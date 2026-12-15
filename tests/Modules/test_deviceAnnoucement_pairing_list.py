#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for the pairing list of Admin > Provisioning when a known device comes back.

A device that left the network (reset) and is paired again is provisioned again, but it
was never added to the pairing list: only a device new to the plugin was.

Modules.deviceAnnoucement is stubbed by tests/conftest.py for the session, so the real one
runs in a subprocess, with the real DeviceExist() / remap_device_nwkid().
"""

import json
import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

OPEN = {"Duration": 240, "Starttime": -10}
CLOSED = {"Duration": 0, "Starttime": -10}
EXPIRED = {"Duration": 240, "Starttime": -300}
ALWAYS = {"Duration": 255, "Starttime": -9999}

# name -> (Status, PreviousStatus or None, NwkId announced, permitTojoin); known as 53ae
CASES = {
    "left_then_new_nwkid": ("Leave", None, "d6ec", OPEN),
    "left_then_same_nwkid": ("Leave", None, "53ae", OPEN),
    "left_pairing_always_open": ("Leave", None, "d6ec", ALWAYS),
    "left_pairing_closed": ("Leave", None, "d6ec", CLOSED),
    "left_pairing_expired": ("Leave", None, "d6ec", EXPIRED),
    "power_cycle": ("inDB", None, "53ae", OPEN),
    "power_cycle_long_after_a_leave": ("inDB", "Leave", "53ae", CLOSED),
}

SNIPPET = textwrap.dedent(
    """
    import json, sys, time, types
    from unittest.mock import MagicMock
    for name in ("Domoticz", "DomoticzEx"):
        mod = types.ModuleType(name)
        mod.Log = mod.Debug = mod.Error = mod.Status = MagicMock()
        sys.modules[name] = mod

    import Modules.readAttributes  # noqa: F401  (first, avoids a circular import)
    import Modules.deviceAnnoucement as annoucement

    # What goes to the radio
    for name in ("lastSeenUpdate", "legrand_refresh_battery_remote", "restart_plugin_reset_ModuleIRCode",
                 "enforce_configure_reporting", "read_attributes_if_needed", "zdp_node_descriptor_request",
                 "zigbee_provision_device", "is_tuya_magic_packet_required"):
        setattr(annoucement, name, MagicMock(name=name, return_value=False))

    IEEE = "000474000082a54f"
    results = {}
    for name, (status, previous, nwkid, permit) in json.loads(sys.argv[1]).items():
        annoucement.zigbee_provision_device.reset_mock()
        device = {"Status": status, "IEEE": IEEE, "Model": "Dimmer switch wo neutral", "Ep": {"01": {}},
                  "MacCapa": "8e", "PowerSource": "Main", "LogicalType": "Router", "Heartbeat": "0"}
        if previous:
            device["PreviousStatus"] = previous
        plugin = MagicMock()
        plugin.ListOfDevices = {"53ae": device}
        plugin.IEEE2NWK = {IEEE: "53ae"}
        plugin.groupmgt = None
        plugin.pluginconf.pluginConf = {"enableReadAttributes": 0, "DropBadAnnoucement": 0}
        plugin.permitTojoin = dict(permit, Starttime=int(time.time()) + permit["Starttime"])

        annoucement.device_annoucementv2(plugin, {}, nwkid + IEEE + "8e", "00")

        results[name] = {
            "listed": [c.args[0] for c in plugin.webserver.add_element_to_devices_in_pairing_mode.call_args_list],
            "provisioned": annoucement.zigbee_provision_device.call_count,
            "status": plugin.ListOfDevices[nwkid]["Status"],
        }

    plugin.webserver = None
    plugin.ListOfDevices[nwkid]["Status"] = "Leave"
    plugin.permitTojoin = {"Duration": 255, "Starttime": 0}
    annoucement.device_annoucementv2(plugin, {}, nwkid + IEEE + "8e", "00")
    results["no_webserver"] = {"status": plugin.ListOfDevices[nwkid]["Status"]}
    print(json.dumps(results))
    """
)


@pytest.fixture(scope="module")
def results():
    completed = subprocess.run(  # nosec B603
        [sys.executable, "-c", SNIPPET, json.dumps(CASES)],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    return json.loads(completed.stdout.strip().splitlines()[-1])


@pytest.mark.parametrize("case, nwkid", [
    ("left_then_new_nwkid", "d6ec"),
    ("left_then_same_nwkid", "53ae"),
    ("left_pairing_always_open", "d6ec"),
])
def test_device_paired_again_is_listed(results, case, nwkid):
    # inDB: the page shows it as paired
    assert results[case] == {"listed": [nwkid], "provisioned": 1, "status": "inDB"}


@pytest.mark.parametrize("case", ["left_pairing_closed", "left_pairing_expired", "power_cycle_long_after_a_leave"])
def test_nothing_is_listed_while_pairing_is_closed(results, case):
    assert results[case]["listed"] == []
    assert results[case]["provisioned"] == 1


def test_power_cycle_during_pairing_is_not_listed(results):
    assert results["power_cycle"]["listed"] == []


def test_without_webserver(results):
    assert results["no_webserver"]["status"] == "inDB"

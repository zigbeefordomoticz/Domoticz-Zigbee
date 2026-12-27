#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Tests for the wait on the Model Name during the pairing (Modules/pairingProcess.py).

Seen on a TS0041 button: it fell asleep before it answered the read of its Model Name. 15 s later the plugin
created a Switch and a Voltage widget on each of its 4 endpoints instead of the button of its certified configuration.

Every test calls processNotinDBDevices() as the heartbeat does, every 5 s. Only the requests sent to the device
and the creation of the widgets are replaced.

The real Modules.* package conflicts with the stubs tests/conftest.py installs for the rest of the session. The
checks are therefore executed in a subprocess, fully isolated from the pytest session.
"""

import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

PREAMBLE = textwrap.dedent(
    """
    import sys, types
    from unittest.mock import MagicMock

    domoticz = types.ModuleType("DomoticzEx")
    for _name in ("Unit", "Connection", "Log", "Debug", "Error", "Status"):
        setattr(domoticz, _name, MagicMock(name=_name))
    domoticz.Configuration = MagicMock(name="Configuration", return_value={})
    sys.modules["DomoticzEx"] = domoticz

    import Modules.tools  # noqa: F401  (import order as in the plugin, avoids a circular import)
    import Modules.readAttributes  # noqa: F401  (same reason)
    import Modules.pairingProcess as pairing
    from Modules.tools import set_status_datastruct

    NWKID = "359e"
    clock = [1000.0]
    pairing.time = types.SimpleNamespace(time=lambda: clock[0])

    reads = []
    created = []
    pairing.ReadAttributeRequest_0000 = lambda self, nwkid, fullScope=True: reads.append(clock[0])
    pairing.zdp_simple_descriptor_request = MagicMock()
    pairing.zdp_node_descriptor_request = MagicMock()
    pairing.is_device_ieee_in_domoticz_db = MagicMock(return_value=False)
    pairing.zigbee_provision_device = MagicMock()

    def _create(self, devices, nwkid):
        created.append((clock[0], self.ListOfDevices[nwkid]["Model"]))
        self.ListOfDevices[nwkid]["Status"] = "inDB"

    pairing.CreateDomoDevice = _create

    def plugin(mac_capa="80", manufacturer="1141", status="8043"):
        button = {"0001": {}, "0006": {}}
        me = MagicMock()
        me.DeviceConf = {"TS0041": {"Ep": {"01": {"0006": ""}}}}
        me.ListOfDevices = {NWKID: {
            "IEEE": "a4c1380000000001", "Status": status, "RIA": "0", "Heartbeat": "0", "Model": "",
            "Manufacturer": manufacturer, "MacCapa": mac_capa, "ProfileID": "0104", "ZDeviceID": "0000",
            "Ep": {"01": dict(button, **{"0000": {}}), "02": dict(button), "03": dict(button), "04": dict(button)},
        }}
        return me

    def run(me, seconds):
        device = me.ListOfDevices[NWKID]
        for _ in range(seconds // 5):
            if device["Status"] in ("inDB", "UNKNOW"):
                return
            clock[0] += 5
            device["Heartbeat"] = str(int(device["Heartbeat"]) + 1)
            pairing.processNotinDBDevices(me, {}, NWKID, device["Status"], int(device["RIA"]))

    def status_logs(me, text):
        return [c for c in me.log.logging.call_args_list if c.args[1] == "Status" and text in c.args[2]]
    """
)


def _run(body):
    result = subprocess.run(  # nosec B603
        [sys.executable, "-c", PREAMBLE + textwrap.dedent(body)],
        cwd=REPO_ROOT, capture_output=True, text=True, timeout=120,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_sleeping_device_without_model_name_is_not_created_from_its_clusters():
    _run(
        """
        me = plugin()
        run(me, 60)
        assert created == []
        assert me.ListOfDevices[NWKID]["Status"] == "8043"
        assert len(status_logs(me, "Wake it up")) == 1
        """
    )


def test_model_name_received_during_the_wait_creates_the_certified_device():
    _run(
        """
        me = plugin()
        run(me, 60)
        me.ListOfDevices[NWKID]["Model"] = "TS0041"
        run(me, 5)
        assert [model for _, model in created] == ["TS0041"]
        """
    )


def test_the_model_name_is_asked_again_every_30_seconds():
    _run(
        """
        me = plugin()
        run(me, 15)
        first = len(reads)
        run(me, 100)
        later = reads[first:]
        assert len(later) == 3, later
        assert all(b - a == 30 for a, b in zip(later, later[1:])), later
        """
    )


def test_the_wait_is_bounded():
    _run(
        """
        me = plugin()
        run(me, 300)
        assert len(created) == 1
        assert 120 <= created[0][0] - 1000 <= 150, created
        assert len(status_logs(me, "did not give its Model Name")) == 1
        """
    )


def test_wait_also_applies_while_endpoints_are_still_described():
    _run(
        """
        me = plugin(status="0043")
        me.ListOfDevices[NWKID]["RIA"] = "4"
        run(me, 60)
        assert created == []
        me.ListOfDevices[NWKID]["Model"] = "TS0041"
        run(me, 5)
        assert [model for _, model in created] == ["TS0041"]
        """
    )


def test_device_which_answers_that_it_has_no_model_name_is_not_delayed():
    _run(
        """
        me = plugin()
        set_status_datastruct(me, "ReadAttributes", NWKID, "01", "0000", "0005", "86")
        run(me, 30)
        assert len(created) == 1
        """
    )


def test_model_without_certified_configuration_is_not_delayed():
    _run(
        """
        me = plugin()
        me.ListOfDevices[NWKID]["Model"] = "UNKNOWN-MODEL"
        run(me, 30)
        assert [model for _, model in created] == ["UNKNOWN-MODEL"]
        """
    )


def test_main_powered_device_is_not_delayed():
    _run(
        """
        me = plugin(mac_capa="8e")
        run(me, 30)
        assert len(created) == 1
        """
    )


def test_profalux_is_not_delayed():
    _run(
        """
        pairing.profalux_fake_deviceModel = MagicMock()
        me = plugin(manufacturer="1110")
        run(me, 30)
        assert len(created) == 1
        """
    )

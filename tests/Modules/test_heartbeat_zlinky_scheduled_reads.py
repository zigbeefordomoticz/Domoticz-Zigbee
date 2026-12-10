#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Tests for Modules/heartbeat.py pollingManufSpecificDevices(): the scheduled ZLinky
reads (ZLinkyPollingPTEC, ZLinkyPolling0702, ZLinkyPollingGlobal, PollingCusterff66).

They used to share one 'ScheduledZLinkyRead' flag. The first read due in a heartbeat
set it, and every other read due in the same heartbeat skipped its turn. With the
Param of the certified ZLinky configurations, ZLinkyPollingGlobal (86400 s) always
comes on a turn of PollingCusterff66 (3600 s), placed before it, so it never ran:
the meter address (0x0702/0x0308) and the subscribed power (0x0b01) were never read
again after pairing.

Coverage:
  - 3 days of heartbeats: each read runs at its own period, the global one included
  - an "HH:MM" target runs once in that minute, not on every heartbeat of it
  - two reads due in the same heartbeat both run

Modules.heartbeat imports the real Modules.* package, which conflicts with the stubs
tests/conftest.py installs for the rest of the session. The checks are therefore
executed in a subprocess, fully isolated from the pytest session.
"""

import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

PREAMBLE = textwrap.dedent(
    """
    import datetime, sys, types
    from unittest.mock import MagicMock

    domoticz = types.ModuleType("DomoticzEx")
    for _name in ("Unit", "Connection", "Log", "Debug", "Error", "Status", "Device"):
        setattr(domoticz, _name, MagicMock(name=_name))
    domoticz.Configuration = MagicMock(name="Configuration", return_value={})
    domoticz.Parameters = {"Name": "Zigbee"}
    domoticz.Devices = {}
    sys.modules["DomoticzEx"] = domoticz

    import plugin  # noqa: F401  resolves the Modules.* circular imports in the right order
    import Modules.heartbeat as hb

    NWKID = "77f0"
    HB_PER_DAY = 86400 // 5

    calls = []
    for _name in ("ReadAttributeReq_ZLinky", "ReadAttributeRequest_ff66",
                  "ReadAttributeReq_Scheduled_ZLinky", "ReadAttributeRequest_0702_ZLinky_TIC",
                  "refresh_zlinky_stge", "ReadAttributeReq_Scheduled_linky_mode"):
        setattr(hb, _name, (lambda n: (lambda self, nwkid: calls.append(n)))(_name))

    def plugin_with(param):
        p = MagicMock()
        p.busy = False
        p.ControllerLink.loadTransmit.return_value = 0
        p.ListOfDevices = {NWKID: {"Param": dict(param)}}
        return p

    def count(name):
        return calls.count(name)

    # Param of a ZLinky_TIC-standard-mono device, in the order it is stored
    ZLINKY_PARAM = {
        "PollingCusterff66": 3600, "ConfigurationReportChunk": 1, "ZLinkyPollingGlobal": 86400,
        "PollingZLinkySTGE": 900, "ZLinkyPollingLinkyMode": 0, "ReadAttributesChunk": 2,
        "ZLinkyPollingPTEC": 900,
    }
    """
)


def run_checks(body):
    script = PREAMBLE + textwrap.dedent(body)
    proc = subprocess.run(  # nosec B603
        [sys.executable, "-c", script],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, (
        f"subprocess failed\n--- stdout ---\n{proc.stdout}\n--- stderr ---\n{proc.stderr}"
    )
    return proc.stdout


def test_each_scheduled_read_runs_at_its_period():
    run_checks(
        """
        p = plugin_with(ZLINKY_PARAM)
        for heartbeat in range(1, 3 * HB_PER_DAY + 1):
            hb.pollingManufSpecificDevices(p, NWKID, heartbeat)

        assert count("ReadAttributeReq_ZLinky") == 3, count("ReadAttributeReq_ZLinky")
        assert count("ReadAttributeRequest_ff66") == 72, count("ReadAttributeRequest_ff66")
        assert count("ReadAttributeReq_Scheduled_ZLinky") == 288, count("ReadAttributeReq_Scheduled_ZLinky")
        assert count("refresh_zlinky_stge") == 288, count("refresh_zlinky_stge")
        """
    )


def test_time_of_day_target_runs_once_in_its_minute():
    run_checks(
        """
        class FrozenClock:
            minute = "07:30"

            @classmethod
            def now(cls):
                return datetime.datetime.strptime("2026-12-10 " + cls.minute, "%Y-%m-%d %H:%M")

        hb.datetime = types.SimpleNamespace(datetime=FrozenClock)

        p = plugin_with({"ZLinkyPollingGlobal": "07:30", "ZLinkyPollingPTEC": 900})
        for heartbeat in range(1, 13):          # one minute of heartbeats at 07:30
            hb.pollingManufSpecificDevices(p, NWKID, heartbeat)
        assert count("ReadAttributeReq_ZLinky") == 1, count("ReadAttributeReq_ZLinky")

        FrozenClock.minute = "07:31"
        hb.pollingManufSpecificDevices(p, NWKID, 13)
        FrozenClock.minute = "07:30"            # same time the next day
        hb.pollingManufSpecificDevices(p, NWKID, 14)
        assert count("ReadAttributeReq_ZLinky") == 2, count("ReadAttributeReq_ZLinky")
        """
    )


def test_two_reads_due_in_the_same_heartbeat_both_run():
    run_checks(
        """
        p = plugin_with({"PollingCusterff66": 3600, "ZLinkyPollingGlobal": 86400})
        hb.pollingManufSpecificDevices(p, NWKID, HB_PER_DAY)

        assert count("ReadAttributeRequest_ff66") == 1, calls
        assert count("ReadAttributeReq_ZLinky") == 1, calls
        """
    )

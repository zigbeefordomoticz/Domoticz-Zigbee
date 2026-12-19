#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Implementation of Zigbee for Domoticz plugin.
#
# SPDX-License-Identifier:    GPL-3.0 license

"""
Log lines of a device that the device filter (MatchingNwkId, MatchingNwkIdStrict) could not see:

  UpdateDevice     level Log without a nwkid: one line per widget update, of every device
  ---> [Unit: ]    given the IEEE as nwkid: hidden even for the selected device
  readZclCluster   level Log: shown for every device once the debug of its cluster was enabled

The lines go through the real LoggingManagement, down to the output. The real Modules.* package
conflicts with the stubs of tests/conftest.py, so the checks run in a subprocess.
"""

import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

PREAMBLE = textwrap.dedent(
    """
    import sys, types
    from itertools import count
    from queue import PriorityQueue
    from unittest.mock import MagicMock

    domoticz = types.ModuleType("DomoticzEx")
    for _name in ("Connection", "Log", "Debug", "Error", "Status", "Unit", "Configuration"):
        setattr(domoticz, _name, MagicMock(name=_name))
    sys.modules["DomoticzEx"] = domoticz

    import Modules.tools  # noqa: F401
    import Modules.readAttributes  # noqa: F401
    import Modules.domoTools as domoTools
    import Modules.readZclClusters as zcl
    import Classes.LoggingManagement as lm

    SELECTED, OTHER = "8cbc", "5c16"
    IEEE = {SELECTED: "00158d0000000001", OTHER: "00158d0000000002"}

    WRITTEN, DIRECT = [], []
    lm.domoticz_log_api = WRITTEN.append           # what the filter lets through
    domoTools.domoticz_log_api = DIRECT.append     # the copy UpdateDevice gives to Domoticz itself
    for _name, _value in (("domo_read_BatteryLevel", 255), ("domo_read_TimedOut", 0), ("domo_read_Color", ""),
                          ("domo_read_nValue_sValue", (0, "0")), ("domo_read_Name", "Plug"), ("domo_update_api", None)):
        setattr(domoTools, _name, MagicMock(return_value=_value))

    class Log(lm.LoggingManagement):
        def __init__(self, conf):
            self.pluginconf = types.SimpleNamespace(pluginConf=conf)
            self.logging_thread, self.logging_queue, self._log_counter = True, PriorityQueue(), count()
            self.reload_debug_settings, self.threadLogConfig, self._thread_filter = False, {}, set()

    def make_plugin(strict, matching=SELECTED, **conf):
        settings = {"MatchingNwkId": matching, "MatchingNwkIdStrict": strict, "enablePluginLogging": False, "logThreadName": False,
                    "forceSwitchSelectorPushButton": 0, "logDeviceUpdate": 1, "Widget": 0, "WidgetUpdate": 0, "ZclClusters": 0, "Electric": 0}
        settings.update(conf)
        p = types.SimpleNamespace(pluginconf=types.SimpleNamespace(pluginConf=settings), log=Log(settings), DeviceConf={}, PluginStores={})
        p.IEEE2NWK = {ieee: nwkid for nwkid, ieee in IEEE.items()}
        p.ListOfDevices = {nwkid: {"IEEE": ieee, "Model": ""} for nwkid, ieee in IEEE.items()}
        p.readZclClusters = {"0702": {"Description": "Metering", "Debug": "Electric", "Attributes": {"0400": {"Name": "InstantaneousDemand"}}}}
        return p

    def output(p):
        while not p.log.logging_queue.empty():
            lm.process_logging_event(p.log, p.log.logging_queue.get())
        lines = list(WRITTEN), list(DIRECT)
        WRITTEN.clear()
        DIRECT.clear()
        return lines

    def update(p, nwkid):
        domoTools.update_domoticz_widget(p, {}, IEEE[nwkid], 1, 0, "216.0", 255, 12)
        return output(p)

    def report(p, nwkid):
        zcl.debug_logging(p, nwkid, "01", "0702", "0400", "2a", "0003", "0000d8", 216.0)
        return output(p)[0]
    """
)


def _run(snippet):
    result = subprocess.run(  # nosec B603
        [sys.executable, "-c", PREAMBLE + textwrap.dedent(snippet)],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, "stdout:\n%s\nstderr:\n%s" % (result.stdout, result.stderr)


def test_update_device_follows_strict():
    _run(
        """
        line = "UpdateDevice - (           Plug) 0:216.0"
        assert update(make_plugin(strict=1), SELECTED) == ([line], [line])
        assert update(make_plugin(strict=1), OTHER) == ([], [])
        """
    )


def test_update_device_is_a_normal_log_line_otherwise():
    _run(
        """
        for settings in ({"strict": 0}, {"strict": 1, "matching": "ffff"}):
            for nwkid in (SELECTED, OTHER):
                written, direct = update(make_plugin(**settings), nwkid)
                assert len(written) == len(direct) == 1, (settings, nwkid, written, direct)
        assert update(make_plugin(strict=0, logDeviceUpdate=0), SELECTED) == ([], [])
        """
    )


def test_update_device_passes_its_nwkid():
    _run(
        """
        written, _ = update(make_plugin(strict=0, logThreadName=True), SELECTED)
        assert "[8cbc]UpdateDevice" in written[0], written
        """
    )


def test_widget_debug_line_is_matched_on_the_nwkid():
    _run(
        """
        for strict in (0, 1):
            written, _ = update(make_plugin(strict, Widget=1, logDeviceUpdate=0), SELECTED)
            assert len(written) == 1 and written[0].startswith("--->  [Unit: 1]"), written
            assert update(make_plugin(strict, Widget=1, logDeviceUpdate=0), OTHER) == ([], [])
        """
    )


def test_read_zcl_cluster_is_a_debug_line_of_its_cluster():
    _run(
        """
        for strict in (0, 1):
            # ZclClusters is off: the line only needs the setting of the cluster
            written = report(make_plugin(strict, Electric=1), SELECTED)
            assert len(written) == 1 and written[0].startswith("readZclCluster - 0x8cbc/01 0x0702 Metering"), written
            assert report(make_plugin(strict, Electric=1), OTHER) == []
        assert len(report(make_plugin(0, matching="ffff", Electric=1), OTHER)) == 1
        assert report(make_plugin(0, matching="ffff", ZclClusters=1), OTHER) == []
        """
    )

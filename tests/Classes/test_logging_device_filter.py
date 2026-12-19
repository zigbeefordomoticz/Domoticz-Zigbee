#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_logging_device_filter.py
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Unit tests for the device filter of the Debug lines (Classes/LoggingManagement.py), settings
MatchingNwkId and MatchingNwkIdStrict.

A line without a device reached the filter as the text "None": as soon as MatchingNwkId held an
address, every such line was hidden, whatever its module. The lines go here from logging() to the
output, as the text was made between the two.

Run with:
    pytest tests/Classes/test_logging_device_filter.py -v
"""

import subprocess
import sys
from itertools import count
from pathlib import Path
from queue import PriorityQueue
from types import SimpleNamespace
from unittest.mock import patch

import pytest

# tests/conftest.py installs the DomoticzEx fake at import time, before collection
import Classes.LoggingManagement as lm  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
NO_DEVICE = [None, "", "ffff", "fffc"]


def _make_log(matching="ffff", strict=0, thread_name=False):
    return SimpleNamespace(
        logging_thread=True,
        logging_queue=PriorityQueue(),
        _log_counter=count(),
        reload_debug_settings=False,
        threadLogConfig={},
        ListOfDevices={"a1b2": {"Model": "TRV"}},
        PluginHealth={},
        permitTojoin={},
        pluginconf=SimpleNamespace(pluginConf={
            "Input": 1,
            "Tuya": 0,
            "MatchingNwkId": matching,
            "MatchingNwkIdStrict": strict,
            "enablePluginLogging": False,
            "logThreadName": thread_name,
        }),
    )


def _written(log, nwkid, level="Debug", module="Input"):
    """What the plugin writes of one line, from the call to the output."""
    lm.LoggingManagement.logging(log, module, level, "message", nwkid)
    with patch.object(lm, "domoticz_log_api") as output, \
         patch.object(lm, "_should_log_debug", return_value=True):
        while not log.logging_queue.empty():
            lm.process_logging_event(log, log.logging_queue.get())
    return [call.args[0] for call in output.call_args_list]


class TestLineWithoutDevice:

    @pytest.mark.parametrize("nwkid", NO_DEVICE)
    @pytest.mark.parametrize("strict", [0, 1])
    def test_shown_when_no_device_is_selected(self, nwkid, strict):
        assert _written(_make_log("ffff", strict), nwkid) == ["message"]

    @pytest.mark.parametrize("nwkid", NO_DEVICE)
    def test_shown_beside_the_selected_device(self, nwkid):
        assert _written(_make_log("a1b2"), nwkid) == ["message"]

    @pytest.mark.parametrize("nwkid", NO_DEVICE)
    def test_hidden_when_strict(self, nwkid):
        assert _written(_make_log("a1b2", strict=1), nwkid) == []

    def test_still_needs_its_module(self):
        assert _written(_make_log("a1b2"), None, module="Tuya") == []

    def test_other_levels_ignore_the_filter(self):
        assert _written(_make_log("a1b2", strict=1), None, level="Log") == ["message"]


class TestLineWithDevice:

    @pytest.mark.parametrize("strict", [0, 1])
    @pytest.mark.parametrize("matching", ["ffff", "a1b2", "A1B2", "3c4d,a1b2", "3c4d, a1b2 "])
    def test_selected(self, matching, strict):
        assert _written(_make_log(matching, strict), "a1b2") == ["message"]
        assert _written(_make_log(matching, strict), "A1B2") == ["message"]

    @pytest.mark.parametrize("strict", [0, 1])
    def test_another_device(self, strict):
        assert _written(_make_log("3c4d", strict), "a1b2") == []


class TestHiddenByStrict:
    """What a caller asks before a routine Log line, as logging() does not filter that level."""

    @pytest.mark.parametrize("nwkid", ["a1b2", "3c4d", *NO_DEVICE])
    @pytest.mark.parametrize("matching, strict", [("ffff", 0), ("ffff", 1), ("a1b2", 0)])
    def test_nothing_without_strict_or_without_a_selection(self, matching, strict, nwkid):
        assert lm.LoggingManagement.is_hidden_by_strict(_make_log(matching, strict), nwkid) is False

    @pytest.mark.parametrize("nwkid, hidden", [("a1b2", False), ("A1B2", False), ("3c4d", True), *((none, True) for none in NO_DEVICE)])
    def test_strict(self, nwkid, hidden):
        assert lm.LoggingManagement.is_hidden_by_strict(_make_log("a1b2", strict=1), nwkid) is hidden


class TestNoDeviceIsNotAText:

    def test_prefix(self):
        line, = _written(_make_log(thread_name=True), None)
        assert line.endswith("[]message")
        line, = _written(_make_log(thread_name=True), "a1b2")
        assert line.endswith("[a1b2]message")

    def test_error_history(self):
        log = _make_log()
        assert lm.loggingBuildContext(log, "thread", "Input", "message", None)["nwkid"] is None
        assert "DeviceInfos" not in lm.loggingBuildContext(log, "thread", "Input", "message", None)
        assert "DeviceInfos" in lm.loggingBuildContext(log, "thread", "Input", "message", "a1b2")


def test_the_setting_is_offered_and_off_by_default():
    # In a child process: conftest.py replaces Modules.tools, which PluginConf needs for real
    code = """
import sys, types
sys.modules["DomoticzEx"] = types.ModuleType("DomoticzEx")
from Classes.PluginConf import SETTINGS
setting = SETTINGS["VerboseLogging"]["param"]["MatchingNwkIdStrict"]
print(setting["type"], setting["default"], setting["restart"], setting["hidden"])
"""
    result = subprocess.run([sys.executable, "-c", code], cwd=REPO_ROOT, capture_output=True, text=True)
    assert result.stdout.strip() == "bool 0 0 False", result.stderr

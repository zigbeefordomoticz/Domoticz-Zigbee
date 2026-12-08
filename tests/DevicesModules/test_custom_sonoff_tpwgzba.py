#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for the Sonoff TP-WGZBA thermostat panel Param handlers in DevicesModules.custom_sonoff
(z4d-certified-devices#201).

Attributes, types and ranges mirror zigbee-herdsman-converters (src/devices/sonoff.ts, TP-WGZBA):
- fc11/0x6028 relayOutputType, bitmap8: bit 0 = 3 A relay, bit 1 = dry contact, 0 = NO, 1 = NC
- fc11/0x6035 radarEnable, boolean; fc11/0x6020 radarSensitivityLevel, uint8 0..2
- 0201/0x0010 localTemperatureCalibration, int8 in tenths of °C, -10..+10 °C
The fc11 attributes are written without manufacturer code, as upstream does.
"""

import importlib
import os
import sys
import types
from unittest.mock import MagicMock

import pytest


def _ensure_stub(name, **attrs):
    mod = sys.modules.get(name)
    if mod is None:
        mod = types.ModuleType(name)
        sys.modules[name] = mod
    for k, v in attrs.items():
        if not hasattr(mod, k):
            setattr(mod, k, v)
    return mod


@pytest.fixture(scope="module")
def sonoff_module():
    _ensure_stub("Modules.basicOutputs", write_attribute=MagicMock(name="write_attribute"))
    _ensure_stub("Modules.sendZigateCommand", raw_APS_request=MagicMock(name="raw_APS_request"))
    _ensure_stub("Modules.tools",
                 get_device_config_param=MagicMock(name="get_device_config_param", return_value=None),
                 get_and_inc_ZCL_SQN=MagicMock(name="get_and_inc_ZCL_SQN", return_value="2a"),
                 is_ack_tobe_disabled=MagicMock(name="is_ack_tobe_disabled", return_value=False),
                 retreive_cmd_payload_from_8002=MagicMock(name="retreive_cmd_payload_from_8002"))
    _ensure_stub("Modules.zigateConsts", ZIGATE_EP="01")

    # Only load custom_sonoff, not every DevicesModules.custom_* module.
    injected_pkg = "DevicesModules" not in sys.modules
    if injected_pkg:
        pkg = types.ModuleType("DevicesModules")
        pkg.__path__ = [os.path.join(os.path.dirname(__file__), "..", "..", "DevicesModules")]
        sys.modules["DevicesModules"] = pkg

    sys.modules.pop("DevicesModules.custom_sonoff", None)
    mod = importlib.import_module("DevicesModules.custom_sonoff")
    yield mod
    sys.modules.pop("DevicesModules.custom_sonoff", None)
    if injected_pkg:
        sys.modules.pop("DevicesModules", None)


NWKID = "1234"


@pytest.fixture
def plugin(sonoff_module):
    self = MagicMock(name="plugin")
    self.log.logging = MagicMock(name="logging")
    self.ListOfDevices = {NWKID: {"Model": "TP-WGZBA", "Param": {}}}
    sonoff_module.write_attribute = MagicMock(name="write_attribute")
    return self


def _apply(sonoff_module, plugin, param, value):
    setting = sonoff_module.SONOFF_DEVICE_PARAMETERS[param]
    setting["callable"](plugin, NWKID, value)


def _written(sonoff_module):
    assert sonoff_module.write_attribute.call_count == 1
    args = sonoff_module.write_attribute.call_args.args
    # self, key, EPin, EPout, clusterID, manuf_id, manuf_spec, attribute, data_type, data
    return {"ep": args[3], "cluster": args[4], "manuf_spec": args[6], "attribute": args[7], "data_type": args[8], "data": args[9]}


def _error_codes(plugin):
    return [c.args[4]["Error code"] for c in plugin.log.logging.call_args_list if c.args[1] == "Error"]


# ─── relay output type, fc11/0x6028 ─────────────────────────────────────────────

@pytest.mark.parametrize("param, value, other_param, other_value, data", [
    ("SONOFF_TPWGZBA_RELAY_OUTPUT", 1, None, None, "01"),                                    # relay NC, contact NO (not set)
    ("SONOFF_TPWGZBA_RELAY_OUTPUT", 0, None, None, "00"),
    ("SONOFF_TPWGZBA_DRY_CONTACT_OUTPUT", 1, None, None, "02"),                              # contact NC, relay NO (not set)
    ("SONOFF_TPWGZBA_RELAY_OUTPUT", 1, "SONOFF_TPWGZBA_DRY_CONTACT_OUTPUT", 1, "03"),        # both NC
    ("SONOFF_TPWGZBA_DRY_CONTACT_OUTPUT", 0, "SONOFF_TPWGZBA_RELAY_OUTPUT", 1, "01"),        # relay bit kept
    ("SONOFF_TPWGZBA_RELAY_OUTPUT", "1", "SONOFF_TPWGZBA_DRY_CONTACT_OUTPUT", "0", "01"),    # strings from the WebUI
    ("SONOFF_TPWGZBA_RELAY_OUTPUT", True, None, None, "01"),
])
def test_relay_output_writes_both_bits(sonoff_module, plugin, param, value, other_param, other_value, data):
    plugin.ListOfDevices[NWKID]["Param"][param] = value
    if other_param:
        plugin.ListOfDevices[NWKID]["Param"][other_param] = other_value

    _apply(sonoff_module, plugin, param, value)

    w = _written(sonoff_module)
    assert (w["ep"], w["cluster"], w["manuf_spec"]) == ("01", "fc11", "00")
    assert (w["attribute"], w["data_type"], w["data"]) == ("6028", "18", data)


@pytest.mark.parametrize("value", [2, -1, 0.5, "NC", None, [1]])
def test_relay_output_invalid_value_is_not_sent(sonoff_module, plugin, value):
    _apply(sonoff_module, plugin, "SONOFF_TPWGZBA_RELAY_OUTPUT", value)

    sonoff_module.write_attribute.assert_not_called()
    assert _error_codes(plugin) == ["SONOFF-TPWGZBA-01"]


def test_relay_output_invalid_other_output_is_not_sent(sonoff_module, plugin):
    plugin.ListOfDevices[NWKID]["Param"]["SONOFF_TPWGZBA_DRY_CONTACT_OUTPUT"] = 5

    _apply(sonoff_module, plugin, "SONOFF_TPWGZBA_RELAY_OUTPUT", 1)

    sonoff_module.write_attribute.assert_not_called()
    error = [c for c in plugin.log.logging.call_args_list if c.args[1] == "Error"][0]
    assert error.args[4]["Param"] == "SONOFF_TPWGZBA_DRY_CONTACT_OUTPUT"


# ─── temperature calibration, 0201/0x0010 ───────────────────────────────────────

@pytest.mark.parametrize("value, data", [
    (0, "00"),
    (1.5, "0f"),       # 15 tenths
    (-1.5, "f1"),      # two's complement of -15
    (10, "64"),
    (-10, "9c"),
    ("-0.2", "fe"),    # string from the WebUI
])
def test_calibration_writes_int8_tenths(sonoff_module, plugin, value, data):
    _apply(sonoff_module, plugin, "SONOFF_TPWGZBA_TEMP_CALIBRATION", value)

    w = _written(sonoff_module)
    assert (w["ep"], w["cluster"], w["manuf_spec"]) == ("01", "0201", "00")
    assert (w["attribute"], w["data_type"], w["data"]) == ("0010", "28", data)


@pytest.mark.parametrize("value", [10.1, -11, "abc", None, True])
def test_calibration_invalid_value_is_not_sent(sonoff_module, plugin, value):
    _apply(sonoff_module, plugin, "SONOFF_TPWGZBA_TEMP_CALIBRATION", value)

    sonoff_module.write_attribute.assert_not_called()
    assert _error_codes(plugin) == ["SONOFF-TPWGZBA-01"]


# ─── radar ──────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("param, value, attribute, data_type, data", [
    ("SONOFF_TPWGZBA_RADAR", 1, "6035", "10", "01"),
    ("SONOFF_TPWGZBA_RADAR", 0, "6035", "10", "00"),
    ("SONOFF_TPWGZBA_RADAR_SENSITIVITY", 0, "6020", "20", "00"),
    ("SONOFF_TPWGZBA_RADAR_SENSITIVITY", "2", "6020", "20", "02"),
])
def test_radar_settings_write_attribute(sonoff_module, plugin, param, value, attribute, data_type, data):
    _apply(sonoff_module, plugin, param, value)

    w = _written(sonoff_module)
    assert (w["ep"], w["cluster"], w["manuf_spec"]) == ("01", "fc11", "00")
    assert (w["attribute"], w["data_type"], w["data"]) == (attribute, data_type, data)


@pytest.mark.parametrize("param, value", [
    ("SONOFF_TPWGZBA_RADAR", 2),
    ("SONOFF_TPWGZBA_RADAR_SENSITIVITY", 3),
    ("SONOFF_TPWGZBA_RADAR_SENSITIVITY", "high"),
])
def test_radar_invalid_value_is_not_sent(sonoff_module, plugin, param, value):
    _apply(sonoff_module, plugin, param, value)

    sonoff_module.write_attribute.assert_not_called()
    assert _error_codes(plugin) == ["SONOFF-TPWGZBA-01"]


# ─── registry ───────────────────────────────────────────────────────────────────

def test_tpwgzba_params_are_registered_with_a_description(sonoff_module):
    for param in ("SONOFF_TPWGZBA_RELAY_OUTPUT", "SONOFF_TPWGZBA_DRY_CONTACT_OUTPUT", "SONOFF_TPWGZBA_TEMP_CALIBRATION",
                  "SONOFF_TPWGZBA_RADAR", "SONOFF_TPWGZBA_RADAR_SENSITIVITY"):
        setting = sonoff_module.SONOFF_DEVICE_PARAMETERS[param]
        assert callable(setting["callable"])
        assert setting["description"].startswith("TP-WGZBA ")

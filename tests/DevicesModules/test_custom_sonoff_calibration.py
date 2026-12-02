#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for the Sonoff fc11 calibration Params
(SONOFF_TEMP_CALIBRATION 0x2003, SONOFF_HUMI_CALIBRATION 0x2004) in DevicesModules.custom_sonoff.

The device stores the offset as an int16 in hundredths (°C or %RH)
(zigbee-herdsman-converters: scale 100, -50..+50, step 0.1). A negative offset
used to be formatted as "-064", which the raw write encoder rejects with a
struct.error, so it never reached the device.
"""

import os
import sys
import types
import importlib

import pytest
from unittest.mock import MagicMock

from Zigbee.encoder_tools import decode_endian_data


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

    # Same isolation as test_custom_sonoff_swv_zfe.py: load custom_sonoff only,
    # not every DevicesModules.custom_* module.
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


@pytest.fixture
def plugin(sonoff_module):
    self = MagicMock(name="plugin")
    self.log.logging = MagicMock(name="logging")
    sonoff_module.write_attribute = MagicMock(name="write_attribute")
    return self


def _error_codes(plugin):
    return [
        c.args[4]["Error code"]
        for c in plugin.log.logging.call_args_list
        if c.args[1] == "Error" and len(c.args) > 4
    ]


@pytest.mark.parametrize("offset, expected", [
    (0, "0000"),
    (2, "00c8"),
    (1.5, "0096"),
    (0.1, "000a"),
    (-1, "ff9c"),
    (-1.5, "ff6a"),
    (-0.1, "fff6"),
    (50, "1388"),
    (-50, "ec78"),
])
def test_temperature_calibration_writes_int16_hundredths(sonoff_module, plugin, offset, expected):
    sonoff_module.sonoff_temperature_calibration(plugin, "1234", offset)

    sonoff_module.write_attribute.assert_called_once()
    args = sonoff_module.write_attribute.call_args.args
    # cluster, manuf id, manuf spec, attribute, data type, data
    assert args[4:10] == ("fc11", "0000", "00", "2003", "29", expected)


@pytest.mark.parametrize("offset", [-50, -1.5, -1, -0.1, 0, 0.1, 2, 50])
def test_encoded_offset_goes_through_the_raw_encoder(sonoff_module, plugin, offset):
    """The value must survive decode_endian_data (int16, little endian on the wire)."""
    sonoff_module.sonoff_temperature_calibration(plugin, "1234", offset)

    data = sonoff_module.write_attribute.call_args.args[9]
    wire = decode_endian_data(data, "29")
    assert int.from_bytes(bytes.fromhex(wire), "little", signed=True) == round(offset * 100)


@pytest.mark.parametrize("offset", [50.1, -50.1, 100, -100])
def test_out_of_range_offset_is_not_written(sonoff_module, plugin, offset):
    sonoff_module.sonoff_temperature_calibration(plugin, "1234", offset)

    sonoff_module.write_attribute.assert_not_called()
    assert _error_codes(plugin) == ["SONOFF-CALIB-02"]


@pytest.mark.parametrize("offset", ["1", None, True, [1], {"v": 1}])
def test_non_numeric_offset_is_not_written(sonoff_module, plugin, offset):
    sonoff_module.sonoff_temperature_calibration(plugin, "1234", offset)

    sonoff_module.write_attribute.assert_not_called()
    assert _error_codes(plugin) == ["SONOFF-CALIB-01"]


def test_param_is_registered(sonoff_module):
    assert sonoff_module.SONOFF_DEVICE_PARAMETERS["SONOFF_TEMP_CALIBRATION"] is sonoff_module.sonoff_temperature_calibration


# Humidity calibration (SONOFF_HUMI_CALIBRATION, attribute 0x2004): same
# encoding, %RH in hundredths.

@pytest.mark.parametrize("offset, expected", [
    (0, "0000"),
    (3, "012c"),
    (-2.5, "ff06"),
    (50, "1388"),
    (-50, "ec78"),
])
def test_humidity_calibration_writes_int16_hundredths(sonoff_module, plugin, offset, expected):
    sonoff_module.sonoff_humidity_calibration(plugin, "1234", offset)

    sonoff_module.write_attribute.assert_called_once()
    args = sonoff_module.write_attribute.call_args.args
    assert args[4:10] == ("fc11", "0000", "00", "2004", "29", expected)


@pytest.mark.parametrize("offset, code", [(51, "SONOFF-CALIB-02"), ("3", "SONOFF-CALIB-01")])
def test_invalid_humidity_offset_is_not_written(sonoff_module, plugin, offset, code):
    sonoff_module.sonoff_humidity_calibration(plugin, "1234", offset)

    sonoff_module.write_attribute.assert_not_called()
    assert _error_codes(plugin) == [code]


def test_humidity_param_is_registered(sonoff_module):
    assert sonoff_module.SONOFF_DEVICE_PARAMETERS["SONOFF_HUMI_CALIBRATION"] is sonoff_module.sonoff_humidity_calibration

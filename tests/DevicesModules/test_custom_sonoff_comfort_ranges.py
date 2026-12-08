#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for the Sonoff fc11 comfort-range Params (SONOFF_TEMP_MAX/MIN,
SONOFF_HUMI_MAX/MIN) in DevicesModules.custom_sonoff.

Attribute ids, from zigbee-herdsman-converters (SNZB-02D, -02DR2, -02UL) and
zha-device-handlers (snzb02d): 0x0003 comfortTemperatureMax,
0x0004 comfortTemperatureMin, 0x0005 comfortHumidityMin,
0x0006 comfortHumidityMax. The humidity pair used to be swapped.
"""

import os
import sys
import types
import importlib

import pytest
from unittest.mock import MagicMock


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


def test_comfort_range_attribute_ids(sonoff_module):
    assert sonoff_module.SONOFF_MAX_TEMP == "0003"
    assert sonoff_module.SONOFF_MIN_TEMP == "0004"
    assert sonoff_module.SONOFF_MIN_HUMI == "0005"
    assert sonoff_module.SONOFF_MAX_HUMI == "0006"


def test_humidity_min_and_max_go_to_their_own_attribute(sonoff_module):
    params = {"SONOFF_TEMP_MAX": 2700, "SONOFF_TEMP_MIN": 1900, "SONOFF_HUMI_MAX": 6000, "SONOFF_HUMI_MIN": 4000}
    plugin = MagicMock(name="plugin")
    sonoff_module.get_device_config_param = MagicMock(side_effect=lambda self, nwkid, key: params.get(key))
    sonoff_module.write_attribute = MagicMock(name="write_attribute")

    sonoff_module.sonoff_temp_humi_ranges(plugin, "1234", None)

    written = {c.args[7]: c.args[9] for c in sonoff_module.write_attribute.call_args_list}
    assert written == {"0003": "0a8c", "0004": "076c", "0005": "0fa0", "0006": "1770"}

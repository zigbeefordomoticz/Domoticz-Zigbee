#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for the Sonoff BASIC-ZB1GSP overload protection Param handlers in
DevicesModules.custom_sonoff.

Attributes, types and limits mirror zigbee-herdsman-converters
(src/devices/sonoff.ts, BASIC-ZB1GSP): fc11 0x700c-0x7011, enable flags uint8,
thresholds uint32 in milli-units, written without manufacturer code.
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


@pytest.fixture
def plugin(sonoff_module):
    self = MagicMock(name="plugin")
    self.log.logging = MagicMock(name="logging")
    sonoff_module.write_attribute.reset_mock()
    return self


def _written(sonoff_module):
    assert sonoff_module.write_attribute.call_count == 1
    args = sonoff_module.write_attribute.call_args.args
    # self, key, EPin, EPout, clusterID, manuf_id, manuf_spec, attribute, data_type, data
    return {"ep": args[3], "cluster": args[4], "manuf_spec": args[6], "attribute": args[7], "data_type": args[8], "data": args[9]}


@pytest.mark.parametrize("param, value, attribute, data_type, data", [
    ("SONOFF_OVERLOAD_CURRENT_ENABLE", 1, "700c", "20", "01"),
    ("SONOFF_OVERLOAD_CURRENT_ENABLE", 0, "700c", "20", "00"),
    ("SONOFF_OVERLOAD_CURRENT_MAX", 16, "700d", "23", "00003e80"),      # 16 A = 16000 mA
    ("SONOFF_OVERLOAD_CURRENT_MAX", 0.1, "700d", "23", "00000064"),     # 100 mA
    ("SONOFF_OVERLOAD_CURRENT_MAX", "10.5", "700d", "23", "00002904"),  # 10500 mA, string from the WebUI
    ("SONOFF_OVERLOAD_VOLTAGE_ENABLE", True, "700e", "20", "01"),
    ("SONOFF_OVERLOAD_VOLTAGE_MAX", 250, "700f", "23", "0003d090"),     # 250000 mV
    ("SONOFF_OVERLOAD_POWER_ENABLE", 1, "7010", "20", "01"),
    ("SONOFF_OVERLOAD_POWER_MAX", 3500, "7011", "23", "003567e0"),      # 3500000 mW
])
def test_overload_param_writes_attribute(sonoff_module, plugin, param, value, attribute, data_type, data):
    sonoff_module.SONOFF_DEVICE_PARAMETERS[param](plugin, "1234", value)

    w = _written(sonoff_module)
    assert (w["ep"], w["cluster"], w["manuf_spec"]) == ("01", "fc11", "00")
    assert (w["attribute"], w["data_type"], w["data"]) == (attribute, data_type, data)


@pytest.mark.parametrize("param, value", [
    ("SONOFF_OVERLOAD_CURRENT_ENABLE", 2),
    ("SONOFF_OVERLOAD_CURRENT_ENABLE", 0.5),
    ("SONOFF_OVERLOAD_CURRENT_MAX", 0),
    ("SONOFF_OVERLOAD_CURRENT_MAX", 33),
    ("SONOFF_OVERLOAD_CURRENT_MAX", "abc"),
    ("SONOFF_OVERLOAD_CURRENT_MAX", None),
    ("SONOFF_OVERLOAD_VOLTAGE_MAX", 84),
    ("SONOFF_OVERLOAD_POWER_MAX", 7681),
])
def test_overload_param_invalid_value_is_not_sent(sonoff_module, plugin, param, value):
    sonoff_module.SONOFF_DEVICE_PARAMETERS[param](plugin, "1234", value)

    sonoff_module.write_attribute.assert_not_called()
    errors = [c for c in plugin.log.logging.call_args_list if c.args[1] == "Error"]
    assert len(errors) == 1
    assert errors[0].args[4]["Error code"] == "SONOFF-OVERLOAD-01"


def test_every_overload_param_is_registered(sonoff_module):
    for param in sonoff_module.SONOFF_OVERLOAD_PROTECTION:
        assert callable(sonoff_module.SONOFF_DEVICE_PARAMETERS[param])

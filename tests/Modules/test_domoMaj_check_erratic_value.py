#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests for Modules/domoMaj.py:check_erratic_value.

An out-of-range value (e.g. a Temp outside [-50, 100]) is dropped. A streak of 6 in a row is reported
once: as an Error the first time for a device since the plugin started, then as a Warning, so a faulty
sensor does not fill the Error log and its history. The device parameter eraticTempRange replaces the
range; disableTrackingEraticValue drops the values without logging.
"""

import sys
import types
import importlib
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


@pytest.fixture
def domoMaj_module():
    stubs = {
        "Modules.basicOutputs": dict(read_attribute=MagicMock()),
        "Modules.domoticzAbstractLayer": dict(
            domo_check_unit=MagicMock(), domo_read_Device_Idx=MagicMock(), domo_read_nValue_sValue=MagicMock(),
            domo_read_Options=MagicMock(), domo_read_SwitchType_SubType_Type=MagicMock(), domo_update_api=MagicMock(),
            find_widget_unit_from_WidgetID=MagicMock(), is_dimmable_blind=MagicMock(),
        ),
        "Modules.domoTools": dict(
            RetreiveSignalLvlBattery=MagicMock(), retrieve_widget_type_list=MagicMock(), TypeFromCluster=MagicMock(),
            remove_bad_cluster_type_entry=MagicMock(), update_domoticz_widget=MagicMock(),
        ),
        "Modules.linky": dict(linky_tarif_color=MagicMock(), linky_tarif_color_ntarf=MagicMock()),
        "Modules.switchSelectorWidgets": dict(SWITCH_SELECTORS={}),
        "Modules.tools": dict(
            get_device_config_param=MagicMock(return_value=None), get_deviceconf_parameter_value=MagicMock(return_value=None),
            is_fake_ep=MagicMock(return_value=False), str_round=MagicMock(), zigpy_plugin_sanity_check=MagicMock(return_value=False),
        ),
        "Modules.zigateConsts": dict(THERMOSTAT_MODE_2_LEVEL={}, ZIGATE_EP="01"),
        "Modules.zlinky": dict(
            ZLINK_CONF_MODEL=(), get_instant_power=MagicMock(), get_notification_day_color=MagicMock(),
            get_tarif_color=MagicMock(), zlinky_sum_all_indexes=MagicMock(),
        ),
        "Zigbee.zdpCommands": dict(zdp_IEEE_address_request=MagicMock()),
    }
    for name, attrs in stubs.items():
        _ensure_stub(name, **attrs)

    sys.modules.pop("Modules.domoMaj", None)
    mod = importlib.import_module("Modules.domoMaj")
    yield mod
    sys.modules.pop("Modules.domoMaj", None)


NWKID = "86e6"
DEVICE = {
    "ZDeviceName": "Kitchen sensor",
    "Model": "TS0201",
    "Manufacturer Name": "_TZ3000_test",
    "IEEE": "00158d0000000001",
}


def _plugin(param=None):
    plugin = MagicMock()
    plugin.log.logging = MagicMock()
    plugin.erratic_value_reported = set()
    plugin.ListOfDevices = {NWKID: dict(DEVICE, Param=param or {})}
    return plugin


def _logs(plugin, log_type=None):
    return [c for c in plugin.log.logging.call_args_list if log_type is None or c.args[1] == log_type]


def _feed(domoMaj_module, plugin, values, low=-50, high=100):
    return [domoMaj_module.check_erratic_value(plugin, NWKID, "Temp", v, low, high) for v in values]


def test_value_in_range_is_accepted_and_clears_the_streak(domoMaj_module):
    plugin = _plugin()
    assert _feed(domoMaj_module, plugin, [200]) == [True]
    assert "Erratic_Temp" in plugin.ListOfDevices[NWKID]

    assert _feed(domoMaj_module, plugin, [21.5]) == [False]
    assert "Erratic_Temp" not in plugin.ListOfDevices[NWKID]


def test_bounds_are_included(domoMaj_module):
    plugin = _plugin()
    assert _feed(domoMaj_module, plugin, [-50, 100]) == [False, False]


def test_first_five_aberrant_values_log_debug_only(domoMaj_module):
    plugin = _plugin()
    assert _feed(domoMaj_module, plugin, [-273] * 5) == [True] * 5
    assert [c.args[1] for c in _logs(plugin)] == ["Debug"] * 5


def test_first_streak_is_one_error_with_device_details_and_code(domoMaj_module):
    plugin = _plugin()
    assert all(_feed(domoMaj_module, plugin, [655.35] * 20))

    errors = _logs(plugin, "Error")
    assert len(errors) == 1
    assert _logs(plugin, "Warning") == []
    message = errors[0].args[2]
    for expected in ("Aberrant Temp: 655.35", NWKID, "Kitchen sensor", "TS0201", "_TZ3000_test", "00158d0000000001",
                     "[-50, 100]", "eraticTempRange", "disableTrackingEraticValue"):
        assert expected in message
    context = errors[0].kwargs["context"]
    assert context["Error code"] == "ERRV0001"
    assert context["Model"] == "TS0201"


def test_later_streaks_are_one_warning_each(domoMaj_module):
    plugin = _plugin()
    _feed(domoMaj_module, plugin, [655.35] * 6 + [21.0] + [655.35] * 10 + [21.0] + [655.35] * 6)

    assert len(_logs(plugin, "Error")) == 1
    assert len(_logs(plugin, "Warning")) == 2


def test_error_is_once_per_device(domoMaj_module):
    plugin = _plugin()
    plugin.ListOfDevices["1234"] = {"Param": {}}
    _feed(domoMaj_module, plugin, [655.35] * 6)
    for _ in range(6):
        domoMaj_module.check_erratic_value(plugin, "1234", "Temp", 655.35, -50, 100)

    assert [c.args[3] for c in _logs(plugin, "Error")] == [NWKID, "1234"]


def test_tracking_disabled_drops_the_value_silently(domoMaj_module):
    plugin = _plugin({"disableTrackingEraticValue": 1})
    assert all(_feed(domoMaj_module, plugin, [655.35] * 10))
    plugin.log.logging.assert_not_called()


def test_device_range_parameter_replaces_the_default(domoMaj_module):
    plugin = _plugin({"eraticTempRange": [-30, 120]})
    assert _feed(domoMaj_module, plugin, [110, -30, 120]) == [False, False, False]
    assert _feed(domoMaj_module, plugin, [-35, 121]) == [True, True]


@pytest.mark.parametrize("bad_range", ["-30;120", [120, -30], [1], [0, "x"], [True, 5], 42])
def test_invalid_range_parameter_falls_back_with_one_warning(domoMaj_module, bad_range):
    plugin = _plugin({"eraticTempRange": bad_range})
    assert _feed(domoMaj_module, plugin, [110, 21.0, 22.0]) == [True, False, False]

    warnings = _logs(plugin, "Warning")
    assert len(warnings) == 1
    assert "eraticTempRange" in warnings[0].args[2]

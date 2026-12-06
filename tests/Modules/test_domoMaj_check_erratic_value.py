#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests for Modules/domoMaj.py:check_erratic_value.

An out-of-range value (e.g. a Temp outside -50..100) is dropped. After more than 5 in a row a
Warning is logged, never an Error: a faulty sensor is not a plugin error and must not fill the
Error log and its history (which also carries a stack trace).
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


def _plugin(param=None):
    plugin = MagicMock()
    plugin.log.logging = MagicMock()
    plugin.ListOfDevices = {NWKID: {"Param": param or {}}}
    return plugin


def _log_types(plugin):
    return [c.args[1] for c in plugin.log.logging.call_args_list]


def test_value_in_range_is_accepted_and_clears_the_streak(domoMaj_module):
    plugin = _plugin()
    assert domoMaj_module.check_erratic_value(plugin, NWKID, "Temp", 200, -50, 100) is True
    assert "Erratic_Temp" in plugin.ListOfDevices[NWKID]

    assert domoMaj_module.check_erratic_value(plugin, NWKID, "Temp", 21.5, -50, 100) is False
    assert "Erratic_Temp" not in plugin.ListOfDevices[NWKID]


def test_first_five_aberrant_values_log_debug_only(domoMaj_module):
    plugin = _plugin()
    for _ in range(5):
        assert domoMaj_module.check_erratic_value(plugin, NWKID, "Temp", -273, -50, 100) is True
    assert _log_types(plugin) == ["Debug"] * 5


def test_sixth_aberrant_value_logs_a_warning_not_an_error(domoMaj_module):
    plugin = _plugin()
    for _ in range(6):
        assert domoMaj_module.check_erratic_value(plugin, NWKID, "Temp", 655.35, -50, 100) is True

    types_logged = _log_types(plugin)
    assert "Error" not in types_logged
    assert types_logged[-1] == "Warning"
    assert "Aberrant Temp: 655.35" in plugin.log.logging.call_args_list[-1].args[2]
    # The streak restarts after the warning
    assert "Erratic_Temp" not in plugin.ListOfDevices[NWKID]


def test_tracking_disabled_drops_the_value_silently(domoMaj_module):
    plugin = _plugin({"disableTrackingEraticValue": 1})
    for _ in range(10):
        assert domoMaj_module.check_erratic_value(plugin, NWKID, "Temp", 655.35, -50, 100) is True
    plugin.log.logging.assert_not_called()

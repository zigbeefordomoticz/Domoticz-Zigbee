#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests for the ClusterType matching of Modules/domoMaj.py:_domo_maj_one_cluster_type_entry (issue #2389).

TypeFromCluster() may return several "/"-separated tokens ("Power/Meter/Ampere" for 0b04). A branch
must match a token, not a substring of the string: "Meter" is not a token of "phMeter", and
"Orientation" is not a token of "BSO-Orientation".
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


NWKID, EP, IEEE = "86e6", "01", "aabbccddeeff0011"


def _run(domoMaj_module, monkeypatch, cluster_type, widget_type, value, attribute=""):
    update = MagicMock(name="update_domoticz_widget")
    instant_power = MagicMock(name="process_instant_power")
    monkeypatch.setattr(domoMaj_module, "update_domoticz_widget", update)
    monkeypatch.setattr(domoMaj_module, "process_instant_power", instant_power)
    monkeypatch.setattr(domoMaj_module, "retreive_device_unit", lambda *args: 7)
    monkeypatch.setattr(domoMaj_module, "domo_read_nValue_sValue", lambda *args: (0, "0"))
    monkeypatch.setattr(domoMaj_module, "domo_read_SwitchType_SubType_Type", lambda *args: (0, 0, 0))
    monkeypatch.setattr(domoMaj_module, "RetreiveSignalLvlBattery", lambda *args: (12, 255))
    plugin = MagicMock()
    plugin.log.logging = MagicMock()
    domoMaj_module._domo_maj_one_cluster_type_entry(
        plugin, {}, NWKID, EP, IEEE, "model", cluster_type, [(EP, 42, widget_type)], "xxxx", value, attribute, "", EP, 42, widget_type)
    return update, instant_power


def test_ampere_token_of_electrical_measurement_updates_the_widget(domoMaj_module, monkeypatch):
    update, _ = _run(domoMaj_module, monkeypatch, "Power/Meter/Ampere", "Ampere", "1.234", attribute="0508")

    update.assert_called_once()
    assert update.call_args.args[4:6] == (0, "1.23")


def test_meter_token_of_metering_routes_instant_power(domoMaj_module, monkeypatch):
    _, instant_power = _run(domoMaj_module, monkeypatch, "Power/Meter", "Meter", "12")

    assert instant_power.called


def test_ph_meter_is_not_a_meter(domoMaj_module, monkeypatch):
    update, instant_power = _run(domoMaj_module, monkeypatch, "phMeter", "Meter", "7.2")

    instant_power.assert_not_called()
    update.assert_not_called()


def test_orientation_token_updates_the_widget(domoMaj_module, monkeypatch):
    monkeypatch.setattr(domoMaj_module, "_domo_convert_orientation", lambda value: (0, value))
    update, _ = _run(domoMaj_module, monkeypatch, "Orientation", "Orientation", "x;y;z")

    update.assert_called_once()


def test_bso_orientation_is_not_orientation(domoMaj_module, monkeypatch):
    monkeypatch.setattr(domoMaj_module, "_domo_convert_orientation", lambda value: (0, value))
    update, _ = _run(domoMaj_module, monkeypatch, "BSO-Orientation", "Orientation", "x;y;z")

    update.assert_not_called()

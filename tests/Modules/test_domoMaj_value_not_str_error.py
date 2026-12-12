#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests for the "value is not provided in str" Error of Modules/domoMaj.py:_domo_maj_one_cluster_type_entry (issue #2389).

The Motion and SwitchAlarm branches expect a hex str. When another type arrives, the widget is still updated
as before, and the Error names the cluster and the attribute the value came from, with an error code.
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


def _run(domoMaj_module, monkeypatch, cluster_type, cluster_id, widget_type, value, attribute=""):
    update = MagicMock(name="update_domoticz_widget")
    monkeypatch.setattr(domoMaj_module, "update_domoticz_widget", update)
    monkeypatch.setattr(domoMaj_module, "retreive_device_unit", lambda *args: 7)
    monkeypatch.setattr(domoMaj_module, "domo_read_nValue_sValue", lambda *args: (0, "Off"))
    monkeypatch.setattr(domoMaj_module, "domo_read_SwitchType_SubType_Type", lambda *args: (0, 0, 0))
    monkeypatch.setattr(domoMaj_module, "RetreiveSignalLvlBattery", lambda *args: (12, 255))
    monkeypatch.setattr(domoMaj_module, "CheckUpdateGroup", MagicMock())
    plugin = MagicMock()
    plugin.log.logging = MagicMock()
    domoMaj_module._domo_maj_one_cluster_type_entry(
        plugin, {}, NWKID, EP, IEEE, "Vicano", cluster_type, [(EP, 42, widget_type)], cluster_id, value, attribute, "", EP, 42, widget_type)
    errors = [c for c in plugin.log.logging.call_args_list if c.args[1] == "Error"]
    return update, errors


def test_motion_int_value_names_the_attribute(domoMaj_module, monkeypatch):
    update, errors = _run(domoMaj_module, monkeypatch, "Motion", "0406", "Motion", 1, attribute="0002")

    assert len(errors) == 1
    message = errors[0].args[2]
    assert "cluster: 0406" in message and "attribute: 0002" in message and "(int)" in message
    assert errors[0].args[3] == NWKID
    context = errors[0].kwargs["context"]
    assert context["Error code"] == "DMAJ0002"
    assert context["Attribute"] == "0002"
    assert context["Value"] == "1"
    # The widget is still updated as before
    assert update.call_args.args[4:6] == (1, "On")


def test_motion_str_value_logs_no_error(domoMaj_module, monkeypatch):
    update, errors = _run(domoMaj_module, monkeypatch, "Motion", "0406", "Motion", "01")

    assert errors == []
    assert update.call_args.args[4:6] == (1, "On")


def test_switch_alarm_int_value_names_the_attribute(domoMaj_module, monkeypatch):
    update, errors = _run(domoMaj_module, monkeypatch, "Switch", "0006", "SwitchAlarm", 0, attribute="0000")

    assert len(errors) == 1
    assert "attribute: 0000" in errors[0].args[2]
    assert errors[0].kwargs["context"]["Error code"] == "DMAJ0001"
    assert update.call_args.args[4:6] == (0, "00")

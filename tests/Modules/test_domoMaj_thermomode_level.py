#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests for the generic ThermoMode / ACMode branch (cluster 0201, attribute 001c System Mode) of
Modules/domoMaj.py:_domo_maj_one_cluster_type_entry.

The ThermoMode selector levels are Off 0, Auto 10, Cool 20, Heat 30, Dry 40, Fan 50. The report
side used to apply the ACMode levels (Off 0, Cool 10, Heat 20, Dry 30, Fan 40) to it as well, so a
thermostat in Heat (0x04) was displayed as Cool and Auto (0x01) never updated the widget
(z4d-certified-devices#201 / #211, Sonoff TP-WGZBA).

THERMOSTAT_MODE_2_LEVEL and the ThermoMode selector are read from the source with ast, not
imported: other tests stub Modules.zigateConsts and Modules.switchSelectorWidgets.
"""

import ast
import importlib
import sys
import types
from pathlib import Path
from unittest.mock import MagicMock

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]


def _module_level_dict(relative_path, name):
    tree = ast.parse((REPO_ROOT / relative_path).read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return ast.literal_eval(node.value)
    raise AssertionError("%s not found in %s" % (name, relative_path))


THERMOSTAT_MODE_2_LEVEL = _module_level_dict("Modules/zigateConsts.py", "THERMOSTAT_MODE_2_LEVEL")
THERMOMODE_SELECTOR = _module_level_dict("Modules/switchSelectorWidgets.py", "SWITCH_SELECTORS")["ThermoMode"]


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


def _report_system_mode(domoMaj_module, monkeypatch, widget_type, value, model_name="TP-WGZBA"):
    update = MagicMock(name="update_domoticz_widget")
    monkeypatch.setattr(domoMaj_module, "update_domoticz_widget", update)
    monkeypatch.setattr(domoMaj_module, "THERMOSTAT_MODE_2_LEVEL", dict(THERMOSTAT_MODE_2_LEVEL))
    monkeypatch.setattr(domoMaj_module, "retreive_device_unit", lambda *args: 3)
    monkeypatch.setattr(domoMaj_module, "domo_read_nValue_sValue", lambda *args: (0, "00"))
    monkeypatch.setattr(domoMaj_module, "domo_read_SwitchType_SubType_Type", lambda *args: (18, 62, 244))
    monkeypatch.setattr(domoMaj_module, "RetreiveSignalLvlBattery", lambda *args: (8, 255))
    plugin = MagicMock()
    plugin.log.logging = MagicMock()
    domoMaj_module._domo_maj_one_cluster_type_entry(
        plugin, {}, NWKID, EP, IEEE, model_name, "ThermoMode", [(EP, 42, widget_type)], "0201", value, "001c", "", EP, 42, widget_type)
    return update


@pytest.mark.parametrize("system_mode, expected", [
    (0x00, (0, "00")),  # Off
    (0x01, (1, "10")),  # Auto: used to be dropped
    (0x03, (2, "20")),  # Cool: used to be shown as Auto
    (0x04, (3, "30")),  # Heat: used to be shown as Cool
    (0x07, (5, "50")),  # Fan only
    (0x08, (4, "40")),  # Dry
])
def test_thermomode_widget_shows_the_reported_mode(domoMaj_module, monkeypatch, system_mode, expected):
    update = _report_system_mode(domoMaj_module, monkeypatch, "ThermoMode", system_mode)

    update.assert_called_once()
    assert update.call_args.args[4:6] == expected


def test_thermomode_unknown_mode_leaves_the_widget_untouched(domoMaj_module, monkeypatch):
    update = _report_system_mode(domoMaj_module, monkeypatch, "ThermoMode", 0x02)

    update.assert_not_called()


@pytest.mark.parametrize("selector_key", [k for k in THERMOMODE_SELECTOR if len(k) == 2])
def test_thermomode_report_matches_the_selector_table(domoMaj_module, monkeypatch, selector_key):
    update = _report_system_mode(domoMaj_module, monkeypatch, "ThermoMode", int(selector_key, 16))

    assert update.call_args.args[4:6] == THERMOMODE_SELECTOR[selector_key]


@pytest.mark.parametrize("system_mode, expected", [
    (0x00, (0, "00")),  # Off
    (0x03, (1, "10")),  # Cool
    (0x04, (2, "20")),  # Heat
    (0x08, (3, "30")),  # Dry
    (0x07, (4, "40")),  # Fan
])
def test_acmode_widget_is_unchanged(domoMaj_module, monkeypatch, system_mode, expected):
    update = _report_system_mode(domoMaj_module, monkeypatch, "ACMode", system_mode)

    update.assert_called_once()
    assert update.call_args.args[4:6] == expected

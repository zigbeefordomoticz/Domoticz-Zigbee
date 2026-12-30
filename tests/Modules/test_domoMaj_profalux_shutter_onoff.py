#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests for the OnOff state (0x0006) of a shutter in Modules/domoMaj.py:_domo_maj_one_cluster_type_entry.

The plugin moves a Profalux shutter with a plain Move to Level, which leaves its OnOff at Off even
when it is fully open. The OnOff read after each command must not set the widget to closed.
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


NWKID, EP, IEEE = "ab12", "01", "aabbccddeeff0011"
BLIND_INVERTED = (16, 73, 244)  # SwitchType, SubType, Type


def _receive(domoMaj_module, monkeypatch, device, cluster_type, cluster_id, value, blind=2, previous=(1, "100")):
    update = MagicMock(name="update_domoticz_widget")
    monkeypatch.setattr(domoMaj_module, "update_domoticz_widget", update)
    monkeypatch.setattr(domoMaj_module, "retreive_device_unit", lambda *args: 7)
    monkeypatch.setattr(domoMaj_module, "domo_read_nValue_sValue", lambda *args: previous)
    monkeypatch.setattr(domoMaj_module, "domo_read_SwitchType_SubType_Type", lambda *args: BLIND_INVERTED)
    monkeypatch.setattr(domoMaj_module, "RetreiveSignalLvlBattery", lambda *args: (12, 255))
    monkeypatch.setattr(domoMaj_module, "is_dimmable_blind", lambda *args: blind)
    plugin = MagicMock()
    plugin.ListOfDevices = {NWKID: device}
    domoMaj_module._domo_maj_one_cluster_type_entry(
        plugin, {}, NWKID, EP, IEEE, "Volet-Profalux", cluster_type, [(EP, 42, "LvlControl")], cluster_id, value, "", "", EP, 42, "LvlControl")
    return update


@pytest.mark.parametrize("zdevice_id", ["0200", "0202"])
@pytest.mark.parametrize("value", ["00", "01"])
@pytest.mark.parametrize("blind", [2, None])  # None: Blind Percentage Inverted, not in DIMMABLE_WIDGETS
def test_profalux_onoff_does_not_move_the_widget(domoMaj_module, monkeypatch, zdevice_id, value, blind):
    device = {"Manufacturer": "1110", "ZDeviceID": zdevice_id}

    _receive(domoMaj_module, monkeypatch, device, "Switch", "0006", value, blind=blind).assert_not_called()


@pytest.mark.parametrize("value, expected", [("01", (0, "0")), ("75", (2, "46")), ("ff", (1, "100"))])
def test_profalux_level_gives_the_position(domoMaj_module, monkeypatch, value, expected):
    device = {"Manufacturer": "1110", "ZDeviceID": "0200"}

    update = _receive(domoMaj_module, monkeypatch, device, "LvlControl", "0008", value)

    update.assert_called_once()
    assert update.call_args.args[4:6] == expected


@pytest.mark.parametrize("device", [
    {"Manufacturer": "105e", "ZDeviceID": "0202"},
    {"Manufacturer": "1110", "ZDeviceID": "0100"},
    {},
])
def test_other_blinds_still_follow_onoff(domoMaj_module, monkeypatch, device):
    update = _receive(domoMaj_module, monkeypatch, device, "Switch", "0006", "00")

    update.assert_called_once()
    assert update.call_args.args[4:6] == (0, "0")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests for Modules/schneider_wiser.py, issue #2420.

The Thermostat cluster temperatures are stored in °C (17.0), no longer in hundredths
(1700). Schneider Wiser keeps computing in hundredths: only the read and the write of
the stored value change, through schneider_get_temperature() / schneider_store_temperature().
A device list saved by an older version still holds hundredths until the device
reports again, so every reader must accept both.
"""

import importlib
import sys
import types
from unittest.mock import MagicMock

import pytest


def _make_stub(name, **attrs):
    mod = types.ModuleType(name)
    for k, v in attrs.items():
        setattr(mod, k, v)
    return mod


@pytest.fixture(scope="module")
def sw():
    """Import the real Modules.schneider_wiser with its dependencies stubbed out."""
    stubs = {
        "Modules.basicOutputs": _make_stub(
            "Modules.basicOutputs", read_attribute=MagicMock(), write_attribute=MagicMock()
        ),
        "Modules.bindings": _make_stub("Modules.bindings", WebBindStatus=MagicMock(), webBind=MagicMock()),
        "Modules.domoMaj": _make_stub("Modules.domoMaj", MajDomoDevice=MagicMock()),
        "Modules.pluginDbAttributes": _make_stub("Modules.pluginDbAttributes", STORE_CONFIGURE_REPORTING="ConfigureReporting"),
        "Modules.readAttributes": _make_stub("Modules.readAttributes", ReadAttributeRequest_0001=MagicMock()),
        "Modules.sendZigateCommand": _make_stub("Modules.sendZigateCommand", raw_APS_request=MagicMock()),
        "Modules.tools": _make_stub(
            "Modules.tools",
            checkAndStoreAttributeValue=MagicMock(),
            get_and_inc_ZCL_SQN=MagicMock(return_value="01"),
            get_device_config_param=MagicMock(return_value=None),
            get_device_nickname=MagicMock(return_value="nick"),
            getAttributeValue=MagicMock(return_value=None),
            is_ack_tobe_disabled=MagicMock(return_value=False),
            retreive_cmd_payload_from_8002=MagicMock(),
            to_little_endian=MagicMock(),
        ),
        "Modules.writeAttributes": _make_stub("Modules.writeAttributes", write_attribute_when_awake=MagicMock()),
        "Modules.zigateConsts": _make_stub("Modules.zigateConsts", MAX_LOAD_ZIGATE=10, ZIGATE_EP="01"),
        "Zigbee.zclCommands": _make_stub(
            "Zigbee.zclCommands", zcl_onoff_off_noeffect=MagicMock(), zcl_onoff_on=MagicMock()
        ),
    }

    tracked = list(stubs) + ["Modules.schneider_wiser"]
    saved = {name: sys.modules.get(name) for name in tracked}
    sys.modules.update(stubs)
    sys.modules.pop("Modules.schneider_wiser", None)
    module = importlib.import_module("Modules.schneider_wiser")

    yield module

    for name, old in saved.items():
        if old is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = old


NWKID = "5c6d"
CLUSTER = "0201"


def _store(self, nwkid, ep, cluster, attribute, value):
    self.ListOfDevices[nwkid]["Ep"].setdefault(ep, {}).setdefault(cluster, {})[attribute] = value


@pytest.fixture
def wiser(sw, monkeypatch):
    p = MagicMock()
    p.log = MagicMock()
    p.log.logging = MagicMock()
    p.SchneiderZone = None
    p.ListOfDevices = {NWKID: {"Model": "Wiser2-Thermostat", "Ep": {"01": {CLUSTER: {}}}}}
    maj_domo = MagicMock(name="MajDomoDevice")
    monkeypatch.setattr(sw, "MajDomoDevice", maj_domo)
    monkeypatch.setattr(sw, "checkAndStoreAttributeValue", _store)
    monkeypatch.setattr(sw, "importSchneiderZoning", MagicMock())
    return p, maj_domo


def _cluster(p, ep="01"):
    return p.ListOfDevices[NWKID]["Ep"][ep][CLUSTER]


# ─── get / store ─────────────────────────────────────────────────────────────

@pytest.mark.parametrize("stored", [21.5, 2150, "0866"])
def test_get_temperature_reads_new_and_legacy_formats(sw, wiser, stored):
    p, _ = wiser
    _cluster(p)["0012"] = stored
    assert sw.schneider_get_temperature(p, NWKID, "01", "0012", 2000) == 2150


@pytest.mark.parametrize("stored", [None, {}, "", "garbage"])
def test_get_temperature_missing_stores_default_in_celsius(sw, wiser, stored):
    p, _ = wiser
    if stored is not None:
        _cluster(p)["0012"] = stored
    assert sw.schneider_get_temperature(p, NWKID, "01", "0012", 2000) == 2000
    assert _cluster(p)["0012"] == 20.0


def test_store_temperature_in_celsius(sw, wiser):
    p, _ = wiser
    sw.schneider_store_temperature(p, NWKID, "01", "0012", 1850)
    assert _cluster(p)["0012"] == 18.5


def test_itrv_attributes_on_ep01(sw, wiser):
    p, _ = wiser
    p.ListOfDevices[NWKID]["Model"] = "iTRV"
    sw.schneider_store_temperature(p, NWKID, "02", "0012", 1850)
    assert _cluster(p, "01")["0012"] == 18.5
    assert "02" not in p.ListOfDevices[NWKID]["Ep"]


# ─── paths that used to read / write hundredths ──────────────────────────────

def test_update_thermostat_device_stores_celsius(sw, wiser):
    p, maj_domo = wiser
    sw.schneider_update_ThermostatDevice(p, {}, NWKID, "01", CLUSTER, 2150)
    assert _cluster(p)["0012"] == 21.5
    maj_domo.assert_called_once_with(p, {}, NWKID, "01", CLUSTER, 21.5, Attribute_="0012")


@pytest.mark.parametrize("stored", [20.0, 2000])
def test_raise_lower_heat_setpoint(sw, wiser, monkeypatch, stored):
    p, maj_domo = wiser
    _cluster(p)["0012"] = stored
    monkeypatch.setattr(sw, "is_boost_in_progress", MagicMock(return_value=False))
    sw.wiser2_setpoint_raiserlower(p, {}, NWKID, "00", "05")  # +0.5 °C
    assert _cluster(p)["0012"] == 20.5
    maj_domo.assert_called_once_with(p, {}, NWKID, "01", CLUSTER, 20.5, Attribute_="0012")


@pytest.mark.parametrize("stored", [24.0, 2400])
def test_raise_lower_cool_setpoint(sw, wiser, monkeypatch, stored):
    p, _ = wiser
    _cluster(p)["0011"] = stored
    monkeypatch.setattr(sw, "is_boost_in_progress", MagicMock(return_value=False))
    sw.wiser2_setpoint_raiserlower(p, {}, NWKID, "01", "fb")  # -0.5 °C
    assert _cluster(p)["0011"] == 23.5


@pytest.mark.parametrize("stored", [21.0, 2100])
def test_answer_setpoint_request_in_hundredths(sw, wiser, stored):
    """The thermostat reads 0x0012 back from Z4D: the frame carries 0x0834 (21.00 °C)."""
    p, _ = wiser
    _cluster(p)["0012"] = stored
    _, _, data_type, data = sw.get_response_data_for_schneider_thermostat_request(p, {}, NWKID, "01", "0012")
    assert (data_type, data) == ("29", "0834")


@pytest.mark.parametrize("stored, expected", [(19.5, "079e"), (1950, "079e"), (-2.5, "ff06")])
def test_answer_local_temperature_request(sw, wiser, stored, expected):
    p, _ = wiser
    _cluster(p)["0000"] = stored
    _, _, data_type, data = sw.get_response_data_for_schneider_thermostat_request(p, {}, NWKID, "01", "0000")
    assert (data_type, data) == ("29", expected)


@pytest.mark.parametrize("stored", [21.0, 2100])
def test_itrv_heating_demand_compares_in_hundredths(sw, wiser, monkeypatch, stored):
    """Local 17 °C against a 21 °C setpoint: gap -400 -> 25 % demand (GAP_TO_DEMAND), whatever the format."""
    p, maj_domo = wiser
    p.ListOfDevices[NWKID]["Model"] = "iTRV"
    _cluster(p)["0012"] = stored
    _cluster(p)["0008"] = 0
    monkeypatch.setattr(sw, "iTRV_local_temperature", MagicMock(return_value=1700))
    sw.define_heating_demand_for_iTRV(p, {}, NWKID)
    maj_domo.assert_called_once_with(p, {}, NWKID, "01", CLUSTER, 25, Attribute_="0008")


@pytest.mark.parametrize("stored", [20.0, 2000])
def test_override_takes_current_setpoint_in_hundredths(sw, wiser, stored):
    p, _ = wiser
    p.ListOfDevices[NWKID]["Param"] = {"OverrideTempInDegree": 2}
    _cluster(p)["0012"] = stored
    override = sw.override_setpoint(p, NWKID, "01", 2500, 30)
    assert override == 2200
    meta = p.ListOfDevices[NWKID]["Schneider"]["ThermostatOverride"]
    assert meta["CurrentSetpoint"] == 2000


def test_heatingpoint_report_stored_in_celsius(sw, wiser, monkeypatch):
    p, maj_domo = wiser
    p.ListOfDevices[NWKID]["Model"] = "EH-ZB-VACT"
    monkeypatch.setattr(sw, "is_boost_in_progress", MagicMock(return_value=False))
    sw.receiving_heatingpoint_attribute(p, {}, NWKID, "01", 19.5, CLUSTER, "0012")
    assert _cluster(p)["0012"] == 19.5
    maj_domo.assert_called_once_with(p, {}, NWKID, "01", CLUSTER, 19.5, Attribute_="0012")


@pytest.mark.parametrize("stored", [21.0, 2100])
def test_vact_wake_up_resends_pending_setpoint(sw, wiser, monkeypatch, stored):
    """Target 22 °C pending, the valve still at 21 °C: the setpoint is sent again."""
    p, _ = wiser
    p.ListOfDevices[NWKID]["Model"] = "EH-ZB-VACT"
    p.ListOfDevices[NWKID]["Ep"] = {"0b": {CLUSTER: {"0012": stored}}}
    p.ListOfDevices[NWKID]["Schneider"] = {"Target SetPoint": 2200, "TimeStamp SetPoint": 0}
    setpoint = MagicMock()
    monkeypatch.setattr(sw, "schneider_setpoint", setpoint)
    sw.callbackDeviceAwake_Schneider_SetPoints(p, NWKID, "0b", CLUSTER)
    setpoint.assert_called_once_with(p, NWKID, 2200, call_back=True)


@pytest.mark.parametrize("stored", [22.0, 2200])
def test_vact_wake_up_setpoint_reached(sw, wiser, monkeypatch, stored):
    p, _ = wiser
    p.ListOfDevices[NWKID]["Model"] = "EH-ZB-VACT"
    p.ListOfDevices[NWKID]["Ep"] = {"0b": {CLUSTER: {"0012": stored}}}
    p.ListOfDevices[NWKID]["Schneider"] = {"Target SetPoint": 2200, "TimeStamp SetPoint": 0}
    setpoint = MagicMock()
    monkeypatch.setattr(sw, "schneider_setpoint", setpoint)
    sw.callbackDeviceAwake_Schneider_SetPoints(p, NWKID, "0b", CLUSTER)
    setpoint.assert_not_called()

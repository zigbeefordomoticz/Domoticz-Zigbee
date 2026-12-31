#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests for Modules/readClusters.py:Cluster0201, issue #2420.

Every temperature attribute of the Thermostat cluster is stored in °C, rounded
to 2 decimals: 0x0001, 0x0003-0x0006, 0x0011-0x0018 (0.01 °C) and 0x0019
(0.1 °C). Before, 0x0011/0x0012 were stored as an int in hundredths (1700) and
0x0001/0x0003-0x0006 as the raw hex payload.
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
def rc():
    """Import Modules.readClusters with all external deps stubbed out."""
    stubs = {
        "Modules.domoMaj": _make_stub(
            "Modules.domoMaj", MajDomoDevice=MagicMock(name="MajDomoDevice")
        ),
        "Modules.ikeaTradfri": _make_stub(
            "Modules.ikeaTradfri", ikea_air_purifier_cluster=MagicMock(name="ikea_air_purifier_cluster")
        ),
        "Modules.lumi": _make_stub(
            "Modules.lumi",
            AqaraOppleDecoding0012=MagicMock(name="AqaraOppleDecoding0012"),
            cube_decode=MagicMock(name="cube_decode"),
            decode_vibr=MagicMock(name="decode_vibr"),
            decode_vibrAngle=MagicMock(name="decode_vibrAngle"),
        ),
        "Modules.philips": _make_stub(
            "Modules.philips", philips_dimmer_switch=MagicMock(name="philips_dimmer_switch")
        ),
        "Modules.readZclClusters": _make_stub(
            "Modules.readZclClusters",
            is_cluster_zcl_config_available=MagicMock(name="is_cluster_zcl_config_available", return_value=False),
            process_cluster_attribute_response=MagicMock(name="process_cluster_attribute_response"),
        ),
        "Modules.schneider_wiser": _make_stub(
            "Modules.schneider_wiser",
            receiving_heatingdemand_attribute=MagicMock(name="receiving_heatingdemand_attribute"),
            receiving_heatingpoint_attribute=MagicMock(name="receiving_heatingpoint_attribute"),
        ),
        "Modules.tools": _make_stub(
            "Modules.tools",
            DeviceExist=MagicMock(name="DeviceExist", return_value=True),
            checkAndStoreAttributeValue=MagicMock(name="checkAndStoreAttributeValue"),
            checkAttribute=MagicMock(name="checkAttribute"),
            checkValidValue=MagicMock(name="checkValidValue", return_value=True),
            get_deviceconf_parameter_value=MagicMock(name="get_deviceconf_parameter_value", return_value=None),
            getEPforClusterType=MagicMock(name="getEPforClusterType", return_value=[]),
            set_status_datastruct=MagicMock(name="set_status_datastruct"),
            set_timestamp_datastruct=MagicMock(name="set_timestamp_datastruct"),
        ),
        "Modules.zclClusterHelpers": _make_stub(
            "Modules.zclClusterHelpers", compute_metering_conso=MagicMock(name="compute_metering_conso")
        ),
        "Modules.zigateConsts": _make_stub("Modules.zigateConsts", ZONE_TYPE={}),
    }

    # Restore whatever was cached before (see test_readClusters_cluster0006.py).
    tracked = list(stubs) + ["Modules.readClusters"]
    saved = {name: sys.modules.get(name) for name in tracked}
    sys.modules.update(stubs)

    sys.modules.pop("Modules.readClusters", None)
    module = importlib.import_module("Modules.readClusters")

    yield module

    for name, old in saved.items():
        if old is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = old


NWKID = "1a2b"
EP = "01"
CLUSTER = "0201"


def _store(self, nwkid, ep, cluster, attribute, value):
    self.ListOfDevices[nwkid]["Ep"][ep].setdefault(cluster, {})[attribute] = value


@pytest.fixture
def thermostat(rc, monkeypatch):
    p = MagicMock()
    p.log = MagicMock()
    p.log.logging = MagicMock()
    p.ListOfDevices = {
        NWKID: {
            "Model": "SomeThermostat",
            "Manufacturer": "1234",
            "Manufacturer Name": "Other",
            "Ep": {EP: {CLUSTER: {}}},
        }
    }
    maj_domo = MagicMock(name="MajDomoDevice")
    monkeypatch.setattr(rc, "MajDomoDevice", maj_domo)
    monkeypatch.setattr(rc, "checkAndStoreAttributeValue", _store)
    return p, maj_domo


def _report(rc, p, attribute, data, data_type="29"):
    rc.Cluster0201(p, {}, "01", NWKID, EP, CLUSTER, attribute, data_type, "0002", data, "8102")


def _stored(p, attribute, cluster=CLUSTER):
    return p.ListOfDevices[NWKID]["Ep"][EP][cluster][attribute]


@pytest.mark.parametrize("attribute", ["0001", "0003", "0004", "0005", "0006", "0011", "0012",
                                       "0013", "0014", "0015", "0016", "0017", "0018"])
@pytest.mark.parametrize("raw, expected", [("06a4", 17.0), ("0866", 21.5), ("0bb8", 30.0), ("fdda", -5.5)])
def test_temperature_attribute_stored_in_celsius(rc, thermostat, attribute, raw, expected):
    p, _ = thermostat
    _report(rc, p, attribute, raw)

    assert _stored(p, attribute) == expected
    assert isinstance(_stored(p, attribute), float)


def test_two_decimals_kept(rc, thermostat):
    """0x0015/0x0016 were rounded to 1 decimal."""
    p, _ = thermostat
    for attribute in ("0012", "0015", "0016"):
        _report(rc, p, attribute, "0867")  # 2151
        assert _stored(p, attribute) == 21.51


def test_dead_band_0019_in_tenths(rc, thermostat):
    p, _ = thermostat
    _report(rc, p, "0019", "19", data_type="28")
    assert _stored(p, "0019") == 2.5


def test_outdoor_temperature_invalid_keeps_widget(rc, thermostat):
    """0x8000 means no outdoor temperature: no -327.68 °C to the widget."""
    p, maj_domo = thermostat
    _report(rc, p, "0001", "8000")
    maj_domo.assert_not_called()


def test_outdoor_temperature_updates_widget(rc, thermostat):
    p, maj_domo = thermostat
    _report(rc, p, "0001", "fdda")
    maj_domo.assert_called_once_with(p, {}, NWKID, EP, "0201", -5.5, Attribute_="0001")


def test_heat_setpoint_widget_unchanged(rc, thermostat):
    p, maj_domo = thermostat
    _report(rc, p, "0012", "06a4")
    maj_domo.assert_called_once_with(p, {}, NWKID, EP, CLUSTER, 17.0, Attribute_="0012")


@pytest.mark.parametrize("model", ["AC201A", "AC211", "CAC221"])
def test_heat_setpoint_stored_in_celsius_for_airzone_models(rc, thermostat, model):
    p, _ = thermostat
    p.ListOfDevices[NWKID]["Model"] = model
    _report(rc, p, "0012", "06a4")
    assert _stored(p, "0012") == 17.0


def test_cooling_setpoint_widget_unchanged(rc, thermostat):
    p, maj_domo = thermostat
    _report(rc, p, "0011", "0960")
    maj_domo.assert_called_once_with(p, {}, NWKID, EP, CLUSTER, 24.0, Attribute_="0011")
    assert _stored(p, "0011") == 24.0


def test_taffetas_setpoint_from_local_temperature(rc, thermostat):
    """TAFFETAS2 carries its setpoint in 0x0000."""
    p, maj_domo = thermostat
    p.ListOfDevices[NWKID]["Model"] = "TAFFETAS2 D1.00P1.01Z1.00"
    _report(rc, p, "0000", "07d0")
    assert _stored(p, "0012") == 20.0
    maj_domo.assert_called_once_with(p, {}, NWKID, EP, "0201", 20.0, Attribute_="0012")


@pytest.mark.parametrize("model", ["EH-ZB-VACT", "iTRV", "CCTFR6700"])
def test_wiser_heat_setpoint_handed_over_in_celsius(rc, thermostat, monkeypatch, model):
    p, _ = thermostat
    p.ListOfDevices[NWKID]["Model"] = model
    receiving = MagicMock(name="receiving_heatingpoint_attribute")
    monkeypatch.setattr(rc, "receiving_heatingpoint_attribute", receiving)
    _report(rc, p, "0012", "06a4")
    receiving.assert_called_once_with(p, {}, NWKID, EP, 17.0, CLUSTER, "0012")


@pytest.mark.parametrize("model", ["EH-ZB-VACT", "iTRV", "CCTFR6700"])
def test_wiser_setpoint_stored_in_celsius_while_target_pending(rc, thermostat, monkeypatch, model):
    """Field log 2026-12-21 (EH-ZB-VACT ceec): 21 °C set from Domoticz, the valve reads back
    0x03e8 before it got the new setpoint. receiving_heatingpoint_attribute does nothing then,
    and the store kept the raw payload "03e8". It must hold 10.0."""
    p, _ = thermostat
    p.ListOfDevices[NWKID]["Model"] = model
    monkeypatch.setattr(rc, "receiving_heatingpoint_attribute", MagicMock(name="receiving_heatingpoint_attribute"))
    _report(rc, p, "0012", "03e8")
    assert _stored(p, "0012") == 10.0

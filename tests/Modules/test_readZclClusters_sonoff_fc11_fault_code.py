#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sonoff eWeLink cluster 0xfc11, attribute 0x0010 (fault code): expected DataType.

A SONOFF BASIC-ZB1GSP sends 0x0010 as uint32 (ZCL type 0x23), both in its own
reports and in read responses (easydomoticz t=14835, 2026-12-04):

    Cluster: fc11 Attribute: 0010 Type: 23 Data: 06020004   (overload protection tripped)
    Cluster: fc11 Attribute: 0010 Type: 23 Data: 06020000   (relay switched back On)

zigbee-herdsman-converters also declares it UINT32 on every Sonoff model it decodes
(TRV-ZBT, TRV-ZBL, BASIC-ZB1GSP, MINI-ZB1GSP, MINI-ZB1GP), and the certified TRVZB config
overrides it to "23". Conf/ZclDefinitions/fc11.json said "2b" (int32), so every frame from
a device without a per-model override wrote a "DataType ... miss-match" line to the
plugin log. The decoding itself follows the frame's type, so the value was right.

These tests load the real fc11.json through load_zcl_cluster().
"""

import importlib
import sys
import types
from pathlib import Path
from unittest.mock import MagicMock

import pytest

CONF_DIR = Path(__file__).resolve().parents[2] / "Conf"


def _make_stub(name, **attrs):
    mod = types.ModuleType(name)
    for k, v in attrs.items():
        setattr(mod, k, v)
    return mod


@pytest.fixture(scope="module")
def rzc():
    """Import Modules.readZclClusters with all external deps stubbed out."""
    stubs = {
        "DevicesModules": _make_stub("DevicesModules", FUNCTION_MODULE={}, FUNCTION_WITH_ACTIONS_MODULE={}),
        "Modules.batterieManagement": _make_stub("Modules.batterieManagement", UpdateBatteryAttribute=MagicMock()),
        "Modules.domoMaj": _make_stub("Modules.domoMaj", MajDomoDevice=MagicMock(name="MajDomoDevice")),
        "Modules.tools": _make_stub(
            "Modules.tools",
            checkAndStoreAttributeValue=MagicMock(name="checkAndStoreAttributeValue"),
            get_device_config_param=MagicMock(return_value=False),
            get_deviceconf_parameter_value=MagicMock(return_value=None),
            getAttributeValue=MagicMock(),
            store_battery_percentage_time_stamp=MagicMock(),
            store_battery_voltage_time_stamp=MagicMock(),
        ),
        "Modules.zclClusterHelpers": _make_stub(
            "Modules.zclClusterHelpers",
            # Same result as the real decode_32bit_uint / decode_32bit_int for these values.
            decoding_attribute_data=MagicMock(
                side_effect=lambda attribute_type, attribute_value, handle_errors=False: int(attribute_value, 16)
            ),
            handle_model_name=MagicMock(),
        ),
    }

    tracked = list(stubs) + ["Modules.readZclClusters"]
    saved = {name: sys.modules.get(name) for name in tracked}
    sys.modules.update(stubs)

    sys.modules.pop("Modules.readZclClusters", None)
    module = importlib.import_module("Modules.readZclClusters")

    yield module

    for name, old in saved.items():
        if old is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = old


NWKID = "fca2"
EP = "01"


def _plugin(rzc):
    p = MagicMock()
    p.log = MagicMock()
    p.pluginconf = MagicMock()
    p.pluginconf.pluginConf = {"pluginConfig": str(CONF_DIR), "TrackingEraticValue": False, "trackZclClustersIn": False}
    # A model with no per-model fc11 override, so the generic fc11.json applies
    p.ListOfDevices = {NWKID: {"Model": "S60ZBTPF"}}
    p.DeviceConf = {"S60ZBTPF": {"Ep": {EP: {"0006": ""}}}}
    p.readZclClusters = {}
    rzc.load_zcl_cluster(p)
    return p


def _mismatch_logs(plugin):
    return [c for c in plugin.log.logging.call_args_list if "miss-match" in str(c.args[2])]


def test_fc11_fault_code_declared_uint32(rzc):
    plugin = _plugin(rzc)
    assert plugin.readZclClusters["fc11"]["Attributes"]["0010"]["DataType"] == "23"


@pytest.mark.parametrize("data", ["06020004", "06020000"])
def test_uint32_fault_code_frame_logs_no_datatype_mismatch(rzc, monkeypatch, data):
    store = MagicMock(name="checkAndStoreAttributeValue")
    monkeypatch.setattr(rzc, "checkAndStoreAttributeValue", store)
    plugin = _plugin(rzc)

    rzc.process_cluster_attribute_response(plugin, {}, "01", NWKID, EP, "fc11", "0010", "23", "0004", data, Source="8102")

    assert _mismatch_logs(plugin) == []
    store.assert_called_once_with(plugin, NWKID, EP, "fc11", "0010", int(data, 16))


def test_other_datatype_still_reported_as_mismatch(rzc, monkeypatch):
    """The check itself is unchanged: a frame typed int32 is now the one flagged."""
    monkeypatch.setattr(rzc, "checkAndStoreAttributeValue", MagicMock())
    plugin = _plugin(rzc)

    rzc.process_cluster_attribute_response(plugin, {}, "01", NWKID, EP, "fc11", "0010", "2b", "0004", "06020004", Source="8102")

    assert len(_mismatch_logs(plugin)) == 1

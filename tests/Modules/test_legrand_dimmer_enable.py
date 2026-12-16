"""
tests/Modules/test_legrand_dimmer_enable.py
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Unit tests for legrand_dimmer_enable(), in Modules/legrand_netatmo.py.

Switching a Legrand dimmer to dimmer mode binds LevelControl and reads the state back.
It must not send a Configure Reporting of its own: the interview already configures
CurrentLevel from the certified configuration, and the two frames sent here had no
reportable change, so the device refused them with status 0x85 (INVALID_FIELD).

The module is imported in isolation against minimal stubs so no Domoticz framework or
radio backend is required.

Run with:
    pytest tests/Modules/test_legrand_dimmer_enable.py -v
"""

import importlib.util
import pathlib
import sys
import types
from unittest.mock import MagicMock

import pytest

NWKID = "704d"
IEEE = "0004740000000001"

# Only what Modules/legrand_netatmo.py imports at module level.
_LEGRAND_DEPS = {
    "Modules.basicOutputs": ("read_attribute", "write_attribute", "write_attributeNoResponse"),
    "Modules.bindings": ("bindDevice", "unbindDevice"),
    "Modules.domoMaj": ("MajDomoDevice",),
    "Modules.readAttributes": (
        "ReadAttributeRequest_0b04_050b",
        "ReadAttributeRequest_0001",
        "ReadAttributeRequest_0006_0000",
        "ReadAttributeRequest_fc01",
        "ReadAttributeRequest_fc40",
    ),
    "Modules.sendZigateCommand": ("raw_APS_request",),
    "Modules.tools": (
        "extract_info_from_8085",
        "get_and_inc_ZCL_SQN",
        "get_deviceconf_parameter_value",
        "is_ack_tobe_disabled",
        "retreive_cmd_payload_from_8002",
    ),
}
_LEGRAND_CONSTS = dict(HEARTBEAT=5, LEGRAND_REMOTES=(), MAX_LOAD_ZIGATE=3, ZIGATE_EP="01")


@pytest.fixture
def legrand(monkeypatch):
    """Load legrand_netatmo from its file path, with its imports stubbed."""
    for name, attributes in _LEGRAND_DEPS.items():
        stub = types.ModuleType(name)
        for attribute in attributes:
            setattr(stub, attribute, MagicMock(name=attribute))
        monkeypatch.setitem(sys.modules, name, stub)

    consts = types.ModuleType("Modules.zigateConsts")
    for key, value in _LEGRAND_CONSTS.items():
        setattr(consts, key, value)
    monkeypatch.setitem(sys.modules, "Modules.zigateConsts", consts)

    path = pathlib.Path(__file__).resolve().parents[2] / "Modules" / "legrand_netatmo.py"
    spec = importlib.util.spec_from_file_location("legrand_netatmo_dimmer_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def plugin():
    plugin = MagicMock()
    plugin.ListOfDevices = {NWKID: {"IEEE": IEEE}}
    plugin.IEEE2NWK = {IEEE: NWKID}
    return plugin


def test_no_configure_reporting_is_sent(legrand, plugin):
    legrand.legrand_dimmer_enable(plugin, NWKID)

    assert plugin.configureReporting.mock_calls == []


def test_level_control_is_bound(legrand, plugin):
    legrand.legrand_dimmer_enable(plugin, NWKID)

    legrand.bindDevice.assert_called_once()
    assert legrand.bindDevice.call_args.args == (plugin, IEEE, "01", "0008")


def test_level_and_onoff_are_read_back(legrand, plugin):
    legrand.legrand_dimmer_enable(plugin, NWKID)

    # read_attribute(self, nwkid, ep_in, ep_out, cluster, direction, manuf_spec, manuf, count, attribute)
    reads = [(call.args[4], call.args[9]) for call in legrand.read_attribute.call_args_list]
    assert reads == [("0008", "0000"), ("0008", "0011"), ("0006", "0000")]


def test_unknown_ieee_sends_nothing(legrand, plugin):
    plugin.IEEE2NWK = {}

    legrand.legrand_dimmer_enable(plugin, NWKID)

    legrand.bindDevice.assert_not_called()
    legrand.read_attribute.assert_not_called()

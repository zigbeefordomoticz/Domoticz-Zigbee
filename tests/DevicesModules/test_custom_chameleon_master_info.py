#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for DevicesModules.custom_Chameleon.erl_z3_master_info.

Every 5 minutes the heartbeat asks erl_z3_master_info to read the key TIC attributes
of a Chameleon module that are still missing. A Chameleon MWA1-TIC answered the
first reads of ADSC (0702/0308) and LTARF (0702/030f) with an empty string,
before it had received those labels from the meter. The empty string was stored
and never read again, so the WebUI showed no contract id and no tariff period
until a manual read returned the real values.

Attributes the module answered 0x86 (unsupported attribute) for, such as
0000/4000 and 070d/0102-0103 on the MWA1-TIC, were read again every 5 minutes.
"""

import importlib
import os
import sys
import types
from unittest.mock import MagicMock, patch

import pytest

NWKID = "46ab"


@pytest.fixture(scope="module")
def chameleon_module():
    pkg = types.ModuleType("DevicesModules")
    pkg.__path__ = [os.path.join(os.path.dirname(__file__), "..", "..", "DevicesModules")]
    # patch.dict restores sys.modules afterwards, so these stubs never leak
    # into other tests that import the real Modules.*.
    stubs = {
        "DevicesModules": pkg,
        "Modules.basicOutputs": MagicMock(),
        "Modules.tools": MagicMock(),
        "Modules.zigateConsts": MagicMock(ZIGATE_EP="01"),
    }
    with patch.dict(sys.modules, stubs):
        sys.modules.pop("DevicesModules.custom_Chameleon", None)
        yield importlib.import_module("DevicesModules.custom_Chameleon")


def _status(cluster_statuses):
    return {"Ep": {"01": {cluster: {"Attributes": attributes} for cluster, attributes in cluster_statuses.items()}}}


def _mwa1_tic_device(**overrides):
    """A Chameleon MWA1-TIC in standard mode, as its device record looked (fake identifiers)."""
    device = {
        "Model": "MWA1-TIC",
        "Ep": {
            "01": {
                "0000": {"0004": "Chameleon", "0005": "MWA1-TIC"},
                "0702": {"0209": 0, "0307": "00000000000000", "0308": "", "030f": ""},
                "070d": {},
                "0b01": {"000a": "02", "000c": "00000000000000", "000d": 6000, "000e": 6000},
            }
        },
        "ReadAttributes": _status({
            "0000": {"4000": "86"},
            "0702": {"0307": "00", "0308": "00", "030f": "00"},
            "070d": {"0102": "86", "0103": "86"},
        }),
    }
    device.update(overrides)
    return device


def _read_attributes(chameleon_module, device):
    plugin = MagicMock()
    plugin.ListOfDevices = {NWKID: device}
    with patch.object(chameleon_module, "read_attribute") as read_attribute:
        chameleon_module.erl_z3_master_info(plugin, NWKID)
    # read_attribute(self, nwkid, ZIGATE_EP, "01", cluster, "00", "00", "0000", 0x01, attr_id, ...)
    return [(call.args[4], call.args[9]) for call in read_attribute.call_args_list]


class TestErlZ3MasterInfo:
    def test_mwa1_tic_reads_only_the_empty_strings(self, chameleon_module):
        assert _read_attributes(chameleon_module, _mwa1_tic_device()) == [("0702", "0308"), ("0702", "030f")]

    def test_nothing_read_once_the_values_arrived(self, chameleon_module):
        device = _mwa1_tic_device()
        device["Ep"]["01"]["0702"].update({"0308": "000000000000", "030f": "BASE"})
        assert _read_attributes(chameleon_module, device) == []

    def test_unsupported_attribute_not_read_again(self, chameleon_module):
        # 0000/4000 and 070d/0102-0103 are absent from Ep, but the last read answered 0x86.
        assert ("0000", "4000") not in _read_attributes(chameleon_module, _mwa1_tic_device())
        assert not any(cluster == "070d" for cluster, _ in _read_attributes(chameleon_module, _mwa1_tic_device()))

    def test_empty_string_with_unsupported_status_not_read(self, chameleon_module):
        device = _mwa1_tic_device()
        device["ReadAttributes"]["Ep"]["01"]["0702"]["Attributes"]["0308"] = "86"
        assert _read_attributes(chameleon_module, device) == [("0702", "030f")]

    def test_other_failure_status_is_read_again(self, chameleon_module):
        # Only 0x86 means "never there"; a timeout or any other status is retried.
        device = _mwa1_tic_device()
        device["ReadAttributes"]["Ep"]["01"]["070d"]["Attributes"]["0102"] = "c4"
        assert ("070d", "0102") in _read_attributes(chameleon_module, device)

    def test_missing_attributes_read_without_read_attributes_record(self, chameleon_module):
        device = _mwa1_tic_device()
        del device["ReadAttributes"]
        assert _read_attributes(chameleon_module, device) == [
            ("0000", "4000"),
            ("0702", "0308"),
            ("0702", "030f"),
            ("070d", "0102"),
            ("070d", "0103"),
        ]

    def test_missing_cluster_reads_all_its_attributes(self, chameleon_module):
        device = _mwa1_tic_device()
        del device["Ep"]["01"]["0b01"]
        reads = _read_attributes(chameleon_module, device)
        assert [attr for cluster, attr in reads if cluster == "0b01"] == ["000a", "000c", "000d", "000e"]

    def test_zero_value_is_kept(self, chameleon_module):
        # LINKY_MODE 0 (historic mode) is a real value, not a missing one.
        assert ("0702", "0209") not in _read_attributes(chameleon_module, _mwa1_tic_device())

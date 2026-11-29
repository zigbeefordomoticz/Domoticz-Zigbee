#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Tests for Modules/zclClusterHelpers.py handle_model_name(): the configuration a
device gets must not depend on the order of the Basic cluster attributes 0x0004
(Manufacturer Name) and 0x0005 (Model Name). Issue #2357.

A Tongou TO-Q-SY1-JZT (TS011F / _TZ3000_qeuvnohg) must get the TS011F-din
configuration, reached through its 'Identifier' entry. When 0x0005 arrives first,
only the bare TS011F configuration can be found. Its endpoints replace those of the
Simple Descriptor and 0702/0b04 are lost. The next 0x0005, once the Manufacturer Name
is known, resolves to TS011F-din but used to be dropped with a Warning. The device was
then provisioned with the On/Off widget only.

Coverage:
  - 0x0005, 0x0004, 0x0005 ends exactly like 0x0004, 0x0005 (TS011F-din)
  - a Param set by the generic configuration does not survive the switch
  - a second 0x0005 while the Manufacturer Name is still unknown changes nothing
  - a device already provisioned keeps its endpoints and ClusterType
  - two different variants of a model: the registered one is still kept

Modules.zclClusterHelpers imports the real Modules.* package, which conflicts with
the stubs tests/conftest.py installs for the rest of the session. The checks are
therefore executed in a subprocess, fully isolated from the pytest session.
"""

import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

PREAMBLE = textwrap.dedent(
    """
    import copy, sys, types
    from unittest.mock import MagicMock

    domoticz = types.ModuleType("DomoticzEx")
    for _name in ("Unit", "Connection", "Log", "Debug", "Error", "Status"):
        setattr(domoticz, _name, MagicMock(name=_name))
    domoticz.Configuration = MagicMock(name="Configuration", return_value={})
    sys.modules["DomoticzEx"] = domoticz

    import Modules.zclClusterHelpers as zch

    NWKID = "75dd"
    MANUF_NAME = "_TZ3000_qeuvnohg"

    # Trimmed copies of z4d-certified-devices Certified/Tuya/TS011F.json and
    # TS011F-din.json: only what handle_model_name() reads.
    TS011F = {
        "Ep": {"01": {"0000": "", "0004": "", "0005": "", "0006": "", "000a": "", "0019": "", "Type": "Switch"}},
        "Type": "",
    }
    TS011F_DIN = {
        "Identifier": [["TS011F", MANUF_NAME]],
        "Ep": {
            "01": {
                "0000": "", "0004": "", "0005": "", "0006": "", "0702": "", "0b04": "",
                "e000": "", "e001": "", "000a": "", "0019": "", "Type": "Switch/Power/Meter/Voltage",
            },
            "f2": {"0000": "", "0021": ""},
        },
        "Type": "",
        "Param": {"PowerOnAfterOffOn": 2, "TuyaBackLight": 1, "PowerPollingFreq": 300},
    }

    # Simple Descriptor of endpoint 01, as received before the Basic attributes
    SIMPLE_DESC_EP01 = {c: {} for c in ("0000", "0004", "0005", "0006", "0702", "0b04", "e000", "e001", "000a", "0019")}

    class Log:
        def __init__(self):
            self.entries = []

        def logging(self, module, level, message, *args, **kwargs):
            self.entries.append((level, message))

        def warnings(self):
            return [m for level, m in self.entries if level == "Warning"]

    def plugin(device_conf=None, **device):
        p = types.SimpleNamespace()
        p.log = Log()
        p.iaszonemgt = None
        p.DeviceConf = copy.deepcopy(device_conf or {"TS011F": TS011F, "TS011F-din": TS011F_DIN})
        p.ModelManufMapping = {
            (m, mf): name for name, conf in p.DeviceConf.items() for m, mf in conf.get("Identifier", [])
        }
        record = {"Ep": {"01": copy.deepcopy(SIMPLE_DESC_EP01)}, "Manufacturer": "1141", "ZDeviceID": "0051", "Model": ""}
        record.update(device)
        p.ListOfDevices = {NWKID: record}
        return p

    def model_name(p, model="TS011F"):
        zch.handle_model_name(p, NWKID, "01", "0000", "0005", "42", "%04x" % len(model), None, model.encode().hex(), model)

    def manufacturer_name(p, name=MANUF_NAME):
        # 0x0004 is only stored (check_store_value + store_specif_attribute)
        p.ListOfDevices[NWKID]["Manufacturer Name"] = name

    def outcome(p):
        d = p.ListOfDevices[NWKID]
        return {k: d.get(k) for k in ("Model", "ConfigSource", "Type", "Param", "Ep")}
    """
)


def run_checks(body):
    script = PREAMBLE + textwrap.dedent(body)
    proc = subprocess.run(  # nosec B603
        [sys.executable, "-c", script],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, (
        f"subprocess failed\n--- stdout ---\n{proc.stdout}\n--- stderr ---\n{proc.stderr}"
    )
    return proc.stdout


def test_manufacturer_name_first_gives_the_variant():
    """Reference order: the variant is found at once."""
    run_checks(
        """
        p = plugin()
        manufacturer_name(p)
        model_name(p)
        d = p.ListOfDevices[NWKID]
        assert d["Model"] == "TS011F-din", d["Model"]
        assert {"0702", "0b04"} <= set(d["Ep"]["01"]), d["Ep"]["01"]
        assert d["Ep"]["01"]["Type"] == "Switch/Power/Meter/Voltage", d["Ep"]["01"]
        """
    )


def test_model_name_first_ends_like_manufacturer_name_first():
    """Issue #2357: 0x0005, 0x0004, 0x0005 must end as 0x0004, 0x0005."""
    run_checks(
        """
        reference = plugin()
        manufacturer_name(reference)
        model_name(reference)

        p = plugin()
        model_name(p)
        # Without the Manufacturer Name only the generic configuration is found
        assert p.ListOfDevices[NWKID]["Model"] == "TS011F", p.ListOfDevices[NWKID]["Model"]
        assert "0702" not in p.ListOfDevices[NWKID]["Ep"]["01"]

        manufacturer_name(p)
        model_name(p)

        assert outcome(p) == outcome(reference), (outcome(p), outcome(reference))
        assert p.log.warnings() == [], p.log.warnings()
        """
    )


def test_generic_param_does_not_survive_the_switch():
    run_checks(
        """
        generic = dict(TS011F, Param={"GenericOnly": 1})
        variant = {k: v for k, v in TS011F_DIN.items() if k != "Param"}
        p = plugin(device_conf={"TS011F": generic, "TS011F-din": variant})
        model_name(p)
        assert p.ListOfDevices[NWKID]["Param"] == {"GenericOnly": 1}

        manufacturer_name(p)
        model_name(p)
        assert p.ListOfDevices[NWKID]["Model"] == "TS011F-din"
        assert "Param" not in p.ListOfDevices[NWKID], p.ListOfDevices[NWKID].get("Param")
        """
    )


def test_model_name_again_without_manufacturer_name_changes_nothing():
    run_checks(
        """
        p = plugin()
        model_name(p)
        before = copy.deepcopy(outcome(p))
        model_name(p)
        assert outcome(p) == before, (outcome(p), before)
        assert p.log.warnings() == [], p.log.warnings()
        """
    )


def test_provisioned_device_keeps_its_endpoints():
    """Widgets exist: the endpoints and their ClusterType are never reset."""
    run_checks(
        """
        provisioned_ep = {"01": {"0006": {}, "ClusterType": {"1": "Switch"}, "Type": "Switch"}}
        p = plugin(Model="TS011F", ConfigSource="DeviceConf", Ep=copy.deepcopy(provisioned_ep))
        manufacturer_name(p)
        model_name(p)
        assert p.ListOfDevices[NWKID]["Ep"] == provisioned_ep, p.ListOfDevices[NWKID]["Ep"]
        """
    )


def test_two_variants_keep_the_registered_one():
    """Only the bare reported model is replaced, never one variant by another."""
    run_checks(
        """
        other = dict(TS011F, Ep={"01": {"0006": "", "Type": "Switch"}})
        p = plugin(device_conf={"TS011F": TS011F, "TS011F-din": TS011F_DIN, "TS011F-other": other})
        p.ListOfDevices[NWKID]["Model"] = "TS011F-other"
        p.ListOfDevices[NWKID]["ConfigSource"] = "DeviceConf"
        manufacturer_name(p)
        model_name(p)
        assert p.ListOfDevices[NWKID]["Model"] == "TS011F-other", p.ListOfDevices[NWKID]["Model"]
        assert len(p.log.warnings()) == 1, p.log.warnings()
        """
    )

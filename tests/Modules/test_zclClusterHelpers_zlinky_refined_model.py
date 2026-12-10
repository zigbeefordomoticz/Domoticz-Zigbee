#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Tests for Modules/zclClusterHelpers.py handle_model_name() on a ZLinky already
provisioned in Domoticz.

The ZLinky reports 'ZLinky_TIC' in Basic 0x0005. The plugin runs it with the
configuration of its Linky mode (e.g. 'ZLinky_TIC-standard-mono', see
Modules/zlinky.py). A Basic read on a rejoin used to set the Model back to
'ZLinky_TIC' and reset Param to that configuration. The next Linky mode read
(0xff66/0x0300) then moved the Model up again through
update_zlinky_device_model_if_needed(), which drops the 'ZLinky' data: the
meter address (ADSC) and the subscribed power (PREF) were lost.

Coverage:
  - a provisioned ZLinky keeps its Model, Param and ZLinky data on 'ZLinky_TIC'
  - the following Linky mode check no longer wipes the ZLinky data
  - a provisioned ZLinky still registered as 'ZLinky_TIC' is left alone
  - another provisioned device reporting a new model name is still updated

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
    from Modules.zlinky import update_zlinky_device_model_if_needed

    NWKID = "77f0"

    # Trimmed Param of z4d-certified-devices Certified/Lixee/ZLinky_TIC*.json
    DEVICE_CONF = {
        "ZLinky_TIC": {"Ep": {}, "Param": {"PollingCusterff66": 3600, "ZLinkyPollingLinkyMode": 120}},
        "ZLinky_TIC-standard-mono": {"Ep": {}, "Param": {"PollingCusterff66": 3600, "ZLinkyPollingLinkyMode": 0}},
        "TS011F": {"Ep": {}, "Param": {"PowerOnAfterOffOn": 255}},
        "TS011F-plug": {"Ep": {}, "Param": {"PowerOnAfterOffOn": 2}},
    }

    PROVISIONED_EP = {"01": {"0702": {"0308": "000000000001"}, "ff66": {"0300": 1}, "ClusterType": {"1": "Meter"}, "Type": "Meter"}}
    ZLINKY_DATA = {"PROTOCOL Linky": 1, "ADSC": "000000000001", "PREF": 9, "ISOUSC": 39}

    class Log:
        def __init__(self):
            self.entries = []

        def logging(self, module, level, message, *args, **kwargs):
            self.entries.append((level, message))

    def plugin(**device):
        p = types.SimpleNamespace()
        p.log = Log()
        p.iaszonemgt = None
        p.configureReporting = None
        p.DeviceConf = copy.deepcopy(DEVICE_CONF)
        p.ModelManufMapping = {}
        record = {"Ep": copy.deepcopy(PROVISIONED_EP), "Manufacturer": "1037", "ZDeviceID": "0053"}
        record.update(copy.deepcopy(device))
        p.ListOfDevices = {NWKID: record}
        return p

    def model_name(p, model):
        zch.handle_model_name(p, NWKID, "01", "0000", "0005", "42", "%04x" % len(model), None, model.encode().hex(), model)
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


def test_refined_zlinky_keeps_model_param_and_data():
    run_checks(
        """
        param = dict(DEVICE_CONF["ZLinky_TIC-standard-mono"]["Param"])
        p = plugin(Model="ZLinky_TIC-standard-mono", Param=param, ZLinky=ZLINKY_DATA, ConfigSource="DeviceConf")
        model_name(p, "ZLinky_TIC")

        d = p.ListOfDevices[NWKID]
        assert d["Model"] == "ZLinky_TIC-standard-mono", d["Model"]
        assert d["Param"] == param, d["Param"]
        assert d["ZLinky"] == ZLINKY_DATA, d["ZLinky"]
        assert d["Ep"] == PROVISIONED_EP, d["Ep"]
        """
    )


def test_linky_mode_check_after_basic_read_keeps_zlinky_data():
    run_checks(
        """
        p = plugin(Model="ZLinky_TIC-standard-mono", ZLinky=ZLINKY_DATA, ReadAttributes={"Ep": {}})
        model_name(p, "ZLinky_TIC")
        update_zlinky_device_model_if_needed(p, NWKID)

        d = p.ListOfDevices[NWKID]
        assert d["Model"] == "ZLinky_TIC-standard-mono", d["Model"]
        assert d.get("ZLinky") == ZLINKY_DATA, d.get("ZLinky")
        assert "ReadAttributes" in d
        """
    )


def test_zlinky_still_generic_is_left_alone():
    run_checks(
        """
        p = plugin(Model="ZLinky_TIC", ZLinky=ZLINKY_DATA)
        model_name(p, "ZLinky_TIC")

        d = p.ListOfDevices[NWKID]
        assert d["Model"] == "ZLinky_TIC", d["Model"]
        assert d["ZLinky"] == ZLINKY_DATA, d["ZLinky"]
        """
    )


def test_other_provisioned_device_still_follows_reported_model():
    run_checks(
        """
        p = plugin(Model="TS011F", Param={"PowerOnAfterOffOn": 255})
        model_name(p, "TS011F-plug")

        d = p.ListOfDevices[NWKID]
        assert d["Model"] == "TS011F-plug", d["Model"]
        assert d["Param"] == {"PowerOnAfterOffOn": 2}, d["Param"]
        assert d["Ep"] == PROVISIONED_EP, d["Ep"]
        """
    )

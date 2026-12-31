#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import subprocess  # nosec B404
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

SCENARIO = r'''
import json, sys, types
from unittest.mock import MagicMock
for name in ("Domoticz", "DomoticzEx"):
    mod = types.ModuleType(name)
    mod.Log = mod.Debug = mod.Error = mod.Status = MagicMock()
    sys.modules[name] = mod

import Classes.WebServer.WebServer
import Modules.casaia as casaia
from Modules.command import _set_level_acmode_2, _set_level_fan_control
from Modules.thermostats import thermostat_Setpoint

sent = []
casaia.raw_APS_request = lambda self, nwkid, ep, cluster, profile, payload, **kw: sent.append(payload[8:])
casaia.get_pac_code = lambda self, ieee: "101"

plugin = MagicMock()
plugin.DeviceConf = {"AC201A": {}}

def run(function, *args, module="101", mode="03", code="101"):
    del sent[:]
    plugin.ListOfDevices = {"1111": {
        "Model": "AC201A", "IEEE": "aa", "Ep": {"01": {"ffad": {}}},
        "CASA.IA": {"01": {"IRCode": "101", "ModuleIRCode": module, "SystemMode": mode}}}}
    if code is None:
        del plugin.ListOfDevices["1111"]["CASA.IA"]["01"]["IRCode"]
    function(plugin, "1111", *args)
    return list(sent)

def fan(self, nwkid, level):
    _set_level_fan_control(self, {}, "aa", 1, 0, 0, False, "FanControl", nwkid, "01", level, "AC201A")

print(json.dumps({
    "off": run(casaia.casaia_system_mode, "Off"),
    "modes": [run(_set_level_acmode_2, "01", level) for level in (10, 20, 30, 40)],
    "fan": [run(fan, level) for level in (10, 20, 30, 40)],
    "cool_setpoint": run(thermostat_Setpoint, 2400),
    "heat_setpoint": run(thermostat_Setpoint, 2150, mode="04"),
    "other_code": run(casaia.casaia_system_mode, "Cool", module="404"),
    "after_a_restart": run(casaia.casaia_system_mode, "Cool", module="0000"),
    "no_code": run(casaia.casaia_system_mode, "Cool", code=None),
}))
'''

READ_STATUS = "020001"


@pytest.fixture(scope="module")
def out():
    result = subprocess.run(  # nosec B603
        [sys.executable, "-c", SCENARIO], cwd=REPO_ROOT, capture_output=True, text=True, timeout=60
    )
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout.splitlines()[-1])


def test_modes_are_sent(out):
    assert out["off"] == ["0300010100", READ_STATUS]
    assert out["modes"] == [["03000101" + mode, READ_STATUS] for mode in ("03", "04", "08", "07")]


def test_fan_speeds_are_sent(out):
    assert out["fan"] == [["03000104" + speed, READ_STATUS] for speed in ("05", "01", "02", "03")]


def test_setpoint_goes_to_the_current_mode(out):
    assert out["cool_setpoint"] == ["030001036009", READ_STATUS]
    assert out["heat_setpoint"] == ["030001026608", READ_STATUS]


@pytest.mark.parametrize("case", ["other_code", "after_a_restart"])
def test_the_code_goes_first_when_the_controller_may_not_have_it(out, case):
    assert out[case] == ["0100016500", READ_STATUS, "0300010103", READ_STATUS]


def test_nothing_is_sent_without_a_code(out):
    assert out["no_code"] == [READ_STATUS]

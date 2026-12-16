#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for WebServer.rest_Chameleon, the GET /chameleon-tic endpoint.

The summary fields (contract id, contract type, current tariff period,
subscribed power) were read only under the names the ERL Z3 config stores
('ADCO', 'NGTF/OPTARIF', 'PTEC/LTARF', 'PREF/ISOUSC'). The MWA1-TIC configs
store them as 'ADSC', 'OPTARIF', 'LTARF', 'PREF' or 'ISOUSC', so on those
devices the WebUI showed "Unknown" for all four.

The TIC mode was read only from 'LINKY_MODE', which only the ERL Z3 config
stores: an MWA1-TIC in standard mode showed "Unknown". VTIC, a standard-mode
label, now gives it. Labels renamed in the device's config (MWA1-TIC 'SINTS'
and 'IRM') stayed in the device record with a frozen value and were listed
next to the current ones; only the labels the config stores are listed now.

rest_Chameleon imports the real Modules.* package, which conflicts with the
stubs tests/conftest.py installs for the session, so the calls run in a
subprocess.
"""

import json
import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[3]

CASES = {
    "erl_z3": {
        "ADCO": "021861348497",
        "NGTF/OPTARIF": "H PLEINE/CREUSE",
        "PTEC/LTARF": "HEURE PLEINE",
        "PREF/ISOUSC": 9,
        "EAST": 5539455,
    },
    "mwa1_tic_standard": {
        "ADSC": "021861348497",
        "LTARF": "HEURE CREUSE",
        "PREF": 6,
        "EAST": 5539455,
    },
    "mwa1_tic_historique_base": {
        "ADSC": "021861348497",
        "OPTARIF": "BASE",
        "ISOUSC": 30,
        "BASE": 1234,
    },
    "nothing_received_yet": {
        "EAST": 5539455,
        "ADCO": "",
    },
    "mwa1_tic_renamed_labels": {
        "VTIC": "02",
        "SINTS": 138,
        "IRM": 1,
        "SINSTS": 345,
        "IRMS1": 1,
        "EAST": 5571703,
    },
    "erl_z3_linky_mode_wins": {
        "LINKY_MODE": 0,
        "VTIC": "02",
    },
}

# Model of the device record for a case; the others have none, as before.
MODELS = {"mwa1_tic_renamed_labels": "MWA1-TIC"}


def _chameleon_attribute(label):
    return {"SpecifStoragelvl1": "Chameleon", "SpecifStoragelvl2": label, "Name": label, "DataType": "25"}


# A cut-down MWA1-TIC certified config: only the labels it stores matter here.
DEVICE_CONF = {
    "MWA1-TIC": {
        "Ep": {
            "01": {
                "0702": {"Attributes": {"0000": _chameleon_attribute("EAST"), "0400": _chameleon_attribute("SINSTS")}},
                "0b01": {"Attributes": {"000a": _chameleon_attribute("VTIC")}},
                "0b04": {"Attributes": {"0508": _chameleon_attribute("IRMS1")}},
                "0019": "",
                "Type": "Switch/Meter/Power/P1Meter/Voltage/Ampere",
            }
        }
    }
}

SNIPPET = textwrap.dedent(
    """
    import json, sys, types
    from unittest.mock import MagicMock
    for name in ("Domoticz", "DomoticzEx"):
        mod = types.ModuleType(name)
        mod.Log = mod.Debug = mod.Error = mod.Status = MagicMock()
        sys.modules[name] = mod

    # Loaded the way the plugin loads it: Modules.linky alone is a circular import.
    from Classes.WebServer.WebServer import WebServer  # noqa: F401
    from Classes.WebServer.rest_Chameleon import rest_chameleon_tic

    models = json.loads(sys.argv[3])
    device_conf = json.loads(sys.argv[4])
    results = {}
    for name, tic in json.loads(sys.argv[2]).items():
        device = {"ZDeviceName": "Linky", "Chameleon": tic, "Ep": {"01": {"0000": {}}}}
        if name in models:
            device["Model"] = models[name]
        server = types.SimpleNamespace(
            ListOfDevices={"1a2b": device},
            DeviceConf=device_conf,
            IEEE2NWK={},
            pluginconf=types.SimpleNamespace(pluginConf={}),
            logging=lambda *args, **kwargs: None,
            fake_mode=lambda: False,
        )
        response = rest_chameleon_tic(server, "GET", None, [])
        results[name] = json.loads(response["Data"])[0]

    print(json.dumps(results))
    """
)


@pytest.fixture(scope="module")
def chameleon_results():
    completed = subprocess.run(  # nosec B603
        [sys.executable, "-c", SNIPPET, "run", json.dumps(CASES), json.dumps(MODELS), json.dumps(DEVICE_CONF)],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert completed.returncode == 0, completed.stderr
    return json.loads(completed.stdout.strip().splitlines()[-1])


def summary(device):
    return (
        device["Identifiant"],
        device["Type de contrat"],
        device["Période tarifaire en cours"],
        device["Puissance Max contrat"],
    )


class TestChameleonSummary:
    def test_erl_z3_keys(self, chameleon_results):
        assert summary(chameleon_results["erl_z3"]) == ("021861348497", "H PLEINE/CREUSE", "HEURE PLEINE", 9)

    def test_mwa1_tic_standard_keys(self, chameleon_results):
        assert summary(chameleon_results["mwa1_tic_standard"]) == ("021861348497", "Unknown", "HEURE CREUSE", 6)

    def test_mwa1_tic_historique_keys(self, chameleon_results):
        assert summary(chameleon_results["mwa1_tic_historique_base"]) == ("021861348497", "BASE", "Unknown", 30)

    def test_missing_or_empty_is_unknown(self, chameleon_results):
        assert summary(chameleon_results["nothing_received_yet"]) == ("Unknown",) * 4

    def test_device_name_and_parameters_unchanged(self, chameleon_results):
        device = chameleon_results["mwa1_tic_standard"]
        assert device["ZDeviceName"] == "Linky"
        assert {"EAST": 5539455} in device["Parameters"]

    def test_no_model_lists_every_label(self, chameleon_results):
        device = chameleon_results["mwa1_tic_historique_base"]
        assert {"BASE": 1234} in device["Parameters"]


class TestChameleonTicMode:
    def test_vtic_means_standard(self, chameleon_results):
        assert chameleon_results["mwa1_tic_renamed_labels"]["TICMode"] == "standard"

    def test_linky_mode_still_used_when_stored(self, chameleon_results):
        assert chameleon_results["erl_z3_linky_mode_wins"]["TICMode"] == "historique"

    def test_unknown_without_linky_mode_or_vtic(self, chameleon_results):
        assert chameleon_results["mwa1_tic_historique_base"]["TICMode"] == "Unknown"


class TestChameleonRenamedLabels:
    def test_renamed_labels_hidden(self, chameleon_results):
        labels = {key for parameter in chameleon_results["mwa1_tic_renamed_labels"]["Parameters"] for key in parameter}
        assert "SINTS" not in labels
        assert "IRM" not in labels

    def test_current_labels_listed(self, chameleon_results):
        parameters = chameleon_results["mwa1_tic_renamed_labels"]["Parameters"]
        for expected in ({"SINSTS": 345}, {"IRMS1": 1}, {"EAST": 5571703}, {"VTIC": "02"}):
            assert expected in parameters

    def test_firmware_entry_kept(self, chameleon_results):
        labels = {key for parameter in chameleon_results["mwa1_tic_renamed_labels"]["Parameters"] for key in parameter}
        assert "Version Firmware" in labels

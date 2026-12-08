#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for WebServer.rest_Chameleon, the GET /chameleon-tic endpoint.

The summary fields (contract id, contract type, current tariff period,
subscribed power) were read only under the names the ERL Z3 config stores
('ADCO', 'NGTF/OPTARIF', 'PTEC/LTARF', 'PREF/ISOUSC'). The MWA1-TIC configs
store them as 'ADSC', 'OPTARIF', 'LTARF', 'PREF' or 'ISOUSC', so on those
devices the WebUI showed "Unknown" for all four.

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

    results = {}
    for name, tic in json.loads(sys.argv[2]).items():
        server = types.SimpleNamespace(
            ListOfDevices={"1a2b": {"ZDeviceName": "Linky", "Chameleon": tic, "Ep": {"01": {"0000": {}}}}},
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
        [sys.executable, "-c", SNIPPET, "run", json.dumps(CASES)],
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

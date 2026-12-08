#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for Classes.WebServer.rest_ZLinky.rest_zlinky: the contract type.

ff66/0000 is stored as "OPTARIF" in every TIC mode (Conf/ZclDefinitions/ff66.json),
so a standard-mode ZLinky has no "NGTF" key. GET /zlinky only lists "NGTF" for the
standard modes, so the contract type was never sent. It is now sent as "NGTF" from
the stored "OPTARIF", without the NUL padding the meter adds.

rest_ZLinky imports the real Modules.* package, which conflicts with the stubs
tests/conftest.py installs for the session, so the calls run in a subprocess.
"""

import json
import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[3]

# Made-up values, shaped like a stored ZLinky
STANDARD = {
    "PROTOCOL Linky": 1, "OPTARIF": "HCHP 22h-6h\x00", "LTARF": "HEURES PLEINES",
    "ADSC": "000000000001", "ADC0": "000000000001", "PREF": 9, "ISOUSC": 39.13,
}
STANDARD_WITH_NGTF = dict(STANDARD, NGTF="TEMPO")
HISTORIQUE = {"PROTOCOL Linky": 0, "OPTARIF": "BBR(\x00", "PTEC": "HPJB", "ISOUSC": 45, "ADC0": "000000000002"}


@pytest.fixture(scope="module")
def answers():
    snippet = textwrap.dedent(
        """
        import json, sys, types
        from unittest.mock import MagicMock
        for name in ("Domoticz", "DomoticzEx"):
            mod = types.ModuleType(name)
            mod.Log = mod.Debug = mod.Error = mod.Status = MagicMock()
            sys.modules[name] = mod
        import Classes.WebServer.rest_ZLinky as rest_zlinky_module

        # Not under test: the device nickname
        rest_zlinky_module.get_device_nickname = lambda self, NwkId=None, Ieee=None: "ZLinky"

        class PluginConf:
            pluginConf = {"PluginAnalytics": False}

        class Plugin:
            def __init__(self, zlinky):
                self.pluginconf = PluginConf()
                self.ListOfDevices = {"46ab": {"ZLinky": zlinky, "Ep": {}}}

            def logging(self, *args, **kwargs):
                pass

            def fake_mode(self):
                return False

        answers = {}
        for name, zlinky in json.loads(sys.argv[1]).items():
            data = rest_zlinky_module.rest_zlinky(Plugin(zlinky), "GET", None, [])["Data"]
            answers[name] = {k: v for item in json.loads(data)[0]["Parameters"] for k, v in item.items()}
        print(json.dumps(answers))
        """
    )
    payloads = {"standard": STANDARD, "standard_with_ngtf": STANDARD_WITH_NGTF, "historique": HISTORIQUE}
    proc = subprocess.run(  # nosec B603
        [sys.executable, "-c", snippet, json.dumps(payloads)],
        cwd=REPO_ROOT, capture_output=True, text=True, timeout=120,
    )
    assert proc.returncode == 0, proc.stderr
    return json.loads(proc.stdout.strip().splitlines()[-1])


def test_standard_mode_sends_the_stored_optarif_as_ngtf(answers):
    parameters = answers["standard"]
    assert parameters["NGTF"] == "HCHP 22h-6h"
    assert "OPTARIF" not in parameters


def test_standard_mode_keeps_a_stored_ngtf(answers):
    assert answers["standard_with_ngtf"]["NGTF"] == "TEMPO"


def test_standard_mode_parameters_otherwise_unchanged(answers):
    parameters = answers["standard"]
    assert parameters["LTARF"] == "HEURES PLEINES"
    assert parameters["PREF"] == 9
    assert "ISOUSC" not in parameters
    assert "ADC0" not in parameters


def test_historique_mode_sends_optarif_without_nul_padding(answers):
    parameters = answers["historique"]
    assert parameters["OPTARIF"] == "BBR("
    assert "NGTF" not in parameters
    assert parameters["ISOUSC"] == 45

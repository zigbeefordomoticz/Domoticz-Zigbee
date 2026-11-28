#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for WebServer.rest_Gammatroniques, the GET /gamma-troniques-ticmeter endpoint.

In the Parameters list, UpTime was built as `format_uptime(...),`: the trailing comma made it a
one-item tuple, sent to the WebUI as ["0d 00:47:49"] instead of "0d 00:47:49". The summary
field 'UpTime' was a string all along.

rest_Gammatroniques imports the real Modules.* package, which conflicts with the stubs
tests/conftest.py installs for the session, so the call runs in a subprocess.
"""

import json
import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[3]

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
    from Classes.WebServer.rest_Gammatroniques import rest_TICMeter

    server = types.SimpleNamespace(
        ListOfDevices={
            "3c4d": {
                "ZDeviceName": "TICMeter",
                "GammaTroniques": {"UpTime": 2869423, "PTEC": "HP..", "HCHC": 1691584},
                "Ep": {"01": {"0000": {"0006": "20240101"}}},
            }
        },
        IEEE2NWK={},
        pluginconf=types.SimpleNamespace(pluginConf={}),
        logging=lambda *args, **kwargs: None,
        fake_mode=lambda: False,
    )
    response = rest_TICMeter(server, "GET", None, [])
    print(json.dumps(json.loads(response["Data"])))
    """
)


@pytest.fixture(scope="module")
def ticmeter():
    completed = subprocess.run(  # nosec B603
        [sys.executable, "-c", SNIPPET],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert completed.returncode == 0, completed.stderr
    return json.loads(completed.stdout.strip().splitlines()[-1])[0]


def parameter(device, key):
    return next(item[key] for item in device["Parameters"] if key in item)


class TestTICMeterUpTime:
    def test_parameter_is_a_string(self, ticmeter):
        assert parameter(ticmeter, "UpTime") == "0d 00:47:49"

    def test_summary_matches_the_parameter(self, ticmeter):
        assert ticmeter["UpTime"] == parameter(ticmeter, "UpTime")

    def test_other_parameters_unchanged(self, ticmeter):
        assert parameter(ticmeter, "PTEC") == "HP.."
        assert parameter(ticmeter, "HCHC") == 1691584
        assert parameter(ticmeter, "Code date") == "20240101"

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZigpyTransport.get_radio_identity: what the radio says about itself.

Every zigpy radio library fills state.node_info, so one reader serves EZSP, ZNP, deCONZ and BLZ.
The cases use the real zigpy NodeInfo, to notice a field renamed by a zigpy bump.

Classes.ZigpyTransport.Transport is stubbed by tests/conftest.py for the session: the calls run in
a subprocess, as in test_remove_ieee.py.
"""

import importlib.util
import json
import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

import pytest

pytestmark = pytest.mark.skipif(
    importlib.util.find_spec("zigpy") is None, reason="requires the real zigpy package"
)

REPO_ROOT = Path(__file__).resolve().parents[2]

# radio module, manufacturer, model, version
RADIOS = {
    "ezsp": ("ezsp", "Elelabs", "ELR023", "6.10.3.0 build 297"),
    "ezsp_without_board_tokens": ("ezsp", None, None, "8.0.2.0 build 397"),
    "znp": ("znp", "Texas Instruments", "CC1352/CC2652, Z-Stack 3.30+", "Z-Stack 20240710"),
    "deconz": ("deCONZ", "dresden elektronik", "Conbee II", "0x26780700"),
    "blz": ("blz", "Bouffalo Lab", "BL706", "1.0.0"),
}

SNIPPET = textwrap.dedent(
    """
    import json, sys, types
    from unittest.mock import MagicMock
    for name in ("Domoticz", "DomoticzEx"):
        mod = types.ModuleType(name)
        mod.Log = mod.Debug = mod.Error = mod.Status = MagicMock()
        sys.modules[name] = mod

    from zigpy.state import NodeInfo
    from Classes.ZigpyTransport.Transport import ZigpyTransport

    def identity(radiomodule, app):
        return ZigpyTransport.get_radio_identity(types.SimpleNamespace(_radiomodule=radiomodule, app=app))

    results = {"no_app": identity("ezsp", None)}
    for name, (radiomodule, manufacturer, model, version) in json.loads(sys.argv[1]).items():
        node_info = NodeInfo(manufacturer=manufacturer, model=model, version=version)
        app = types.SimpleNamespace(state=types.SimpleNamespace(node_info=node_info))
        results[name] = identity(radiomodule, app)
    print(json.dumps(results))
    """
)


@pytest.fixture(scope="module")
def identities():
    completed = subprocess.run(  # nosec B603
        [sys.executable, "-c", SNIPPET, json.dumps(RADIOS)],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert completed.returncode == 0, completed.stderr
    return json.loads(completed.stdout.strip().splitlines()[-1])


@pytest.mark.parametrize("name", RADIOS)
def test_identity_of_each_radio(identities, name):
    radio_type, manufacturer, board, version = RADIOS[name]
    assert identities[name] == {
        "Radio Type": radio_type,
        "Radio Manufacturer": manufacturer,
        "Radio Board Name": board,
        "Radio Firmware Version": version,
    }


def test_radio_stopped(identities):
    assert identities["no_app"] == {
        "Radio Type": "ezsp",
        "Radio Manufacturer": None,
        "Radio Board Name": None,
        "Radio Firmware Version": None,
    }

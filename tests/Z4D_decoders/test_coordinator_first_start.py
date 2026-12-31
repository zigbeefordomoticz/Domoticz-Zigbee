#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
First start with a coordinator the plugin does not know yet.

The radio sends its version (0x8010) while it starts, then the network details (0x8009). For an
unknown IEEE, Decode8009 builds a new coordinator record (initLODZigate): it dropped what Decode8010
had just stored, so Model and the radio identity were missing until the next restart of the plugin.

Both real decoders are run in that order, in a subprocess: tests/conftest.py stubs Modules.* for the
session.
"""

import json
import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

IEEE = "00212effff000001"
PREVIOUS_IEEE = "00212effff000002"
IDENTITY = {
    "Radio Type": "deCONZ",
    "Radio Manufacturer": "dresden elektronik",
    "Radio Board Name": "Conbee III",
    "Radio Firmware Version": "0x26450900",
}

# The records known before the radio starts
CASES = {
    "new_install": {},
    "coordinator_replaced": {"0000": {"IEEE": PREVIOUS_IEEE, "Ep": {"01": {}}, "Neighbours": ["old"]}},
    "known_coordinator": {"0000": {"IEEE": IEEE, "Ep": {"01": {}}, "Neighbours": ["kept"]}},
}

SNIPPET = textwrap.dedent(
    """
    import json, sys, types
    from unittest.mock import MagicMock
    for name in ("Domoticz", "DomoticzEx"):
        mod = types.ModuleType(name)
        mod.Log = mod.Debug = mod.Error = mod.Status = MagicMock()
        sys.modules[name] = mod

    import Modules.zigbeeController as zigbeeController
    from Z4D_decoders.z4d_decoder_Nwk_Status import Decode8009
    from Z4D_decoders.z4d_decoder_Zigate_Firmware_Version import Decode8010

    zigbeeController.zdp_active_endpoint_request = MagicMock()
    ieee, identity, cases = sys.argv[1], json.loads(sys.argv[2]), json.loads(sys.argv[3])

    results = {}
    for name, records in cases.items():
        plugin = MagicMock()
        plugin.ListOfDevices = records
        plugin.IEEE2NWK = {record["IEEE"]: nwkid for nwkid, record in records.items()}
        plugin.ControllerData = {}
        plugin.pluginParameters = {"Mode1": "ZigpydeCONZ"}
        plugin.pluginconf.pluginConf = {"channel": "11"}
        plugin.ControllerLink.get_radio_identity.return_value = identity
        Decode8010(plugin, {}, "43" + "00" + "0000" + "0x26450900", "00")
        Decode8009(plugin, {}, "0000" + ieee + "1a2b" + "bd1247ec9d358634" + "0b", "00")
        results[name] = plugin.ListOfDevices["0000"]
    print(json.dumps(results))
    """
)


@pytest.fixture(scope="module")
def records():
    completed = subprocess.run(  # nosec B603
        [sys.executable, "-c", SNIPPET, IEEE, json.dumps(IDENTITY), json.dumps(CASES)],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert completed.returncode == 0, completed.stderr
    return json.loads(completed.stdout.strip().splitlines()[-1])


@pytest.mark.parametrize("case", CASES)
def test_identity_is_there_from_the_first_start(records, case):
    record = records[case]
    assert record["Model"] == "Conbee III"
    assert {key: record.get(key) for key in IDENTITY} == IDENTITY
    assert record["IEEE"] == IEEE


def test_nothing_else_is_kept_from_the_previous_coordinator(records):
    assert "Neighbours" not in records["coordinator_replaced"]
    assert records["coordinator_replaced"]["Ep"] == {}


def test_record_of_a_known_coordinator_is_not_rebuilt(records):
    assert records["known_coordinator"]["Neighbours"] == ["kept"]

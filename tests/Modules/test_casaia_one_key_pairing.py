#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for the one-key pairing of the AC201A, AC221 and CAC221 (Modules.casaia),
from the REST route down to the ZCL frame sent, and back from the ZCL frame received.

The AC221 / CAC221 frames follow zigbee-herdsman-converters, src/devices/owon.ts. The radio is the
only part replaced. Modules.casaia imports the real Modules.* package, which conflicts with
the stubs tests/conftest.py installs, so the scenario runs in a subprocess.
"""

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

# The WebServer first: Modules.casaia alone hits the circular import domoMaj / linky / tuya
import Classes.WebServer.WebServer as webserver
import Modules.casaia as casaia
from Modules.inRawAps import inRawAps
from Modules.tools_fcf import retreive_cmd_payload_from_8002

sent = []
casaia.raw_APS_request = lambda self, nwkid, ep, cluster, profile, payload, **kw: sent.append([nwkid, ep, cluster, profile, payload])

class Plugin:
    pass

plugin = Plugin()
plugin.log = MagicMock()
plugin.pluginconf = MagicMock()
plugin.pluginconf.pluginConf = {}
plugin.ListOfDevices = {
    nwkid: {"IEEE": ieee, "Model": model, "Manufacturer": "113c", "Manufacturer Name": "OWON", "Ep": {"01": {"ffac": {}}}}
    for nwkid, ieee, model in (("1111", "aa", "AC221"), ("2222", "bb", "CAC221"), ("3333", "cc", "AC201A"), ("4444", "dd", "AC211"))
}

def rest(verb, body=None, *parameters):
    data = body if body is None or isinstance(body, bytes) else json.dumps(body).encode()
    answer = webserver.WebServer.rest_casa_one_key_pairing(plugin, verb, data, list(parameters))
    return [answer["Status"][:3], json.loads(answer["Data"])]

def put(nwkid, action):
    del sent[:]
    answer = rest("PUT", {"NwkId": nwkid, "Action": action})
    return {"answer": answer, "sent": [f[:4] + [f[4][:6] + "SQ" + f[4][8:]] for f in sent]}

def receive(payload, nwkid="1111", cluster="ffac"):
    _, glob, sqn, manuf, cmd, data = retreive_cmd_payload_from_8002(payload)
    inRawAps(plugin, {}, nwkid, "01", cluster, "0000", "01", sqn, glob, manuf, cmd, data, payload)
    state = rest("GET", None, nwkid)[1]
    state.pop("TimeStamp", None)
    return state

out = {}
out["start"] = put("1111", "start")
out["accepted"] = receive("1d3c11055200")
out["result"] = receive("1d3c110680021c00f703")
out["db_untouched"] = "CASA.IA" not in plugin.ListOfDevices["1111"]
out["stop"] = put("1111", "stop")
out["after_stop"] = rest("GET", None, "1111")[1].get("Codes")
put("1111", "start")
out["codes_after_restart"] = rest("GET", None, "1111")[1].get("Codes")
out["no_code"] = receive("1d3c11078000")
out["truncated"] = receive("1d3c11088003" + "1c00" + "f7")
out["empty"] = receive("1d3c110980")
out["refused"] = receive("1d3c110a5201")
out["cac221"] = put("2222", "start")
out["unsupported"] = receive("1c3c110b0b5281", "2222")
out["default_response_other_command"] = receive("1c3c110c0b2081", "1111")
out["ac201_stop"] = put("3333", "stop")
out["ac201"] = put("3333", "start")
out["ac201_accepted"] = receive("1d3c110952" + "00", "3333", "ffad")
out["ac201_nothing"] = receive("1d3c110a80" + "0100", "3333", "ffad")
put("3333", "start")
out["ac201_result"] = receive("1d3c110b80" + "026500ca00", "3333", "ffad")
out["ac211"] = put("4444", "start")
out["bad_action"] = put("1111", "again")
out["unknown_device"] = put("9999", "start")
out["bad_bodies"] = [rest("PUT", b)[0] for b in (None, b"{", [], {}, {"NwkId": ["1111"], "Action": "start"})]
out["get_unknown"] = rest("GET", None, "9999")[0]
out["get_no_parameter"] = rest("GET")[0]
receive("0d3c110d001c00")
out["read_code_still_stored"] = plugin.ListOfDevices["1111"]["CASA.IA"]["01"]["ModuleIRCode"]
out["errors"] = [str(c) for c in plugin.log.logging.call_args_list if c.args[1] == "Error"]
print(json.dumps(out))
'''


@pytest.fixture(scope="module")
def out():
    proc = subprocess.run(  # nosec B603
        [sys.executable, "-c", SCENARIO], cwd=REPO_ROOT, capture_output=True, text=True, timeout=120
    )
    assert proc.returncode == 0, proc.stderr
    return json.loads(proc.stdout.strip().splitlines()[-1])


@pytest.mark.parametrize(
    "name, nwkid, action, payload",
    [("start", "1111", "start", "5201"), ("stop", "1111", "stop", "5200"), ("cac221", "2222", "start", "5201")],
)
def test_request_frame(out, name, nwkid, action, payload):
    assert out[name]["answer"] == ["200", {"NwkId": nwkid, "Action": action}]
    assert out[name]["sent"] == [[nwkid, "01", "ffac", "0104", "153c11SQ" + payload]]


def test_ac201(out):
    assert out["ac201"]["answer"] == ["200", {"NwkId": "3333", "Action": "start"}]
    assert out["ac201"]["sent"] == [["3333", "01", "ffad", "0104", "053c11SQ52000101"]]
    assert out["ac201_stop"]["sent"] == [["3333", "01", "ffad", "0104", "053c11SQ52000100"]]
    assert out["ac201_accepted"]["Status"] == "accepted"
    assert (out["ac201_nothing"]["Status"], out["ac201_nothing"]["Codes"]) == ("completed", [])
    assert out["ac201_result"]["Codes"] == ["101", "202"]


def test_response_then_result(out):
    assert out["accepted"] == {"Request": "start", "Status": "accepted", "RawResponse": "00"}
    assert out["result"]["Status"] == "completed"
    assert out["result"]["Count"] == 2
    # Little-endian on air, decimal for the user, as the IRCode already is
    assert out["result"]["Codes"] == ["28", "1015"]


def test_codes_live_in_memory_until_the_next_start(out):
    assert out["db_untouched"]
    assert out["after_stop"] == ["28", "1015"]
    assert out["codes_after_restart"] is None


def test_short_results(out):
    assert (out["no_code"]["Count"], out["no_code"]["Codes"]) == (0, [])
    assert (out["truncated"]["Count"], out["truncated"]["Codes"]) == (3, ["28"])
    assert (out["empty"]["Count"], out["empty"]["Codes"]) == (0, [])


def test_refusals(out):
    assert out["refused"]["Status"] == "refused"
    assert (out["unsupported"]["Status"], out["unsupported"]["DefaultResponse"]) == ("refused", "81")
    # A Default Response to another command says nothing about the pairing
    assert "DefaultResponse" not in out["default_response_other_command"]


@pytest.mark.parametrize("name", ["ac211", "bad_action", "unknown_device"])
def test_nothing_is_sent_when_not_supported(out, name):
    assert out[name]["answer"][0] == "400"
    assert out[name]["sent"] == []


def test_malformed_requests(out):
    assert out["bad_bodies"] == ["400"] * 5
    assert (out["get_unknown"], out["get_no_parameter"]) == ("400", "400")


def test_existing_commands_unchanged(out):
    assert out["read_code_still_stored"] == "001c"
    assert out["errors"] == []

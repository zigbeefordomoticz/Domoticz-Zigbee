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

import Classes.WebServer.WebServer as webserver
import Modules.casaia as casaia
from Modules.casaiaFeed import CasaiaFeed
from Modules.inRawAps import inRawAps
from Modules.tools_fcf import retreive_cmd_payload_from_8002

casaia.raw_APS_request = lambda *a, **kw: None
casaia.MajDomoDevice = lambda *a, **kw: None

server = webserver.WebServer.__new__(webserver.WebServer)
server.log = MagicMock()
server.ListOfDevices = {
    nwkid: {"IEEE": ieee, "Model": model, "Manufacturer": "113c", "Ep": {"01": {"ffac": {}, "ffad": {}}}}
    for nwkid, ieee, model in (("1111", "aa", "AC201A"), ("2222", "bb", "AC211"), ("3333", "cc", "TS0001"))
}
server.ListOfDevices["4444"] = {"IEEE": "dd"}
server.REST_COMMANDS, server.logging = {}, lambda *a: None
server.pluginconf = types.SimpleNamespace(pluginConf={"enableKeepalive": True})
server.setup_list_rest_commands()
answers = []
server.sendResponse = lambda connection, response: answers.append(json.loads(response["Data"]))

def rest(verb, command, body=None, *parameters):
    server.do_rest(None, verb, body and json.dumps(body).encode(), "1", command, list(parameters))
    return answers.pop()

def receive(payload):
    _, glob, sqn, manuf, cmd, data = retreive_cmd_payload_from_8002(payload)
    inRawAps(server, {}, "1111", "01", "ffad", "0000", "01", sqn, glob, manuf, cmd, data, payload)

out = {"empty": rest("GET", "casaia-ir-feed")}
rest("PUT", "casaia-one-key-pairing", {"NwkId": "1111", "Action": "start"})
receive("1d3c11015200")
receive("1d3c1102800" + "16500")
out["pairing"] = rest("GET", "casaia-ir-feed", None, "0")
rest("PUT", "casaia-ircode-search", {"NwkId": "1111", "Action": "start"})
receive("0c3c11030b4000")
rest("PUT", "casaia-ircode-search", {"NwkId": "1111", "Action": "stop"})
receive("1d3c11046006")
receive("0c3c11050b4070")
rest("PUT", "casaia-ircode-search", {"NwkId": "1111", "Action": "save"})
receive("1d3c1106020000016500490701d007280a01")
rest("PUT", "casaia-ircode-search", {"NwkId": "3333", "Action": "start"})
rest("PUT", "casaia-ircode-search", {"NwkId": "2222", "Action": "start", "Code": 808})
out["search"] = rest("GET", "casaia-ir-feed", None, "3")
out["wrong_since"] = len(rest("GET", "casaia-ir-feed", None, "x")["Events"])
small = CasaiaFeed(2)
for i in range(3):
    small.add(Event=i)
out["bounded"] = [e["Seq"] for e in small.snapshot()["Events"]]
print(json.dumps(out))
'''


@pytest.fixture(scope="module")
def out():
    proc = subprocess.run(  # nosec B603
        [sys.executable, "-c", SCENARIO], cwd=REPO_ROOT, capture_output=True, text=True, timeout=120
    )
    assert proc.returncode == 0, proc.stderr
    return json.loads(proc.stdout.strip().splitlines()[-1])


def lines(answer):
    return [
        (e["Tool"], e["Event"], e.get("Action") or e.get("Code") or e.get("Codes"), e.get("Payload"))
        for e in answer["Events"]
    ]


def test_devices_and_their_tools(out):
    assert out["empty"]["Seq"] == 0
    assert out["empty"]["Events"] == []
    assert out["empty"]["Devices"] == {
        "aa": {"NwkId": "1111", "Pairing": {}, "Search": {}, "StartCode": False, "CodeList": 30},
        "bb": {"NwkId": "2222", "Search": {}, "StartCode": True, "CodeList": 0},
    }


def test_pairing_lines(out):
    assert lines(out["pairing"]) == [
        ("pairing", "request", "start", "52000101"),
        ("pairing", "accepted", None, "5200"),
        ("pairing", "result", ["101"], "80016500"),
    ]
    assert out["pairing"]["Devices"]["aa"]["Pairing"]["Codes"] == ["101"]
    first = out["pairing"]["Events"][0]
    assert (first["NwkId"], first["IEEE"], first["Seq"]) == ("1111", "aa", 1)
    assert 0 <= out["pairing"]["Now"] - first["Time"] < 60


def test_search_lines_after_a_seq(out):
    assert lines(out["search"]) == [
        ("search", "request", "start", "4000e0"),
        ("search", "accepted", None, "0b4000"),
        ("search", "request", "stop", "4000f0"),
        ("search", "paused", None, "6006"),
        ("search", "refused", None, "0b4070"),
        ("search", "request", "save", "4004f0"),
        ("search", "saved", "101", None),
        ("search", "request", "start", "4000e02803"),
    ]
    assert "Code" not in out["search"]["Events"][0]
    assert out["search"]["Events"][-1]["Code"] == "808"
    assert out["search"]["Seq"] == 11


def test_feed_is_bounded(out):
    assert out["bounded"] == [2, 3]
    assert out["wrong_since"] == 11

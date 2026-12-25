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
from Modules.inRawAps import inRawAps
from Modules.tools_fcf import retreive_cmd_payload_from_8002

sent = []
casaia.raw_APS_request = lambda self, nwkid, ep, cluster, profile, payload, **kw: sent.append([cluster, payload[:6] + payload[8:]])
casaia.MajDomoDevice = lambda *a, **kw: None

DEVICES = {
    nwkid: {"IEEE": ieee, "Model": model, "Manufacturer": "113c", "Ep": {"01": {"ffac": {}, "ffad": {}}},
            "CASA.IA": {"01": {"IRCode": "0000"}}}
    for nwkid, ieee, model in (("1111", "aa", "AC201A"), ("2222", "bb", "CAC221"), ("3333", "cc", "TS0001"))
}
server = webserver.WebServer.__new__(webserver.WebServer)
server.log, server.ListOfDevices = MagicMock(), DEVICES
server.REST_COMMANDS, server.logging = {}, lambda *a: None
server.pluginconf = types.SimpleNamespace(pluginConf={"enableKeepalive": True})
server.setup_list_rest_commands()
answers = []
server.sendResponse = lambda connection, response: answers.append([response["Status"][:3], json.loads(response["Data"])])

def rest(verb, body=None, *parameters):
    data = body if body is None or isinstance(body, bytes) else json.dumps(body).encode()
    server.do_rest(None, verb, data, "1", "casaia-ircode-search", list(parameters))
    return answers.pop()

def put(nwkid, action, **more):
    del sent[:]
    return [rest("PUT", dict(NwkId=nwkid, Action=action, **more))[0], list(sent)]

def state(nwkid):
    values = rest("GET", None, nwkid)[1]
    values.pop("TimeStamp", None)
    return values

def receive(nwkid, cluster, payload):
    _, glob, sqn, manuf, cmd, data = retreive_cmd_payload_from_8002(payload)
    inRawAps(server, {}, nwkid, "01", cluster, "0000", "01", sqn, glob, manuf, cmd, data, payload)
    return state(nwkid)

ACTIONS = ("start", "stop", "previous", "resume", "next", "save", "cancel")
STATUS = "000001%s480701d007280a01"
out = {"idle": state("1111")}
out["ac201"] = {a: put("1111", a) for a in ACTIONS}
out["cac221"] = {a: put("2222", a) for a in ACTIONS}
out["start_from"] = put("2222", "start", Code=600)
put("1111", "start")
out["accepted"] = receive("1111", "ffad", "18310b4000")
out["running"] = receive("1111", "ffad", "0d3c11026005")
put("1111", "stop")
out["stop_accepted"] = receive("1111", "ffad", "18310b4000")["Search"]
out["paused"] = receive("1111", "ffad", "0d3c11036006")
out["unknown_status"] = receive("1111", "ffad", "0d3c1103607f")["Search"]
out["refused"] = receive("1111", "ffad", "18310b4070")
receive("1111", "ffad", "0d3c11036006")
put("1111", "resume")
out["resume_refused"] = receive("1111", "ffad", "18310b4070")["Search"]
put("1111", "resume")
out["resume_accepted"] = receive("1111", "ffad", "18310b4000")["Search"]
put("1111", "start")
out["start_refused"] = receive("1111", "ffad", "18310b4070").get("Search")
put("1111", "start")
receive("1111", "ffad", "18310b4000")
put("1111", "cancel")
out["cancel_accepted"] = receive("1111", "ffad", "18310b4000")["Search"]
put("1111", "start")
receive("1111", "ffad", "18310b4000")
put("1111", "stop")
out["stop_denied"] = receive("1111", "ffad", "18310b4070")
put("1111", "start")
receive("1111", "ffad", "18310b4070")
put("1111", "cancel")
out["not_confirmed_by"] = receive("1111", "ffad", "0d3c11036006")["Status"]
out["confirmed_by_status"] = receive("1111", "ffad", "1d3c110e6000")
put("2222", "start")
out["cac221_accepted"] = receive("2222", "ffac", "1c3c11310b4000")["Search"]

receive("1111", "ffad", "0d3c110402" + STATUS % "6500")
out["status_read_without_save"] = DEVICES["1111"]["CASA.IA"]["01"]["IRCode"]

put("1111", "save")
receive("1111", "ffad", "18310b4000")
receive("1111", "ffad", "0d3c11056000")
out["saved"] = receive("1111", "ffad", "0d3c110602" + STATUS % "6500")
out["saved_ircode"] = DEVICES["1111"]["CASA.IA"]["01"]["IRCode"]
receive("1111", "ffad", "0d3c110702" + STATUS % "ca00")
out["later_status_read"] = DEVICES["1111"]["CASA.IA"]["01"]["IRCode"]

put("1111", "save")
out["nothing_saved"] = receive("1111", "ffad", "0d3c110802" + STATUS % "ffff")["Status"]
put("1111", "save")
receive("1111", "ffad", "18310b4070")
out["save_refused"] = receive("1111", "ffad", "0d3c110902" + STATUS % "ca00")["Status"]
out["ircode_after_failures"] = DEVICES["1111"]["CASA.IA"]["01"]["IRCode"]

put("2222", "save")
out["cac221_saved"] = receive("2222", "ffac", "0d3c110a006500")
out["cac221_ircode"] = DEVICES["2222"]["CASA.IA"]["01"]["IRCode"]
out["cac221_running"] = receive("2222", "ffac", "0d3c110b6005")["Search"]

out["list"] = put("1111", "start", Codes=[101, 28])
out["list_requested"] = state("1111")
out["list_accepted"] = receive("1111", "ffad", "1d3c1120" + "50" + "000101000100")
put("1111", "stop")
out["list_paused"] = receive("1111", "ffad", "1d3c1121" + "70" + "000101000102")
out["list_ended"] = receive("1111", "ffad", "1d3c1122" + "70" + "000101000103")["Search"]
put("1111", "start", Codes=[101])
out["list_short_answer"] = receive("1111", "ffad", "1d3c1123" + "50" + "00")["Search"]
put("1111", "start", Codes=[101])
out["list_refused"] = receive("1111", "ffad", "1d3c1124" + "50" + "000101000101")
put("1111", "start", Codes=[101])
out["list_unsupported"] = receive("1111", "ffad", "1c3c11250b5081")
out["feed_codes"] = [e.get("Codes") for e in casaia.CASAIA_FEED.snapshot()["Events"] if e["Event"] == "request"][-1]

def ended():
    del sent[:]
    receive("1111", "ffad", "1d3c1126" + "70" + "000101000103")
    return [list(sent), state("1111").get("Search")]

out["blocks"] = [put("1111", "start", Code=1150)]
receive("1111", "ffad", "1d3c1127" + "50" + "000101000100")
out["blocks"] += [ended(), ended()]
put("1111", "start", Code=750)
put("1111", "stop")
out["blocks_stopped"] = ended()
put("1111", "resume")
out["blocks_resumed"] = ended()
put("1111", "start")
out["blocks_forgotten"] = ended()

out["bad"] = {
    "list_model": put("2222", "start", Codes=[101]), "list_empty": put("1111", "start", Codes=[]),
    "list_long": put("1111", "start", Codes=[1] * 31), "list_text": put("1111", "start", Codes=["101"]),
    "list_not_a_list": put("1111", "start", Codes=101), "list_on_stop": put("1111", "stop", Codes=[101]),
    "list_and_code": put("1111", "start", Code=1, Codes=[101]),
    "model": put("3333", "start"), "device": put("9999", "start"), "action": put("1111", "again"),
    "code_ac201": put("1111", "start", Code=1201),
    "code_text": put("2222", "start", Code="600"), "code_bool": put("2222", "start", Code=True),
    "code_range": put("2222", "start", Code=65535), "code_negative": put("2222", "start", Code=-1),
    "code_on_stop": put("2222", "stop", Code=1), "action_type": put("1111", ["start"]),
}
out["bad_bodies"] = [rest("PUT", b)[0] for b in (None, b"{", [], {})] + [rest("GET", None, "9999")[0], rest("GET")[0]]
out["errors"] = [str(c) for c in server.log.logging.call_args_list if c.args[1] == "Error"]
print(json.dumps(out))
'''

PARAMETERS = {
    "start": "00e0", "stop": "00f0", "previous": "01f0", "resume": "02f0", "next": "03f0", "save": "04f0", "cancel": "05f0",
}


@pytest.fixture(scope="module")
def out():
    proc = subprocess.run(  # nosec B603
        [sys.executable, "-c", SCENARIO], cwd=REPO_ROOT, capture_output=True, text=True, timeout=120
    )
    assert proc.returncode == 0, proc.stderr
    return json.loads(proc.stdout.strip().splitlines()[-1])


@pytest.mark.parametrize("action", sorted(PARAMETERS))
def test_frames(out, action):
    sent_to_ac201 = {"previous": "next", "next": "previous"}.get(action, action)
    ac201 = [["ffad", "053c1140" + PARAMETERS[sent_to_ac201]]]
    cac221 = [["ffac", "053c1140" + PARAMETERS[action]]]
    if action == "save":
        ac201.append(["ffad", "053c11020001"])
        cac221.append(["ffac", "153c110000"])
    assert out["ac201"][action] == ["200", ac201]
    assert out["cac221"][action] == ["200", cac221]


def test_start_from_a_code(out):
    assert out["start_from"] == ["200", [["ffac", "053c114000e05802"]]]


def test_only_some_codes(out):
    assert out["list"] == ["200", [["ffad", "053c1150000101000100" + "6500" + "1c00"]]]
    assert out["list_requested"] == {"Action": "start", "Status": "requested"}
    assert (out["list_accepted"]["Status"], out["list_accepted"]["Search"]) == ("accepted", "running")
    assert (out["list_paused"]["Status"], out["list_paused"]["Search"]) == ("accepted", "paused")
    assert (out["list_ended"], out["list_short_answer"]) == ("ended", "running")
    assert (out["list_refused"]["Status"], out["list_refused"].get("Search")) == ("refused", None)
    assert (out["list_unsupported"]["Status"], out["list_unsupported"]["DefaultResponse"]) == ("refused", "81")
    assert out["feed_codes"] == ["101"]


def _block(first, last):
    return [["ffad", "053c1150000101000100" + "".join(c.to_bytes(2, "little").hex() for c in range(first, last + 1))]]


def test_start_at_a_code_goes_block_by_block(out):
    first, second, end = out["blocks"]
    assert first == ["200", _block(1150, 1179)]
    assert second == [_block(1180, 1200), "running"]
    assert end == [[], "ended"]


def test_next_block_only_while_searching(out):
    assert out["blocks_stopped"] == [[], "ended"]
    assert out["blocks_resumed"] == [_block(780, 809), "running"]
    assert out["blocks_forgotten"] == [[], "ended"]


def test_state_follows_the_device(out):
    assert out["idle"] == {}
    assert out["accepted"] == {"Action": "start", "Status": "accepted", "DefaultResponse": "00", "Search": "running"}
    assert out["running"] == {**out["accepted"], "RawStatus": "05"}
    assert out["stop_accepted"] == "paused"
    assert (out["resume_refused"], out["resume_accepted"]) == ("paused", "running")
    assert out["start_refused"] is None
    assert out["cac221_accepted"] == "running"
    assert out["paused"]["Search"] == "paused"
    assert out["unknown_status"] == "unknown"
    assert (out["refused"]["Status"], out["refused"]["DefaultResponse"]) == ("refused", "70")


def test_search_is_over_without_a_status(out):
    assert out["cancel_accepted"] == "exited"
    assert (out["stop_denied"]["Status"], out["stop_denied"]["Search"]) == ("refused", "exited")


def test_status_confirms_without_a_default_response(out):
    assert out["not_confirmed_by"] == "requested"
    assert out["confirmed_by_status"] == {
        "Action": "cancel", "Status": "accepted", "Search": "exited", "RawStatus": "00", "DefaultResponse": "70",
    }


def test_saved_code_becomes_the_ircode(out):
    assert (out["saved"]["Status"], out["saved"]["Code"], out["saved"]["Search"]) == ("saved", "101", "exited")
    assert out["saved_ircode"] == "101"
    assert (out["cac221_saved"]["Status"], out["cac221_ircode"]) == ("saved", "101")
    assert out["cac221_running"] == "running"


def test_ircode_only_changes_on_a_successful_save(out):
    assert out["status_read_without_save"] == "0000"
    assert out["later_status_read"] == "101"
    assert (out["nothing_saved"], out["save_refused"]) == ("not saved", "refused")
    assert out["ircode_after_failures"] == "101"


def test_wrong_requests(out):
    assert out["bad"] == {name: ["400", []] for name in out["bad"]}
    assert out["bad_bodies"] == ["400"] * 6
    assert out["errors"] == []

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for PUT /permit-to-join through one router, then GET /permit-to-join.

The WebUI asks for the pairing window right after opening it, and stops asking for the
devices that join when the window is closed. Through one router, the plugin only knew the
window was open once the router had answered (0x8036 -> 8014), so the first GET said
"closed" and no device was listed in Admin > Provisioning.

Importing Classes/WebServer/WebServer.py pulls the real Modules.* package in, which
conflicts with the stubs tests/conftest.py installs for the session, so the calls run in
a subprocess.
"""

import json
import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[3]

CLOSED = {"Duration": 0, "Starttime": 0}

# name -> (permitTojoin before, body of the PUT); Starttime is relative to now
CASES = {
    "open": (CLOSED, {"PermitToJoin": 240, "Router": "8596"}),
    "stop": ({"Duration": 240, "Starttime": -10}, {"PermitToJoin": 0, "Router": "8596"}),
    "extend": ({"Duration": 240, "Starttime": -200}, {"PermitToJoin": 240, "Router": "8596"}),
    "always_open": ({"Duration": 255, "Starttime": 0}, {"PermitToJoin": 240, "Router": "8596"}),
    "no_limit_asked": (CLOSED, {"PermitToJoin": 255, "Router": "8596"}),
    "unknown_router": (CLOSED, {"PermitToJoin": 240, "Router": "dead"}),
}

SNIPPET = textwrap.dedent(
    """
    import json, sys, time, types
    from unittest.mock import MagicMock
    for name in ("Domoticz", "DomoticzEx"):
        mod = types.ModuleType(name)
        mod.Log = mod.Debug = mod.Error = mod.Status = MagicMock()
        sys.modules[name] = mod

    import Classes.WebServer.WebServer as web

    results = {}
    for name, (before, body) in json.loads(sys.argv[1]).items():
        web.PermitToJoin = MagicMock()
        server = web.WebServer.__new__(web.WebServer)
        server.logging = MagicMock()
        server.pluginParameters = {"Mode2": "USB"}
        server.pluginconf = types.SimpleNamespace(pluginConf={})
        server.ListOfDevices = {"8596": {}}
        shared = dict(before, Starttime=int(time.time()) + before["Starttime"])
        server.permitTojoin = shared

        server.rest_PermitToJoin("PUT", json.dumps(body).encode(), [])
        # No answer of the router in between
        left = json.loads(server.rest_PermitToJoin("GET", None, [])["Data"])["PermitToJoin"]
        results[name] = {
            "left": left,
            "same_object": server.permitTojoin is shared,
            "sent": [[c.args[1], c.kwargs] for c in web.PermitToJoin.call_args_list],
        }
    print(json.dumps(results))
    """
)


@pytest.fixture(scope="module")
def results():
    completed = subprocess.run(  # nosec B603
        [sys.executable, "-c", SNIPPET, json.dumps(CASES)],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    return json.loads(completed.stdout.strip().splitlines()[-1])


def test_window_is_open_before_the_router_answers(results):
    assert 235 <= results["open"]["left"] <= 240


def test_extending_restarts_the_window(results):
    assert 235 <= results["extend"]["left"] <= 240


def test_stop_closes_the_window_at_once(results):
    assert results["stop"]["left"] == 0


def test_network_open_with_no_limit_stays_so(results):
    assert results["always_open"]["left"] == 255


def test_one_router_is_never_open_with_no_limit(results):
    # The transport caps a permit to 254 seconds
    assert 249 <= results["no_limit_asked"]["left"] <= 254


def test_unknown_router_opens_nothing(results):
    assert results["unknown_router"]["left"] == 0
    assert results["unknown_router"]["sent"] == []


def test_request_still_goes_to_the_router_only(results):
    assert results["open"]["sent"] == [["f0", {"TargetAddress": "8596"}]]
    assert results["stop"]["sent"] == [["00", {"TargetAddress": "8596"}]]


def test_window_stays_shared_with_the_plugin(results):
    assert all(result["same_object"] for result in results.values())

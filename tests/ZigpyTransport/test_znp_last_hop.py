#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit tests for App_znp.on_af_message() (Classes/ZigpyTransport/AppZnp.py).

Z-Stack gives the MAC source of each frame it receives, i.e. the router the frame came through.
zigpy-znp does not pass it on, so the plugin notes it for its log.

Each scenario runs in a subprocess, as test_znp_green_power_group.py does: importing AppZnp pulls
in modules tests/conftest.py stubs for the session. The frames are real zigpy-znp callbacks.
"""

import importlib.util
import json
import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

import pytest

pytestmark = pytest.mark.skipif(
    importlib.util.find_spec("zigpy_znp") is None, reason="requires the real zigpy-znp package"
)

REPO_ROOT = Path(__file__).resolve().parents[2]

HARNESS = textwrap.dedent(
    """
    import asyncio, json, sys, types
    from unittest.mock import MagicMock

    domoticz = types.ModuleType("DomoticzEx")
    for _name in ("Unit", "Connection", "Log", "Debug", "Error", "Status"):
        setattr(domoticz, _name, MagicMock(name=_name))
    sys.modules["DomoticzEx"] = domoticz

    import zigpy_znp.commands as c
    import zigpy_znp.types as t
    from Classes.ZigpyTransport.AppZnp import App_znp

    sc = json.loads(sys.argv[1])
    received = []

    class App(App_znp):
        # The state of zigpy is not needed: the frame only goes through on_af_message()
        def __init__(self):
            self.state = types.SimpleNamespace(node_info=types.SimpleNamespace(nwk=t.NWK(0x0000)))

        _device = types.SimpleNamespace(endpoints={1: types.SimpleNamespace(profile_id=0x0104)})

        def packet_received(self, packet):
            received.append("%04x" % packet.src.address)

    app = App()
    transport = types.SimpleNamespace(_last_hops={})
    if sc["transport"]:
        app.zigpy_running_ref = transport

    asyncio.run(app.on_af_message(c.AF.IncomingMsg.Callback(
        GroupId=0x0000, ClusterId=0x0201, SrcAddr=t.NWK(0x9E75), SrcEndpoint=11, DstEndpoint=1,
        WasBroadcast=t.Bool(sc["broadcast"]), LQI=102, SecurityUse=t.Bool.false, TimeStamp=0, TSN=1,
        Data=t.ShortBytes(b"abc"), MacSrcAddr=t.NWK(0x212A), MsgResultRadius=29,
    )))
    print("RESULT=" + json.dumps({"hops": transport._last_hops, "received": received}))
    """
)


def run(broadcast=False, transport=True):
    result = subprocess.run(  # nosec B603
        [sys.executable, "-c", HARNESS, json.dumps({"broadcast": broadcast, "transport": transport})],
        cwd=REPO_ROOT, capture_output=True, text=True, timeout=60,
    )
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout.split("RESULT=")[-1])


def test_router_of_the_last_frame_is_noted_and_the_frame_passed_on():
    assert run() == {"hops": {"9e75": "212a"}, "received": ["9e75"]}


def test_a_broadcast_tells_nothing_of_the_path():
    assert run(broadcast=True) == {"hops": {}, "received": ["9e75"]}


def test_without_transport_the_frame_is_still_passed_on():
    assert run(transport=False) == {"hops": {}, "received": ["9e75"]}

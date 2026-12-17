#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for AppGeneric.packet_received() clearing the "not reachable" mark of a device.

Once a send to a device fails, transport_request() drops the requests queued for it. Only the
APS ACK of a later request cleared the mark, so a device whose frames always ask for two answers
(a ZCL Default Response without APS ACK, then the answer itself, queued behind it) stayed marked
while it was talking: seen on a Tuya clamp meter, 3789 answers dropped and no report for hours.

Each scenario runs in a subprocess, as test_appGeneric_packet_rssi.py does: importing AppGeneric
pulls in modules tests/conftest.py stubs for the session. The real zigpy package is required.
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

SNIPPET = textwrap.dedent(
    """
    import asyncio, json, sys, types
    from unittest.mock import MagicMock

    domoticz = types.ModuleType("DomoticzEx")
    for _name in ("Unit", "Connection", "Log", "Debug", "Error", "Status"):
        setattr(domoticz, _name, MagicMock(name=_name))
    sys.modules["DomoticzEx"] = domoticz

    import zigpy.types as t

    import Classes.ZigpyTransport.AppGeneric as AG
    from Classes.ZigpyTransport import zigpySend

    scenario = json.loads(sys.argv[1])
    METER = t.EUI64.convert("70:ac:08:ff:fe:d0:3d:18")
    OTHER = t.EUI64.convert("70:ac:08:ff:fe:d0:3d:19")
    logs = []

    class Log:
        def logging(self, module, level, message, *args, **kwargs):
            logs.append((level, message))

    class Upstream:
        # Stands for zigpy's ControllerApplication, reached via super(type(self), self)
        def get_device(self, ieee=None, nwk=None):
            for dev in self.devices:
                if dev.ieee == ieee or dev.nwk == nwk:
                    return dev
            raise KeyError(nwk)

        def packet_received(self, packet):
            pass

    class FakeApp(Upstream):
        def __init__(self, transport):
            self.log = Log()
            self.pluginconf = types.SimpleNamespace(pluginConf={})
            self.captureRxFrame = None
            self.callBackFunction = lambda frame: None
            self.callBackGetDevice = None
            self.devices = [
                types.SimpleNamespace(ieee=METER, nwk=t.NWK(0xEDD6), rssi=-60, lqi=109),
                types.SimpleNamespace(ieee=OTHER, nwk=t.NWK(0x1A2B), rssi=-60, lqi=109),
            ]
            if transport is not None:
                self.zigpy_running_ref = transport

    def packet(nwk=0xEDD6, ieee=None, zdo=False):
        src = t.AddrModeAddress(addr_mode=t.AddrMode.NWK, address=t.NWK(nwk))
        if ieee is not None:
            src = t.AddrModeAddress(addr_mode=t.AddrMode.IEEE, address=ieee)
        ep = 0 if zdo else 1
        return t.ZigbeePacket(
            src=src, src_ep=ep,
            dst=t.AddrModeAddress(addr_mode=t.AddrMode.NWK, address=t.NWK(0x0000)), dst_ep=ep,
            profile_id=0x0000 if zdo else 0x0104,
            cluster_id=0x0013 if zdo else 0xEF00,
            data=t.SerializableBytes(bytes.fromhex("0919255000")),
            lqi=109, rssi=-60,
        )

    transport = types.SimpleNamespace(
        zigpy_loop=None, log=Log(), statistics=MagicMock(),
        _concurrent_requests_semaphores_list={}, _currently_waiting_requests_list={},
        _currently_not_reachable=[str(METER), str(OTHER)],
        _not_reachable_dropped={str(METER): 3789},
    )
    app = FakeApp(None if scenario["case"] == "no_transport" else transport)
    sent = []

    def receive():
        case = scenario["case"]
        if case == "ieee_source":
            AG.packet_received(app, packet(ieee=METER))
        elif case == "zdo":
            AG.packet_received(app, packet(zdo=True))
        elif case == "unknown":
            AG.packet_received(app, packet(nwk=0x7777))
        elif case != "silent":
            AG.packet_received(app, packet())

    async def exchange():
        # The two answers to one 0x25 request, the first one holding the only slot of the device
        async def send(self, function, *args, **kwargs):
            sent.append(function)
            running.set()
            await release.wait()
            return 0x00

        def request(function, no_ack):
            return asyncio.ensure_future(zigpySend.transport_request(
                transport, function, app.devices[0], 0x0104, 0xEF00, 1, 1, 1, b"", ack_is_disable=no_ack))

        running, release = asyncio.Event(), asyncio.Event()
        zigpySend._send_request = send
        zigpySend.check_transport_readiness = lambda self: True
        first = request("default_response", True)
        await running.wait()  # before Python 3.12 the slot is taken one loop turn later
        second = request("gateway_status", False)
        while not transport._currently_waiting_requests_list[str(METER)]:
            await asyncio.sleep(0)
        release.set()
        await asyncio.gather(first, second)

    receive()
    not_reachable = list(transport._currently_not_reachable)
    asyncio.run(exchange())

    print(json.dumps({
        "meter": str(METER) in not_reachable,
        "other": str(OTHER) in not_reachable,
        "sent": sent,
        "dropped": transport._not_reachable_dropped.get(str(METER)),
        "log": [m for level, m in logs if level == "Log"],
    }))
    """
)


def run(case):
    result = subprocess.run(  # nosec B603
        [sys.executable, "-c", SNIPPET, json.dumps({"case": case})],
        cwd=REPO_ROOT, capture_output=True, text=True, timeout=60,
    )
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout.strip().splitlines()[-1])


@pytest.mark.parametrize("case", ["zcl", "ieee_source", "zdo"])
def test_frame_of_a_not_reachable_device_clears_its_mark(case):
    outcome = run(case)
    assert outcome["meter"] is False
    assert outcome["sent"] == ["default_response", "gateway_status"]


def test_a_frame_is_not_logged_as_an_acknowledgement():
    # The device is heard, which does not tell that it receives: the count stays for the next ACK
    outcome = run("zcl")
    assert outcome["log"] == []
    assert outcome["dropped"] == 3789


def test_other_devices_keep_their_mark():
    assert run("zcl")["other"] is True


def test_silent_device_keeps_its_mark_and_its_queue_is_dropped():
    outcome = run("silent")
    assert outcome["meter"] is True
    assert outcome["sent"] == ["default_response"]


@pytest.mark.parametrize("case", ["unknown", "no_transport"])
def test_frame_that_matches_no_marked_device_changes_nothing(case):
    outcome = run(case)
    assert (outcome["meter"], outcome["other"]) == (True, True)

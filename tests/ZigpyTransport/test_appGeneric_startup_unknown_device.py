#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Frames received between start_network() and the pre-load of the plugin's devices.

Z-Stack sends its source routes (ZDO.SrcRtgInd) as soon as the network is up. At that time
zigpy's table has neither the plugin's devices nor, for the first ones, the coordinator. zigpy
then broadcasts an IEEE_addr_req for a device the plugin knows, which fails on the coordinator's
own lookup and, since zigpy 2.4.0, is logged as an Error with a traceback for each frame.

The plugin's App classes run here on the real radio libraries, only the radio is missing.
Importing them pulls in modules tests/conftest.py stubs for the rest of the session, so each
scenario runs in a subprocess, as in test_appGeneric_initialize.py.
"""

import importlib.metadata
import json
import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

RADIOS = {
    "zigpy_znp": ("AppZnp", "App_znp"),
    "bellows": ("AppBellows", "App_bellows"),
    "zigpy_deconz": ("AppDeconz", "App_deconz"),
    "zigpy_blz": ("AppBlz", "App_blz"),
}

HARNESS = textwrap.dedent(
    """
    import asyncio, importlib, json, logging, sys, types
    from unittest.mock import AsyncMock, MagicMock

    domoticz = types.ModuleType("DomoticzEx")
    for _name in ("Unit", "Connection", "Log", "Debug", "Error", "Status"):
        setattr(domoticz, _name, MagicMock(name=_name))
    sys.modules["DomoticzEx"] = domoticz

    import zigpy.device
    import zigpy.types as t
    import zigpy.zdo.types as zdo_t

    sc = json.loads(sys.argv[1])
    App = getattr(importlib.import_module("Classes.ZigpyTransport." + sc["module"]), sc["cls"])

    records = []

    class Handler(logging.Handler):
        def emit(self, record):
            if record.levelno >= logging.WARNING:
                records.append([record.levelname, record.getMessage()])

    logging.getLogger().addHandler(Handler())

    COORDINATOR = t.EUI64.convert("00:12:4b:00:00:00:00:01")
    DEVICE = t.EUI64.convert("00:12:4b:00:00:00:00:02")
    NWK = t.NWK(0xE2CA)

    async def main():
        app = App({"device": {"path": "/dev/null"}})
        app.log = MagicMock()
        app.callBackGetDevice = lambda ieee, nwk: (0xE2CA, 2) if nwk == "e2ca" else None
        app.state.node_info = app.state.node_info.replace(ieee=COORDINATOR, nwk=t.NWK(0x0000))
        app.send_packet = AsyncMock()
        if sc["coordinator"]:
            app.devices[COORDINATOR] = zigpy.device.ZigbeeDevice(app, COORDINATOR, t.NWK(0x0000))
        else:
            # What the radio libraries do: the coordinator is looked up to send
            app.send_packet.side_effect = lambda *a, **k: app._device
        if sc["in_table"]:
            app.devices[DEVICE] = zigpy.device.ZigbeeDevice(app, DEVICE, NWK)
        if sc["preloaded"]:
            app.devices_preloaded = True

        if sc["frame"] == "relays":
            app.handle_relays(NWK, [t.NWK(0x1207)])
        else:
            # zigpy's own packet_received(), where ZDO frames are sent by the plugin
            super(App, app).packet_received(t.ZigbeePacket(
                src=t.AddrModeAddress(addr_mode=t.AddrMode.NWK, address=NWK), src_ep=0,
                dst=t.AddrModeAddress(addr_mode=t.AddrMode.NWK, address=t.NWK(0x0000)), dst_ep=0,
                profile_id=0, cluster_id=zdo_t.ZDOCmd.Mgmt_Lqi_rsp,
                data=t.SerializableBytes(bytes.fromhex("0100000000")),
            ))
        for _ in range(10):
            await asyncio.sleep(0)

        relays = app.devices[DEVICE].relays if sc["in_table"] else None
        print("RESULT=" + json.dumps({
            "broadcasts": app.send_packet.call_count,
            "errors": [m for level, m in records if level == "ERROR"],
            "relay_warnings": [m for _, m in records if "relays" in m or "get_device miss" in m],
            "relays": None if relays is None else [int(r) for r in relays],
        }))

    asyncio.run(main())
    """
)


def _run(radio="zigpy_znp", frame="relays", coordinator=False, in_table=False, preloaded=False):
    # Not find_spec(): tests/conftest.py puts stubs of the radio libraries in sys.modules
    try:
        importlib.metadata.version(radio)
    except importlib.metadata.PackageNotFoundError:
        pytest.skip("requires the real %s package" % radio)
    module, cls = RADIOS[radio]
    scenario = dict(module=module, cls=cls, frame=frame, coordinator=coordinator, in_table=in_table, preloaded=preloaded)
    proc = subprocess.run(  # nosec B603
        [sys.executable, "-c", HARNESS, json.dumps(scenario)],
        cwd=REPO_ROOT, capture_output=True, text=True, timeout=60,
    )
    assert proc.returncode == 0, proc.stderr
    line = next(ln for ln in proc.stdout.splitlines() if ln.startswith("RESULT="))
    return json.loads(line[len("RESULT="):])


@pytest.mark.parametrize("radio", RADIOS)
@pytest.mark.parametrize("coordinator", [False, True])
def test_relays_before_the_preload_are_ignored(radio, coordinator):
    assert _run(radio, coordinator=coordinator) == {
        "broadcasts": 0, "errors": [], "relay_warnings": [], "relays": None}


@pytest.mark.parametrize("radio", RADIOS)
def test_packet_before_the_preload_starts_no_discovery(radio):
    result = _run(radio, frame="packet")
    assert (result["broadcasts"], result["errors"]) == (0, [])


def test_relays_before_the_preload_are_kept_for_a_device_in_the_table():
    """zigpy's persistent database puts the devices in the table before the network starts."""
    assert _run(in_table=True)["relays"] == [0x1207]


@pytest.mark.parametrize("frame", ["relays", "packet"])
def test_unknown_device_after_the_preload_is_still_discovered(frame):
    result = _run(frame=frame, coordinator=True, preloaded=True)
    assert (result["broadcasts"], result["errors"]) == (1, [])


def test_relays_after_the_preload_are_kept():
    assert _run(coordinator=True, in_table=True, preloaded=True)["relays"] == [0x1207]

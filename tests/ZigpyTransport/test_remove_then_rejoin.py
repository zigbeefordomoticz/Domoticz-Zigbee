#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests for a device paired again while its removal is pending (forum t=14872).

zigpy's remove() waits up to 30 s for a sleeping device to answer the Leave, then
drops the device holding this IEEE. When the device was paired again meanwhile, it
was the new one which got dropped.

Runs the plugin's remove_ieee() and handle_join() on a real zigpy application, only
the Leave is held. In a subprocess (see test_remove_ieee.py); a radio whose library
is missing there is skipped.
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

RADIOS = [
    ("zigpy_znp", "AppZnp", "App_znp"),
    ("bellows", "AppBellows", "App_bellows"),
    ("zigpy_deconz", "AppDeconz", "App_deconz"),
    ("zigpy_blz", "AppBlz", "App_blz"),
]

HARNESS = textwrap.dedent(
    """
    import asyncio, importlib, json, sys, time, types
    from unittest.mock import MagicMock

    domoticz = types.ModuleType("DomoticzEx")
    for _name in ("Unit", "Connection", "Log", "Debug", "Error", "Status"):
        setattr(domoticz, _name, MagicMock(name=_name))
    domoticz.Configuration = MagicMock(name="Configuration", return_value={})
    sys.modules["DomoticzEx"] = domoticz

    sc = json.loads(sys.argv[1])
    try:
        importlib.import_module(sc["library"])
    except ImportError:
        print("RESULT=" + json.dumps({"missing": True}))
        sys.exit(0)

    import zigpy.config, zigpy.types as t
    import Modules.tools  # noqa: F401  (import order as in the plugin, avoids a circular import)
    App = getattr(importlib.import_module("Classes.ZigpyTransport." + sc["module"]), sc["class"])

    IEEE = t.EUI64.convert("00:12:4b:00:04:25:ea:71")
    OTHER = t.EUI64.convert("00:12:4b:00:04:25:ea:72")


    async def main():
        app = App({zigpy.config.CONF_DEVICE: {zigpy.config.CONF_DEVICE_PATH: "/dev/null"}})
        app.log = MagicMock()
        app.callBackUpdDevice = app.callBackGetDevice = None
        opened = {"open": time.time(), "expired": time.time() - 300, "closed": None}[sc["permit"]]
        app.permit_to_join_timer = {"Timer": opened, "Duration": 254 if opened else None}

        answer = asyncio.Event()
        cancelled = []

        async def leave(**kwargs):
            try:
                await answer.wait()
            except asyncio.CancelledError:
                cancelled.append(True)
                raise

        old = app.add_device(IEEE, t.NWK(0x1234))
        other = app.add_device(OTHER, t.NWK(0x2222))
        for dev in (old, other):
            dev.zdo.leave = leave
            dev.schedule_initialize = MagicMock()
        old_removed = MagicMock()
        old._on_remove_callbacks.append(old_removed)

        for ieee in ([IEEE, OTHER] if sc["remove_other"] else [IEEE]):
            await app.remove_ieee(ieee)
        await asyncio.sleep(0)

        # Nothing sent by the new device's interview
        type(old).schedule_initialize = MagicMock()
        if sc["join"]:
            app.handle_join(t.NWK(sc["nwk"]), IEEE, None, handle_rejoin=sc["join"] == "announce")
            await asyncio.sleep(0)
            if hasattr(app, "device_stores") and IEEE in app.devices:
                store = app.device_stores.get(IEEE)
                store_closed = store is not None and store.closed
            else:
                store_closed = False
        else:
            store_closed = None
        answer.set()
        for _ in range(5):
            await asyncio.sleep(0)

        dev = app.devices.get(IEEE)
        print("RESULT=" + json.dumps({
            "in_table": dev is not None,
            "new_device": dev is not None and dev is not old,
            "nwk": None if dev is None else int(dev.nwk),
            "leave_cancelled": len(cancelled),
            "old_torn_down": old_removed.call_count,
            "store_closed": store_closed,
            "other_in_table": OTHER in app.devices,
            "status": sum(call.args[1] == "Status" for call in app.log.logging.call_args_list),
        }))


    asyncio.run(main())
    """
)


def _run(radio, permit="open", join="announce", nwk=0x5678, remove_other=False):
    library, module, class_name = radio
    scenario = {
        "library": library, "module": module, "class": class_name,
        "permit": permit, "join": join, "nwk": nwk, "remove_other": remove_other,
    }
    proc = subprocess.run(  # nosec B603
        [sys.executable, "-c", HARNESS, json.dumps(scenario)],
        cwd=REPO_ROOT, capture_output=True, text=True, timeout=60,
    )
    assert proc.returncode == 0, proc.stderr
    line = next(ln for ln in proc.stdout.splitlines() if ln.startswith("RESULT="))
    result = json.loads(line[len("RESULT="):])
    if result.get("missing"):
        pytest.skip("requires %s" % library)
    return result


@pytest.mark.parametrize("radio", RADIOS, ids=[r[1] for r in RADIOS])
class TestRemoveThenRejoin:

    @pytest.mark.parametrize("nwk", [0x5678, 0x1234], ids=["new_nwk", "same_nwk"])
    def test_device_paired_again_is_kept(self, radio, nwk):
        result = _run(radio, nwk=nwk)
        assert result["in_table"] and result["new_device"]
        assert result["nwk"] == nwk
        assert result["leave_cancelled"] == 1
        assert result["old_torn_down"] == 1
        assert result["store_closed"] is False
        assert result["status"] == 1

    @pytest.mark.parametrize("permit", ["closed", "expired"])
    def test_device_waking_up_is_still_removed(self, radio, permit):
        result = _run(radio, permit=permit)
        assert not result["in_table"]
        assert result["leave_cancelled"] == 0

    def test_address_response_is_not_a_join(self, radio):
        result = _run(radio, join="address_response")
        assert not result["in_table"]
        assert result["leave_cancelled"] == 0

    def test_removal_without_join_is_unchanged(self, radio):
        result = _run(radio, join=None)
        assert not result["in_table"]
        assert result["leave_cancelled"] == 0

    def test_removal_of_another_device_goes_on(self, radio):
        result = _run(radio, remove_other=True)
        assert result["in_table"]
        assert not result["other_in_table"]
        assert result["leave_cancelled"] == 1

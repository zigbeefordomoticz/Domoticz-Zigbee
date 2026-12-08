#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Coordinator port missing at startup (issue #2327).

Each start attempt used to log three Errors with a traceback:
"Couldn't start application" (App*.startup), "AppGeneric backup failed"
(AppGeneric.shutdown backing up a radio that never connected) and
"Error at startup" (radioStart._radio_startup). Now:

  - radioErrors.is_missing_port tells a missing port from other failures
  - App*.startup stays silent for a missing port, and marks the radio as
    never connected
  - AppGeneric.shutdown makes no backup when the radio never connected
  - _radio_startup logs one Error per attempt, naming the port, no traceback

App*.startup and AppGeneric.shutdown import the radio libraries and
Classes.ZigpyTransport.Transport, which tests/conftest.py stubs for the rest
of the session: those scenarios run in a subprocess, as in
test_appGeneric_initialize.py.
"""

import asyncio
import errno
import importlib.util
import json
import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from Classes.ZigpyTransport.radioErrors import is_missing_port

REPO_ROOT = Path(__file__).resolve().parents[2]
HAS_ZIGPY = importlib.util.find_spec("zigpy") is not None


def run(coro):
    loop = asyncio.new_event_loop()
    try:
        return loop.run_until_complete(coro)
    finally:
        loop.close()


# ---------------------------------------------------------------------------
# is_missing_port
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("exc", [
    FileNotFoundError(errno.ENOENT, "No such file or directory", "/dev/ttyUSB0"),
    OSError(errno.ENXIO, "Device not configured"),
    OSError(errno.ENODEV, "No such device"),
])
def test_missing_port(exc):
    assert is_missing_port(exc)


@pytest.mark.parametrize("exc", [
    PermissionError("The serial port is locked by another application"),
    PermissionError(errno.EACCES, "Permission denied"),
    OSError(errno.EIO, "Input/output error"),
    ConnectionRefusedError(errno.ECONNREFUSED, "Connection refused"),
    TimeoutError(),
    RuntimeError("Failed to form network"),
    OSError("no errno"),
])
def test_not_a_missing_port(exc):
    assert not is_missing_port(exc)


# ---------------------------------------------------------------------------
# radioStart._radio_startup: one Error per attempt
# ---------------------------------------------------------------------------

def _transport(startup_error):
    t = MagicMock()
    t.log = MagicMock()
    t.log.logging = MagicMock()
    t._serialPort = "/dev/ttyUSB0"
    t.app = MagicMock()
    t.app.startup = AsyncMock(side_effect=startup_error)
    return t


def _errors(t):
    return [c for c in t.log.logging.call_args_list if c.args[1] == "Error"]


def _radio_startup(t):
    from Classes.ZigpyTransport import radioStart
    with patch.object(radioStart.asyncio, "sleep", new=AsyncMock()):
        run(radioStart._radio_startup(t, MagicMock(), MagicMock(), False, False, "znp"))
    return radioStart


def test_missing_port_one_error_per_attempt_naming_the_port():
    t = _transport(FileNotFoundError(errno.ENOENT, "No such file or directory", "/dev/ttyUSB0"))
    radioStart = _radio_startup(t)

    attempts = radioStart.MAX_STARTUP_RETRIES
    assert t.app.startup.await_count == attempts
    errors = _errors(t)
    port_errors = [c for c in errors
                   if len(c.args) > 4 and c.args[4].get("Error code") == "ZIGPY-START-01"]
    assert len(port_errors) == attempts
    for n, c in enumerate(port_errors, start=1):
        message, context = c.args[2], c.args[4]
        assert "/dev/ttyUSB0" in message
        assert "No such file or directory" in message
        assert "Traceback" not in message
        assert f"attempt {n}/{attempts}" in message
        assert context == {"Error code": "ZIGPY-START-01", "Port": "/dev/ttyUSB0",
                           "Radio": "znp", "Errno": errno.ENOENT, "Attempt": n}
    # Besides them, only the final "giving up" Error
    others = [c.args[2] for c in errors if c not in port_errors]
    assert others == ["All startup attempts failed, giving up"]


def test_other_startup_error_keeps_the_traceback():
    t = _transport(RuntimeError("Failed to form network"))
    _radio_startup(t)

    messages = [c.args[2] for c in _errors(t)]
    startup = [m for m in messages if m.startswith("Error at startup RuntimeError")]
    assert len(startup) == 3
    assert all("Traceback" in m for m in startup)
    assert not any("Coordinator port" in m for m in messages)


# ---------------------------------------------------------------------------
# App*.startup and AppGeneric.shutdown (subprocess)
# ---------------------------------------------------------------------------

HARNESS = textwrap.dedent(
    """
    import asyncio, errno, importlib, json, sys, types
    from unittest.mock import AsyncMock, MagicMock, patch

    domoticz = types.ModuleType("DomoticzEx")
    for _name in ("Unit", "Connection", "Log", "Debug", "Error", "Status"):
        setattr(domoticz, _name, MagicMock(name=_name))
    sys.modules["DomoticzEx"] = domoticz

    sc = json.loads(sys.argv[1])
    result = {}

    def make_error(kind):
        if kind == "enoent":
            return FileNotFoundError(errno.ENOENT, "No such file or directory", "/dev/ttyUSB0")
        return RuntimeError("Failed to form network")

    if sc["mode"] == "startup":
        module_name, class_name = sc["radio"]
        module = importlib.import_module("Classes.ZigpyTransport." + module_name)
        cls = getattr(module, class_name)
        app = cls.__new__(cls)
        seen = {}

        if sc["fail_at"] == "connect":
            app.connect = AsyncMock(side_effect=make_error(sc["error"]))
            app.initialize = AsyncMock()
        else:
            app.connect = AsyncMock()
            app.initialize = AsyncMock(side_effect=make_error(sc["error"]))

        async def shutdown(*, db=True):
            seen["radio_connected_at_shutdown"] = app.radio_connected
        app.shutdown = shutdown

        with patch.object(module.LOGGER, "error") as error, \\
                patch.object(module.asyncio, "sleep", new=AsyncMock()):
            try:
                asyncio.run(app.startup(MagicMock(), 1, MagicMock(), False, MagicMock(), log=MagicMock()))
                result["raised"] = None
            except Exception as e:
                result["raised"] = type(e).__name__
        result.update(seen)
        result["logger_errors"] = [str(c.args[0]) for c in error.call_args_list]

    elif sc["mode"] == "shutdown":
        import zigpy.config as zc
        import Classes.ZigpyTransport.AppGeneric as AG

        class Base:
            async def shutdown(self, *, db=True):
                calls.append("zigpy_shutdown")

        class FakeApp(Base):
            pass

        calls = []
        app = FakeApp()
        app.shutting_down = False
        app.current_error = sc.get("current_error")
        app.config = {zc.CONF_NWK_BACKUP_ENABLED: True}
        app.backups = types.SimpleNamespace(create_backup=AsyncMock(return_value=None))
        if "radio_connected" in sc:
            app.radio_connected = sc["radio_connected"]

        with patch.object(AG.asyncio, "sleep", new=AsyncMock()):
            asyncio.run(AG.shutdown(app))
        result["create_backup"] = app.backups.create_backup.await_count
        result["calls"] = calls

    print("RESULT=" + json.dumps(result))
    """
)


def _run(**scenario):
    proc = subprocess.run(  # nosec B603
        [sys.executable, "-c", HARNESS, json.dumps(scenario)],
        cwd=REPO_ROOT, capture_output=True, text=True, timeout=60,
    )
    assert proc.returncode == 0, proc.stderr
    line = next(ln for ln in proc.stdout.splitlines() if ln.startswith("RESULT="))
    return json.loads(line[len("RESULT="):])


RADIOS = [
    (("AppZnp", "App_znp"), "zigpy_znp"),
    (("AppBellows", "App_bellows"), "bellows"),
    (("AppDeconz", "App_deconz"), "zigpy_deconz"),
    (("AppBlz", "App_blz"), "zigpy_blz"),
]


def _radio_params_gen():
    for radio, package in RADIOS:
        yield pytest.param(radio, id=radio[0], marks=pytest.mark.skipif(
            not HAS_ZIGPY or importlib.util.find_spec(package) is None,
            reason=f"requires zigpy and {package}"))


RADIO_PARAMS = list(_radio_params_gen())


@pytest.mark.parametrize("radio", RADIO_PARAMS)
def test_startup_missing_port_is_silent_and_not_connected(radio):
    result = _run(mode="startup", radio=radio, fail_at="connect", error="enoent")
    assert result["raised"] == "FileNotFoundError"
    assert result["radio_connected_at_shutdown"] is False
    assert result["logger_errors"] == []


@pytest.mark.parametrize("radio", RADIO_PARAMS)
def test_startup_other_error_still_logged(radio):
    result = _run(mode="startup", radio=radio, fail_at="initialize", error="runtime")
    assert result["raised"] == "RuntimeError"
    assert result["radio_connected_at_shutdown"] is True
    assert result["logger_errors"] == ["Couldn't start application"]


shutdown_needs_zigpy = pytest.mark.skipif(not HAS_ZIGPY, reason="requires the real zigpy package")


@shutdown_needs_zigpy
def test_shutdown_no_backup_when_radio_never_connected():
    result = _run(mode="shutdown", radio_connected=False)
    assert result["create_backup"] == 0
    assert result["calls"] == ["zigpy_shutdown"]


@shutdown_needs_zigpy
def test_shutdown_backup_when_radio_connected():
    result = _run(mode="shutdown", radio_connected=True)
    assert result["create_backup"] == 1


@shutdown_needs_zigpy
def test_shutdown_backup_when_flag_absent():
    """An application that never went through App*.startup keeps the old behaviour."""
    result = _run(mode="shutdown")
    assert result["create_backup"] == 1


@shutdown_needs_zigpy
def test_shutdown_connection_lost_still_skips_backup():
    result = _run(mode="shutdown", radio_connected=True, current_error="connection lost")
    assert result["create_backup"] == 0

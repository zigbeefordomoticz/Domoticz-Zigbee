#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for GET /rest-z4d/1/plugin-log (rest_logPlugin).

When the plugin log file was removed while the plugin runs, the handler raised
FileNotFoundError from os.path.getsize(), and the dispatcher logged an Error with
its traceback each time the WebUI Tools screen asked for the log. It now answers
an empty body, as when plugin logging is disabled: no URL, so the WebUI shows no
download link.

Classes.WebServer.rest_logging imports the real Modules.* package, which
conflicts with the stubs tests/conftest.py installs for the session, so the
call runs in a subprocess.
"""

import json
import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]

SNIPPET = textwrap.dedent(
    """
    import json, sys, types
    from unittest.mock import MagicMock
    for name in ("Domoticz", "DomoticzEx"):
        mod = types.ModuleType(name)
        mod.Log = mod.Debug = mod.Error = mod.Status = MagicMock()
        sys.modules[name] = mod

    from Classes.WebServer.rest_logging import rest_logPlugin

    class PluginConf:
        pluginConf = {"pluginLogs": sys.argv[1], "enablePluginLogging": True}

    class Plugin:
        pluginconf = PluginConf()
        hardwareID = 2
        logged = []
        def logging(self, level, message):
            self.logged.append([level, message])

    plugin = Plugin()
    response = rest_logPlugin(plugin, "GET", None, [])
    data = response["Data"]
    print(json.dumps({
        "status": response["Status"],
        "data": json.loads(data) if isinstance(data, str) else data,
        "logged": plugin.logged,
    }))
    """
)


def _call(log_dir):
    proc = subprocess.run(  # nosec B603
        [sys.executable, "-c", SNIPPET, str(log_dir)],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, f"stdout:\n{proc.stdout}\nstderr:\n{proc.stderr}"
    return json.loads(proc.stdout)


def test_existing_log_is_described(tmp_path):
    (tmp_path / "PluginZigbee_02.log").write_bytes(b"0123456789")
    result = _call(tmp_path)
    assert result["status"] == "200 OK"
    assert result["data"] == {
        "Filename": "/PluginZigbee_02.log",
        "Size": 10,
        "URL": f"/download{tmp_path}/PluginZigbee_02.log",
    }


def test_removed_log_answers_without_url(tmp_path):
    result = _call(tmp_path)
    assert result["status"] == "200 OK"
    assert "URL" not in result["data"]
    assert [level for level, _ in result["logged"]] == ["Log"]
    assert "PluginZigbee_02.log" in result["logged"][0][1]

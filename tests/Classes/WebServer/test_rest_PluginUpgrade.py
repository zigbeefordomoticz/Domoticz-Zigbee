#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for Classes.WebServer.rest_PluginUpgrade.

Covers two regressions:
- certified_devices_update() / rest_plugin_upgrade() used to log/return only
  process.stdout, silently dropping process.stderr (where pip normally
  writes its failure reason).
- certified_devices_update() used to pick the pip upgrade command with
  ``distro.version() >= '12'``, a *string* comparison. Lexicographically
  '9' >= '12' is True, so Debian 9 wrongly took the Debian-12+
  --break-system-packages branch.
"""

import subprocess
import sys
import types
from unittest.mock import MagicMock

import pytest


def _ensure_attr(module_name, **attrs):
    """Add attributes to a stub (or create one) without replacing existing modules."""
    mod = sys.modules.get(module_name)
    if mod is None:
        mod = types.ModuleType(module_name)
        sys.modules[module_name] = mod
    for k, v in attrs.items():
        setattr(mod, k, v)
    return mod


@pytest.fixture
def rpu():
    """Import Classes.WebServer.rest_PluginUpgrade fresh, with heavy deps stubbed."""
    _ensure_attr("Modules.database", import_local_device_conf=MagicMock(name="import_local_device_conf"))
    _ensure_attr("Modules.matomo_request", matomo_plugin_update=MagicMock(name="matomo_plugin_update"))

    sys.modules.pop("Classes.WebServer.rest_PluginUpgrade", None)
    import Classes.WebServer.rest_PluginUpgrade as m
    return m


@pytest.fixture
def plugin():
    p = MagicMock()
    p.logging = MagicMock()
    p.pluginParameters = {"HomeFolder": "/tmp/plugin"}
    p.pluginconf = MagicMock()
    p.pluginconf.pluginConf = {
        "internetAccess": True,
        "MatomoOptIn": False,
        "enableCache": False,
        "enableKeepalive": False,
    }
    return p


def _fake_process(stdout="", stderr="", returncode=0):
    proc = MagicMock()
    proc.stdout = stdout
    proc.stderr = stderr
    proc.returncode = returncode
    return proc


# ---------------------------------------------------------------------------
# certified_devices_update()
# ---------------------------------------------------------------------------

class TestCertifiedDevicesUpdateNoInternet:
    def test_internet_disabled_skips_subprocess(self, rpu, plugin, monkeypatch):
        plugin.pluginconf.pluginConf["internetAccess"] = False
        run_mock = MagicMock()
        monkeypatch.setattr(rpu.subprocess, "run", run_mock)

        result = rpu.certified_devices_update(plugin)

        run_mock.assert_not_called()
        assert result["ReturnCode"] == -1


class TestCertifiedDevicesUpdateStderrCapture:
    def test_failure_stderr_is_included_in_result(self, rpu, plugin, monkeypatch):
        proc = _fake_process(stdout="", stderr="ERROR: externally-managed-environment", returncode=1)
        monkeypatch.setattr(rpu.subprocess, "run", MagicMock(return_value=proc))
        monkeypatch.setattr(rpu.distro, "id", lambda: "debian")
        monkeypatch.setattr(rpu.distro, "version", lambda: "12")

        result = rpu.certified_devices_update(plugin)

        assert "externally-managed-environment" in result["result"]
        assert result["ReturnCode"] == 1

    def test_failure_stderr_is_logged_at_error_level(self, rpu, plugin, monkeypatch):
        proc = _fake_process(stdout="", stderr="ERROR: network unreachable", returncode=1)
        monkeypatch.setattr(rpu.subprocess, "run", MagicMock(return_value=proc))
        monkeypatch.setattr(rpu.distro, "id", lambda: "debian")
        monkeypatch.setattr(rpu.distro, "version", lambda: "12")

        rpu.certified_devices_update(plugin)

        logged_messages = [c.args[1] for c in plugin.logging.call_args_list]
        assert any("network unreachable" in m for m in logged_messages)
        error_calls = [c for c in plugin.logging.call_args_list if c.args[0] == "Error"]
        assert any("network unreachable" in c.args[1] for c in error_calls)

    def test_success_logs_at_log_level(self, rpu, plugin, monkeypatch):
        proc = _fake_process(stdout="Successfully installed z4d-certified-devices", stderr="", returncode=0)
        monkeypatch.setattr(rpu.subprocess, "run", MagicMock(return_value=proc))
        monkeypatch.setattr(rpu.distro, "id", lambda: "debian")
        monkeypatch.setattr(rpu.distro, "version", lambda: "12")

        result = rpu.certified_devices_update(plugin)

        assert result["ReturnCode"] == 0
        error_calls = [c for c in plugin.logging.call_args_list if c.args[0] == "Error"]
        assert not error_calls


class TestCertifiedDevicesUpdateDistroVersion:
    """distro.version() must be compared numerically, not lexicographically."""

    @pytest.mark.parametrize(
        "distro_id, distro_version, expect_break_system_packages",
        [
            ("debian", "9", False),     # regression: '9' >= '12' is True as strings
            ("debian", "9.13", False),
            ("debian", "10", False),
            ("debian", "11", False),
            ("debian", "12", True),
            ("debian", "12.5", True),
            ("debian", "13", True),
            ("raspbian", "12", True),
            ("raspbian", "11", False),
            ("fedora", "40", False),    # not debian/raspbian: never break-system-packages
            ("debian", "", False),      # unparsable version: safe fallback
            ("debian", "unknown", False),
        ],
    )
    def test_upgrade_cmd_selection(
        self, rpu, plugin, monkeypatch, distro_id, distro_version, expect_break_system_packages
    ):
        proc = _fake_process(stdout="ok", stderr="", returncode=0)
        run_mock = MagicMock(return_value=proc)
        monkeypatch.setattr(rpu.subprocess, "run", run_mock)
        monkeypatch.setattr(rpu.distro, "id", lambda: distro_id)
        monkeypatch.setattr(rpu.distro, "version", lambda: distro_version)

        rpu.certified_devices_update(plugin)

        used_cmd = run_mock.call_args.args[0]
        assert ("--break-system-packages" in used_cmd) is expect_break_system_packages


# ---------------------------------------------------------------------------
# rest_plugin_upgrade()
# ---------------------------------------------------------------------------

class TestRestPluginUpgradeStderrCapture:
    def test_failure_stderr_is_included_in_response_and_log(self, rpu, plugin, monkeypatch):
        proc = _fake_process(stdout="", stderr="permission denied", returncode=1)
        monkeypatch.setattr(rpu.subprocess, "run", MagicMock(return_value=proc))

        response = rpu.rest_plugin_upgrade(plugin, "GET", {}, {})

        assert "permission denied" in response["Data"]
        logged = [c.args[1] for c in plugin.logging.call_args_list if c.args[0] == "Log"]
        assert "permission denied" in logged
        error_calls = _error_calls(plugin)
        assert len(error_calls) == 1
        assert "permission denied" in error_calls[0].args[2]
        assert error_calls[0].args[4]["Output"] == ["permission denied"]

    def test_script_is_asked_to_fail_when_git_pull_fails(self, rpu, plugin, monkeypatch):
        # Without it the script ends with 0, and the WebUI shows a successful upgrade
        monkeypatch.setenv("SOME_VARIABLE", "kept")
        run_mock = MagicMock(return_value=_fake_process(stdout="ok"))
        monkeypatch.setattr(rpu.subprocess, "run", run_mock)

        rpu.rest_plugin_upgrade(plugin, "GET", {}, {})

        env = run_mock.call_args.kwargs["env"]
        assert env["Z4D_UPGRADE_FAIL_ON_GIT_PULL"] == "1"
        assert env["SOME_VARIABLE"] == "kept"

    def test_non_get_verb_short_circuits(self, rpu, plugin, monkeypatch):
        run_mock = MagicMock()
        monkeypatch.setattr(rpu.subprocess, "run", run_mock)

        rpu.rest_plugin_upgrade(plugin, "POST", {}, {})

        run_mock.assert_not_called()


def _error_calls(plugin):
    """The Error entries the upgrade wrote to the error history (self.log.logging)."""
    return [c for c in plugin.log.logging.call_args_list if c.args[1] == "Error"]


# Output of a WebUI upgrade whose git pull failed (field log, 2026-12-09), cut short
GIT_PULL_FAILED_OUTPUT = "\n".join(
    ["Requirement already satisfied: package%d in /opt/venv/lib/python3.13/site-packages" % i for i in range(40)]
    + [
        'Current version  : {"branch": "stable9", "version": "9.1.011"}',
        "Latest git commit: 708ade5544bc29a00588756565ac1a35ede5a8c9 Merge pull request #2379",
        "",
        "ERROR: the plugin code was NOT updated, 'git pull' failed:",
        "Host key verification failed.",
        "fatal: Could not read from remote repository.",
        "",
        "Please make sure you have the correct access rights",
        "and the repository exists.",
        "The Python modules are those of the version already installed.",
        "See https://zigbeefordomoticz.github.io/wiki/en-eng/Plugin_Update.html#in-case-of-error",
        "[main] Upgrade script exited with code 10",
        "",
    ]
)


class TestRestPluginUpgradeErrorHistory:
    """A failed upgrade is one Error, not one per output line (it flushed the error history)."""

    def test_failed_upgrade_logs_a_single_error(self, rpu, plugin, monkeypatch):
        proc = _fake_process(stdout=GIT_PULL_FAILED_OUTPUT, returncode=10)
        monkeypatch.setattr(rpu.subprocess, "run", MagicMock(return_value=proc))

        rpu.rest_plugin_upgrade(plugin, "GET", {}, {})

        assert not [c for c in plugin.logging.call_args_list if c.args[0] == "Error"]
        error_calls = _error_calls(plugin)
        assert len(error_calls) == 1
        module, _, message, nwkid, context = error_calls[0].args
        assert module == "WebServer"
        assert nwkid is None
        assert "exit code 10" in message
        assert "the plugin code was NOT updated" in message
        assert context["Error code"] == "UPG0001"
        assert context["Return code"] == 10
        assert context["Output"][0].startswith("ERROR: the plugin code was NOT updated")
        assert "Host key verification failed." in context["Output"]
        assert not any("Requirement already satisfied" in line for line in context["Output"])
        assert "" not in context["Output"]

    def test_failed_upgrade_output_still_reaches_domoticz_log(self, rpu, plugin, monkeypatch):
        proc = _fake_process(stdout=GIT_PULL_FAILED_OUTPUT, returncode=10)
        monkeypatch.setattr(rpu.subprocess, "run", MagicMock(return_value=proc))

        rpu.rest_plugin_upgrade(plugin, "GET", {}, {})

        logged = [c.args[1] for c in plugin.logging.call_args_list if c.args[0] == "Log"]
        for line in GIT_PULL_FAILED_OUTPUT.split("\n"):
            assert line in logged

    def test_successful_upgrade_logs_no_error(self, rpu, plugin, monkeypatch):
        proc = _fake_process(stdout="Already up to date.\n[main] Upgrade script exited with code 0", returncode=0)
        monkeypatch.setattr(rpu.subprocess, "run", MagicMock(return_value=proc))

        rpu.rest_plugin_upgrade(plugin, "GET", {}, {})

        assert not _error_calls(plugin)
        assert not [c for c in plugin.logging.call_args_list if c.args[0] == "Error"]

    @pytest.mark.parametrize("succeeded, returncode", [(True, 0), (False, 10)])
    def test_matomo_gets_the_outcome(self, rpu, plugin, monkeypatch, succeeded, returncode):
        plugin.pluginconf.pluginConf["MatomoOptIn"] = True
        monkeypatch.setattr(rpu.subprocess, "run", MagicMock(return_value=_fake_process(stdout="x", returncode=returncode)))
        matomo = MagicMock()
        monkeypatch.setattr(rpu, "matomo_plugin_update", matomo)

        rpu.rest_plugin_upgrade(plugin, "GET", {}, {})

        matomo.assert_called_once_with(plugin, succeeded)

    def test_no_error_history_without_logger(self, rpu, plugin, monkeypatch):
        plugin.log = None
        monkeypatch.setattr(rpu.subprocess, "run", MagicMock(return_value=_fake_process(stdout="boom", returncode=1)))

        response = rpu.rest_plugin_upgrade(plugin, "GET", {}, {})

        assert "boom" in response["Data"]


class TestUpgradeFailureExcerpt:
    def test_from_the_git_pull_report_to_the_end(self, rpu):
        excerpt = rpu.upgrade_failure_excerpt(GIT_PULL_FAILED_OUTPUT)
        assert excerpt[0] == "ERROR: the plugin code was NOT updated, 'git pull' failed:"
        assert excerpt[-1] == "[main] Upgrade script exited with code 10"
        assert len(excerpt) == 8

    def test_without_the_report_keeps_the_last_lines(self, rpu):
        output = "\n".join("line %d" % i for i in range(100)) + "\n\n"
        excerpt = rpu.upgrade_failure_excerpt(output)
        assert excerpt == ["line %d" % i for i in range(100 - rpu.UPGRADE_ERROR_TAIL_LINES, 100)]

    def test_empty_output(self, rpu):
        assert rpu.upgrade_failure_excerpt("") == []

    def test_externally_managed_report_is_the_excerpt(self, rpu):
        report = [
            "ERROR: the Python modules were NOT updated, Domoticz runs without a Python virtual environment",
            "Create a virtual environment",
            "[main] Upgrade script exited with code 11",
        ]
        output = "\n".join(["line %d" % i for i in range(100)] + report)
        assert rpu.upgrade_failure_excerpt(output) == report

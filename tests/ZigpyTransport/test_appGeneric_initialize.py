#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit tests for AppGeneric.initialize() and _retrieve_previous_backup().

AppGeneric's functions are monkey-patched onto each radio's
ControllerApplication at runtime; here they are driven against a fake app
whose base class provides form_network(), so that both
`super(type(self), self).form_network()` and `self.form_network()` resolve
to the same recorded call — exactly as with the real radio libraries, none
of which override form_network().

Importing AppGeneric pulls in Classes.ZigpyTransport.Transport and
Classes.ZigateTransport.sqnMgmt, which tests/conftest.py stubs for the rest
of the session. Each scenario therefore runs in a subprocess, fully isolated
from the pytest session. The real zigpy package is required (NetworkBackup
comparisons); the module is skipped when it is not installed.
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

# PAN IDs used to tell apart which backup was picked up / restored
PLUGIN_BACKUP_PAN = 0x1111
DB_BACKUP_PAN = 0x2222

HARNESS = textwrap.dedent(
    """
    import asyncio, json, sys, types
    from unittest.mock import MagicMock

    domoticz = types.ModuleType("DomoticzEx")
    for _name in ("Unit", "Connection", "Log", "Debug", "Error", "Status"):
        setattr(domoticz, _name, MagicMock(name=_name))
    sys.modules["DomoticzEx"] = domoticz

    import zigpy.config as zc
    import zigpy.exceptions
    import zigpy.state
    import zigpy.types as t
    from datetime import datetime, timedelta, timezone
    from zigpy.backups import NetworkBackup

    import Classes.ZigpyTransport.AppGeneric as AG

    sc = json.loads(sys.argv[1])

    NOW = datetime(2026, 10, 23, 12, 0, 0, tzinfo=timezone.utc)

    def backup_with_pan(pan, age_hours=0, tx_counter=0, naive=False, now=None):
        b = NetworkBackup()
        backup_time = (now or datetime.now(timezone.utc)) - timedelta(hours=age_hours)
        network_info = b.network_info.replace(
            pan_id=t.PanId(pan),
            network_key=b.network_info.network_key.replace(tx_counter=tx_counter),
        )
        return b.replace(
            network_info=network_info,
            backup_time=backup_time.replace(tzinfo=None) if naive else backup_time,
        )

    class Log:
        def __init__(self):
            self.records = []
        def logging(self, category, level, message, *args, **kwargs):
            self.records.append([level, str(message)])

    class FakeBackups:
        def __init__(self, app, db_pans, state_pan, restore_fails):
            self.app = app
            self.backups = [backup_with_pan(p) for p in db_pans]
            self.state = backup_with_pan(state_pan)
            self.restore_fails = restore_fails
        def add_backup(self, backup):
            self.backups.append(backup)
        def most_recent_backup(self):
            return self.backups[-1] if self.backups else None
        def from_network_state(self):
            return self.state
        async def restore_backup(self, backup, *, counter_increment=10000):
            self.app.calls.append("restore_backup:%04x" % backup.network_info.pan_id)
            self.app.increments.append(counter_increment)
            if self.restore_fails:
                raise RuntimeError("restore failed")
            self.app.network_formed = True

    class RadioControllerApplication:
        # Stands in for zigpy.application.ControllerApplication, the only
        # class that defines form_network() in every radio library's MRO.
        async def form_network(self):
            self.calls.append("form_network")
            if self.form_fails:
                raise RuntimeError("form failed")
            self.network_formed = True

    class FakeApp(RadioControllerApplication):
        def __init__(self):
            self.calls = []
            self.increments = []
            self.log = Log()
            self.network_formed = sc.get("network_formed", True)
            self.form_fails = sc.get("form_fails", False)
            self.config = {
                zc.CONF_WATCHDOG_ENABLED: False,
                zc.CONF_NWK_VALIDATE_SETTINGS: sc.get("validate", False),
                zc.CONF_TOPO_SCAN_ENABLED: False,
            }
            self.pluginconf = types.SimpleNamespace(pluginConf={
                "autoRestore": sc.get("autoRestore", 1),
                "OverWriteCoordinatorIEEEOnlyOnce": sc.get("overwrite_ieee", 0),
            })
            self.backups = FakeBackups(
                self, sc.get("db_pans", []), sc.get("state_pan", 0), sc.get("restore_fails", False)
            )
            network_info = zigpy.state.NetworkInfo(tx_power=sc["radio_tx_power"]) if "radio_tx_power" in sc else None
            self.state = types.SimpleNamespace(network_info=network_info, node_info=None)
            self.callBackGetAllDevices = None
            if sc.get("green_power"):
                # zigpy with Green Power support (> 2.3.0)
                app = self
                async def gp_startup():
                    app.calls.append("green_power.startup:%d" % len(app.devices))
                self.green_power = types.SimpleNamespace(startup=gp_startup)
                self.devices = {}
                self.callBackGetAllGpDevices = lambda: app.calls.append("get_all_gp_devices") or []
        def add_listener(self, listener):
            self.calls.append("add_listener:%s" % type(listener).__name__)
        async def load_network_info(self, *, load_devices=False):
            self.calls.append("load_network_info")
            if not self.network_formed:
                raise zigpy.exceptions.NetworkNotFormed()
        async def start_network(self):
            self.calls.append("start_network")
        async def _get_effective_tx_power(self):
            return sc.get("effective_tx_power")
        async def _get_effective_maximum_tx_power(self):
            return None
        async def set_tx_power(self, power):
            # As bellows: the power applied, as a float; None from a radio that does not support it
            self.calls.append("set_tx_power:%s" % power)
            if sc.get("tx_power_fails"):
                raise RuntimeError("tx power failed")
            return None if sc.get("tx_power_unsupported") else float(power)
        def _persist_coordinator_model_strings_in_db(self):
            pass

    plugin_pan = sc.get("plugin_pan")
    plugin_age_hours = sc.get("plugin_age_hours", 0)
    AG.do_retrieve_backup = lambda self: (
        backup_with_pan(plugin_pan, plugin_age_hours).as_dict() if plugin_pan is not None else None)

    if sc.get("repair_dbm") is not None:
        FakeApp.TX_POWER_LEFT_AT_0DBM_REPAIR = sc["repair_dbm"]

    if sc.get("green_power") and not sc.get("real_preload"):
        AG._preload_devices_from_plugin_db = lambda self: self.calls.append(
            "preload:%s" % getattr(self, "devices_preloaded", False))

    app = FakeApp()
    if sc.get("real_preload"):
        app.callBackGetAllDevices = lambda: []
    if sc.get("gpd_in_table"):
        # A GPD restored by an earlier initialize() of the same app (startup retry)
        import zigpy.device, zigpy.zgp.types as gp
        gpd = zigpy.device.GreenPowerDevice(app, application_id=gp.ApplicationID.SrcID, src_id=gp.SrcID(0x0155A3B2))
        app.devices[gpd.ieee] = gpd
    result = {"error": None}
    if sc["mode"] == "increment":
        backup = backup_with_pan(0x1111, sc["age_hours"], sc.get("tx_counter", 0), sc.get("naive", False), now=NOW)
        result["increment"] = AG._restore_counter_increment(backup, now=NOW)
    elif sc["mode"] == "retrieve":
        backup = AG._retrieve_previous_backup(app)
        result["backup_pan"] = None if backup is None else int(backup.network_info.pan_id)
        result["overwrite_flag"] = None if backup is None else backup.network_info.stack_specific.get(
            "ezsp", {}).get("i_understand_i_can_update_eui64_only_once_and_i_still_want_to_do_it")
        result["manager_pans"] = [int(b.network_info.pan_id) for b in app.backups.backups]
    else:
        try:
            asyncio.run(AG.initialize(app, auto_form=sc.get("auto_form", True), force_form=sc.get("force_form", False)))
        except Exception as e:
            result["error"] = type(e).__name__
    result["calls"] = app.calls
    result["devices_preloaded"] = getattr(app, "devices_preloaded", False)
    result["network_tx_power"] = app.state.network_info.tx_power if app.state.network_info is not None else None
    result["increments"] = app.increments
    result["logs"] = app.log.records
    print("RESULT=" + json.dumps(result))
    """
)


def _run(**scenario):
    scenario.setdefault("mode", "initialize")
    proc = subprocess.run(  # nosec B603
        [sys.executable, "-c", HARNESS, json.dumps(scenario)],
        cwd=REPO_ROOT, capture_output=True, text=True, timeout=60,
    )
    assert proc.returncode == 0, proc.stderr
    line = next(ln for ln in proc.stdout.splitlines() if ln.startswith("RESULT="))
    return json.loads(line[len("RESULT="):])


def _restores(result):
    return [c for c in result["calls"] if c.startswith("restore_backup")]


def _errors(result):
    return [msg for level, msg in result["logs"] if level == "Error"]


# ─── #1: form OR restore, never both ─────────────────────────────────────────

class TestNetworkNotFormed:

    def test_no_backup_forms_network_exactly_once(self):
        result = _run(network_formed=False)
        assert result["error"] is None
        assert result["calls"].count("form_network") == 1
        assert _restores(result) == []

    def test_backup_is_restored_without_forming_first(self):
        result = _run(network_formed=False, plugin_pan=PLUGIN_BACKUP_PAN, state_pan=PLUGIN_BACKUP_PAN)
        assert result["error"] is None
        assert "form_network" not in result["calls"]
        assert _restores(result) == ["restore_backup:%04x" % PLUGIN_BACKUP_PAN]

    def test_without_auto_form_the_error_propagates(self):
        result = _run(network_formed=False, auto_form=False)
        assert result["error"] == "NetworkNotFormed"
        assert "form_network" not in result["calls"]
        assert "start_network" not in result["calls"]

    def test_formed_network_is_left_untouched(self):
        result = _run(network_formed=True, plugin_pan=PLUGIN_BACKUP_PAN, state_pan=PLUGIN_BACKUP_PAN)
        assert result["error"] is None
        assert "form_network" not in result["calls"]
        assert _restores(result) == []
        assert "start_network" in result["calls"]


# ─── #2: settings validation compares against the retrieved backup ───────────

class TestValidateNetworkSettings:

    def test_compatible_state_starts_the_network(self):
        result = _run(validate=True, plugin_pan=PLUGIN_BACKUP_PAN, state_pan=PLUGIN_BACKUP_PAN)
        assert result["error"] is None
        assert "start_network" in result["calls"]

    def test_incompatible_state_raises_settings_inconsistent(self):
        # Previously compared against the BackupManager and crashed with AttributeError
        result = _run(validate=True, plugin_pan=PLUGIN_BACKUP_PAN, state_pan=0x9999)
        assert result["error"] == "NetworkSettingsInconsistent"
        assert "start_network" not in result["calls"]

    def test_validation_disabled_ignores_incompatible_state(self):
        result = _run(validate=False, plugin_pan=PLUGIN_BACKUP_PAN, state_pan=0x9999)
        assert result["error"] is None
        assert "start_network" in result["calls"]

    def test_no_backup_skips_validation(self):
        result = _run(validate=True, state_pan=0x9999)
        assert result["error"] is None
        assert "start_network" in result["calls"]


# ─── #3: a failed forced form / restore is logged, startup goes on ───────────

class TestForceForm:

    def test_failed_restore_is_logged_and_startup_continues(self):
        result = _run(force_form=True, plugin_pan=PLUGIN_BACKUP_PAN, state_pan=PLUGIN_BACKUP_PAN, restore_fails=True)
        assert result["error"] is None
        assert "start_network" in result["calls"]
        errors = _errors(result)
        assert len(errors) == 1
        assert "restore the most recent network backup" in errors[0]
        assert "restore failed" in errors[0]

    def test_failed_form_is_logged_and_startup_continues(self):
        result = _run(force_form=True, form_fails=True)
        assert result["error"] is None
        assert "start_network" in result["calls"]
        errors = _errors(result)
        assert len(errors) == 1
        assert "form a new network" in errors[0]

    def test_successful_restore_logs_no_error(self):
        result = _run(force_form=True, plugin_pan=PLUGIN_BACKUP_PAN, state_pan=PLUGIN_BACKUP_PAN)
        assert result["error"] is None
        assert _restores(result) == ["restore_backup:%04x" % PLUGIN_BACKUP_PAN]
        assert _errors(result) == []

    def test_successful_form_without_backup(self):
        result = _run(force_form=True)
        assert result["error"] is None
        assert result["calls"].count("form_network") == 1
        assert _errors(result) == []


# ─── #5: backup source — plugin file first, zigpy database as fallback ───────

class TestRetrievePreviousBackup:

    def test_auto_restore_disabled_returns_nothing(self):
        result = _run(mode="retrieve", autoRestore=0, plugin_pan=PLUGIN_BACKUP_PAN, db_pans=[DB_BACKUP_PAN])
        assert result["backup_pan"] is None
        assert result["manager_pans"] == [DB_BACKUP_PAN]

    def test_plugin_backup_file_is_preferred_and_registered(self):
        result = _run(mode="retrieve", plugin_pan=PLUGIN_BACKUP_PAN, db_pans=[DB_BACKUP_PAN])
        assert result["backup_pan"] == PLUGIN_BACKUP_PAN
        assert result["manager_pans"] == [DB_BACKUP_PAN, PLUGIN_BACKUP_PAN]
        assert any("plugin backup (file or Domoticz records)" in msg for _, msg in result["logs"])

    def test_falls_back_to_most_recent_zigpy_db_backup(self):
        result = _run(mode="retrieve", db_pans=[0x3333, DB_BACKUP_PAN])
        assert result["backup_pan"] == DB_BACKUP_PAN
        # Already known to the backup manager: not added a second time
        assert result["manager_pans"] == [0x3333, DB_BACKUP_PAN]
        assert any("zigpy database" in msg for _, msg in result["logs"])

    def test_no_backup_anywhere_returns_nothing(self):
        result = _run(mode="retrieve")
        assert result["backup_pan"] is None
        assert result["manager_pans"] == []

    def test_eui64_overwrite_flag_applies_to_zigpy_db_backup(self):
        result = _run(mode="retrieve", overwrite_ieee=1, db_pans=[DB_BACKUP_PAN])
        assert result["backup_pan"] == DB_BACKUP_PAN
        assert result["overwrite_flag"] is True

    def test_eui64_overwrite_flag_not_set_by_default(self):
        result = _run(mode="retrieve", plugin_pan=PLUGIN_BACKUP_PAN)
        assert result["overwrite_flag"] is None

    def test_empty_radio_is_restored_from_zigpy_db_backup(self):
        result = _run(network_formed=False, db_pans=[DB_BACKUP_PAN], state_pan=DB_BACKUP_PAN, validate=True)
        assert result["error"] is None
        assert "form_network" not in result["calls"]
        assert _restores(result) == ["restore_backup:%04x" % DB_BACKUP_PAN]


# ─── TX power left at 0 dBm by older plugin versions (bellows persists it) ──

def _tx_power_calls(result):
    return [c for c in result["calls"] if c.startswith("set_tx_power")]


class TestRepairTxPowerLeftAt0dBm:

    def test_radio_left_at_0dbm_is_set_to_the_library_default(self):
        result = _run(repair_dbm=8, radio_tx_power=0)
        assert result["error"] is None
        assert _tx_power_calls(result) == ["set_tx_power:8"]
        assert any(level == "Status" and "left by an older plugin version" in msg for level, msg in result["logs"])
        assert result["network_tx_power"] == 8

    def test_radio_at_another_power_is_left_alone(self):
        result = _run(repair_dbm=8, radio_tx_power=8)
        assert _tx_power_calls(result) == []

    def test_radio_that_does_not_opt_in_is_left_alone(self):
        # ZNP, deCONZ, BLZ: their TX power is not persisted by the plugin's earlier forcing
        result = _run(radio_tx_power=0)
        assert _tx_power_calls(result) == []

    def test_unknown_radio_tx_power_is_left_alone(self):
        result = _run(repair_dbm=8)
        assert _tx_power_calls(result) == []

    def test_a_configured_tx_power_wins_and_no_repair_runs(self):
        result = _run(repair_dbm=8, radio_tx_power=0, effective_tx_power=5)
        assert _tx_power_calls(result) == ["set_tx_power:5"]
        assert not any("left by an older plugin version" in msg for _, msg in result["logs"])
        assert result["network_tx_power"] == 5

    def test_a_failed_repair_is_logged_and_startup_continues(self):
        result = _run(repair_dbm=8, radio_tx_power=0, tx_power_fails=True)
        assert result["error"] is None
        assert "start_network" in result["calls"]
        errors = _errors(result)
        assert len(errors) == 1
        assert "stays at 0 dBm" in errors[0]
        assert result["network_tx_power"] == 0

    def test_a_radio_that_reports_no_applied_power_keeps_its_recorded_value(self):
        # zigpy's default _set_tx_power() (deCONZ, BLZ) returns None: nothing to record
        result = _run(radio_tx_power=3, effective_tx_power=5, tx_power_unsupported=True)
        assert _tx_power_calls(result) == ["set_tx_power:5"]
        assert result["network_tx_power"] == 3


# ─── #6: NWK frame counter margin on restore, sized on the backup's age ──────

def _increment(**scenario):
    return _run(mode="increment", **scenario)["increment"]


class TestRestoreCounterIncrement:

    def test_fresh_backup_gets_the_upstream_margin(self):
        assert _increment(age_hours=0) == 10000

    def test_one_day_old_backup(self):
        # 10 000 + 86 400 s x 10 frames/s
        assert _increment(age_hours=24) == 874000

    def test_one_week_old_backup(self):
        assert _increment(age_hours=24 * 7) == 6058000

    def test_backup_from_the_future_counts_as_fresh(self):
        assert _increment(age_hours=-5) == 10000

    def test_naive_backup_time_is_taken_as_utc(self):
        assert _increment(age_hours=24, naive=True) == 874000

    def test_restored_counter_stays_below_the_ceiling(self):
        assert _increment(age_hours=24, tx_counter=0xF0000000 - 5000) == 5000

    def test_counter_already_above_the_ceiling_gets_no_margin(self):
        assert _increment(age_hours=24, tx_counter=0xF8000000) == 0


class TestRestoreUsesAgeMargin:

    @staticmethod
    def _single_increment(result):
        assert len(result["increments"]) == 1
        return result["increments"][0]

    def test_empty_radio_restore_passes_the_margin(self):
        result = _run(network_formed=False, plugin_pan=PLUGIN_BACKUP_PAN, state_pan=PLUGIN_BACKUP_PAN, plugin_age_hours=24)
        assert result["error"] is None
        # A few seconds pass between building the backup and restoring it
        assert 874000 <= self._single_increment(result) <= 874000 + 600

    def test_force_form_restore_passes_the_margin(self):
        result = _run(force_form=True, plugin_pan=PLUGIN_BACKUP_PAN, state_pan=PLUGIN_BACKUP_PAN, plugin_age_hours=24)
        assert result["error"] is None
        assert 874000 <= self._single_increment(result) <= 874000 + 600

    def test_margin_is_logged(self):
        result = _run(network_formed=False, plugin_pan=PLUGIN_BACKUP_PAN, state_pan=PLUGIN_BACKUP_PAN, plugin_age_hours=24)
        increment = self._single_increment(result)
        assert any(
            level == "Status" and "NWK frame counter 0 raised by %d to %d" % (increment, increment) in msg
            for level, msg in result["logs"]
        )


# ─── Green Power listener ────────────────────────────────────────────────────

class TestGreenPowerListener:

    def test_registered_when_zigpy_supports_green_power(self):
        result = _run(green_power=True)
        assert result["error"] is None
        assert result["calls"].count("add_listener:GreenPowerListener") == 1
        # Registered once the network is started
        assert result["calls"].index("start_network") < result["calls"].index("add_listener:GreenPowerListener")

    def test_devices_restored_after_preload_then_manager_started(self):
        result = _run(green_power=True)
        assert result["error"] is None
        calls = result["calls"]
        assert calls.index("preload:False") < calls.index("get_all_gp_devices") < calls.index("green_power.startup:0")
        assert _errors(result) == []

    def test_retry_with_a_restored_device_in_the_table(self):
        # The device table dump of the pre-load must cope with a GreenPowerDevice (no node_desc)
        result = _run(green_power=True, real_preload=True, gpd_in_table=True)
        assert result["error"] is None
        assert "green_power.startup:1" in result["calls"]
        assert _errors(result) == []

    def test_not_registered_without_green_power(self):
        result = _run()
        assert not any(c.startswith("add_listener") for c in result["calls"])


# ─── Unknown devices are looked up once the plugin's devices are in the table ─

class TestDevicesPreloaded:

    def test_set_once_the_preload_is_done(self):
        result = _run(green_power=True)
        assert "preload:False" in result["calls"]
        assert result["devices_preloaded"] is True

    def test_not_set_when_the_network_does_not_start(self):
        assert _run(network_formed=False, auto_form=False)["devices_preloaded"] is False

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Implementation of Zigbee for Domoticz plugin.
#
# This file is part of Zigbee for Domoticz plugin. https://github.com/zigbeefordomoticz/Domoticz-Zigbee
# (C) 2015-2024
#
# Initial authors: badz & pipiche38 & badz
#
# SPDX-License-Identifier:    GPL-3.0 license
"""
AppGeneric.py — Radio-agnostic Zigpy application layer overrides.

Part of the Zigbee for Domoticz plugin.
https://github.com/zigbeefordomoticz/Domoticz-Zigbee

Overview
--------
This module defines a set of standalone functions that override or extend
methods of zigpy's ControllerApplication class. Rather than subclassing
ControllerApplication directly, these functions are injected into
radio-specific application classes at runtime (zigpy-znp, bellows/EZSP,
zigpy-zigate, zigpy-deconz, etc.) via the ZigpyTransport layer. Each
function receives the application instance as its first argument (self),
following the same calling convention as bound methods.

This design allows a single set of plugin-specific behaviours to be shared
across all supported radio backends without duplicating code in each
radio-specific module.

Relationship to Zigpy
---------------------
The functions here override the following ControllerApplication methods:

    _load_db()                  — adds error handling around DB restore
    initialize()                — adds watchdog setup, backup restore,
                                  TX power clamping and topology scan start
    watchdog_feed()             — thin delegation to _watchdog_feed()
    _watchdog_loop()            — overrides period to 5s (upstream: 30s)
    shutdown()                  — adds coordinator backup before teardown
    connection_lost()           — adds radio-specific recovery and restart logic
    get_device()                — adds plugin DB fallback on zigpy cache miss
    handle_join()               — adds NWK sync and invalid IEEE filtering
    handle_leave()              — adds plugin 0x8048 frame delivery
    handle_relays()             — ignores unknown devices before the pre-load
    _discover_unknown_device()  — no discovery before the pre-load
    permit_gp()                 — Green Power commissioning only when enabled
    packet_received()           — full routing override for plugin frame delivery

The following are plugin-only additions with no upstream equivalent:

    connection_lost_error()     — shared fatal-error handler
    get_device_ieee()           — NWK-to-IEEE lookup for the plugin layer
    get_device_with_address()   — AddrModeAddress convenience wrapper
    get_device_rssi()           — RSSI retrieval by NWK address
    get_zigpy_version()         — transport version for the plugin layer
    register_specific_endpoints() — vendor-specific endpoint registration
    is_zigpy_topology_in_progress() — topology scan state query
    network_interference_scan() — channel energy scan with report persistence
    build_json_to_store()       — energy report formatter for WebUI
    scan_channel()              — per-channel energy level formatter
    _retrieve_previous_backup() — backup retrieval and auto-restore setup
    _create_backup()            — backup persistence via plugin callback
    do_retreive_backup()        — deferred delegate to Modules.zigpyBackup
    _update_nkdids_if_needed()  — NWK address sync between zigpy and plugin DB
    measure_execution_time()    — decorator for packet handler timing

Packet Routing
--------------
The central function in this module is packet_received(), which intercepts
every incoming Zigbee frame before (and sometimes instead of) passing it to
the upstream zigpy stack. The routing logic separates:

    - Green Power tunnels / GPD alias Device_annce → upstream zigpy only
    - ZDO frames (coordinator or ZDO endpoint) → upstream zigpy
    - Mgmt_Permit_Join_rsp (0x8036)            → plugin frame 0x8014
    - Mgmt_Leave_rsp (0x8034)                  → plugin frame 0x8047
    - ZCL frames from devices (profile 0x0104) → plugin frame 0x8002,
                                                  upstream skipped so the
                                                  plugin owns ZCL responses
                                                  (the packet's RSSI is still
                                                  copied onto zigpy's Device)
    - All other frames                          → plugin frame 0x8002
                                                  + upstream zigpy

Connection Recovery
-------------------
connection_lost() implements a grace-period mechanism to tolerate NCP
resets that occur within GRACE_PERIOD_AFTER_START (60) seconds of plugin
startup. Outside that window, any fatal radio error sets self.restarting
and triggers a full plugin restart via self.callBackRestartPlugin().

Note that connection_lost() imports bellows-specific types inline
(NcpFailure, NcpResetCode). On non-bellows radios these imports will
fail if bellows is not installed; this is a known limitation of the
current implementation.

Coordinator Backup and Restore
-------------------------------
On shutdown, a full coordinator backup (including the device list) is
created via zigpy's backup API and handed to the plugin layer through
self.callBackBackup(). On startup, if 'autoRestore' is set in plugin
config, the most recent backup is retrieved (the plugin backup first,
the zigpy persistent database as fallback) and passed to
self.backups.restore_backup() instead of forming a new network, allowing
the coordinator's PAN ID, extended PAN ID, network key and device list to
survive a coordinator replacement. The NWK frame counter is raised by a
margin that grows with the backup's age (_restore_counter_increment()), so
the restored coordinator is not ignored by its neighbours as a replay.

The 'OverWriteCoordinatorIEEEOnlyOnce' config key injects the EZSP-specific
one-time EUI64 overwrite flag into the backup metadata when restoring to a
new bellows/EZSP coordinator.

Module-level Constants
----------------------
ENERGY_SCAN_WARN_THRESHOLD : float
    Energy level (0–255 scale) above which a channel is considered
    heavily congested. Set to 75% of the maximum (0.75 * 255 = 191.25).
    Currently defined but not yet used in scan reporting logic.

GRACE_PERIOD_AFTER_START : int
    Number of seconds after plugin startup during which an NCP ACK-timeout
    reset is tolerated without triggering a plugin restart. Default: 60.

Dependencies
------------
External:
    zigpy               — core Zigbee stack and type system
    zigpy.backups       — NetworkBackup for coordinator state persistence
    serial              — SerialException detection in connection_lost()
    bellows             — NcpFailure / NcpResetCode (inline import,
                          bellows-only radios)

Internal:
    Classes.ZigpyTransport.Transport        — ZigpyTransport (isinstance guard)
    Classes.ZigpyTransport.instrumentation  — write_capture_rx_frames()
    Classes.ZigpyTransport.plugin_encoders  — build_plugin_80xx_frame_content()
    Modules.zigpyBackup                     — handle_zigpy_retreive_last_backup()
                                              (deferred import in do_retreive_backup)

Known Limitations
-----------------
- The inline bellows imports in connection_lost() couple this generic module
  to a specific radio backend. Non-bellows deployments should ensure these
  imports are guarded or that the bellows package is present in the
  environment.

- super(type(self), self) is used throughout in place of super() because
  these are module-level functions rather than class methods. This pattern
  is fragile in deep inheritance chains and may cause infinite recursion if
  a subclass of the injected class calls these functions. This is a known
  architectural trade-off of the monkey-patching approach.

- do_retreive_backup() retains its misspelled name for backwards
  compatibility with callers in other modules. The public-facing wrapper
  _retrieve_previous_backup() uses the correct spelling.

- The z4d_ieee parameter of get_device_rssi() is accepted for API symmetry
  but is not currently used in the device lookup.
"""

import asyncio
import binascii
import contextlib
import json
import logging
import os.path
import time
from datetime import UTC, datetime
from pathlib import Path

import serial
import zigpy.config as zigpy_conf
import zigpy.device
import zigpy.exceptions
import zigpy.types as zigpy_t
import zigpy.zdo
import zigpy.zdo.types as zdo_types

try:
    import zigpy.zgp.tunneling as zgp_tunneling
except ImportError:
    # zigpy without Green Power tunneling: a plugin update without the
    # requirements upgrade must still start
    zgp_tunneling = None
from zigpy.backups import NetworkBackup

from Classes.ZigpyTransport.greenPower import (
    is_green_power_device, register_green_power_listener, report_gp_packet,
    report_gp_window, restore_green_power_devices)
from Classes.ZigpyTransport.plugin_encoders import (GP_WINDOW_CLOSED,
                                                    GP_WINDOW_DISABLED,
                                                    GP_WINDOW_OPENED)
from Classes.ZigpyTransport.instrumentation import write_capture_rx_frames
from Classes.ZigpyTransport.plugin_encoders import (
    build_plugin_8002_frame_content, build_plugin_8014_frame_content,
    build_plugin_8047_frame_content, build_plugin_8048_frame_content)
from Classes.ZigpyTransport.supervisor import zigpy_heartbeat_activity
from Classes.ZigpyTransport.Transport import ZigpyTransport
from Classes.ZigpyTransport.zigpySend import clear_not_reachable
from Modules.maskKeys import mask_keys

LOGGER = logging.getLogger(__name__)

ENERGY_SCAN_WARN_THRESHOLD = 0.75 * 255
GRACE_PERIOD_AFTER_START = 60  # 60 seconds of period after plugin start to allow NCP to recover

# ---------------------------------------------------------------------------
# Cluster constants (avoids magic numbers scattered through the method)
# ---------------------------------------------------------------------------
CLUSTER_MGMT_PERMIT_JOIN_RSP = 0x8036
CLUSTER_MGMT_LEAVE_RSP       = 0x8034
PROFILE_ZHA                  = 0x0104
COORDINATOR_NWK              = "0000"
GP_ALIAS_ANNCE_IEEE          = b"\xff" * 8  # IEEE in the Device_annce of a Green Power alias

# ---------------------------------------------------------------------------
# NWK frame counter margin when restoring a backup
# Neighbours drop any coordinator frame whose counter is not above the last one
# they saw, so the restored counter must cover every frame sent since the backup.
# ---------------------------------------------------------------------------
RESTORE_COUNTER_BASE = 10000  # zigpy's own restore_backup() default
RESTORE_COUNTER_RATE = 10  # frames per second of backup age, well above a busy network
RESTORE_COUNTER_CEILING = 0xF0000000  # keep the restored counter clear of the 32-bit wrap


async def _load_db(self) -> None:
    """
    Restore the Zigpy persistent device database from disk.

    Wraps the upstream ControllerApplication._load_db() with error handling so
    that a corrupted or missing database file does not silently swallow the
    exception — it is logged and re-raised to let the caller decide how to
    proceed.
    """
    try:
        await super(type(self),self)._load_db()
    except Exception as e:
        LOGGER.error("error loading Zigpy Persistent Db", exc_info=e)
        raise


async def initialize(self, *, auto_form: bool = False, force_form: bool = False):
    """
    Start the Zigbee network on the connected radio.

    Overrides ControllerApplication.initialize() (reference: zigpy 2.5.2;
    2.4.0 added green_power.startup(), see below). Sequence, with the deltas
    to upstream:

    1. Feed the firmware watchdog and start the watchdog loop, if enabled
       in config (radioStart.py always enables it). The period is the radio
       library's _watchdog_period (zigpy 30s, bellows 10s, deCONZ 30s,
       BLZ 60s, ZNP inherits zigpy). Delta: 1s sleep after starting the loop.
    2. Retrieve the backup to restore from: _retrieve_previous_backup().
       Delta: upstream uses self.backups.most_recent_backup() (zigpy DB);
       here the plugin backup (file or Domoticz records) comes first, the zigpy DB is the
       fallback, and nothing is retrieved unless 'autoRestore' is set.
    3. Plugin only: if force_form, form a new network (no backup) or
       restore the backup. A failure is logged and startup continues.
       Delta (here and in 4): the backup is restored with a NWK frame
       counter margin sized on its age, not zigpy's fixed 10 000.
    4. load_network_info(). On NetworkNotFormed and auto_form, form a new
       network (no backup) or restore the backup, never both.
       Delta: then load_network_info(load_devices=True) again.
    5. If CONF_NWK_VALIDATE_SETTINGS (off by default, never set by the
       plugin), raise NetworkSettingsInconsistent when the radio state is
       not compatible with the retrieved backup.
    6. start_network().
    7. Clamp and apply the TX power to the regulatory domain maximum.
       Plugin only: state.network_info.tx_power follows the applied value (_apply_tx_power()).
       Plugin only: with no TX power to apply, _repair_tx_power_left_at_0dbm().
    8. Plugin only: register the Green Power listener (greenPower.py) when
       zigpy supports Green Power, so GPD events reach the plugin.
    9. Plugin only: _preload_devices_from_plugin_db().
    10. Plugin only: restore_green_power_devices() (greenPower.py): the GPDs
        of the plugin's Green Power device store are rebuilt as zigpy's
        database load does (zigpy runs with an in-memory database), then
        await self.green_power.startup() as upstream does.
    11. _persist_coordinator_model_strings_in_db().
    12. Start periodic topology scans if CONF_TOPO_SCAN_ENABLED.

    Steps of upstream initialize() that are NOT performed here:

    - permit(0) after start_network(), which closes joining on radios that
      erroneously permit joins on startup (tolerating
      MAC_CHANNEL_ACCESS_FAILURE). Done at the plugin application layer
      instead: plugin.py zigateInit_Phase2() calls ZigatePermitToJoin(0)
      when 'resetPermit2Join' is set (default on).
    - self.backups.start_periodic_backups() when CONF_NWK_BACKUP_ENABLED.
      Replaced by the plugin's own schedule: plugin.py
      _trigger_coordinator_backup() sends COORDINATOR-BACKUP at most once a day
      during night-shift jobs when 'autoBackup' is set, handled by
      workerLoop.py -> App*.coordinator_backup().
    - self.ota.start_periodic_broadcasts() when OTA and OTA broadcast are
      enabled. Not needed: radioStart.py forces zigpy OTA off (the plugin
      runs its own OTA).
    - The warning when the coordinator is in CONF_BLOCKED_DEVICES (zigpy
      2.5.0). Not needed: the plugin never sets that option.

    Re-check this list against upstream on every zigpy version bump, and
    greenPower.gp_device_from_record() against zigpy's appdb _load_gp_devices().

    Args:
        auto_form:  If True, automatically form a new network when none is
                    found on the radio.
        force_form: If True, unconditionally re-form (or restore) the network
                    before loading network info, regardless of current state.

    Raises:
        zigpy.exceptions.NetworkNotFormed: If no network exists and
            auto_form is False.
        zigpy.exceptions.NetworkSettingsInconsistent: If the current radio
            state is incompatible with the most recent backup and
            CONF_NWK_VALIDATE_SETTINGS is enabled.
    """
    self.log.logging("TransportZigpy", "Log", "AppGeneric:initialize auto_form: %s force_form: %s Class: %s Logger: %s" %( auto_form, force_form, type(self), LOGGER))
    # Make sure the first thing we do is feed the watchdog
    if self.config[zigpy_conf.CONF_WATCHDOG_ENABLED]:
        await self.watchdog_feed()
        self._watchdog_task = asyncio.create_task(self._watchdog_loop(), name="watchdog_loop")
        await asyncio.sleep(1)
        self.log.logging("TransportZigpy", "Log", "AppGeneric:initialize - Watchdog loop started watchdog_task: {}".format(self._watchdog_task))

    # Retreive Last Backup
    _retrieved_backup = _retrieve_previous_backup(self)

    # If We need to Create a new Zigbee network annd restore the last backup
    if force_form:
        try:
            if _retrieved_backup is None:
                await super(type(self),self).form_network()
            else:
                self.log.logging("Zigpy", "Status", "++ Force Form: Restoring the most recent network backup")
                await _restore_backup(self, _retrieved_backup)
        except Exception as e:
            # Non-fatal: startup goes on with whatever network the radio currently holds
            action = "form a new network" if _retrieved_backup is None else "restore the most recent network backup"
            self.log.logging("TransportZigpy", "Error", "Force Form: failed to %s (%r), continuing with the network currently on the radio" % (action, e))
            LOGGER.error("Force Form failed", exc_info=e)

    # Load Network Information
    try:
        await self.load_network_info(load_devices=False)

    except zigpy.exceptions.NetworkNotFormed:
        self.log.logging("TransportZigpy", "Log", "Network is not formed")

        if not auto_form:
            raise

        # Form OR restore, never both: form_network() is not overridden by any
        # radio library, so an extra call here would form the network twice.
        if _retrieved_backup is None:
            # Form a new network if we have no backup
            self.log.logging("Zigpy", "Status", "++ Forming a new network with no backup")
            await self.form_network()
        else:
            # Otherwise, restore the most recent backup
            self.log.logging("Zigpy", "Status", "++ Restoring the most recent network backup")
            await _restore_backup(self, _retrieved_backup)

        await self.load_network_info(load_devices=True)

    new_state = self.backups.from_network_state()
    if (
        self.config[zigpy_conf.CONF_NWK_VALIDATE_SETTINGS]
        and _retrieved_backup is not None
        and not new_state.is_compatible_with(_retrieved_backup)
    ):
        raise zigpy.exceptions.NetworkSettingsInconsistent(
            f"Radio network settings are not compatible with most recent backup!\n"
            f"Current settings: {new_state!r}\n"
            f"Last backup: {_retrieved_backup!r}",
            old_state=_retrieved_backup,
            new_state=new_state,
        )

    self.log.logging("TransportZigpy", "Debug", f"Network info: {mask_keys(self.state.network_info)}")
    self.log.logging("TransportZigpy", "Debug", f"Node info   : {self.state.node_info}")

    # Start Network
    await self.start_network()

    # Networks can move between RF domains so we need to be able to adjust the TX
    # power on startup
    tx_power = await self._get_effective_tx_power()
    max_tx_power = await self._get_effective_maximum_tx_power()
    self.log.logging("TransportZigpy", "Status", f"Effective TxPower: {tx_power}, Max TxPower: {max_tx_power}")

    if max_tx_power is not None and tx_power is not None and tx_power > max_tx_power:
        LOGGER.warning(
            "Requested TX power %0.2f dBm exceeds maximum %0.2f dBm for"
            " regulatory domain, limiting",
            tx_power,
            max_tx_power,
        )
        tx_power = max_tx_power

    if tx_power is not None:
        await _apply_tx_power(self, tx_power)
    else:
        await _repair_tx_power_left_at_0dbm(self)

    register_green_power_listener(self)

    # Preload devices from plugin DB before registering specific endpoints, so that the plugin device list is available during endpoint registration if needed (e.g. for deConz group membership restoration)
    _preload_devices_from_plugin_db(self)
    self.devices_preloaded = True

    # Plugin only: Green Power devices from the plugin store, then green_power.startup()
    await restore_green_power_devices(self)

    self._persist_coordinator_model_strings_in_db()

    # Config Top Scan
    if self.config[zigpy_conf.CONF_TOPO_SCAN_ENABLED]:
        # Config specifies the period in minutes, not seconds
        self.topology.start_periodic_scans( period=(60 * self.config[zigpy.config.CONF_TOPO_SCAN_PERIOD]) )


async def _apply_tx_power(self, tx_power) -> None:
    """
    set_tx_power(), then record the TX power the radio took in state.network_info.

    network_info was loaded before the TX power step, and nothing upstream refreshes it, so
    the start-up "Network settings" dump (radioStart.py) showed the previous value. Updated
    only when the radio library reports the power it applied (bellows does; radios that do
    not support it return None).
    """
    actual_tx_power = await self.set_tx_power(tx_power)
    if actual_tx_power is not None and self.state.network_info is not None:
        self.state.network_info = self.state.network_info.replace(tx_power=int(actual_tx_power))


async def _repair_tx_power_left_at_0dbm(self) -> None:
    """
    Put back the radio library's default TX power on a coordinator left at 0 dBm.

    Before TXpower_set = 0 meant "leave it to the radio", the plugin forced 0 dBm at every
    start on every zigpy install that never set it. A radio library that persists the TX
    power it sets (bellows writes radioTxPower to NVRAM) keeps that 0 dBm, and since the
    plugin no longer sets anything by default, nothing would ever move it.

    Called by initialize() only when there is no TX power to apply (no TXpower_set, no
    country code). The radio class opts in with TX_POWER_LEFT_AT_0DBM_REPAIR, the dBm to
    set; others are left alone. Once set, the radio reports that value, so this runs once.
    A failure is logged and startup continues.
    """
    repair_dbm = getattr(self, "TX_POWER_LEFT_AT_0DBM_REPAIR", None)
    network_info = self.state.network_info
    if repair_dbm is None or network_info is None or network_info.tx_power != 0:
        return

    self.log.logging("TransportZigpy", "Status", f"Coordinator TX power is 0 dBm, left by an older plugin version: setting {repair_dbm} dBm, "
                     "the radio library's default. Set TX Power in the plugin settings to choose another value")
    try:
        await _apply_tx_power(self, repair_dbm)
    except Exception as e:
        self.log.logging("TransportZigpy", "Error", f"Setting the coordinator TX power to {repair_dbm} dBm failed ({e!r}), it stays at 0 dBm")


async def watchdog_feed(self) -> None:
    """

    Feed the zigpy radio watchdog and notify the supervisor heartbeat.

    Overrides ControllerApplication.watchdog_feed() to add a supervisor
    liveness signal on every coordinator-level watchdog tick (~every 5s).
    This keeps _last_heartbeat fresh on empty networks where no device
    traffic reaches packet_received().

    Transient TimeoutError from the coordinator (e.g. during heavy OTA
    block transfer) are tolerated up to MAX_WATCHDOG_FAILURES consecutive
    misses before propagating the error and triggering reconnection.
    """
    MAX_WATCHDOG_FAILURES = 3

    try:
        await super(type(self), self).watchdog_feed()
        # Reset failure counter on success
        self._watchdog_failure_count = 0
    except TimeoutError as e:
        count = getattr(self, '_watchdog_failure_count', 0) + 1
        self._watchdog_failure_count = count
        self.log.logging(
            "TransportZigpy", "Warning",
            f"watchdog_feed - coordinator did not respond (attempt {count}/{MAX_WATCHDOG_FAILURES}): {e}"
        )
        if count < MAX_WATCHDOG_FAILURES:
            # Tolerate transient congestion (e.g. during OTA firmware transfer)
            return
        # Exceeded tolerance — propagate so zigpy triggers reconnection
        self._watchdog_failure_count = 0
        raise

    _transport = getattr(self, 'zigpy_running_ref', None)
    if _transport is not None and getattr(_transport, 'zigpy_loop', None) is not None:
        _transport._last_heartbeat = _transport.zigpy_loop.time()


async def shutdown(self, *, db: bool = True) -> None:
    """
    Shut down the controller application cleanly.

    Overrides ControllerApplication.shutdown() to add plugin-specific teardown:

    - Guards against duplicate shutdown calls via self.shutting_down.
    - Skips coordinator backup when the radio never connected (port missing,
      set by App*.startup), there is no coordinator state to save.
    - Skips coordinator backup if the current error is 'connection lost',
      since the radio state may be unreliable.
    - Creates and persists a full coordinator backup (including device list)
      before shutting down, if CONF_NWK_BACKUP_ENABLED is set.
    - Waits 3 seconds after calling the upstream shutdown to allow in-flight
      operations to complete.

    Args:
        db: Whether to persist the Zigpy device database on shutdown.
            Passed through to the upstream implementation.
    """
    if self.shutting_down:
        LOGGER.warning("Ignoring duplicate shutdown event")
        return

    LOGGER.info("AppGeneric shutdown")

    if not getattr(self, "radio_connected", True):
        LOGGER.info("AppGeneric shutdown: the radio never connected, no coordinator backup")

    elif self.current_error == "connection lost":
        LOGGER.warning("AppGeneric shutdown called while connection lost, not backup-ing the coordinator state")

    elif self.config[zigpy_conf.CONF_NWK_BACKUP_ENABLED] and self.backups is not None:
        try:
            backup_coordinator = await self.backups.create_backup(load_devices=True)
            if backup_coordinator is None:
                LOGGER.warning("AppGeneric backup not created, no coordinator state to backup")
            else:
                await _create_backup(self, backup_coordinator)
                LOGGER.info("Backup completed")
        except Exception as e:
            LOGGER.error("AppGeneric backup failed", exc_info=e)

    LOGGER.info("AppGeneric application shutdown")
    self.shutting_down = True 

    try:
        # await ControllerApplication.shutdown(self, db=db)
        await super(type(self),self).shutdown( db=db)
    except Exception as e:
        LOGGER.error("AppGeneric shutdown failed", exc_info=e)
    
    await asyncio.sleep(3)


async def _create_backup(self, backup) -> None:
    """ Create a coordinator backup"""
    try:
        self.callBackBackup(backup)

    except Exception:
        LOGGER.warning("Failed to create backup", exc_info=False)


def connection_lost(self, exc: Exception) -> None:
    """
    Handle an unexpected loss of connection to the radio.

    Overrides ControllerApplication.connection_lost() to implement
    plugin-specific recovery logic:

    - No-ops if a shutdown or restart is already in progress.
    - For bellows NcpFailure with ERROR_EXCEEDED_MAXIMUM_ACK_TIMEOUT_COUNT,
      allows a grace period of GRACE_PERIOD_AFTER_START seconds after plugin
      startup before treating it as fatal, to accommodate NCP recovery on
      restart.
    - Treats SerialException, CancelledError, TimeoutError, and
      asyncio.TimeoutError as fatal connection errors requiring a plugin
      restart.
    - Any other error (NcpFailure with another code, ControllerException from
      the zigpy watchdog, None when the remote side closes the port) is fatal
      too, but only while the stack is up (_supervisor_running). Otherwise it
      is logged and left to the start retries or to the shutdown in progress.

    Note:
        Bellows-specific types (NcpFailure, NcpResetCode) are imported inline.
        On non-bellows radios these imports will fail at runtime if bellows is
        not installed. Callers on non-bellows stacks should ensure this code
        path is not reached, or the imports should be guarded with a
        try/except ImportError.

    Args:
        exc: The exception that caused the connection loss, None when the port
             was closed without an error.
    """

    try:
        from bellows.ash import \
            NcpFailure  # pylint: disable=import-outside-toplevel
        from bellows.types.named import \
            NcpResetCode  # pylint: disable=import-outside-toplevel
        is_ncp_failure = isinstance(exc, NcpFailure) and exc.code == NcpResetCode.ERROR_EXCEEDED_MAXIMUM_ACK_TIMEOUT_COUNT
    except ImportError:
        is_ncp_failure = False

    LOGGER.warning("+ Connection to the radio was lost: %s %r", type(exc), exc)

    if self.shutting_down or self.restarting:
        LOGGER.warning("+ shutdown or restart in progress")
        return

    if is_ncp_failure:
        # it seems that the NCP is stuck, but during a plugin restart, it usally recovery, so let's give a grace period
        if time.time() < (self.start_time + GRACE_PERIOD_AFTER_START):
            LOGGER.warning("+ Connection to the radio was lost, give time for recover ...")
            return

        connection_lost_error( self, "NCP reset due to exceeded maximum ACK timeout count" )

    elif isinstance(exc, (serial.serialutil.SerialException, asyncio.CancelledError)):
        connection_lost_error( self, "Connection to coordinator lost, SerialError or CancelledError" )


    elif isinstance(exc, OSError):
        # With the new serialx lib we get different exceptions when the serial port is disconnected or in use by another process, so let's catch OSError as well
        connection_lost_error( self, "Connection to coordinator lost, OSError (device disconnected or in use by another process)" )


    elif isinstance(exc, (TimeoutError, asyncio.TimeoutError)):
        connection_lost_error( self, "Connection to coordinator lost, TimeOut" )

    elif not getattr(self, '_supervisor_running', False):
        # Stack not up yet, or already stopping. A failed start attempt closes the port itself (exc is None) and the
        # start has its own retries: a recovery here would turn each failed attempt into a plugin restart.
        LOGGER.warning("+ Zigbee stack not running, no recovery started")

    elif exc is None:
        connection_lost_error( self, "Connection to coordinator lost, port closed by the remote side" )

    else:
        connection_lost_error( self, f"Connection to coordinator lost, unexpected error {exc!r}" )


def connection_lost_error(self, message: str) -> None:
    """
    Mark the controller as restarting and trigger a plugin restart.

    Sets self.restarting = True and self.current_error = 'connection lost',
    logs the provided message at ERROR level with the recovery started, then
    signals the supervisor to restart the Zigbee stack. Without an active
    supervisor, calls self.callBackRestartPlugin() to request a full plugin
    restart from the Domoticz layer.

    This is a shared helper called by connection_lost() for all fatal
    error conditions.

    Args:
        message: A human-readable description of the error condition,
                 included in the ERROR log entry.
    """
    self.restarting = True
    self.current_error = "connection lost"

    # If the in-process supervisor is active, let it handle recovery
    # without triggering a full Domoticz plugin restart
    # If the supervisor is active, let it handle recovery without a full plugin restart.
    # _supervisor_running and zigpy_running_ref are injected onto self.app by _radio_startup().
    supervisor_active = getattr(self, '_supervisor_running', False)
    transport = getattr(self, 'zigpy_running_ref', None)

    # Tell the user what happens next, there is nothing to do by hand
    recovery = "restarting the Zigbee stack" if supervisor_active and transport is not None else "restarting the plugin"
    LOGGER.error("%s, %s", message, recovery)

    self.log.logging(
        "TransportZigpyStack", "Debug",
        f"connection_lost_error: supervisor_active={supervisor_active}, "
        f"transport={'set' if transport is not None else 'None'}, "
        f"writer_queue={'set' if (transport and transport.writer_queue) else 'None'}"
    )

    if supervisor_active and transport is not None:
        LOGGER.warning("connection_lost — signalling supervisor for stack restart")
        self.log.logging(
            "TransportZigpyStack", "Debug",
            "connection_lost_error: setting zigpy_running=False and sending STOP sentinel"
        )
        # Setting zigpy_running=False causes worker_loop to exit on its next tick.
        # The STOP sentinel wakes get_next_command immediately (it polls at 100ms).
        transport.zigpy_running = False
        if transport.writer_queue:
            with contextlib.suppress(Exception):
                transport.writer_queue.put_nowait("STOP")
    else:
        LOGGER.warning("connection_lost — no active supervisor, requesting plugin restart")
        self.log.logging("TransportZigpyStack", "Debug", "connection_lost_error: falling back to callBackRestartPlugin()")
        self.callBackRestartPlugin()


def _retrieve_previous_backup(self):
    """
    Return the coordinator backup to restore from, or None.

    Only when 'autoRestore' is enabled. The plugin backup is preferred: the
    most recent of Coordinator-XX.backup and the copy kept in the Domoticz
    records (Modules.zigpyBackup); when there is none, fall back to
    the most recent backup held in the zigpy persistent database (loaded by
    _load_db() before startup, so empty when the persistent DB is disabled).
    """
    if not self.pluginconf.pluginConf.get("autoRestore"):
        return None

    # In case of a fresh coordinator, let's load the latest backup
    _retrieved_backup = do_retrieve_backup( self )
    if _retrieved_backup:
        _retrieved_backup = NetworkBackup.from_dict( _retrieved_backup )
        source = "plugin backup (file or Domoticz records)"
        self.backups.add_backup( backup=_retrieved_backup )
    else:
        # Already registered in the backup manager, no add_backup() needed
        _retrieved_backup = self.backups.most_recent_backup()
        source = "zigpy database"

    if _retrieved_backup is None:
        self.log.logging("TransportZigpy", "Log", "No coordinator backup available (plugin backup nor zigpy database)")
        return None

    self.log.logging("TransportZigpy", "Log", "Coordinator backup retrieved from %s" % source)
    if self.pluginconf.pluginConf[ "OverWriteCoordinatorIEEEOnlyOnce"]:
        self.log.logging("TransportZigpy", "Log", "Allow eui64 overwrite only once !!!")
        _retrieved_backup.network_info.stack_specific.setdefault("ezsp", {})[ "i_understand_i_can_update_eui64_only_once_and_i_still_want_to_do_it"] = True

    self.log.logging("TransportZigpy", "Debug", "Last backup retreived: %s" % mask_keys(_retrieved_backup) )
    return _retrieved_backup


def _restore_counter_increment(backup, now=None):
    """
    Return the NWK frame counter increment to apply when restoring 'backup'.

    zigpy's restore_backup() adds a fixed 10 000, which covers only the frames
    sent in the first minutes after the backup. Each neighbour of the coordinator
    keeps the last counter it received from it and drops anything not above it,
    so a restored counter that is too low leaves the coordinator unheard until
    the counter catches up.

    The increment grows with the backup's age at RESTORE_COUNTER_RATE frames per
    second, on top of RESTORE_COUNTER_BASE. A backup time in the future (clock
    skew) counts as age 0. A naive backup time is taken as UTC. The restored
    counter never goes above RESTORE_COUNTER_CEILING.
    """
    now = now or datetime.now(UTC)
    backup_time = backup.backup_time
    if backup_time.tzinfo is None:
        backup_time = backup_time.replace(tzinfo=UTC)

    age = max(0.0, (now - backup_time).total_seconds())
    increment = RESTORE_COUNTER_BASE + int(age * RESTORE_COUNTER_RATE)
    headroom = RESTORE_COUNTER_CEILING - backup.network_info.network_key.tx_counter
    return max(0, min(increment, headroom))


async def _restore_backup(self, backup):
    """Restore 'backup' with a NWK frame counter margin sized on its age."""
    increment = _restore_counter_increment(backup)
    tx_counter = backup.network_info.network_key.tx_counter
    self.log.logging(
        "Zigpy", "Status",
        "++ Backup taken %s: NWK frame counter %d raised by %d to %d" % (
            backup.backup_time.isoformat(), tx_counter, increment, tx_counter + increment))
    await self.backups.restore_backup(backup, counter_increment=increment)


def _dump_zigpy_devices(self):
    """Log every device currently in the zigpy device table.

    The logical type is dumped alongside the addresses because a device with no
    node descriptor is silently skipped by every zigpy topology scan, and that
    was invisible in the log until it was tracked down (issue #2110).
    """
    devices = list(self.devices.values())
    LOGGER.info("zigpy device table (%d entries):", len(devices))
    for dev in devices:
        # A Green Power device has no node descriptor at all (restored ones are
        # in the table when initialize() runs again on a startup retry)
        node_desc = getattr(dev, "node_desc", None)
        LOGGER.info(
            "  ieee=%-20s  nwk=0x%04x  logical_type=%s",
            dev.ieee, dev.nwk,
            "green_power" if is_green_power_device(dev) else "none" if node_desc is None else node_desc.logical_type.name,
        )


# The plugin's logical type spelling -> zigpy's enum
_PLUGIN_LOGICAL_TYPES = {
    "coordinator": zdo_types.LogicalType.Coordinator,
    "router": zdo_types.LogicalType.Router,
    "end_device": zdo_types.LogicalType.EndDevice,
}


# The node descriptor the plugin captured off the wire is 13 bytes, 26 hex chars
_RAW_NODE_DESCRIPTOR_LENGTH = 26

# How many undescribed devices to name in the startup line before summarising
PRELOAD_UNDESCRIBED_TO_LIST = 10

_VALID_LOGICAL_TYPES = (
    zdo_types.LogicalType.Coordinator,
    zdo_types.LogicalType.Router,
    zdo_types.LogicalType.EndDevice,
)


# Where a descriptor came from, for the pre-load log: how much of the device
# table rests on a descriptor the device itself sent is worth being able to see.
NODE_DESCRIPTOR_FROM_DEVICE = "the descriptor captured from the device"
NODE_DESCRIPTOR_FROM_RECORD = "the plugin's recorded device type"


def _build_node_descriptor(fields):
    """Build a zigpy NodeDescriptor from what the plugin knows of a device.

    `fields` is what Modules.tools_mac_capa.node_descriptor_fields() returns, or
    None when the plugin knows neither a raw descriptor nor a device type -- in
    which case nothing is invented and the device is registered as before.

    The descriptor the plugin captured off the wire is preferred: it is the very
    thing being reconstructed, it is never rewritten, and it is the only source
    that distinguishes a coordinator from a router. Everything else is a
    fallback for a device that never answered a Node Descriptor request.

    Returns (descriptor, where it came from), both None when there is nothing to
    build one from.
    """
    if not fields:
        return None, None

    node_desc = _node_descriptor_from_raw(fields.get("raw"))
    if node_desc is not None:
        return node_desc, NODE_DESCRIPTOR_FROM_DEVICE

    node_desc = _node_descriptor_from_fields(fields)
    if node_desc is None:
        return None, None

    return node_desc, NODE_DESCRIPTOR_FROM_RECORD


def _node_descriptor_from_raw(raw):
    """Parse the node descriptor the plugin captured off the wire.

    _rawNodeDescriptor is the descriptor section of the plugin's 0x8042 frame,
    as Z4D_decoders/z4d_decoder_Node_Desc_Rsp.py slices it and as
    Zigbee/zdpDecoders.buildframe_node_descriptor_response() lays it out: each
    16-bit field byte-swapped into readable big-endian hex, and in the frame's
    own field order, which is not the descriptor's. Reordering it back into the
    ZDP wire layout lets zigpy parse it, so no field is reconstructed by hand
    and nothing is lost -- including the APS flags and the frequency band, which
    the plugin does not keep anywhere else.

    Returns None rather than raising on anything unexpected, so that a damaged
    or truncated record simply falls through to the other sources.
    """
    if not isinstance(raw, str) or len(raw) < _RAW_NODE_DESCRIPTOR_LENGTH:
        return None

    try:
        manufacturer_code = int(raw[0:4], 16)
        maximum_incoming_transfer_size = int(raw[4:8], 16)
        maximum_outgoing_transfer_size = int(raw[8:12], 16)
        server_mask = int(raw[12:16], 16)
        descriptor_capability_field = int(raw[16:18], 16)
        mac_capability_flags = int(raw[18:20], 16)
        maximum_buffer_size = int(raw[20:22], 16)
        # The 16-bit bit field holds the descriptor's first two bytes, swapped
        aps_flags_and_frequency_band = int(raw[22:24], 16)
        logical_type_and_flags = int(raw[24:26], 16)
    except ValueError:
        return None

    wire = (
        bytes([logical_type_and_flags, aps_flags_and_frequency_band, mac_capability_flags])
        + manufacturer_code.to_bytes(2, "little")
        + bytes([maximum_buffer_size])
        + maximum_incoming_transfer_size.to_bytes(2, "little")
        + server_mask.to_bytes(2, "little")
        + maximum_outgoing_transfer_size.to_bytes(2, "little")
        + bytes([descriptor_capability_field])
    )

    try:
        node_desc, remaining = zdo_types.NodeDescriptor.deserialize(wire)
    except Exception as error:  # noqa: BLE001 - a bad record must not stop the pre-load
        LOGGER.debug("could not parse the stored node descriptor %s: %s", raw, error)
        return None

    if remaining or node_desc.logical_type not in _VALID_LOGICAL_TYPES:
        LOGGER.debug("ignoring an implausible stored node descriptor %s -> %s", raw, node_desc)
        return None

    return node_desc


def _node_descriptor_from_fields(fields):
    """Build a descriptor from the plugin's decoded fields.

    For a device that never answered a Node Descriptor request, so there is no
    captured descriptor to parse.

    Every field is set, not only the logical type zigpy's topology scan reads:
    appdb persists a descriptor through NodeDescriptor.as_tuple(), which needs a
    fully specified struct, so a partial one would break the save. The three
    fields the plugin does not record are given the only values that make sense
    here -- no complex or user descriptor, no APS flags, and the 2.4 GHz band,
    which is the only band this plugin supports.
    """
    logical_type = _PLUGIN_LOGICAL_TYPES.get(fields.get("logical_type"))
    if logical_type is None:
        return None

    return zdo_types.NodeDescriptor(
        logical_type=logical_type,
        complex_descriptor_available=0,
        user_descriptor_available=0,
        reserved=0,
        aps_flags=0,
        frequency_band=zdo_types.FrequencyBand.Freq2400MHz,
        mac_capability_flags=zdo_types.MACCapabilityFlags(fields.get("mac_capability", 0)),
        manufacturer_code=fields.get("manufacturer_code", 0),
        maximum_buffer_size=fields.get("maximum_buffer_size", 0),
        maximum_incoming_transfer_size=fields.get("maximum_incoming_transfer_size", 0),
        server_mask=fields.get("server_mask", 0),
        maximum_outgoing_transfer_size=fields.get("maximum_outgoing_transfer_size", 0),
        descriptor_capability_field=zdo_types.DescriptorCapability(
            fields.get("descriptor_capability_field", 0)
        ),
    )


def _preload_devices_from_plugin_db(self):
    LOGGER.info("Pre-loading devices from plugin DB")

    if not hasattr(self, 'callBackGetAllDevices') or not self.callBackGetAllDevices:
        LOGGER.error("callBackGetAllDevices is not defined")
        return

    LOGGER.info("zigpy device table BEFORE pre-load (%d entries):", len(self.devices))
    _dump_zigpy_devices(self)

    devices = self.callBackGetAllDevices()
    LOGGER.info("Plugin DB returned %d device(s) to pre-load", len(devices))

    loaded = 0
    skipped = 0
    kept = 0
    described = {NODE_DESCRIPTOR_FROM_DEVICE: 0, NODE_DESCRIPTOR_FROM_RECORD: 0}
    undescribed = []
    for ieee_int, nwk_int, node_descriptor_fields in devices:
        eui64 = zigpy_t.EUI64(zigpy_t.uint64_t(ieee_int).serialize())
        nwkid = "%04x" % nwk_int
        LOGGER.info("  processing ieee=%s (0x%016x)  nwk=0x%04x", eui64, ieee_int, nwk_int)
        if eui64 not in self.devices:
            dev = self.add_device(eui64, nwk_int)
            LOGGER.info("    -> added to zigpy table")
            loaded += 1

            # add_device() leaves node_desc at None, and zigpy skips a device
            # with no node_desc in every topology scan. Hand over the descriptor
            # the plugin already holds. See issue #2110.
            node_desc, source = _build_node_descriptor(node_descriptor_fields)
            _apply_node_descriptor(self, dev, nwkid, node_desc, source, described, undescribed)
        else:
            dev = self.devices[eui64]
            # The radio library puts the coordinator in the table itself, at every start
            is_coordinator = nwk_int == dev.nwk == 0x0000
            LOGGER.log(
                logging.DEBUG if is_coordinator else logging.WARNING,
                "Device with IEEE %s already exists (0x%x, 0x%04x) vs. (%s, 0x%04x) in zigpy db, skipping add_device()",
                eui64, ieee_int, nwk_int, dev.ieee, dev.nwk,
            )
            skipped += 1

            # A device restored from zigpy's own database can be missing its
            # descriptor too, and is just as unscannable for it. An existing
            # descriptor is never overwritten: zigpy interviewed the device
            # itself, and that is the better source.
            if dev.node_desc is None:
                node_desc, source = _build_node_descriptor(node_descriptor_fields)
                _apply_node_descriptor(self, dev, nwkid, node_desc, source, described, undescribed)
            else:
                kept += 1
                self.log.logging(
                    "TransportZigpy", "Debug",
                    "Pre-load %s: keeping the node descriptor zigpy already has (%s)" % (
                        nwkid, dev.node_desc.logical_type.name), nwkid
                )

    _log_preload_summary(self, loaded, skipped, kept, described, undescribed)

    LOGGER.info("zigpy device table AFTER pre-load (%d entries):", len(self.devices))
    _dump_zigpy_devices(self)


def _apply_node_descriptor(self, dev, nwkid, node_desc, source, described, undescribed):
    """Attach a descriptor to a device, and say in the plugin log what happened."""
    if node_desc is None:
        undescribed.append(nwkid)
        self.log.logging(
            "TransportZigpy", "Debug",
            "Pre-load %s: no node descriptor known, left unset" % nwkid, nwkid
        )
        return

    dev.node_desc = node_desc
    described[source] = described.get(source, 0) + 1
    self.log.logging(
        "TransportZigpy", "Debug",
        "Pre-load %s: node descriptor says %s, from %s" % (nwkid, node_desc.logical_type.name, source), nwkid
    )


def _log_preload_summary(self, loaded, skipped, kept, described, undescribed):
    """Two startup lines saying how much of zigpy's device table is described.

    In the plugin's own log, not only zigpy's, because this is the number that
    says whether a topology scan can reach the mesh at all: zigpy skips any
    device with no node descriptor before sending a single request (#2110).

    The two lines account for every device separately -- how it got into the
    table, and where its descriptor came from -- because a device already in
    zigpy's table can keep a descriptor zigpy interviewed itself, so the two
    counts do not line up with each other.
    """
    from_device = described.get(NODE_DESCRIPTOR_FROM_DEVICE, 0)
    from_record = described.get(NODE_DESCRIPTOR_FROM_RECORD, 0)

    self.log.logging(
        "TransportZigpy", "Status",
        "Pre-loaded %s device(s) into zigpy's table: %s added, %s already there" % (
            loaded + skipped, loaded, skipped)
    )
    self.log.logging(
        "TransportZigpy", "Status",
        "Node descriptors: %s from the device's own, %s rebuilt from the plugin's "
        "record, %s already known to zigpy, %s missing" % (
            from_device, from_record, kept, len(undescribed))
    )
    LOGGER.info(
        "Pre-load complete: %d added, %d already there; node descriptors: %d from the "
        "device, %d rebuilt, %d already known, %d missing",
        loaded, skipped, from_device, from_record, kept, len(undescribed),
    )

    if not undescribed:
        return

    # Naming them is the actionable part: those are the device records to look
    # at, and the devices that will be missing from a topology report.
    listed = sorted(undescribed)
    shown = ", ".join(listed[:PRELOAD_UNDESCRIBED_TO_LIST])
    if len(listed) > PRELOAD_UNDESCRIBED_TO_LIST:
        shown += " and %s more" % (len(listed) - PRELOAD_UNDESCRIBED_TO_LIST)
    self.log.logging(
        "TransportZigpy", "Status",
        "%s device(s) have no node descriptor and will be skipped by any zigpy "
        "topology scan: %s" % (len(listed), shown)
    )


def get_device(self, ieee=None, nwk=None):
    """
    Look up a zigpy Device by IEEE address or NWK address.

    Overrides ControllerApplication.get_device() to add a two-stage lookup:

    1. Attempts the standard zigpy lookup. On success, calls
       _update_nkdids_if_needed() to ensure the plugin database is in sync
       with zigpy's view of the device's NWK address.
    2. On KeyError (device not in zigpy's database), falls back to
       self.callBackGetDevice() to query the plugin database. 

    Args:
        ieee: The IEEE (EUI64) address of the device, or None.
        nwk:  The 16-bit NWK address of the device, or None.

    Returns:
        A zigpy Device object.

    Raises:
        KeyError: If the device is not found in either the zigpy database
                  or the plugin database.
    """
    dev = None
    try:
        dev = super(type(self),self).get_device(ieee, nwk)
        # We have found in Zigpy db.
        # We might have to check that the plugin and zigpy Dbs are in sync
        # Let's check if the tupple (dev.ieee, dev.nwk ) are aligned with plugin Db
        _update_nkdids_if_needed(self, dev.ieee, dev.nwk )

    except KeyError:
        # Not found in zigpy's device table.
        # All known devices should have been pre-loaded at startup.
        # If we still miss, log for diagnostics but do not call add_device()
        # from inside frame-processing context — that can trigger listener
        # registration side-effects in zigpy ≥ 1.2.
        if self.callBackGetDevice:
            _nwk = nwk.serialize()[::-1].hex() if nwk is not None else None
            _ieee = "%016x" % zigpy_t.uint64_t.deserialize(ieee.serialize())[0] if ieee is not None else None

            found = self.callBackGetDevice(_ieee if ieee else None, _nwk if nwk else None)
            # bellows looks the coordinator up in start_network(), before adding it to the table
            if found is not None and found[0] != 0x0000:
                LOGGER.warning(
                    "get_device miss for a known plugin device ieee=%s nwk=%s — "
                    "device was not pre-loaded at startup", _ieee, _nwk
                )

    if dev is not None:
        return dev

    LOGGER.debug("AppZnp get_device raise KeyError ieee: %s nwk: %s !!" %( ieee, nwk))
    raise KeyError


def _is_permit_to_join_open(self) -> bool:
    timer = self.permit_to_join_timer
    return bool(
        timer
        and timer["Timer"]
        and timer["Duration"]
        and timer["Timer"] + timer["Duration"] > time.time()
    )


def _close_pending_removal(self, ieee: zigpy_t.EUI64) -> None:
    """
    Stop the removal of a device which is being paired again.

    zigpy's remove() waits for the answer to the Leave in a task, up to 30 s for an
    end device, then drops whatever device holds this IEEE. The task has no public
    handle: it is found by the name zigpy gives it. The old device is dropped here,
    as _remove_device() does at its end, and the join registers a new one.
    """
    tasks = [
        task for task in self._tasks
        if task.get_name().startswith("remove_device-")
        and task.get_name().endswith("-ieee=%r" % ieee)
        and not task.done()
    ]
    if not tasks:
        return

    for task in tasks:
        task.cancel()

    device = self.devices.pop(ieee, None)
    if hasattr(self, "device_stores"):  # zigpy >= 2.5.0
        self.device_stores.pop(ieee)
    if device is not None:
        device.on_remove()

    self.log.logging("TransportZigpy", "Status", "Device %s is paired again, its pending removal is cancelled" % ieee)


def handle_join( self, nwk: zigpy_t.NWK, ieee: zigpy_t.EUI64, parent_nwk: zigpy_t.NWK, handle_rejoin: bool = True, ) -> None:
    """
    Handle a device join or rejoin announcement on the Zigbee network.

    Overrides ControllerApplication.handle_join() to add plugin-specific
    behaviour:

    - Drops joins from invalid IEEE addresses (all-zeros or all-ones).
    - Paired again while its removal is pending: closes the removal first, so the
      join is handled as a first join.
    - On first join, registers the device via add_device().
    - On rejoin, updates last_seen, cancels any pending requests that were
      waiting on the old session, and logs the event.
    - If the device's NWK address has changed, updates it on the device
      object and notifies the plugin database via _update_nkdids_if_needed().
    - Delegates to the upstream handle_join() after local processing.

    Args:
        nwk:          The new 16-bit NWK address assigned to the device.
        ieee:         The device's IEEE (EUI64) address.
        parent_nwk:   The NWK address of the device's parent router.
        handle_rejoin: If True, log and process the event as a rejoin.
                       Passed through to the upstream implementation.
    """
    self.log.logging("TransportZigpy", "Debug","handle_join (0x%04x %s)" %(nwk, ieee), "%04x" % nwk)

    if str(ieee) in {"00:00:00:00:00:00:00:00", "ff:ff:ff:ff:ff:ff:ff:ff"}:
        # invalid ieee, drop
        self.log.logging("TransportZigpy", "Log", "ignoring invalid neighbor: %s" %ieee, "%04x" % nwk)
        return

    ieee = zigpy_t.EUI64(ieee)

    if handle_rejoin and _is_permit_to_join_open(self):
        _close_pending_removal(self, ieee)

    try:
        dev = self.get_device(ieee)
        self.log.logging("TransportZigpy", "Debug", "Device 0x%04x (%s) joined the network" %(nwk, ieee), "%04x" % nwk)

    except KeyError:
        dev = self.add_device(ieee, nwk)

    else:
        if handle_rejoin:
            LOGGER.info("Device 0x%04x (%s) joined the network", nwk, ieee)

        self.log.logging("TransportZigpy", "Debug", "New device 0x%04x (%s) joined the network" %(nwk, ieee), "%04x" % nwk)

        # Not all stacks send a ZDO command when a device joins so the last_seen should
        # be updated
        dev.last_seen = datetime.now(UTC)

        # Cancel all pending requests for the device
        dev._concurrent_requests_semaphore.cancel_waiting(
            zigpy.exceptions.DeliveryError("Device has re-joined the network")
        )

    if dev.nwk != nwk:
        dev.nwk = nwk
        _update_nkdids_if_needed(self, ieee, dev.nwk )
        self.log.logging("TransportZigpy", "Debug", "Device %s changed id (0x%04x => 0x%04x)" %(ieee, dev.nwk, nwk), "%04x" % nwk)

    super(type(self),self).handle_join(nwk, ieee, parent_nwk, handle_rejoin=handle_rejoin)


def get_device_ieee(self, nwk):
    """
    Return the IEEE address for a device identified by its NWK address.

    Intended to be called from the plugin layer, which passes NWK addresses
    as hex strings (e.g. '1a2b').

    Args:
        nwk: A hex string representing the 16-bit NWK address.

    Returns:
        A 16-character lowercase hex string representing the IEEE (EUI64)
        address (e.g. '0123456789abcdef'), or None if the device is not
        found in the zigpy database.
    """
    try:
        dev = super(type(self),self).get_device( nwk=int(nwk,16))
        LOGGER.debug("AppZnp get_device  nwk: %s returned %s" %( nwk, dev))
        
    except KeyError:
        LOGGER.debug("AppZnp get_device raise KeyError nwk: %s !!" %( nwk))
        return None
    
    if dev.ieee:
        return "%016x" % zigpy_t.uint64_t.deserialize(dev.ieee.serialize())[0]
    return None


def handle_leave(self, nwk, ieee):
    """
    Handle a device leave event.

    Overrides ControllerApplication.handle_leave() to notify the plugin layer
    in addition to the standard zigpy processing.

    get it handled by plugin and do the cleanup first (via 0x8048), then 
    calls the upstream handle_leave().

    Args:
        nwk: The 16-bit NWK address of the departing device.
        ieee: The IEEE (EUI64) address of the departing device.
    """
    self.log.logging("TransportZigpy", "Debug","handle_leave (0x%04x %s)" %(nwk, ieee), "%04x" % nwk)
    plugin_frame = build_plugin_8048_frame_content(self, ieee)
    self.callBackFunction(plugin_frame)

    super(type(self),self).handle_leave(nwk, ieee)
    

def handle_relays(self, nwk, relays) -> None:
    """
    Handle receipt of a source-routing relay list for a device.

    Overrides ControllerApplication.handle_relays() with logging, then
    delegates to the upstream implementation. Until the plugin's devices are
    pre-loaded, the relays of a device not in zigpy's table are ignored:
    Z-Stack sends them as soon as the network is up, and upstream would report
    each device as unknown. The next relay list of the device is taken.

    Args:
        nwk:    The 16-bit NWK address of the device whose relay list was
                received.
        relays: The list of NWK addresses of intermediate relay devices.
    """
    self.log.logging("TransportZigpy", "Debug","handle_relays (0x%04x %s)" %(nwk, str(relays)), "%04x" % nwk)
    if not _devices_preloaded(self) and not any(dev.nwk == nwk for dev in self.devices.values()):
        self.log.logging("TransportZigpy", "Debug", "handle_relays 0x%04x ignored, devices not pre-loaded yet" % nwk, "%04x" % nwk)
        return
    super(type(self),self).handle_relays(nwk, relays)


def _devices_preloaded(self) -> bool:
    """True once initialize() has put the plugin's devices in zigpy's table."""
    return getattr(self, "devices_preloaded", False)


async def _discover_unknown_device(self, nwk) -> None:
    """
    Ask the network for the IEEE address of a device with an unknown NWK address.

    Overrides ControllerApplication._discover_unknown_device(), which upstream
    starts as a task for a relay list or a packet of an unknown device. Until
    the plugin's devices are pre-loaded every device is unknown, so nothing is
    sent. The coordinator may not be in the table either: the broadcast would
    fail on its own lookup, and zigpy (2.4.0 on) logs a failed task as an Error
    with its traceback, out of reach of _zigpy_loop_exception_handler()
    (zigpyThread.py).

    Args:
        nwk: The 16-bit NWK address to resolve.
    """
    if not _devices_preloaded(self):
        self.log.logging("TransportZigpy", "Debug", "discovery of 0x%04x skipped, devices not pre-loaded yet" % nwk)
        return
    await super(type(self),self)._discover_unknown_device(nwk)


async def permit_gp(self, time_s: int) -> None:
    """
    Open or close (time_s=0) the Green Power commissioning window.

    Overrides ControllerApplication.permit_gp() (zigpy > 2.3.0) to make Green
    Power opt-in. Upstream permit() calls permit_gp() first on every permit
    join, network-wide even when node= targets one router; permit_ncp() does
    not, so deCONZ calls it explicitly (workerLoop.py PERMIT-TO-JOIN).

    - 'GreenPowerEnable' set: delegates to the upstream implementation.
    - Not set: opening is dropped, so no proxy commissioning broadcast is
      sent. Closing is passed on only while a window is open (the setting
      changed while it was open), so the startup permit(0) stays silent.

    Args:
        time_s: Window duration in seconds, 0 to close it.
    """
    green_power = getattr(self, "green_power", None)
    if green_power is None:
        # zigpy without Green Power support
        return

    if not self.pluginconf.pluginConf.get("GreenPowerEnable") and (time_s or not green_power.is_commissioning):
        self.log.logging("TransportZigpy", "Debug", "permit_gp(%s) skipped, Green Power not enabled" % time_s)
        if time_s:
            # Shown on Admin → Provisioning: pairing is open, Green Power commissioning is not
            report_gp_window(self, GP_WINDOW_DISABLED, time_s)
        return

    if time_s:
        self.log.logging("TransportZigpy", "Status", "++ opening Green Power commissioning for %s seconds" % time_s)
    else:
        self.log.logging("TransportZigpy", "Status", "++ closing Green Power commissioning")

    await super(type(self),self).permit_gp(time_s)
    report_gp_window(self, GP_WINDOW_OPENED if time_s else GP_WINDOW_CLOSED, time_s)


async def open_gp_commissioning(self, time_s: int) -> None:
    """
    Open or close (time_s=0) Green Power commissioning only, from the Green
    Power page of Admin > Provisionning (PERMIT-GP, workerLoop.py).

    Unlike permit_gp(), which zigpy's permit() calls on every Zigbee permit
    join, this is an explicit request: 'GreenPowerEnable' does not gate it,
    and the Zigbee network is not opened.
    """
    green_power = getattr(self, "green_power", None)
    if green_power is None:
        self.log.logging("TransportZigpy", "Error", "Green Power commissioning not available: zigpy without Green Power support",
                         None, {"Error code": "GPWINDOW-OPEN-01"})
        return

    if time_s:
        self.log.logging("TransportZigpy", "Status", "++ opening Green Power commissioning only for %s seconds" % time_s)
    else:
        self.log.logging("TransportZigpy", "Status", "++ closing Green Power commissioning")

    await super(type(self), self).permit_gp(time_s)
    report_gp_window(self, GP_WINDOW_OPENED if time_s else GP_WINDOW_CLOSED, time_s)


def gp_packet_received(self, packet) -> None:
    """
    A Green Power frame (GPDF), received by the coordinator or tunneled by a proxy.

    Overrides ControllerApplication.gp_packet_received() (zigpy > 2.3.0),
    where every GPDF converges, to report it to the Green Power pairing feed
    (greenPower.report_gp_packet(), which never raises) before zigpy handles it.
    """
    report_gp_packet(self, packet)
    super(type(self), self).gp_packet_received(packet)


def measure_execution_time(func):
    def wrapper(self, packet):
        t_start = None
        if self.pluginconf.pluginConf.get("ZigpyReactTime", False):
            t_start = int(1000 * time.time())

        try:
            func(self, packet)

        finally:
            try:
                if t_start:
                    t_end = int(1000 * time.time())
                    t_elapse = t_end - t_start
                    self.statistics.add_rxTiming(t_elapse)  
                    self.log.logging("TransportZigpy", "Log", f"| (packet_received) | {t_elapse} | {packet.src.address.serialize()[::-1].hex()} | {packet.profile_id} | {packet.lqi} | {packet.rssi} |")
            except Exception as e:
                self.log.logging("TransportZigpy", "Error", f"Error in measure_execution_time: {e}") 
            
    return wrapper


# ---------------------------------------------------------------------------
# Helper: unpack the fields we care about from a ZigbeePacket
# ---------------------------------------------------------------------------
def _unpack_packet(packet):
    """Return a plain dict of the scalar fields used by the routing logic."""
    return {
        "sender":    packet.src.address.serialize()[::-1].hex(),
        "addr_mode": int(packet.src.addr_mode) if packet.src.addr_mode is not None else None,
        "profile":   int(packet.profile_id)    if packet.profile_id  is not None else None,
        "cluster":   int(packet.cluster_id)    if packet.cluster_id  is not None else None,
        "src_ep":    int(packet.src_ep)        if packet.src_ep      is not None else None,
        "dst_ep":    int(packet.dst_ep)        if packet.dst_ep      is not None else None,
        "source_route":   packet.source_route,
        "dst_addressing": packet.dst.addr_mode if packet.dst else None,
    }


# ---------------------------------------------------------------------------
# Helper: build a human-readable summary for log lines
# ---------------------------------------------------------------------------
def _pkt_summary(f, hex_message):
    return (
        f"{f['sender']}  profile={f['profile']:04x}  cluster={f['cluster']:04x}"
        f"  srcEp={f['src_ep']:02x}  dstEp={f['dst_ep']:02x}  msg={hex_message}"
    )


# ---------------------------------------------------------------------------
# Helper: handle clusters that need both a plugin frame and upstream delivery
# ---------------------------------------------------------------------------
def _handle_zdo_cluster(self, cluster, sender, hex_message, packet):
    """
    Build the appropriate plugin frame for a ZDO-management cluster,
    deliver it, forward to upstream, and return True so the caller
    can exit early.
    """
    if cluster == CLUSTER_MGMT_PERMIT_JOIN_RSP:
        frame = build_plugin_8014_frame_content(self, sender, hex_message)
        tag   = "0x8036 (Mgmt_Permit_Join_rsp)"
    elif cluster == CLUSTER_MGMT_LEAVE_RSP:
        frame = build_plugin_8047_frame_content(self, sender, hex_message)
        tag   = "0x8034 (Mgmt_Leave_rsp)"
    else:
        return False  # not a cluster we own here

    self.log.logging("TransportZigpy", "Debug", f"packet_received {tag}: {hex_message}", sender)
    self.callBackFunction(frame)
    super(type(self), self).packet_received(packet)
    return True


# ---------------------------------------------------------------------------
# Helper: keep zigpy's Device.rssi in step with the packet handed to the plugin
# ---------------------------------------------------------------------------
def _refresh_device_rssi(self, packet):
    """
    Copy the packet's RSSI onto zigpy's Device record.

    zigpy refreshes Device.rssi in its own packet_received(), which a ZCL
    packet from a device never reaches (the plugin owns the response, see
    step 5a), or reaches only after the plugin frame is queued (step 5b).
    decode8002 reads Device.rssi through get_device_rssi() for every ZCL
    frame, so without this RollingRSSI repeats the RSSI of an older packet.
    """
    if packet.rssi is None or packet.src.addr_mode != zigpy_t.AddrMode.NWK:
        return

    try:
        dev = super(type(self), self).get_device(None, packet.src.address)
    except KeyError:
        return
    dev.rssi = packet.rssi


# ---------------------------------------------------------------------------
# Helper: a device that sends a frame is reachable
# ---------------------------------------------------------------------------
def _sender_is_reachable(self, packet):
    """
    Clear the "not reachable" mark of the device that sent the packet.

    The mark makes transport_request() drop the requests queued for the device (see
    is_skipped_as_not_reachable()). It is read and written in the zigpy loop only,
    where packet_received() runs as well. Nothing is logged: a device that is heard may still
    not receive, only an acknowledgement tells (see mark_reachable()).
    """
    transport = getattr(self, 'zigpy_running_ref', None)
    if transport is None or not transport._currently_not_reachable or packet.src.addr_mode != zigpy_t.AddrMode.NWK:
        return

    try:
        dev = super(type(self), self).get_device(None, packet.src.address)
    except KeyError:
        return
    clear_not_reachable(transport, str(dev.ieee))


# ---------------------------------------------------------------------------
# Helper: Green Power frames only zigpy must see
# ---------------------------------------------------------------------------
def _is_green_power_for_zigpy_only(packet):
    """
    True for the Green Power frames that must not reach the plugin decoder:

    - GPDFs tunneled by a proxy (GP Notification / Commissioning Notification,
      profile a1e0, cluster 0x0021, ep 242). zigpy decrypts them, drops
      duplicates and checks the frame counter. The plugin would take them as
      raw frames from the GPD alias or from the proxy NWK.
    - A sink's Device_annce of a GPD alias, whose IEEE is ff:ff:ff:ff:ff:ff:ff:ff
      (GP spec A.3.6.3.4.2). The plugin would record a device with that IEEE
      and start interviewing the alias.
    """
    if zgp_tunneling is not None and zgp_tunneling.is_gp_tunnel_packet(packet):
        return True

    if packet.dst_ep != zigpy.zdo.ZDO_ENDPOINT or packet.cluster_id != zdo_types.ZDOCmd.Device_annce:
        return False

    # TSN (1) + NWKAddr (2) + IEEEAddr (8) + Capability (1)
    return packet.data.serialize()[3:11] == GP_ALIAS_ANNCE_IEEE


# ---------------------------------------------------------------------------
# Helper: give the plugin a NWK source address, never an IEEE one
# ---------------------------------------------------------------------------
def _with_nwk_source(self, packet):
    """
    Return the packet with its IEEE source address replaced by the device's NWK address.

    The plugin keys every device by its NWK address: decode8002 takes a
    16-hex-digit IEEE source for an unknown NwkId and drops the frame, and the
    ZDO request decoders put it where a NWK address belongs. Some radios report
    an IEEE source: zigpy-deconz maps the firmware's IEEE and NWK_AND_IEEE
    modes to AddrMode.IEEE (seen with a ConBee III and an ESP32 ZBOSS end
    device, espressif/arduino-esp32#12520).

    The NWK address comes from zigpy, then from the plugin database. A device
    neither knows keeps its IEEE source, as before.
    """
    if packet.src is None or packet.src.addr_mode != zigpy_t.AddrMode.IEEE:
        return packet

    ieee = packet.src.address
    nwk = None
    try:
        nwk = super(type(self), self).get_device(ieee=ieee).nwk
    except KeyError:
        if self.callBackGetDevice:
            found = self.callBackGetDevice("%016x" % zigpy_t.uint64_t.deserialize(ieee.serialize())[0], None)
            if found is not None:
                nwk = zigpy_t.NWK(found[0])

    if nwk is None:
        self.log.logging("TransportZigpy", "Debug", f"packet_received IEEE source {ieee} unknown, kept as is")
        return packet

    self.log.logging("TransportZigpy", "Debug", f"packet_received IEEE source {ieee} → NWK {nwk}", "%04x" % nwk)
    return packet.replace(src=zigpy_t.AddrModeAddress(addr_mode=zigpy_t.AddrMode.NWK, address=nwk))


def _source_nwkid(packet):
    """The nwkid a packet comes from, as the plugin writes it. None when the source is an IEEE address."""
    if packet.src is None or packet.src.addr_mode != zigpy_t.AddrMode.NWK:
        return None
    return packet.src.address.serialize()[::-1].hex()


@measure_execution_time
def packet_received(self, packet: zigpy_t.ZigbeePacket) -> None:
    """
    Process an incoming Zigbee packet and route it to the plugin and/or zigpy.

    Overrides ControllerApplication.packet_received() to implement
    plugin-specific frame routing before (and sometimes instead of) passing
    the packet to the upstream zigpy stack.

    Routing (in order):

    1. Always write to capture log.
    1b. Green Power tunnels and GPD alias Device_annce → upstream only,
        return (see _is_green_power_for_zigpy_only()).
    2. ZDO / coordinator packets → upstream only, then return.
    3. Mgmt_Permit_Join_rsp (0x8036) → plugin 0x8014 + upstream, return.
    4. Mgmt_Leave_rsp       (0x8034) → plugin 0x8047 + upstream, return.
    5. All others            → plugin 0x8002 frame.
       5a. ZCL (profile 0x0104) from a non-coordinator → plugin owns the
           response; return without calling upstream.
       5b. Everything else → also call upstream.
    """
    self.log.logging("TransportZigpy", "Debug", "packet_received %s" %(packet), _source_nwkid(packet))

    # Notify the watchdog that the stack is alive.
    # zigpy_heartbeat_activity() expects the ZigpyTransport instance,
    # not self (which is the App_* object).
    _transport = getattr(self, 'zigpy_running_ref', None)
    if _transport is not None and getattr(_transport, 'zigpy_loop', None) is not None:
        now = _transport.zigpy_loop.time()
        _transport._last_activity = now
        _transport._last_heartbeat = now
    else:
        self.log.logging("TransportZigpyStack", "Debug", "packet_received: zigpy_running_ref not set — heartbeat skipped")

    # The plugin works with NWK addresses only
    packet = _with_nwk_source(self, packet)

    # Before the frame is queued: the answers of the plugin must not be dropped
    _sender_is_reachable(self, packet)

    sender = packet.src.address.serialize()[::-1].hex()
    addr_mode = int(packet.src.addr_mode) if packet.src.addr_mode is not None else None
    profile = int(packet.profile_id) if packet.profile_id is not None else None
    cluster = int(packet.cluster_id) if packet.cluster_id is not None else None
    src_ep = int(packet.src_ep) if packet.src_ep is not None else None
    dst_ep = int(packet.dst_ep) if packet.dst_ep is not None else None
    source_route = packet.source_route

    if source_route:
        self.log.logging("trackReceivedRoute", "Log", f"packet_received from {sender} via {source_route}", sender)

    # ── 1. Unpack fields ────────────────────────────────────────────────────
    f = _unpack_packet(packet)
    message = packet.data.serialize()
    hex_msg = binascii.hexlify(message).decode("utf-8")

    if f["source_route"]:
        self.log.logging( "trackReceivedRoute", "Log", f"packet_received from {f['sender']} via {f['source_route']}", f["sender"] )

    self.log.logging(
        "TransportZigpy", "Debug",
        f"packet_received - src={f['sender']}  {f['profile']}  {f['cluster']}"
        f"  srcEp={f['src_ep']}  dstEp={f['dst_ep']}  msg={hex_msg}"
        f"  dst_addr_mode={f['dst_addressing']}", f["sender"]
    )

    write_capture_rx_frames( self, packet.src, f["profile"], f["cluster"], f["src_ep"], f["dst_ep"], message, hex_msg, f["dst_addressing"], )

    # ── 1b. Green Power → upstream only
    if _is_green_power_for_zigpy_only(packet):
        self.log.logging( "TransportZigpy", "Debug", f"packet_received Green Power, zigpy only: {_pkt_summary(f, hex_msg)}", f["sender"] )
        super(type(self), self).packet_received(packet)
        return

    upstream_called = False

    # ── 2. ZDO / coordinator → upstream only
    is_zdo = zigpy.zdo.ZDO_ENDPOINT in (packet.src_ep, packet.dst_ep)
    if f["sender"] == COORDINATOR_NWK or is_zdo:
        self.log.logging( "TransportZigpy", "Debug", f"packet_received from coordinator/ZDO: {_pkt_summary(f, hex_msg)}", f["sender"] )
        super(type(self), self).packet_received(packet)
        upstream_called = True

    # ── 3 & 4. Management clusters → plugin frame + upstream
    if _handle_zdo_cluster(self, f["cluster"], f["sender"], hex_msg, packet):
        return

    # ── 5. General device packet → plugin 0x8002 frame
    packet.lqi = int(packet.lqi or 0x00)
    effective_profile = 0x0000 if (f["src_ep"] == f["dst_ep"] == 0x00) else f["profile"]

    if effective_profile and f["cluster"]:
        self.log.logging( "TransportZigpy", "Debug", f"packet_received device: {_pkt_summary(f, hex_msg)}  lqi={packet.lqi}", f["sender"] )

    # Before the frame is queued: decode8002 reads the RSSI from zigpy's Device
    _refresh_device_rssi(self, packet)

    plugin_frame = build_plugin_8002_frame_content(
        self, f["sender"],
        effective_profile, f["cluster"],
        f["src_ep"], f["dst_ep"],
        message, packet.lqi,
        src_addrmode=f["addr_mode"],
    )
    self.log.logging( "TransportZigpy", "Debug", f"packet_received Sender: {f['sender']} frame for plugin: {plugin_frame}", f["sender"] )
    self.callBackFunction(plugin_frame)

    # ── 5a. ZCL from a non-coordinator: plugin owns the ZCL response
    if effective_profile == PROFILE_ZHA and f["sender"] != COORDINATOR_NWK:
        return

    # ── 5b. Let zigpy process everything else if not yet sent to upstream
    if not upstream_called:
        super(type(self), self).packet_received(packet)

 
def _update_nkdids_if_needed( self, ieee, new_nwkid ):
    if not isinstance(self, ZigpyTransport):
        return
    _ieee = "%016x" % zigpy_t.uint64_t.deserialize(ieee.serialize())[0]
    _nwk = new_nwkid.serialize()[::-1].hex()
    self.callBackUpdDevice(_ieee, _nwk)


def get_zigpy_version(self):
    # This is a fake version number. This is just to inform the plugin that we are using ZNP over Zigpy
    LOGGER.debug("get_zigpy_version fake version number. !!")
    return self.version


def get_device_with_address( self, address: zigpy_t.AddrModeAddress ) -> zigpy.device.Device:
    """Gets a `Device` object using the provided address mode address."""

    if address.addr_mode == zigpy_t.AddrMode.NWK:
        return self.get_device(nwk=address.address)

    elif address.addr_mode == zigpy_t.AddrMode.IEEE:
        return self.get_device(ieee=address.address)

    else:
        raise ValueError(f"Invalid address: {address!r}")


async def register_specific_endpoints(self):
    """
    Registers all necessary endpoints.
    The exact order in which this method is called depends on the radio module.
    """

    # Endpoint configurations
    endpoint_configs = {
        "Wiser2": (0x03, [zigpy.zcl.clusters.general.Basic.cluster_id, zigpy.zcl.clusters.hvac.Thermostat.cluster_id], []),
        "Livolo": (0x08, [zigpy.zcl.clusters.general.Basic.cluster_id, zigpy.zcl.clusters.general.OnOff.cluster_id], [zigpy.zcl.clusters.security.IasZone.cluster_id]),
        "Orvibo": (0x0a, [zigpy.zcl.clusters.general.Basic.cluster_id], []),
        "Wiser": (0x0b, [zigpy.zcl.clusters.general.Basic.cluster_id, zigpy.zcl.clusters.hvac.Thermostat.cluster_id], []),
        "Terncy": (0x6e, [zigpy.zcl.clusters.general.Basic.cluster_id], []),
        "Konke": (0x15, [zigpy.zcl.clusters.general.Basic.cluster_id, zigpy.zcl.clusters.general.OnOff.cluster_id], [zigpy.zcl.clusters.security.IasZone.cluster_id]),
    }

    # Iterate through endpoint configurations
    for plugin, (endpoint, input_clusters, output_clusters) in endpoint_configs.items():
        if plugin in self.pluginconf.pluginConf and self.pluginconf.pluginConf[plugin]:
            self.log.logging("TransportZigpy", "Status", f"++ Adding {plugin} Endpoint 0x{endpoint:x}")
            await self.add_endpoint(
                zdo_types.SimpleDescriptor(
                    endpoint=endpoint,
                    profile=zigpy.profiles.zha.PROFILE_ID,
                    device_type=zigpy.profiles.zll.DeviceType.CONTROLLER,
                    device_version=0b0000,
                    input_clusters=input_clusters,
                    output_clusters=output_clusters,
                )
            )


def do_retrieve_backup( self ):
    from Modules.zigpyBackup import handle_zigpy_retreive_last_backup
    
    LOGGER.debug("Retreiving last backup")
    return handle_zigpy_retreive_last_backup( self )


async def network_interference_scan(self):

    self.log.logging( "NetworkEnergy", "Debug", "network_interference_scan")
    
    # Each scan period is 15.36ms. Scan for at least 200ms (2^4 + 1 periods) to
    # pick up WiFi beacon frames.
    results = await self.energy_scan( channels=zigpy_t.Channels.ALL_CHANNELS, duration_exp=4, count=1 )
    
    self.log.logging( "NetworkEnergy", "Debug", "Network Energly Level Report: %s" % results)

    _filename = Path( self.pluginconf.pluginConf["pluginReports"] ) / ("NetworkEnergy-v3-" + "%02d.json" % self.HardwareID)
    if os.path.isdir( Path(self.pluginconf.pluginConf["pluginReports"]) ):

        nbentries = 0
        if os.path.isfile(_filename):
            with open(_filename, "r") as fin:
                data = fin.read().splitlines(True)
                nbentries = len(data)

        with open(_filename, "w") as fout:
            # we need to short the list by todayNumReports - todayNumReports - 1
            maxNumReports = self.pluginconf.pluginConf["numTopologyReports"]
            start = (nbentries - maxNumReports) + 1 if nbentries >= maxNumReports else 0
            self.log.logging( "NetworkEnergy", "Log", "Rpt max: %s , New Start: %s, Len:%s " % (maxNumReports, start, nbentries))

            if nbentries != 0:
                fout.write("\n")
                fout.writelines(data[start:])
            fout.write("\n")
            json.dump(build_json_to_store(self, results), fout)
    else:
        self.log.logging( "NetworkEnergy", "Error", "Unable to get access to directory %s, please check PluginConf.txt" % (
            self.pluginconf.pluginConf["pluginReports"]) )


def build_json_to_store(self, scan_result):
    """Build the energy report in a format to be stored and used by WebUI"""

    timestamp = int(time.time())

    self.log.logging("TransportZigpy", "Log", "Energy scan result:")

    router = {
        "_NwkId": "0000",
        "MeshRouters": [ {
            "_NwkId": "0000",
            "ZDeviceName": "Zigbee Coordinator",
            "Tx": 0,
            "Fx": 0,
            "Channels": scan_channel( self, scan_result )
        }]
    }
    return {timestamp: [ router, ] }


def scan_channel( self, scan_result ):
    list_channels = []
    for channel, value in scan_result.items():
        percentage = 100 * value / 255
        self.log.logging("TransportZigpy", "Log", f"  [{channel}] : {percentage:.2f}%")
        list_channels.append(  { "Channel": str(channel), "Level": int(value)} )
        
    return list_channels


def is_zigpy_topology_in_progress(self):
    zigpy_topology = self.topology
    return zigpy_topology._scan_task is not None and not zigpy_topology._scan_task.done()


def get_device_rssi(self, z4d_ieee=None, z4d_nwk=None):
    """ retreive RSSI of the device nwk or ieee """

    try:
        nwk = zigpy_t.NWK.convert(z4d_nwk)
        dev = super(type(self),self).get_device(None, nwk)
        return dev.rssi
    except KeyError:
        return None

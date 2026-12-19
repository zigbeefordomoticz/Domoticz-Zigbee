#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Implementation of Zigbee for Domoticz plugin.
#
# This file is part of Zigbee for Domoticz plugin. https://github.com/zigbeefordomoticz/Domoticz-Zigbee
# (C) 2015-2024
#
# Initial authors: deufo & pipiche38
#
# SPDX-License-Identifier:    GPL-3.0 license

"""
Module : LoggingManagement.py

Description:
    Provides structured, thread-safe logging management for the Zigbee for Domoticz plugin.

    This module implements a dedicated logging thread that decouples log emission from
    the calling threads, ensuring that logging never blocks plugin execution. Log events
    are enqueued with a monotonic counter to guarantee strict FIFO ordering, then
    processed by a background thread that routes them to Domoticz APIs and/or a
    rotating log file depending on configuration.

    Key features:
        - Asynchronous logging via a PriorityQueue and dedicated background thread
        - Per-module and per-thread debug filtering controlled by plugin configuration
        - Persistent error history stored as JSON, with automatic rotation and cleanup
        - Configurable log rotation (time-based or size-based) using Python's logging handlers
        - Fine-grained logging level control for zigpy and its transport backends
          (ZNP, EZSP, zigate, deCONZ, BLZ) via plugin configuration flags

Dependencies:
    - Modules.domoticzAbstractLayer: domoticz_log_api, domoticz_error_api, domoticz_status_api

Constants:
    LOG_ERROR_HISTORY       Prefix for the JSON error history filename
    LOG_FILE                Prefix for the rotating plugin log filename
    LOG_MAX_ERRORS_PER_SESSION  Maximum number of errors stored per plugin session
    LOG_MAX_SESSIONS        Maximum number of plugin sessions retained in error history
    LOG_RETENTION_SECONDS   Age threshold in seconds after which old history entries are purged
    THREAD_GROUP            Mapping of logical thread group names to thread name patterns
"""

import contextlib
import itertools
import inspect
import json
import logging
import os
import sys
import os.path
import threading
import time
import traceback
from collections import deque
from collections.abc import Mapping
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler
from pathlib import Path
from queue import PriorityQueue

from Modules.domoticzAbstractLayer import (domoticz_error_api,
                                           domoticz_log_api,
                                           domoticz_status_api)

LOG_ERROR_HISTORY = "PluginZigbee_log_error_history_"
LOG_FILE = "PluginZigbee_"

LOG_MAX_ERRORS_PER_SESSION = 20
LOG_MAX_SESSIONS = 5
LOG_RETENTION_SECONDS = 7 * 24 * 3600  # 7 days
BROADCAST_NWKIDS = ("fffb", "fffc", "fffd", "ffff")  # Not a device: low power routers, routers, rx on when idle, all
JSON_SAFE_MAX_DEPTH = 12  # Recursion guard for json_safe(); device entries are far shallower

# What an error says about its device. Named one by one: a device entry also holds what must not
# reach a history attached to public issues (IAS_KEYPAD has the PIN codes of an alarm keypad).
DEVICE_INFOS_ATTRIBUTES = (
    "IEEE", "ZDeviceName", "Model", "Manufacturer", "Manufacturer Name", "ZDeviceID", "ProfileID",
    "DeviceType", "LogicalType", "MacCapa", "PowerSource", "Type", "Version", "CertifiedDevice", "ConfigSource",
    "App Version", "Stack Version", "HW Version", "ZCL Version", "SWBUILD_1", "SWBUILD_2", "SWBUILD_3",
    "Status", "Health", "Battery", "LQI", "RSSI", "RIA", "Param",
)

# Names must match the Thread(name=...) of each thread exactly: a ThreadXxx filter
# turned on with a name no thread carries silences every debug line.
THREAD_GROUP = {
    "Domoticz": [ "MainThread", ],
    "Communication": [ "ZiGateSerial_%s", "ZiGateTCPIP_%s", "ZigpyCommunication_%s", ],
    "Forwarder": [ "ZiGateForwarder_%s", "ZigpyForwarder_%s", ],
    "Writer": [ "ZiGateWriter_%s", ],
}


class _ReopenWhenRemovedMixin:
    """
    Reopen the plugin log file when it was removed or replaced on disk, as logging.handlers.WatchedFileHandler does.

    A rotating handler keeps writing to the file it opened: once that file is deleted by hand, every line goes to
    the deleted file until the next rotation or plugin restart, and the WebUI has no log to offer. Checking the
    path before each line brings the file back with the next line.
    Handler.handle() holds the handler lock around emit(), so the check is safe from every thread logging here.
    """

    _file_id = None

    def _open(self):
        stream = super()._open()
        stat = os.fstat(stream.fileno())
        self._file_id = (stat.st_dev, stat.st_ino)
        return stream

    def _file_was_removed(self):
        try:
            stat = os.stat(self.baseFilename)
        except FileNotFoundError:
            return True
        except OSError:
            # Cannot tell (permissions, I/O error): keep writing where we are
            return False
        return (stat.st_dev, stat.st_ino) != self._file_id

    def emit(self, record):
        if self.stream is not None and self._file_was_removed():
            with contextlib.suppress(OSError):
                self.stream.close()
            # FileHandler.emit() opens the file again, at its path, when there is no stream
            self.stream = None
        super().emit(record)


class _ReopeningTimedRotatingFileHandler(_ReopenWhenRemovedMixin, TimedRotatingFileHandler):
    pass


class _ReopeningRotatingFileHandler(_ReopenWhenRemovedMixin, RotatingFileHandler):
    pass


class LoggingManagement:
    """
    Manages all logging activity for the Zigbee for Domoticz plugin.

    Log events are submitted via the `logging()` method from any thread. They are
    placed on an internal PriorityQueue and consumed by a dedicated background thread,
    which routes each event to the appropriate output (Domoticz log API, status API,
    error API, or a rotating file handler) based on log type, module, and configuration.

    Error events are additionally persisted to a JSON history file on disk, which
    survives plugin restarts and is used to surface recurring issues in the UI.

    Attributes:
        pluginconf:             Plugin configuration object, provides access to pluginConf dict.
        PluginHealth:           Dict tracking the current health status text of the plugin.
        HardwareID:             Domoticz hardware ID, used to namespace log files and threads.
        ListOfDevices:          Reference to the active device registry, used to enrich error context.
                                See loggingUpdateListOfDevices().
        permitTojoin:           Current permit-to-join state, included in error context snapshots.
        FirmwareVersion:        Coordinator firmware version, recorded in error history.
        FirmwareMajorVersion:   Coordinator firmware major version, recorded in error history.
        PluginVersion:          What identifies the running plugin - version, revision and
                                certified database version - recorded in error history.
        LogErrorHistory:        In-memory dict of persisted error history, loaded from and written to disk.
        threadLogConfig:        Mapping of thread names to their logical group (e.g. Communication, Forwarder).

    Thread safety:
        All public logging calls are safe to call from any thread. The internal queue
        serialises all log processing onto the single background logging thread.

    Usage:
        # Initialise (typically in plugin onStart)
        self.log = LoggingManagement(pluginconf, PluginHealth, HardwareID, ListOfDevices, permitTojoin)
        self.log.openLogFile()

        # Emit a log message from anywhere
        self.log.logging("MyModule", "Log", "Something happened")
        self.log.logging("MyModule", "Error", "Something went wrong", nwkid="1234")

        # Shutdown (typically in plugin onStop)
        self.log.closeLogFile()
    """
    
    def __init__(self, pluginconf, PluginHealth, HardwareID, ListOfDevices, permitTojoin):
        self._newError = False
        self.LogErrorHistory = {}
        self.pluginconf = pluginconf
        self.PluginHealth = PluginHealth
        self.HardwareID = HardwareID
        self.ListOfDevices = ListOfDevices
        self.permitTojoin = permitTojoin
        self.FirmwareVersion = None
        self.FirmwareMajorVersion = None
        self.PluginVersion = None
        self.logging_running = True
        self.logging_queue = None
        self.logging_thread = None
        self._startTime = int(time.time())
        self._log_counter = itertools.count(1)  # Ordering Queue
        self._logging_failures = set()  # Causes already reported by _catch_error_event()

        self.debugZigpy = None
        self.debugZNP = None
        self.debugEZSP = None
        self.debugBLZ = None
        self.debugZigate = None
        self.debugdeconz = None
        
        self._thread_filter = set()
        self.reload_debug_settings = True

        self._plugin_file_logger = logging.getLogger("Z4D.plugin.%s" % self.HardwareID)
        start_logging_thread(self)

        # Thread log filter configuration
        self.threadLogConfig = {
            (thread % HardwareID if "%s" in thread else thread): group
            for group, threads in THREAD_GROUP.items()
            for thread in threads
        }
        
    def reset_new_error(self):
        self._newError = False


    def is_new_error(self):
        return bool(self._newError and bool(self.LogErrorHistory))


    def zigpy_login(self):
        self.reload_debug_settings = False

        _configure_debug_mode(self, "Zigpy", configure_zigpy_loggers)
        _configure_debug_mode(self, "ZigpyZNP", configure_zigpy_znp_loggers)
        _configure_debug_mode(self, "ZigpyEZSP", configure_zigpy_ezsp_loggers)
        _configure_debug_mode(self, "ZigpyZigate", configure_zigpy_zigate_loggers)
        _configure_debug_mode(self, "ZigpydeCONZ", configure_zigpy_deconz_loggers)
        _configure_debug_mode(self, "ZigpyBLZ", configure_zigpy_blz_loggers)
        
        default_mode = logging.INFO if self.pluginconf.pluginConf["ZigpyDefaultLoggingInfo"] else logging.WARNING

        for param in self.pluginconf.pluginConf:
            if 'Python/' in param:
                logger_name = param.split('/')[1]
                logger_name = logger_name.replace( '-', '.')
                mode = self.pluginconf.pluginConf[param]

                _set_logging_level = logging.DEBUG if mode == 1 else default_mode
                if logging.getLogger(logger_name).level != _set_logging_level:
                    logging.getLogger(logger_name).setLevel(_set_logging_level)
                    
        # Reuild the thread filter
        _rebuild_thread_filter(self)


    def loggingUpdatePluginVersion(self, Version):
        self.PluginVersion = Version
        session = _current_error_session(self)
        if session is not None:
            session["PluginVersion"] = Version


    def loggingUpdateFirmware(self, FirmwareVersion, FirmwareMajorVersion):
        if self.FirmwareVersion and self.FirmwareMajorVersion:
            return
        self.FirmwareVersion = FirmwareVersion
        self.FirmwareMajorVersion = FirmwareMajorVersion
        session = _current_error_session(self)
        if session is not None:
            session["FirmwareVersion"] = FirmwareVersion
            session["FirmwareMajorVersion"] = FirmwareMajorVersion


    def openLogFile(self):
        self.open_logging_mode()
        self.open_log_history()


    def open_logging_mode(self):
        if not self.pluginconf.pluginConf["enablePluginLogging"]:
            domoticz_status_api("Z4D Plugin logs are redirected to Domoticz log")
            return

        _pluginlogs = Path(self.pluginconf.pluginConf["pluginLogs"])
        _logfilename = _pluginlogs / (LOG_FILE + "%02d.log" % self.HardwareID)
        _backupCount = int(self.pluginconf.pluginConf.get("loggingBackupCount", 7))
        _maxBytes = int(self.pluginconf.pluginConf.get("loggingMaxMegaBytes", 0)) * 1024 * 1024

        domoticz_status_api("Z4D Please watch plugin logs into %s" % _logfilename)

        handler = (
            _ReopeningTimedRotatingFileHandler(_logfilename, when="midnight", interval=1, backupCount=_backupCount, encoding='utf-8')
            if _maxBytes == 0
            else _ReopeningRotatingFileHandler(_logfilename, maxBytes=_maxBytes, backupCount=_backupCount, encoding='utf-8')
        )
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)-8s:%(message)s"))

        # Remove any existing handlers on the root logger to avoid the ASCII fallback
        root_logger = logging.getLogger()
        root_logger.handlers.clear()
        
        root_logger.setLevel(logging.WARNING)  # Default level, can be overridden by zigpy loggers configuration
        root_logger.addHandler(handler)

        self._plugin_file_logger.handlers.clear()
        self._plugin_file_logger.setLevel(logging.DEBUG)
        self._plugin_file_logger.propagate = True
        

        _log_mode = self.pluginconf.pluginConf.get("PluginLogMode")
        if _log_mode in (0o640, 0o644):
            os.chmod(_logfilename, _log_mode)


    def open_log_history(self):
        _pluginlogs = Path( self.pluginconf.pluginConf["pluginLogs"] )
        jsonLogHistory = _pluginlogs / ( LOG_ERROR_HISTORY + "%02d.json" % self.HardwareID)
        try:
            handle = open(jsonLogHistory, "r", encoding="utf-8")
        except FileNotFoundError:
            domoticz_status_api("Log history not found, no error logged")
            return
        except OSError as e:
            domoticz_error_api("Failed to open log history %s: %s" % (jsonLogHistory, e))
            return
    
        with handle:
            try:
                history = json.load(handle)
                if not _is_error_history(history):
                    raise ValueError("unexpected content")
                self.LogErrorHistory = history

            except json.decoder.JSONDecodeError as e:
                loggingWriteErrorHistory(self)  # flush the file to avoid the error next startup
                domoticz_error_api("load Json LogErrorHistory poorly-formed %s, not JSON: %s" % (jsonLogHistory, e))

            except Exception as e:
                loggingWriteErrorHistory(self)  # flush the file to avoid the error next startup
                domoticz_error_api("load Json LogErrorHistory Error %s, not JSON: %s" % (jsonLogHistory, e))


    def loggingUpdateListOfDevices(self, ListOfDevices):
        """The device registry, once loaded: LoadDeviceList() replaces the one given at creation."""
        self.ListOfDevices = ListOfDevices


    def closeLogFile(self):
        if self.logging_thread is None:
            domoticz_error_api("closeLogFile - logging_thread is None")
            return

        self.logging_running = False
        if self.logging_queue is None:
            domoticz_error_api("closeLogFile - logging_queue is None")
            return

        if self.logging_queue:
            self.logging_queue.put([0, "QUIT"])
        if self.logging_thread:
            self.logging_thread.join()
        del self.logging_thread
        self.logging_thread = None
        del self.logging_queue
        self.logging_queue = None

        # Write to file
        loggingWriteErrorHistory(self)
        domoticz_log_api("Logging Thread shutdown")


    def loggingCleaningErrorHistory(self):
        """Forget the errors older than LOG_RETENTION_SECONDS, and the sessions left with none."""
        limit = time.time() - LOG_RETENTION_SECONDS

        for index in _numbered_keys(self.LogErrorHistory):
            session = self.LogErrorHistory[index]
            if "Time" in session:
                # old structure: the error itself, not a session of errors
                if _is_older_than(session, limit):
                    self.LogErrorHistory.pop(index)
                continue

            for entry in _numbered_keys(session):
                if _is_older_than(session[entry], limit):
                    session.pop(entry)
            if not _numbered_keys(session):
                self.LogErrorHistory.pop(index)

        if not _numbered_keys(self.LogErrorHistory):
            self.LogErrorHistory.clear()


    def loggingClearErrorHistory(self):
        self.LogErrorHistory.clear()
        self._newError = False


    def is_hidden_by_strict(self, nwkid):
        """
        Does MatchingNwkIdStrict hide the lines of this device?

        For the caller of a routine Log line, one per update of a device: logging() only filters Debug.
        """
        return bool(self.pluginconf.pluginConf["MatchingNwkIdStrict"]) and not _is_matching_nwkid(self, nwkid)


    def logging(self, module, logType, message, nwkid=None, context=None):

        try:
            thread_id = threading.current_thread().native_id
            # native_id exists since python 3.8.
        except AttributeError:
            thread_id = 0

        if logType == "Error":
            context = dict(context) if context else {}
            context["StackTrace"] = get_stack_trace()
                
        if isinstance( module, str):
            if _is_to_be_logged(self, logType, module):
                enqueue_logging( self, thread_id, module, logType, message, nwkid, context )

        elif isinstance( module, list):
            for module_instance in module:
                if _is_to_be_logged(self, logType, module_instance):
                    enqueue_logging( self, thread_id, module_instance, logType, message, nwkid, context )
                    break  # Log only once


def _is_to_be_logged(self, logType, module):
    
    # Always log if logType is Log, Status or Error, no matter the module, to avoid missing important information in Domoticz log or status
    if logType in ( "Log", "Status", "Error", "Warning"):
        return True

    # Debug mode, check if module is in debug list
    if module in self.pluginconf.pluginConf:
        if self.pluginconf.pluginConf[module]:
            return True
    else:
        # If module is not in pluginConf, log it to Domoticz log to inform user about missing configuration for this module, but only for debug logType to avoid flooding Domoticz log with unknown module in case of error logType
        domoticz_error_api("%s debug module unknown %s" % (module, module))
        return True
    
    # If not explicitly enabled, do not log
    return False


def enqueue_logging( self, thread_id, module, logType, message, nwkid, context ):
    if self.logging_thread and self.logging_queue:
        logging_tuple = [
            next(self._log_counter),
            str(threading.current_thread().name),
            str(thread_id),
            str(module),
            str(logType),
            str(message),
            str(nwkid) if nwkid else None,
            context,
        ]

        self.logging_queue.put(logging_tuple)
    else:
        domoticz_log_api("%s" % message)

def _logging_warning(self, thread_name, message, module, nwkid):

    if self.pluginconf.pluginConf["logThreadName"]:
        message = "[%17s] " %thread_name + "[%17s] " %module + "[%s]" % (nwkid or "") + message

    if self.pluginconf.pluginConf["enablePluginLogging"]:
        # Log to plugin log file
        self._plugin_file_logger.warning(message)
        
    # Log to Domoticz status
    domoticz_status_api(message)

def _logging_status(self, thread_name, message, module, nwkid):
    if self.pluginconf.pluginConf["logThreadName"]:
        message = "[%17s] " %thread_name + "[%17s] " %module + "[%s]" % (nwkid or "") + message

    if self.pluginconf.pluginConf["enablePluginLogging"]:
        # Log to plugin log file
        self._plugin_file_logger.info(message)

    # Log to Domoticz status
    domoticz_status_api(message)


def _logging_to_plugin_log(self, thread_name, message, module, nwkid):
    if self.pluginconf.pluginConf["logThreadName"]:
        message = "[%17s] " % thread_name + "[%17s] " % module + "[%s]" % (nwkid or "") + message

    if self.pluginconf.pluginConf["enablePluginLogging"]:
        # Log to plugin log file
        self._plugin_file_logger.info(message)
    else:
        # Log to Domoticz log
        domoticz_log_api(message)


def _debug_logging_filtering(self, thread_name, message, module, nwkid):
    """
    Write a Debug line, unless MatchingNwkId limits the log to other devices.

    A line without a device (no nwkid, or a broadcast address) cannot be matched: it is written too,
    as its module is enabled, unless MatchingNwkIdStrict asks for the selected devices only.
    """
    if _is_matching_nwkid(self, nwkid):
        _logging_to_plugin_log(self, thread_name, message, module, nwkid.lower() if nwkid else None)


def _is_matching_nwkid(self, nwkid):
    selected = [item.strip() for item in self.pluginconf.pluginConf["MatchingNwkId"].lower().split(",")]
    nwkid = nwkid.lower() if nwkid else None

    if "ffff" in selected:
        return True
    if nwkid is None or nwkid in BROADCAST_NWKIDS:
        return not self.pluginconf.pluginConf["MatchingNwkIdStrict"]
    return nwkid in selected


def loggingDirector(self, thread_name, logType, message, module, nwkid):
    if logType == "Log":
        _logging_to_plugin_log(self, thread_name, message, module, nwkid)

    elif logType == "Status":
        _logging_status(self, thread_name, message, module, nwkid)

    elif logType == "Warning":
        _logging_warning(self, thread_name, message, module, nwkid)


def loggingError(self, thread_name, message, module, nwkid, context):
    domoticz_error_api(message)
    self._newError = True

    # Log to file
    if self.pluginconf.pluginConf["enablePluginLogging"]:
        self._plugin_file_logger.error(" [%17s] " % thread_name + "[%17s] " %module + message)

    session = _current_error_session(self)
    if session is None:
        session = _open_error_session(self)
    else:
        session["LastLog"] += 1
    session[str(session["LastLog"])] = loggingBuildContext(self, thread_name, module, message, nwkid, context)

    # Too many errors for this plugin start, or too many plugin starts: the oldest go
    _keep_newest(session, LOG_MAX_ERRORS_PER_SESSION)
    _keep_newest(self.LogErrorHistory, LOG_MAX_SESSIONS)

    loggingWriteErrorHistory(self)


def _numbered_keys(entries):
    """
    The keys of the sessions of the error history, or of the errors of a session, oldest first.

    Both dicts also hold named keys ("LastLog", "StartTime", "PluginVersion"...): an entry
    is told by its key being a number, never by its position.
    """
    return sorted((key for key in list(entries) if key.isdigit()), key=int)


def _is_error_history(history):
    """Is it what loggingError() and loggingCleaningErrorHistory() can work on?"""
    if not isinstance(history, dict) or not isinstance(history.get("LastLog", 0), int):
        return False
    sessions = [history[index] for index in _numbered_keys(history)]
    return all(isinstance(session, dict) for session in sessions) and all(
        isinstance(session[entry], dict) for session in sessions for entry in _numbered_keys(session))


def _keep_newest(entries, count):
    for key in _numbered_keys(entries)[:-count]:
        entries.pop(key)


def _is_older_than(entry, limit):
    entry_time = entry.get("Time")
    return isinstance(entry_time, (int, float)) and entry_time < limit


def _current_error_session(self):
    """The session of the error history opened by this plugin start, None if it has none yet."""
    session = self.LogErrorHistory.get(str(self.LogErrorHistory.get("LastLog")))
    # A session of an older version of the plugin has no StartTime
    if session is not None and session.get("StartTime") == self._startTime:
        return session
    return None


def _open_error_session(self):
    index = self.LogErrorHistory["LastLog"] + 1 if "LastLog" in self.LogErrorHistory else 0
    self.LogErrorHistory["LastLog"] = index
    self.LogErrorHistory[str(index)] = {
        "LastLog": 0,
        "StartTime": self._startTime,
        "FirmwareVersion": self.FirmwareVersion,
        "FirmwareMajorVersion": self.FirmwareMajorVersion,
        "PluginVersion": self.PluginVersion,
    }
    return self.LogErrorHistory[str(index)]


def get_stack_trace():
    # Get the current stack frame
    current_frame = inspect.currentframe()

    # Get the call stack ( -2 to exclude the get_stack_trace() and logging()
    stack = traceback.extract_stack(current_frame)[:-2]

    # Format the stack trace
    stack_trace = traceback.format_list(stack)

    # Alternatively, you can return the formatted stack trace as a string
    return ''.join(stack_trace)


def json_safe(obj, _depth=0):
    """
    Return a deep, JSON-serializable copy of obj.

    The error history is persisted with a plain json.dump() (see
    loggingWriteErrorHistory), which raises on any value it does not know. A single
    such value anywhere in the context aborts the write *after* the file has been
    truncated, so one unserializable device attribute used to cost the whole error
    history. Runtime device entries legitimately hold non-JSON values - RollingLQI
    is a deque (Modules/tools_sqn.py) - so the context is sanitized here rather than
    left to the caller.

    Containers are rebuilt so the snapshot cannot alias (and later drift from) the
    live structures, and anything else is rendered with repr() as a last resort.
    """
    if isinstance(obj, (str, int, float, bool)) or obj is None:
        return obj

    if _depth >= JSON_SAFE_MAX_DEPTH:
        # Depth guard: device entries are shallow, so this means a self-referencing
        # or pathological structure. Keep the error, drop the recursion.
        return repr(obj)

    if isinstance(obj, Mapping):
        # json.dump() only accepts str/int/float/bool/None keys; normalise the rest.
        # list() first: the other threads may add or remove keys meanwhile.
        return {
            (k if isinstance(k, (str, int, float, bool)) or k is None else str(k)):
                json_safe(v, _depth + 1)
            for k, v in list(obj.items())
        }

    if isinstance(obj, (list, tuple, set, frozenset, deque)):
        return [json_safe(v, _depth + 1) for v in list(obj)]

    if isinstance(obj, (bytes, bytearray)):
        return obj.hex()

    if isinstance(obj, BaseException):
        return "%s: %s" % (type(obj).__name__, obj)

    return repr(obj)


def device_infos(device):
    """What an error records of its device: DEVICE_INFOS_ATTRIBUTES, and per endpoint the clusters and the widgets."""
    infos = {attribute: device.get(attribute) for attribute in DEVICE_INFOS_ATTRIBUTES if attribute in device}

    endpoints = device.get("Ep")
    if isinstance(endpoints, Mapping):
        infos["Ep"] = {
            ep: {"Clusters": sorted(str(key) for key in list(clusters) if key not in ("Type", "ClusterType")),
                 "Type": clusters.get("Type"),
                 "ClusterType": clusters.get("ClusterType")}
            for ep, clusters in list(endpoints.items()) if isinstance(clusters, Mapping)
        }
    return json_safe(infos)


def _is_group_id(nwkid, context):
    """
    Is the id the one of a group? Groups and devices share the same 4 hex digits: only the
    caller knows, and an error about a group names it as the GroupId of its context.
    """
    return isinstance(context, Mapping) and nwkid is not None and context.get("GroupId") == nwkid


def loggingBuildContext(self, thread_name, module, message, nwkid, context=None):

    _txt = self.PluginHealth.get("Txt", "Not Started")

    _context = {
        "Time": int(time.time()),
        "PermitToJoin": json_safe(self.permitTojoin),
        "PluginHealth": _txt,
        "Thread": thread_name,
        "nwkid": nwkid,
        "Module": module,
        "message": message,
    }

    device = None if _is_group_id(nwkid, context) else self.ListOfDevices.get(nwkid)
    if isinstance(device, Mapping):
        _context["DeviceInfos"] = device_infos(device)

    if context is not None:
        _context["context"] = json_safe(context) if isinstance(context, dict) else str(context)

    return _context


def loggingWriteErrorHistory(self):
    _pluginlogs = Path( self.pluginconf.pluginConf["pluginLogs"] )
    jsonLogHistory = _pluginlogs / ( LOG_ERROR_HISTORY + "%02d.json" % self.HardwareID)

    # Serialize before opening the file: open(..., "w") truncates, so a serialization
    # failure used to leave an empty file and lose the whole error history.
    try:
        payload = json.dumps(dict(self.LogErrorHistory))
    except Exception as e:
        domoticz_error_api("Hops ! Unable to serialize LogErrorHistory error: %s log: %s" % (e, self.LogErrorHistory))
        return

    try:
        with open(jsonLogHistory, "w", encoding="utf-8") as json_file:
            json_file.write(payload)
            json_file.write("\n")
    except Exception as e:
        domoticz_error_api("Hops ! Unable to write LogErrorHistory error: %s log: %s" % (e, self.LogErrorHistory))


def start_logging_thread(self):
    #domoticz_log_api("start_logging_thread")
    if self.logging_thread:
        domoticz_error_api("start_logging_thread - Looks like logging_thread already started !!!")
        return

    self.logging_queue = PriorityQueue()
    self.logging_thread = threading.Thread( name="LoggingManagement_%s" % self.HardwareID, target=logging_thread, args=(self,) )
    self.logging_thread.daemon = False
    self.logging_thread.start()


def logging_thread(self):

    domoticz_log_api("logging_thread - listening")
    while self.logging_running:
        # We loop until self.logging_running is set to False,
        # which indicate plugin shutdown
        logging_tuple = self.logging_queue.get()
        
        if len(logging_tuple) == 2:
            _, command = logging_tuple
            if command == "QUIT":
                domoticz_log_api("logging_thread Exit requested")
                break

        elif len(logging_tuple) == 8:  # 8 expected
            try:
                process_logging_event( self, logging_tuple)
            except Exception as e:
                # An exception leaving this loop ends the thread: every later line, of any
                # level, would then be queued and never written until the plugin restarts.
                _catch_error_event(self, logging_tuple, e)

        else:
            domoticz_error_api("logging_thread unexpected tuple %s" % (str(logging_tuple)))
    domoticz_log_api("logging_thread - ended")


def process_logging_event( self, logging_tuple):
    _, thread_name, thread_id, module, logType, message, nwkid, context = logging_tuple

    if self.reload_debug_settings:
        self.zigpy_login()

    thread_name = thread_name + " " + thread_id

    if logType == "Error":
        loggingError(self, thread_name, message, module, nwkid, context)
        
    elif logType == "Warning":
        loggingDirector(self, thread_name, logType, message, module, nwkid)

    elif logType == "Debug" and _should_log_debug(self, thread_name) and _is_to_be_logged(self, logType, module):
        _debug_logging_filtering(self, thread_name, message, module, nwkid)

    else:
        loggingDirector(self, thread_name, logType, message, module, nwkid)


def _rebuild_thread_filter(self):
    self._thread_filter = {
        x for x in self.threadLogConfig
        if self.pluginconf.pluginConf.get(f"Thread{self.threadLogConfig[x]}") == 1
    }


def _should_log_debug(self, thread_name):
    return not self._thread_filter or thread_name in self._thread_filter


def _catch_error_event(self, logging_tuple, err):
    """
    A line could not be processed. Report why, once per cause - the same one usually fails
    on every line - and give the line itself to Domoticz, so that it is not lost.

    Runs in the logging thread and must not raise.
    """
    with contextlib.suppress(Exception):
        _, thread_name, _, module, logType, message, _, _ = logging_tuple

        last_frame = traceback.extract_tb(err.__traceback__)[-1]
        cause = (type(err).__name__, last_frame.filename, last_frame.lineno)
        if cause not in self._logging_failures:
            self._logging_failures.add(cause)
            domoticz_error_api("Z4D logging failed on a %s line of %s (thread %s): %s: %s at %s:%s" % (
                logType, module, thread_name, type(err).__name__, err, os.path.basename(last_frame.filename), last_frame.lineno))

        # loggingError() gives the message to Domoticz before anything can fail; a Debug line is only for the plugin log
        if logType not in ("Error", "Debug"):
            domoticz_log_api(message)


def configure_loggers(self, logger_names, mode):
    #domoticz_log_api( f"configure_loggers - {logger_names} {mode}")
    if mode == "debug":
        _set_logging_level = logging.DEBUG
    elif mode == "warning":
        _set_logging_level = logging.WARNING
    elif mode == "info":
        _set_logging_level = logging.INFO
    else:
        domoticz_error_api( f"configure_loggers error {logger_names} - {mode} set to INFO")
        _set_logging_level = logging.INFO
        
    for logger_name in logger_names:
        #domoticz_log_api( f"     - {logger_name} {_set_logging_level}")
        logging.getLogger(logger_name).setLevel(_set_logging_level)
        

# Loggers configurations
def configure_zigpy_loggers(self, mode="info"):
    """ Configure Logging level for zigpy """
    #domoticz_log_api( f"configure_zigpy_loggers - {mode}")
    if mode == self.debugZigpy:
        return
    self.debugZigpy = mode

    logger_names = [
        "aiosqlite",
        "serial_asyncio",
        "zigpy.appdb", "zigpy.application", "zigpy.backups", "zigpy.device",
        "zigpy.endpoint", "zigpy.group", "zigpy.listeners", "zigpy.state", "zigpy.topology",
        "zigpy.util",
        "zigpy.config",
        "zigpy.ota",
        "zigpy.profiles",
        "zigpy.quirks",
        "zigpy.zcl", "zigpy.zdo",
        "Classes.ZigpyTransport.AppGeneric",
    ]
    configure_loggers(self, logger_names, mode)


def configure_zigpy_znp_loggers(self, mode="info"):
    """ Configure Logging level for zigpy-znp """
    #domoticz_log_api( f"configure_zigpy_znp_loggers - {mode}")
    if mode == self.debugZNP:
        return
    self.debugZNP = mode

    logger_names = [
        "AppZnp",
        "zigpy_znp",
        "zigpy_znp.uart",
        "zigpy_znp.znp",
        "zigpy_znp.znp.uart",
        "zigpy_znp.znp.znp",
        "zigpy_znp.zigbee", 
        "zigpy_znp.zigbee.application", 
        "zigpy_znp.zigbee.device", 
        "Classes.ZigpyTransport.AppZnp", 
    ]
    configure_loggers(self, logger_names, mode)


def configure_zigpy_ezsp_loggers(self, mode="info"):
    """ Configure Logging level for bellows """
    domoticz_log_api( f"configure_zigpy_ezsp_loggers - {mode}")
    if mode == self.debugEZSP:
        return
    self.debugEZSP = mode

    logger_names = [
        "AppBellows",
        "bellows", 
        "bellows.zigbee", 
        "bellows.zigbee.application", 
        "bellows.zigbee.device", 
        "bellows.uart", 
        "ZigpyTransport.AppBellows", 
    ]
    configure_loggers(self, logger_names, mode)


def configure_zigpy_zigate_loggers(self, mode="info"):
    """ Configure Logging level for zigpy-zigate """
    #domoticz_log_api( f"configure_zigpy_zigate_loggers - {mode}")
    if mode == self.debugZigate:
        return

    self.debugZigate = mode

    logger_names = [
        "zigpy_zigate",
        "Classes.ZigpyTransport.AppZigate"
    ]
    configure_loggers(self, logger_names, mode)


def configure_zigpy_deconz_loggers(self, mode="info"):
    """ Configure Logging level for zigpy-deconz """
    #domoticz_log_api( "configure_zigpy_deconz_loggers")
    if mode == self.debugdeconz:
        return
    self.debugdeconz = mode

    logger_names = [
        "zigpy_deconz",
        "ZigpyTransport.AppDeconz",
    ]
    configure_loggers(self, logger_names, mode)


def configure_zigpy_blz_loggers(self, mode="info"):
    """ Configure Logging level for Blz """
    #domoticz_log_api( f"configure_zigpy_blz_loggers - {mode}")
    if mode == self.debugBLZ:
        return
    self.debugBLZ = mode

    logger_names = [
        "AppBlz",
        "zigpy_blz", 
        "zigpy_blz.zigbee", 
        "zigpy_blz.zigbee.application", 
        "zigpy_blz.uart", 
        "ZigpyTransport.AppBlz", 
    ]
    configure_loggers(self, logger_names, mode)


def _configure_debug_mode(self, config_name, config_function):
    """ if debug_flag set to True, or ConfigName parameter set to True, enable python module logging"""
    
    #domoticz_log_api( f"_configure_debug_mode - {config_name}")
   
    if self.pluginconf.pluginConf[config_name]:
        return config_function(self, "debug")

    default_mode = "info" if self.pluginconf.pluginConf["ZigpyDefaultLoggingInfo"] else "warning"
    config_function(self,default_mode)

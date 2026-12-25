#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Implementation of Zigbee for Domoticz plugin.
#
# This file is part of Zigbee for Domoticz plugin. https://github.com/zigbeefordomoticz/Domoticz-Zigbee
# (C) 2015-2024
#
# Initial authors: zaraki673 & pipiche38
#
# SPDX-License-Identifier:    GPL-3.0 license

import json
import os
import subprocess  # nosec
from pathlib import Path
import sys

import distro
import z4d_certified_devices

from Classes.WebServer.headerResponse import (prepResponseMessage,
                                              setupHeadersResponse)
from Modules.database import import_local_device_conf
from Modules.matomo_request import matomo_plugin_update


PLUGIN_UPGRADE_SCRIPT = "Tools/plugin-auto-upgrade.sh"
# Printed by Tools/plugin-auto-upgrade-v1.sh / -v2.sh when git pull failed
UPGRADE_FAILURE_REPORT_MARKERS = (
    "ERROR: the plugin code was NOT updated",
    "ERROR: the Python modules were NOT updated",
)
UPGRADE_ERROR_TAIL_LINES = 15

def rest_plugin_upgrade(self, verb, data, parameters):
    
    _response = prepResponseMessage(self, setupHeadersResponse())
    if verb != "GET" or len(parameters) != 0:
        return _response
    
    pluginFolder = Path(self.pluginParameters["HomeFolder"])
    upgrade_script = str( pluginFolder / PLUGIN_UPGRADE_SCRIPT)

    # Identify the current Python version
    python_version = f"{sys.version_info.major}.{sys.version_info.minor}"
    self.logging("Log", f"Current Python version: {python_version}")

    self.logging("Log", "Plugin Upgrade starting: %s" %(upgrade_script))
    
    process = subprocess.run( 
        f"{upgrade_script} {python_version}",
        cwd=self.pluginParameters["HomeFolder"],
        universal_newlines=True,
        text=True,
        capture_output=True,
        shell=True,
        errors='backslashreplace',
        # Plugin code not updated (git pull failed) is a failed upgrade for the WebUI
        env={**os.environ, "Z4D_UPGRADE_FAIL_ON_GIT_PULL": "1"},
    )
    output = str(process.stdout) + str(process.stderr)
    result = {"result": output, "ReturnCode": process.returncode }

    self.logging("Debug", "Result: %s" %str(result))

    # The whole output goes to the Domoticz log. A failure is one Error, not one per line:
    # pip alone prints dozens, and the error history keeps only the last 20 of a session.
    for line in output.split("\n"):
        self.logging("Log", "%s" % (line))

    upgrade_succeeded = result["ReturnCode"] == 0
    if not upgrade_succeeded:
        _log_upgrade_failure(self, result["ReturnCode"], output)

    _response["Data"] = json.dumps(result)

    if self.pluginconf.pluginConf["MatomoOptIn"]:
        matomo_plugin_update(self, upgrade_succeeded)

    return _response


def upgrade_failure_excerpt(output):
    """The lines of the upgrade output that say why it failed.

    From the script's own failure report ("ERROR: the plugin code was NOT updated...", printed
    when git pull fails, or "ERROR: the Python modules were NOT updated...", printed when the
    system Python refuses pip) to the end, otherwise the last UPGRADE_ERROR_TAIL_LINES lines.
    Blank lines are left out.
    """
    lines = [line for line in output.split("\n") if line.strip()]
    for index, line in enumerate(lines):
        if line.startswith(UPGRADE_FAILURE_REPORT_MARKERS):
            return lines[index:]
    return lines[-UPGRADE_ERROR_TAIL_LINES:]


def _log_upgrade_failure(self, return_code, output):
    if not self.log:
        return
    excerpt = upgrade_failure_excerpt(output)
    context = {"Error code": "UPG0001", "Return code": return_code, "Output": excerpt}
    reason = excerpt[0] if excerpt else "no output"
    self.log.logging(
        "WebServer", "Error",
        "Plugin upgrade failed (exit code %s): %s - full output in the Domoticz log" % (return_code, reason),
        None, context)


def rest_reload_device_conf(self, verb, data, parameters):
    
    _response = prepResponseMessage(self, setupHeadersResponse())
    _response["Headers"]["Content-Type"] = "application/json; charset=utf-8"
    if verb != "GET":
        return _response
    _reload_device_conf(self)
    _response["Data"] = {"Certified Configuration loaded"}
    return _response

def _reload_device_conf(self):
    
    self.DeviceConf = {}
    self.ModelManufMapping = {}
    import_local_device_conf(self)
    z4d_certified_devices_pathname = os.path.dirname( z4d_certified_devices.__file__ ) + "/"
    z4d_certified_devices.z4d_import_device_configuration(self, z4d_certified_devices_pathname )

def certified_devices_update(self):
    
    if not self.pluginconf.pluginConf["internetAccess"]:
        # No Internet, or Internet disabled
        self.logging( "Error", "Internet access is disable !!!")
        return { "result": "Internet access disabled !!!", "ReturnCode": -1}

    try:
        debian_major_version = int(distro.version().split(".")[0])
    except (ValueError, IndexError):
        debian_major_version = 0

    if distro.id() in ("debian", "raspbian") and debian_major_version >= 12:
        CERTIFIED_DEVICES_UPGRADE_CMD = "python3 -m pip install z4d-certified-devices --upgrade --break-system-packages"
    else:
        CERTIFIED_DEVICES_UPGRADE_CMD = "python3 -m pip install z4d-certified-devices --upgrade"

    self.logging("Status", "Plugin looks to upgrade the Certified Device package")

    process = subprocess.run(
        CERTIFIED_DEVICES_UPGRADE_CMD ,
        cwd=self.pluginParameters["HomeFolder"],
        universal_newlines=True,
        text=True,
        capture_output=True,
        shell=True,
        errors='backslashreplace'
    )
    output = str(process.stdout) + str(process.stderr)
    result = {"result": output, "ReturnCode": process.returncode }
    Logging_mode = "Log" if result["ReturnCode"] == 0 else "Error"

    #_reload_device_conf(self)
    self.logging(Logging_mode, "Certified Device package upgrade results")
    for line in output.split("\n"):
        self.logging( Logging_mode, "%s" %(line))

    return result
  
   
def rest_certified_devices_update(self, verb, data, parameters):
    
    _response = prepResponseMessage(self, setupHeadersResponse())
    if verb != "GET" or len(parameters) != 0:
        return _response
    
    result = {"result": str(certified_devices_update(self))}
    _response["Data"] = json.dumps(result)
    return _response

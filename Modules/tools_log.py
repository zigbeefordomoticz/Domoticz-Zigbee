#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Implementation of Zigbee for Domoticz plugin.
#
# This file is part of Zigbee for Domoticz plugin. https://github.com/zigbeefordomoticz/Domoticz-Zigbee
# (C) 2015-2026
#
# SPDX-License-Identifier:    GPL-3.0 license

"""
    Module : tools_log.py

    Device records as they can be written to a log.

    A log is attached to public issues, and a record can hold the last code typed on an alarm
    keypad (IAS_KEYPAD). Any log of a whole record, or of ListOfDevices, goes through here.
    The value of the keypad text widget holds that code too.
"""

from collections.abc import Mapping

MASKED = "****"


def device_for_log(device):
    """Return a copy of a device record with the keypad code masked. The record is not modified."""
    # Mapping: the records of ListOfDevices are ThreadSafeDeviceDict, which is not a dict
    if not isinstance(device, Mapping):
        return device

    # items() of a ThreadSafeDeviceDict is a snapshot: safe while another thread updates the record
    record = dict(device.items())
    if isinstance(record.get("IAS_KEYPAD"), Mapping):
        record["IAS_KEYPAD"] = {
            key: _mask_code(value) for key, value in record["IAS_KEYPAD"].items()
        }
    return record


def devices_for_log(list_of_devices):
    """Return a copy of ListOfDevices where each record is as given by device_for_log()."""
    return {nwkid: device_for_log(device) for nwkid, device in list_of_devices.items()}


def keypad_text_for_log(text):
    """Return the value of a KeypadText widget, "<arm mode>,<code>", with the code masked."""
    arm_mode, separator, code = str(text).partition(",")
    return f"{arm_mode}{separator}{MASKED if code else ''}"


def _mask_code(command):
    """Mask the code of a keypad command. An empty one stays: no code was typed."""
    if not isinstance(command, Mapping) or not command.get("Code"):
        return command
    return {**dict(command.items()), "Code": MASKED}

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
Room sensors: which sensors measure a room, and what they measure.

A sensor belongs to a room when its "SensorRoom" Param holds the room number (1 or above,
0 = no room). A device which needs the temperature or the humidity of a room asks for it here.
"""

import time

SENSOR_ROOM_PARAM = "SensorRoom"

TEMPERATURE_CLUSTER = "0402"
HUMIDITY_CLUSTER = "0405"
THERMOSTAT_CLUSTER = "0201"
MEASURED_VALUE = "0000"

# Outside of these, the sensor reports that it has no measure (0x8000 = -327.68 °C, 0xffff = 655.35 %)
PLAUSIBLE_VALUES = {TEMPERATURE_CLUSTER: (-100, 200), HUMIDITY_CLUSTER: (0, 100)}

# Sensors commonly report every hour at the latest: allow two missed reports.
ROOM_SENSOR_MAX_AGE = 3 * 3600


def room_number(value):
    """ Room number of a Param value, 0 (no room) when it is not a whole number above 0 """
    if isinstance(value, bool):
        return 0
    try:
        room = int(value)
    except (TypeError, ValueError, OverflowError):
        return 0
    return room if room > 0 and room == _as_number(value) else 0


def check_room_param(self, nwkid, param, value):
    """ Log an Error for a room Param which is neither a room number nor 0 """
    if room_number(value) or (not isinstance(value, bool) and _as_number(value) == 0):
        return True
    self.log.logging(
        "DeviceParameter", "Error", "%s invalid value %s, expected a room number (0 = no room)" % (param, value),
        nwkid, {"Error code": "ROOM-01", "Param": param, "Value": value})
    return False


def get_room_measure(self, room, cluster, exclude=None, max_age=ROOM_SENSOR_MAX_AGE):
    """
    Average of a measure over the sensors of a room.

    Thermostats are left out: they store their own temperature, measured on the radiator, as 0402.
    So are the sensors not heard for max_age seconds.

    Returns:
        (known, value): known tells if the room has a sensor for this measure, value is the average
        (°C or %RH), or None when no sensor has a recent one.
    """
    if not room:
        return False, None

    known = False
    values = []
    now = time.time()
    for nwkid, device in list(self.ListOfDevices.items()):
        if nwkid == exclude or room_number((device.get("Param") or {}).get(SENSOR_ROOM_PARAM)) != room:
            continue
        value = _device_measure(device, cluster)
        if value is None:
            continue
        known = True
        last_seen = _as_number((device.get("Stamp") or {}).get("LastSeen")) or 0
        if now - last_seen > max_age:
            self.log.logging("DeviceParameter", "Debug", "get_room_measure - room %s: %s not heard since %s, skipped" % (room, nwkid, last_seen), nwkid)
            continue
        values.append(value)

    return known, (sum(values) / len(values) if values else None)


def _device_measure(device, cluster):
    endpoints = [ep for ep in (device.get("Ep") or {}).values() if hasattr(ep, "get")]
    if any(THERMOSTAT_CLUSTER in ep for ep in endpoints):
        return None
    minimum, maximum = PLAUSIBLE_VALUES[cluster]
    for ep in endpoints:
        attributes = ep.get(cluster)
        value = _as_number(attributes.get(MEASURED_VALUE)) if hasattr(attributes, "get") else None
        if value is not None and minimum <= value <= maximum:
            return value
    return None


def _as_number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _sensor_room(self, nwkid, value):
    check_room_param(self, nwkid, SENSOR_ROOM_PARAM, value)


ROOM_SENSOR_DEVICE_PARAMETERS = {
    SENSOR_ROOM_PARAM: {
        "callable": _sensor_room,
        "description": "Number of the room this sensor measures (0 = none). Devices set to the same room use its temperature and humidity",
    },
}

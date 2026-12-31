#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Implementation of Zigbee for Domoticz plugin.
#
# This file is part of Zigbee for Domoticz plugin. https://github.com/zigbeefordomoticz/Domoticz-Zigbee
# (C) 2015-2026
#
# Initial authors: zaraki673 & pipiche38
#
# SPDX-License-Identifier:    GPL-3.0 license

"""Temperatures of the Thermostat cluster (0x0201) as stored in ListOfDevices.

Every temperature attribute of 0x0201 is stored in °C, as a float rounded to 2
decimals: a Heat Setpoint 0x0012 received as 0x06a4 (1700) is stored as 17.0.

Before issue #2420 the store was mixed: 0x0011/0x0012 held an int in hundredths
of °C (1700), 0x0001 and 0x0003-0x0006 held the raw hex payload ("06a4"), some
Tuya paths an int in °C. A device loaded from an older database keeps that value
until it reports again, so code reading a stored value goes through
stored_celsius(), which accepts every one of these formats.
"""

ZCL_INT16_INVALID = -0x8000  # 0x8000: "invalid / unknown" for a ZCL int16 temperature


def zcl_temperature_to_celsius(value, scale=100):
    """Convert a decoded ZCL temperature to °C rounded to 2 decimals.

    value is the signed integer the device sent (int or decimal string, as
    decodeAttribute returns it), in 1/scale °C: 0.01 °C for int16 temperatures,
    0.1 °C (scale=10) for the int8 dead band. Returns None for 0x8000 (invalid)
    or a value that is not a number.
    """
    try:
        value = int(value)
    except (TypeError, ValueError):
        return None
    if scale == 100 and value == ZCL_INT16_INVALID:
        return None
    return round(value / scale, 2)


def stored_celsius(value, default=None):
    """Return a temperature stored under cluster 0x0201 in °C.

    Accepted formats:
      - float: °C, the current format
      - int: legacy. Hundredths of °C when abs(value) >= 100 (1700 -> 17.0), °C
        otherwise (a Tuya setpoint stored as 20); no setpoint is 100 °C or more,
        and no hundredths value of 1 °C or more is below 100
      - str: legacy raw int16 payload in hex ("06a4" -> 17.0)
    Anything else (missing, {} placeholder, "", unparsable) returns default.
    """
    if isinstance(value, bool):
        return default

    if isinstance(value, float):
        return round(value, 2)

    if isinstance(value, int):
        return round(value / 100, 2) if abs(value) >= 100 else float(value)

    if isinstance(value, str) and value:
        try:
            raw = int(value, 16)
        except ValueError:
            return default
        if raw > 0x7FFF:
            raw -= 0x10000
        if raw == ZCL_INT16_INVALID:
            return default
        return round(raw / 100, 2)

    return default


def stored_centidegrees(value, default):
    """Return a temperature stored under cluster 0x0201 in hundredths of °C (int).

    For code that computes in hundredths (Schneider Wiser). default is in
    hundredths too and is returned when nothing usable is stored.
    """
    celsius = stored_celsius(value)
    if celsius is None:
        return default
    return int(round(celsius * 100))


def centidegrees_to_stored(centidegrees):
    """Return the stored form (°C, 2 decimals) of a temperature in hundredths of °C."""
    return round(int(centidegrees) / 100, 2)

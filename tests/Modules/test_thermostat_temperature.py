#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests for Modules/thermostat_temperature.py (issue #2420).

Temperatures of the Thermostat cluster 0x0201 are stored in °C, 2 decimals.
stored_celsius() must also read what an older plugin version saved: an int in
hundredths (0x0011/0x0012), the raw hex payload (0x0001, 0x0003-0x0006), an int
in °C (Tuya).
"""

import pytest

from Modules.thermostat_temperature import (centidegrees_to_stored,
                                            stored_celsius,
                                            stored_centidegrees,
                                            zcl_temperature_to_celsius)


@pytest.mark.parametrize("value, expected", [
    ("1700", 17.0),
    (1700, 17.0),
    ("2150", 21.5),
    ("-550", -5.5),
    ("1", 0.01),
    ("0", 0.0),
    ("-32768", None),   # 0x8000: invalid
    ("", None),
    (None, None),
    ("abc", None),
])
def test_zcl_temperature_to_celsius(value, expected):
    assert zcl_temperature_to_celsius(value) == expected


def test_zcl_temperature_to_celsius_dead_band_scale():
    # 0x0019 Min Setpoint Dead Band: int8 in 0.1 °C
    assert zcl_temperature_to_celsius(25, scale=10) == 2.5
    assert zcl_temperature_to_celsius(10, scale=10) == 1.0


@pytest.mark.parametrize("stored, expected", [
    (17.0, 17.0),          # current format
    (21.456, 21.46),
    (-5.5, -5.5),
    (1700, 17.0),          # legacy int, hundredths
    (2000, 20.0),
    (-550, -5.5),
    (20, 20.0),            # legacy int, °C (Tuya)
    (0, 0.0),
    ("06a4", 17.0),        # legacy raw hex payload
    ("07D0", 20.0),
    ("fdda", -5.5),        # negative int16
    ("8000", None),        # invalid
    ("", None),
    ("not-hex", None),
    ({}, None),            # placeholder
    (None, None),
    (True, None),
])
def test_stored_celsius_reads_every_format(stored, expected):
    assert stored_celsius(stored) == expected


def test_stored_celsius_default():
    assert stored_celsius({}, default=20.0) == 20.0
    assert stored_celsius(None, default=20.0) == 20.0


@pytest.mark.parametrize("stored, expected", [
    (17.0, 1700),
    (21.5, 2150),
    (1700, 1700),
    ("07d0", 2000),
    (20.07, 2007),         # float rounding must not give 2006
])
def test_stored_centidegrees(stored, expected):
    assert stored_centidegrees(stored, 2000) == expected
    assert isinstance(stored_centidegrees(stored, 2000), int)


def test_stored_centidegrees_default():
    assert stored_centidegrees({}, 2000) == 2000
    assert stored_centidegrees(None, None) is None


@pytest.mark.parametrize("centi, expected", [(1700, 17.0), (2150, 21.5), (-550, -5.5), ("2000", 20.0)])
def test_centidegrees_to_stored(centi, expected):
    stored = centidegrees_to_stored(centi)
    assert stored == expected
    assert isinstance(stored, float)


@pytest.mark.parametrize("centi", [500, 1700, 2150, 2007, 3000, -550])
def test_round_trip(centi):
    assert stored_centidegrees(centidegrees_to_stored(centi), None) == centi

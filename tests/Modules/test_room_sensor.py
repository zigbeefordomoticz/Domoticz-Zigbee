#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Unit tests for Modules.room_sensor: sensors of a room and average of what they measure."""

import time
from unittest.mock import MagicMock

import pytest

from Modules.room_sensor import (HUMIDITY_CLUSTER, ROOM_SENSOR_MAX_AGE,
                                 TEMPERATURE_CLUSTER, check_room_param,
                                 get_room_measure, room_id)


def _sensor(room, temp=None, humi=None, age=60, **clusters):
    ep = {"0000": {}}
    if temp is not None:
        ep["0402"] = {"0000": temp}
    if humi is not None:
        ep["0405"] = {"0000": humi}
    ep.update({key.strip("_"): value for key, value in clusters.items()})
    return {"Param": {"SensorRoom": room}, "Ep": {"01": ep}, "Stamp": {"LastSeen": int(time.time()) - age}}


def _plugin(**devices):
    self = MagicMock(name="plugin")
    self.ListOfDevices = devices
    return self


@pytest.mark.parametrize("value, expected", [
    (1, "1"), ("2", "2"), (3.0, "3"), ("3.0", "3"), (" 4 ", "4"),
    ("kitchen", "kitchen"), ("  Living   Room ", "living room"), ("Chambre d'amis", "chambre d'amis"), ("Room 1", "room 1"),
    ("V\u00e9randa", "v\u00e9randa"), ("Ve\u0301randa", "v\u00e9randa"), ("nan", "nan"),
    (0, ""), ("0", ""), (-1, ""), ("-1", ""), (1.5, ""), (True, ""), (None, ""), ("", ""), ("  ", ""), ({}, ""),
    (float("inf"), ""), (float("nan"), ""),
])
def test_room_id(value, expected):
    assert room_id(value) == expected


@pytest.mark.parametrize("value, errors", [(1, 0), (0, 0), ("0", 0), ("", 0), ("kitchen", 0), (-1, 1), ("1.5", 1), (True, 1), ({}, 1)])
def test_check_room_param_reports_a_bad_value(value, errors):
    self = _plugin()
    assert check_room_param(self, "1234", "SensorRoom", value) is (errors == 0)
    assert self.log.logging.call_count == errors
    if errors:
        assert self.log.logging.call_args.args[1] == "Error"
        assert self.log.logging.call_args.args[4]["Error code"] == "ROOM-01"


def test_room_zero_never_matches():
    self = _plugin(a=_sensor(0, 20.0), b={"Ep": {"01": {"0402": {"0000": 21.0}}}})
    assert get_room_measure(self, 0, TEMPERATURE_CLUSTER) == (False, None)


def test_only_the_sensors_of_the_room():
    self = _plugin(a=_sensor(1, 20.0, 40), b=_sensor("2", 10.0, 80), c={}, d={"Param": None})
    assert get_room_measure(self, 1, TEMPERATURE_CLUSTER) == (True, 20.0)
    assert get_room_measure(self, 2, HUMIDITY_CLUSTER) == (True, 80.0)
    assert get_room_measure(self, 3, TEMPERATURE_CLUSTER) == (False, None)


def test_room_given_by_its_name():
    self = _plugin(a=_sensor("Living room", 20.0), b=_sensor("living  Room ", 22.0), c=_sensor("Bedroom", 10.0), d=_sensor(1, 5.0))
    assert get_room_measure(self, "LIVING ROOM", TEMPERATURE_CLUSTER) == (True, 21.0)
    assert get_room_measure(self, "Garden", TEMPERATURE_CLUSTER) == (False, None)


def test_true_average_of_three_sensors():
    self = _plugin(a=_sensor(1, 18.0), b=_sensor(1, 20.0), c=_sensor(1, 25.0))
    assert get_room_measure(self, 1, TEMPERATURE_CLUSTER) == (True, 21.0)


def test_silent_sensor_is_known_but_has_no_value():
    old = _sensor(1, 20.0, age=ROOM_SENSOR_MAX_AGE + 60)
    assert get_room_measure(_plugin(a=old), 1, TEMPERATURE_CLUSTER) == (True, None)
    assert get_room_measure(_plugin(a=old, b=_sensor(1, 22.0)), 1, TEMPERATURE_CLUSTER) == (True, 22.0)


def test_sensor_never_heard_has_no_value():
    device = _sensor(1, 20.0)
    del device["Stamp"]
    assert get_room_measure(_plugin(a=device), 1, TEMPERATURE_CLUSTER) == (True, None)


def test_thermostats_and_the_asking_device_are_left_out():
    self = _plugin(trv=_sensor(1, 30.0, _0201={}), me=_sensor(1, 25.0), a=_sensor(1, 20.0))
    assert get_room_measure(self, 1, TEMPERATURE_CLUSTER, exclude="me") == (True, 20.0)


@pytest.mark.parametrize("temp", [-327.68, {}, ""])
def test_invalid_measure_is_ignored(temp):
    self = _plugin(a=_sensor(1, temp), b=_sensor(1, 20.0))
    assert get_room_measure(self, 1, TEMPERATURE_CLUSTER) == (True, 20.0)


def test_zero_degree_is_a_measure():
    assert get_room_measure(_plugin(a=_sensor(1, 0)), 1, TEMPERATURE_CLUSTER) == (True, 0.0)

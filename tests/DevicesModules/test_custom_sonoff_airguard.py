#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for DevicesModules.custom_sonoff_airguard: rooms shown on the screen of the
Sonoff AirGuard TH (SNZB-02DR2), fc11 0x600e then 0x601e.
"""

import importlib
import os
import sys
import time
import types
from unittest.mock import MagicMock

import pytest

from Zigbee.encoder_tools import decode_endian_data

AIRGUARD = "a1b2"
IEEE = "00124b0000000001"


def _ensure_stub(name, **attrs):
    mod = sys.modules.get(name)
    if mod is None:
        mod = types.ModuleType(name)
        sys.modules[name] = mod
    for k, v in attrs.items():
        if not hasattr(mod, k):
            setattr(mod, k, v)
    return mod


@pytest.fixture(scope="module")
def airguard():
    _ensure_stub("Modules.basicOutputs", write_attribute=MagicMock(), read_attribute=MagicMock())
    _ensure_stub("Modules.sendZigateCommand", raw_APS_request=MagicMock())
    _ensure_stub("Modules.tools",
                 get_device_config_param=MagicMock(return_value=None),
                 get_and_inc_ZCL_SQN=MagicMock(return_value="2a"),
                 is_ack_tobe_disabled=MagicMock(return_value=False),
                 retreive_cmd_payload_from_8002=MagicMock())
    _ensure_stub("Modules.zigateConsts", ZIGATE_EP="01")

    # Same isolation as test_custom_sonoff_calibration.py
    injected_pkg = "DevicesModules" not in sys.modules
    if injected_pkg:
        pkg = types.ModuleType("DevicesModules")
        pkg.__path__ = [os.path.join(os.path.dirname(__file__), "..", "..", "DevicesModules")]
        sys.modules["DevicesModules"] = pkg

    names = ("DevicesModules.custom_sonoff_airguard", "DevicesModules.custom_sonoff")
    for name in names:
        sys.modules.pop(name, None)
    mod = importlib.import_module(names[0])
    yield mod
    for name in names:
        sys.modules.pop(name, None)
    if injected_pkg:
        sys.modules.pop("DevicesModules", None)


def _sensor(room, temp=None, humi=None, age=60):
    ep = {}
    if temp is not None:
        ep["0402"] = {"0000": temp}
    if humi is not None:
        ep["0405"] = {"0000": humi}
    return {"Param": {"SensorRoom": room}, "Ep": {"01": ep}, "Stamp": {"LastSeen": int(time.time()) - age}}


@pytest.fixture
def make_plugin(airguard):
    airguard._last_update.clear()
    airguard._firmware_reported.clear()

    def _make(params, firmware="1.0.5", model="SNZB-02DR2", written=None, **sensors):
        self = MagicMock(name="plugin")
        device = {"Model": model, "IEEE": IEEE, "Param": params, "Ep": {"01": {"0000": {"4000": firmware}}}}
        self.ListOfDevices = {AIRGUARD: device, **sensors}
        self.sent = []

        def _write(plugin, key, epin, epout, cluster, manuf_id, manuf_spec, attribute, data_type, data, ackIsDisabled=False):
            assert (key, epout, cluster, manuf_id, manuf_spec) == (AIRGUARD, "01", "fc11", "0000", "00")
            self.sent.append((attribute, data_type, data))
            _remember(device, attribute, data)

        airguard.write_attribute = _write
        airguard.read_attribute = MagicMock(name="read_attribute")
        if written:
            _remember(device, "600e", written)
        return self

    return _make


def _remember(device, attribute, data):
    # As Modules.basicOutputs.write_attribute does
    node = device
    for key in ("WriteAttributes", "Ep", "01", "fc11", "ZigateRequest", attribute):
        node = node.setdefault(key, {})
    node["data"] = data


def _awake(airguard, plugin):
    plugin.sent.clear()
    airguard.callbackDeviceAwake_Sonoff(plugin, {}, AIRGUARD, "01", "0402")
    return list(plugin.sent)


def _array(content):
    return "20" + (len(content) // 2).to_bytes(2, "little").hex() + content


# An item left out of 0x601e keeps its last value on the screen: the four are always sent
T1_UNBOUND, H1_UNBOUND, T2_UNBOUND, H2_UNBOUND = "00000000", "01000000", "00010000", "01010000"


def _items(*items):
    content = "%02x" % len(items) + "".join(items)
    return _array("01010003" + "%02x" % (len(content) // 2) + content)


def test_one_room_status_first_then_items(airguard, make_plugin):
    plugin = make_plugin({"RemoteRoom1": 1}, s1=_sensor(1, 23.45, 51.2))
    assert _awake(airguard, plugin) == [
        ("600e", "20", "01"),
        ("601e", "48", _items("00000102" + "2909", "01000102" + "0014", T2_UNBOUND, H2_UNBOUND)),
    ]


def test_array_goes_out_unchanged_on_the_wire(airguard, make_plugin):
    plugin = make_plugin({"RemoteRoom1": 1}, s1=_sensor(1, 23.45))
    data = _awake(airguard, plugin)[1][2]
    assert decode_endian_data(data, "48") == data


def test_room_name_gives_the_same_writes_as_a_number(airguard, make_plugin):
    by_name = _awake(airguard, make_plugin({"RemoteRoom1": "bedroom"}, s1=_sensor("Bedroom", 23.45, 51.2)))
    airguard._last_update.clear()
    assert len(by_name) == 2
    assert by_name == _awake(airguard, make_plugin({"RemoteRoom1": 1}, s1=_sensor(1, 23.45, 51.2)))


def test_two_rooms_and_a_negative_temperature(airguard, make_plugin):
    plugin = make_plugin({"RemoteRoom1": 1, "RemoteRoom2": "2"}, s1=_sensor(1, 20), s2=_sensor(2, -5.5))
    assert _awake(airguard, plugin)[1][2] == _items("00000102" + "d007", H1_UNBOUND, "00010102" + "dafd", H2_UNBOUND)


def test_removed_room_is_cleared_from_the_screen(airguard, make_plugin):
    params = {"RemoteRoom1": "ext", "RemoteRoom2": "cave"}
    plugin = make_plugin(params, s1=_sensor("ext", 10.7), s2=_sensor("cave", 13.2, 79.8))
    assert _awake(airguard, plugin)[1][2] == _items("00000102" + "2e04", H1_UNBOUND, "00010102" + "2805", "01010102" + "2c1f")
    del params["RemoteRoom2"]
    airguard._last_update.clear()
    assert _awake(airguard, plugin)[1][2] == _items("00000102" + "2e04", H1_UNBOUND, T2_UNBOUND, H2_UNBOUND)


def test_room_without_sensor_is_offline_and_its_humidity_cleared(airguard, make_plugin):
    plugin = make_plugin({"RemoteRoom1": "ext", "RemoteRoom2": "typo"}, s1=_sensor("ext", 10.7))
    assert _awake(airguard, plugin)[1][2] == _items("00000102" + "2e04", H1_UNBOUND, "00010200", H2_UNBOUND)


def test_full_humidity_is_limited_to_what_the_screen_shows(airguard, make_plugin):
    plugin = make_plugin({"RemoteRoom1": 1}, s1=_sensor(1, humi=100))
    assert _awake(airguard, plugin)[1][2] == _items(T1_UNBOUND, "01000102" + (9990).to_bytes(2, "little").hex(), T2_UNBOUND, H2_UNBOUND)


def test_silent_sensor_is_offline_beside_a_live_one(airguard, make_plugin):
    plugin = make_plugin({"RemoteRoom1": 1, "RemoteRoom2": 2}, s1=_sensor(1, 20.0), s2=_sensor(2, 21.0, age=86400))
    assert _awake(airguard, plugin)[1][2] == _items("00000102" + "d007", H1_UNBOUND, "00010200", H2_UNBOUND)


def test_temperature_out_of_the_accepted_range_is_offline(airguard, make_plugin):
    plugin = make_plugin({"RemoteRoom1": 1}, s1=_sensor(1, -25.0, 80.0))
    assert _awake(airguard, plugin)[1][2] == _items("00000200", "01000102" + "401f", T2_UNBOUND, H2_UNBOUND)


@pytest.mark.parametrize("sensors", [{"s1": _sensor(1, 20.0, age=86400)}, {}])
def test_no_live_sensor_marks_the_source_offline_once_bound(airguard, make_plugin, sensors):
    assert _awake(airguard, make_plugin({"RemoteRoom1": 1}, written="01", **sensors)) == [("600e", "20", "02")]


def test_no_live_sensor_writes_nothing_when_never_bound(airguard, make_plugin):
    assert _awake(airguard, make_plugin({"RemoteRoom1": 1})) == []


def test_one_update_per_period(airguard, make_plugin, monkeypatch):
    plugin = make_plugin({"RemoteRoom1": 1, "RemoteRoomFreq": 600}, s1=_sensor(1, 20.0))
    now = time.time()
    monkeypatch.setattr(airguard.time, "time", lambda: now)
    assert len(_awake(airguard, plugin)) == 2
    monkeypatch.setattr(airguard.time, "time", lambda: now + 599)
    assert _awake(airguard, plugin) == []
    monkeypatch.setattr(airguard.time, "time", lambda: now + 600)
    assert len(_awake(airguard, plugin)) == 2


def test_param_change_applies_at_the_next_message(airguard, make_plugin):
    plugin = make_plugin({"RemoteRoom1": 1}, s1=_sensor(1, 20.0))
    _awake(airguard, plugin)
    airguard.SONOFF_AIRGUARD_DEVICE_PARAMETERS["RemoteRoom1"]["callable"](plugin, AIRGUARD, 1)
    assert len(_awake(airguard, plugin)) == 2


@pytest.mark.parametrize("params", [{}, {"RemoteRoom1": 0, "RemoteRoom2": 0}, {"RemoteRoom1": 1, "RemoteRoomFreq": 0}])
def test_rooms_removed_unbinds_once(airguard, make_plugin, params):
    plugin = make_plugin(params, written="01", s1=_sensor(1, 20.0))
    assert _awake(airguard, plugin) == [("600e", "20", "00")]
    airguard._last_update.clear()
    assert _awake(airguard, plugin) == []


def test_nothing_written_without_a_room(airguard, make_plugin):
    assert _awake(airguard, make_plugin({}, s1=_sensor(1, 20.0))) == []


def test_other_sonoff_models_are_left_alone(airguard, make_plugin):
    # 0x600e selects the sensor which drives the heating on a TRVZB
    assert _awake(airguard, make_plugin({"RemoteRoom1": 1}, model="TRVZB", s1=_sensor(1, 20.0))) == []


def test_old_firmware_is_reported_once_and_read_again(airguard, make_plugin):
    plugin = make_plugin({"RemoteRoom1": 1}, firmware="1.0.4", s1=_sensor(1, 20.0))
    for reads in (1, 2):
        airguard._last_update.clear()
        assert _awake(airguard, plugin) == []
        assert airguard.read_attribute.call_count == reads
    errors = [c for c in plugin.log.logging.call_args_list if c.args[1] == "Error"]
    assert len(errors) == 1
    assert errors[0].args[4]["Error code"] == "SONOFF-AIRGUARD-01"


@pytest.mark.parametrize("firmware", ["1.0.5", "1.1.0", "2.0.0", None, {}, "unknown"])
def test_recent_or_unknown_firmware_is_tried(airguard, make_plugin, firmware):
    assert len(_awake(airguard, make_plugin({"RemoteRoom1": 1}, firmware=firmware, s1=_sensor(1, 20.0)))) == 2


def test_params_are_described_for_the_webui(airguard):
    for param in ("RemoteRoom1", "RemoteRoom2", "RemoteRoomFreq"):
        setting = airguard.SONOFF_AIRGUARD_DEVICE_PARAMETERS[param]
        assert callable(setting["callable"]) and setting["description"]

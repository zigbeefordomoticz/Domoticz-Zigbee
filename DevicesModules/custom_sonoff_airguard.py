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
Sonoff AirGuard TH (SNZB-02DR2): show the temperature and humidity of up to two rooms on its screen.

RemoteRoom1 and RemoteRoom2 hold the room names or numbers, the sensors of a room being those with the same
SensorRoom (Modules/room_sensor.py). The AirGuard sleeps, so the values are written when it is heard,
at most every RemoteRoomFreq seconds.

fc11 attributes, from zigbee-herdsman-converters src/devices/sonoff.ts "SNZB-02DR2" (firmware 1.0.5):
- 0x600e uint8, remote source status: 0 unbound, 1 using, 2 offline
- 0x601e ARRAY(uint8): 01 01 00 03, length, item count, then for each item: type (0 temperature,
  1 humidity), source (0-1), state (0 unbound, 1 online, 2 offline), value length, value (int16 LE,
  hundredths). An item left out keeps its last value on the screen: the four are always sent.
  Refused as long as 0x600e is unbound, hence written second.
"""

import re
import time

from DevicesModules.custom_sonoff import (SONOFF_CLUSTER_ID,
                                          ZCL_ARRAY_DATA_TYPE,
                                          ZCL_UINT8_DATA_TYPE,
                                          _zcl_uint8_array)
from Modules.basicOutputs import read_attribute, write_attribute
from Modules.room_sensor import (HUMIDITY_CLUSTER, TEMPERATURE_CLUSTER,
                                 check_room_param, get_room_measure,
                                 room_id)
from Modules.zigateConsts import ZIGATE_EP

AIRGUARD_MODEL = "SNZB-02DR2"
AIRGUARD_EP = "01"
AIRGUARD_MIN_FIRMWARE = (1, 0, 5)

REMOTE_STATUS_ATTRIBUTE = "600e"
REMOTE_ITEMS_ATTRIBUTE = "601e"
STATUS_UNBOUND, STATUS_USING, STATUS_OFFLINE = "00", "01", "02"
ITEM_UNBOUND, ITEM_ONLINE, ITEM_OFFLINE = 0x00, 0x01, 0x02

REMOTE_ROOM_PARAMS = ("RemoteRoom1", "RemoteRoom2")
REMOTE_ROOM_FREQ_PARAM = "RemoteRoomFreq"
REMOTE_ROOM_DEFAULT_FREQ = 1800   # the screen refreshes the remote values every 30 minutes
REMOTE_ROOM_MIN_FREQ = 300

# item type: (cluster, minimum, maximum accepted by the device)
REMOTE_MEASURES = {
    0x00: (TEMPERATURE_CLUSTER, -20, 60),
    0x01: (HUMIDITY_CLUSTER, 0, 100),
}
REMOTE_HUMIDITY_MAX = 99.9   # highest value the screen shows

_last_update = {}        # IEEE: time of the last write
_firmware_reported = set()   # IEEE of the devices whose firmware was reported as too old


def callbackDeviceAwake_Sonoff(self, Devices, NwkId, EndPoint, cluster):
    """ Called for each message received from a Sonoff device """
    if self.ListOfDevices[NwkId].get("Model") == AIRGUARD_MODEL:
        airguard_update_remote_rooms(self, NwkId)


def airguard_update_remote_rooms(self, nwkid):
    device = self.ListOfDevices[nwkid]
    params = device.get("Param") or {}
    ieee = device.get("IEEE")

    freq = _update_period(params.get(REMOTE_ROOM_FREQ_PARAM, REMOTE_ROOM_DEFAULT_FREQ))
    rooms = [room_id(params.get(param)) for param in REMOTE_ROOM_PARAMS] if freq else []
    bound = _last_written_status(device) not in (None, STATUS_UNBOUND)
    if not any(rooms) and not bound:
        return

    now = time.time()
    if ieee in _last_update and now - _last_update[ieee] < (freq or REMOTE_ROOM_DEFAULT_FREQ):
        return
    _last_update[ieee] = now

    if not _firmware_supported(self, nwkid, ieee):
        return

    if not any(rooms):
        self.log.logging("Sonoff", "Debug", "airguard_update_remote_rooms - %s no room any more, unbind" % nwkid, nwkid)
        _write_fc11(self, nwkid, REMOTE_STATUS_ATTRIBUTE, ZCL_UINT8_DATA_TYPE, STATUS_UNBOUND)
        return

    items = []
    for source, room in enumerate(rooms):
        items += _source_items(self, nwkid, source, room)
    online = any(state == ITEM_ONLINE for _, _, state, _ in items)
    self.log.logging("Sonoff", "Debug", "airguard_update_remote_rooms - %s rooms: %s items: %s" % (nwkid, rooms, items), nwkid)

    if not online:
        if bound:
            # Marks all the items offline
            _write_fc11(self, nwkid, REMOTE_STATUS_ATTRIBUTE, ZCL_UINT8_DATA_TYPE, STATUS_OFFLINE)
        return

    _write_fc11(self, nwkid, REMOTE_STATUS_ATTRIBUTE, ZCL_UINT8_DATA_TYPE, STATUS_USING)
    _write_fc11(self, nwkid, REMOTE_ITEMS_ATTRIBUTE, ZCL_ARRAY_DATA_TYPE, _zcl_uint8_array(remote_items_elements(items)))


def remote_items_elements(items):
    """ Elements of the 0x601e array for a list of (type, source, state, value in hundredths or None) """
    content = [len(items)]
    for item_type, source, state, value in items:
        data = [] if value is None else list(value.to_bytes(2, "little", signed=True))
        content += [item_type, source, state, len(data)] + data
    return [0x01, 0x01, 0x00, 0x03, len(content)] + content


def _source_items(self, nwkid, source, room):
    """ One item per measure: what the room does not measure is unbound, which clears it from the screen """
    items = []
    for item_type, (cluster, minimum, maximum) in REMOTE_MEASURES.items():
        known, value = get_room_measure(self, room, cluster, exclude=nwkid)
        if not known:
            items.append((item_type, source, ITEM_UNBOUND, None))
            continue
        if value is None or not minimum <= value <= maximum:
            items.append((item_type, source, ITEM_OFFLINE, None))
            continue
        if cluster == HUMIDITY_CLUSTER:
            value = min(value, REMOTE_HUMIDITY_MAX)
        items.append((item_type, source, ITEM_ONLINE, round(value * 100)))
    if room and all(state == ITEM_UNBOUND for _, _, state, _ in items):
        # A room without any sensor: shown as offline ("---") rather than hidden, to be noticed
        items[0] = (0x00, source, ITEM_OFFLINE, None)
    return items


def _write_fc11(self, nwkid, attribute, data_type, data):
    write_attribute(self, nwkid, ZIGATE_EP, AIRGUARD_EP, SONOFF_CLUSTER_ID, "0000", "00", attribute, data_type, data, ackIsDisabled=False)


def _last_written_status(device):
    """ Last value written to 0x600e: kept in the device record, so still known after a restart """
    node = device
    for key in ("WriteAttributes", "Ep", AIRGUARD_EP, SONOFF_CLUSTER_ID, "ZigateRequest", REMOTE_STATUS_ATTRIBUTE):
        node = node.get(key) if hasattr(node, "get") else None
    return node.get("data") if hasattr(node, "get") else None


def _update_period(value):
    """ Seconds between two updates, 0 when disabled """
    try:
        value = int(value)
    except (TypeError, ValueError, OverflowError):
        return REMOTE_ROOM_DEFAULT_FREQ
    return max(value, REMOTE_ROOM_MIN_FREQ) if value > 0 else 0


def _firmware_supported(self, nwkid, ieee):
    """ False when the firmware is known to be older than 1.0.5, which has no 0x601e """
    basic = self.ListOfDevices[nwkid].get("Ep", {}).get(AIRGUARD_EP, {}).get("0000")
    firmware = basic.get("4000") if hasattr(basic, "get") else None
    version = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)", firmware.strip("\x00 ")) if isinstance(firmware, str) else None
    if version is None or tuple(map(int, version.groups())) >= AIRGUARD_MIN_FIRMWARE:
        _firmware_reported.discard(ieee)
        return True

    if ieee not in _firmware_reported:
        _firmware_reported.add(ieee)
        self.log.logging(
            "Sonoff", "Error", "AirGuard firmware %s cannot show remote rooms, 1.0.5 or above is needed: update it over the air" % firmware,
            nwkid, {"Error code": "SONOFF-AIRGUARD-01", "Firmware": firmware})
    # The firmware may have been updated since it was read
    read_attribute(self, nwkid, ZIGATE_EP, AIRGUARD_EP, "0000", "00", "00", "0000", 1, "4000", ackIsDisabled=False)
    return False


def _remote_room_setter(param):
    def remote_room(self, nwkid, value):
        if param in REMOTE_ROOM_PARAMS:
            check_room_param(self, nwkid, param, value)
        # Apply the change the next time the device is heard
        _last_update.pop(self.ListOfDevices.get(nwkid, {}).get("IEEE"), None)
    return remote_room


SONOFF_AIRGUARD_DEVICE_PARAMETERS = {
    "RemoteRoom1": {
        "callable": _remote_room_setter("RemoteRoom1"),
        "description": "SNZB-02DR2: room shown as first remote source, the SensorRoom of its sensor (0 = none)",
    },
    "RemoteRoom2": {
        "callable": _remote_room_setter("RemoteRoom2"),
        "description": "SNZB-02DR2: room shown as second remote source, the SensorRoom of its sensor (0 = none)",
    },
    REMOTE_ROOM_FREQ_PARAM: {
        "callable": _remote_room_setter(REMOTE_ROOM_FREQ_PARAM),
        "description": "SNZB-02DR2: seconds between two updates of the remote rooms (default 1800, minimum 300, 0 = disabled)",
    },
}

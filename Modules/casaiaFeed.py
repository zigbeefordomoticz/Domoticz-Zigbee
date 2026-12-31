#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Implementation of Zigbee for Domoticz plugin.
#
# This file is part of Zigbee for Domoticz plugin. https://github.com/zigbeefordomoticz/Domoticz-Zigbee
#
# SPDX-License-Identifier:    GPL-3.0 license

import threading
import time
from collections import deque

FEED_SIZE = 200


class CasaiaFeed:
    def __init__(self, size=FEED_SIZE):
        self._lock = threading.Lock()
        self._events = deque(maxlen=size)
        self._seq = 0

    def add(self, **fields):
        with self._lock:
            self._seq += 1
            self._events.append({"Seq": self._seq, "Time": int(time.time()), **fields})

    def snapshot(self, since=0):
        with self._lock:
            return {"Seq": self._seq, "Events": [dict(event) for event in self._events if event["Seq"] > since]}


CASAIA_FEED = CasaiaFeed()

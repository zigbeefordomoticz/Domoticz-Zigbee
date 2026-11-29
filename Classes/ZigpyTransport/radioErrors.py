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

"""
Classify the errors raised while opening the coordinator.

Shared by the radio classes (App*.startup) and radioStart, which must agree
on which failure is a missing port: the radio class then stays silent, and
radioStart logs one Error naming the port.
"""

import errno

# The serial port cannot be opened because it is not there:
#   ENOENT  the device node does not exist (stick unplugged before the start)
#   ENXIO   the node exists, the device behind it is gone (stick just unplugged)
#   ENODEV  same, reported by some USB serial drivers
MISSING_PORT_ERRNOS = frozenset({errno.ENOENT, errno.ENXIO, errno.ENODEV})


def is_missing_port(exc: BaseException) -> bool:
    """True when exc says the coordinator port is not there."""
    return isinstance(exc, OSError) and exc.errno in MISSING_PORT_ERRNOS

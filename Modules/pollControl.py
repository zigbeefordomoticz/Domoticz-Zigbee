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
    Module: pollControl.py

    Description: Implement the Poll Control commands

"""
#  An End Device cannot receive data packets directly, as it may be asleep when a packet arrives.
#  The data packets for an End Device are therefore buffered by the device’s parent and
#  the End Device polls its parent for data while awake. An individual data packet will only be held
#  on the parent node for a maximum of 7.68 seconds and if many packets for the End Device are expected
#  over a short period of time, the End Device should retrieve these packets as quickly as possible.
#  An End Device can implement two polling modes, which are dependent on
#  the poll interval (time-period between consecutive polls):
#      Normal poll mode: A long poll interval is used - this mode is appropriate when the End Device is not expecting data packets
#      Fast poll mode: A short poll interval is used - this mode is appropriate when the End Device is expecting data packets
#
# https://zigbeealliance.org/wp-content/uploads/2019/12/07-5123-06-zigbee-cluster-library-specification.pdf
# Page 239
#
# Check-in Interval >= Long Poll Interval >= Short Poll IntervalThe default values chosen for this cluster are:
# 0x0020/0x0000: Check-in Interval =1 hour = 0x3840 quartersecondsLong
# 0x0020/0x0001: Poll Interval = 5 seconds = 0x14 quarterseconds
# 0x0020/0x0002: Short Poll Interval = 2 quarterseconds = 0x02 quarterseconds
# 0x0020/0x0003: Fast Poll Timeout = 10 seconds = 0x28 quarterseconds
# Notethat for the Check-in Interval, 0 is a special value and does not apply to this equation.


import struct
import time

from Modules.basicOutputs import raw_APS_request

# For reference the Danfoss eTRV polling is set as followed
# the default configuration is
# - Long poll every 7 seconds, = 0x1c quarter
# - 2 short polls every 0,5 seconds,
# - moreover we check-in every 5 minutes.

from Modules.tools import get_and_inc_ZCL_SQN, get_device_config_param
from Modules.zigateConsts import LEGRAND_REMOTES

# While the device is being paired (interview, then one fast-poll period after its provisioning:
# binds, Configure Reporting, reads), a Check-in is answered with a long fast poll and no stop.
# The period, in seconds, is the device Param "PairingFastPollTimeout", else the plugin setting
# of the same name, else this default (0x0FC0 quarter-seconds = 1008 s, about 17 minutes).
# 0 disables it: Check-ins during pairing are then answered as after pairing.
PAIRING_FAST_POLL_PARAMETER = "PairingFastPollTimeout"
PAIRING_FAST_POLL_DEFAULT = 0x0FC0 // 4  # seconds
PAIRING_FAST_POLL_MAX = 0xFFFF // 4  # seconds: the Fast Poll Timeout is a uint16 in quarter-seconds

# After pairing, a Check-in is answered as ZHA does (PollControlClusterHandler): fast poll for 2 s,
# set the long poll interval to 6 s, then Fast Poll Stop. Times in quarter-seconds.
CHECKIN_FAST_POLL_TIMEOUT = 2 * 4
CHECKIN_LONG_POLL_INTERVAL = 6 * 4

# Manufacturer codes whose long poll interval is left as is (ZHA: IKEA)
LONG_POLL_SKIP_MANUFACTURERS = ("117c",)


def _fast_poll_seconds(value):
    """A usable fast-poll period in seconds, or None."""
    if isinstance(value, bool):
        return None
    try:
        seconds = int(float(value))
    except (TypeError, ValueError):
        return None
    return seconds if 0 <= seconds <= PAIRING_FAST_POLL_MAX else None


def pairing_fast_poll_seconds(self, nwkid):
    """Fast-poll period while pairing: device Param, else plugin setting, else the default."""
    for source, value in (
        ("device", get_device_config_param(self, nwkid, PAIRING_FAST_POLL_PARAMETER)),
        ("plugin", self.pluginconf.pluginConf.get(PAIRING_FAST_POLL_PARAMETER)),
    ):
        if value is None:
            continue
        seconds = _fast_poll_seconds(value)
        if seconds is not None:
            return seconds
        self.log.logging("PollControl", "Log", "%s %s %s: %r is not a number of seconds between 0 and %s, ignored" % (
            nwkid, source, PAIRING_FAST_POLL_PARAMETER, value, PAIRING_FAST_POLL_MAX), nwkid)
    return PAIRING_FAST_POLL_DEFAULT


def is_pairing_window(self, nwkid, window):
    device = self.ListOfDevices.get(nwkid, {})
    if device.get("PairingInProgress"):
        return True
    pairing_time = device.get("PairingTime")
    return isinstance(pairing_time, (int, float)) and (time.time() - pairing_time) <= window


def receive_poll_cluster(self, srcnwkid, srcep, cluster, dstnwkid, dstep, Sqn, ManufacturerCode, Command, Data):
    # Call from inRawAPS ( 0x8002)
    # Poll Control: Check-in Response

    manuf = model = None
    if "Manufacturer" in self.ListOfDevices[srcnwkid] and self.ListOfDevices[srcnwkid]["Manufacturer"]:
        manuf = self.ListOfDevices[srcnwkid]["Manufacturer"]
    if "Model" in self.ListOfDevices[srcnwkid] and self.ListOfDevices[srcnwkid]["Model"]:
        model = self.ListOfDevices[srcnwkid]["Model"]

    self.log.logging( "PollControl", "Debug", "receive_poll_cluster %s/%s %s %s %s" % (srcnwkid, srcep, cluster, Command, Data))
    if Command != "00":  # Only the Check-in command is handled
        return

    pairing_fast_poll = pairing_fast_poll_seconds(self, srcnwkid)
    if pairing_fast_poll and is_pairing_window(self, srcnwkid, pairing_fast_poll):
        # Keep the device reachable while the plugin provisions it
        poll_checkin_response_command(self, Sqn, srcnwkid, srcep, ContinueFastPoll=True, DurationFastPoll=pairing_fast_poll * 4)
        if model in LEGRAND_REMOTES:
            poll_fast_poll_stop(self, get_and_inc_ZCL_SQN(self, srcnwkid), srcnwkid, srcep)
        return

    # After pairing: a short fast poll, the long poll interval, then stop fast polling so the
    # device goes back to sleep instead of keeping its radio on.
    poll_checkin_response_command(self, Sqn, srcnwkid, srcep, ContinueFastPoll=True, DurationFastPoll=CHECKIN_FAST_POLL_TIMEOUT)
    if manuf not in LONG_POLL_SKIP_MANUFACTURERS and model not in LEGRAND_REMOTES:
        poll_set_long_poll_interval(self, get_and_inc_ZCL_SQN(self, srcnwkid), srcnwkid, srcep, NewLongPollInterval=CHECKIN_LONG_POLL_INTERVAL)
    poll_fast_poll_stop(self, get_and_inc_ZCL_SQN(self, srcnwkid), srcnwkid, srcep)


def poll_checkin_command(self, Sqn, snwkid, ep):
    # Server -> End Device
    # The Poll Control Cluster server sends out a Check-in command to the devices to which it is paired based on the server’s Check-inIntervalattribute.
    # It does this to find out if any of the Poll Control Cluster Clients with which it is paired are interested in having it enter fastpoll mode
    # so that it can be managed. This request is sent out based on either the Check-inInterval,
    # or the next Check-in value in the Fast Poll Stop Request generated by the Poll Control Cluster Client.
    # The Check-in command expects a Check-in Response command to be sent back from the Poll Control Client.
    # If the Poll Control Server does not receive a Check-in response back from the Poll Control Client up to7.68 seconds
    # it is free to return to polling according to the LongPollInterval.

    self.log.logging( "PollControl", "Debug", "poll_checkin_command %s %s" % (snwkid, ep))
    cmd = "00"
    if snwkid not in self.ListOfDevices:
        self.log.logging( "PollControl", "Error"," - nwkid: %s do not exist" % snwkid)
        return
    cluster_id = "0020"  # Poll Control Cluster

    cluster_frame = "11"

    payload = cluster_frame + Sqn + cmd
    raw_APS_request(self, snwkid, ep, "0020", "0104", payload)
    self.log.logging( "PollControl", "Debug", "Accept Fast Poll command 0x%s for %s/%s with payload: %s" % (cmd, snwkid, ep, payload))
    return


def poll_checkin_response_command(self, Sqn, nwkid, ep, ContinueFastPoll=True, DurationFastPoll=PAIRING_FAST_POLL_DEFAULT * 4):

    # Poll Control: Check-in Response
    # DurationFastPoll is in quarter-seconds (0xFC0 => 1008 s of Fast Polling); 0 => the device's own FastPollTimeout

    self.log.logging( "PollControl", "Debug", "poll_checkin_response_command %s/%s %s %s" % (nwkid, ep, ContinueFastPoll, DurationFastPoll))

    cmd = "00"  # Check-in Response
    if nwkid not in self.ListOfDevices:
        self.log.logging( "PollControl", "Error", " - nwkid: %s do not exist" % nwkid)
        return
    cluster_id = "0020"  # Poll Control Cluster
    ContinueFastPoll = "%02x" % ContinueFastPoll
    DurationFastPoll = "%04x" % (struct.unpack(">H", struct.pack("H", int("%04x" % DurationFastPoll, 16)))[0])

    cluster_frame = "11"
    payload = cluster_frame + Sqn + cmd + ContinueFastPoll + DurationFastPoll
    raw_APS_request(self, nwkid, ep, "0020", "0104", payload)
    self.log.logging( "PollControl", "Debug", "Accept Fast Poll command 0x%s for %s/%s with payload: %s" % (cmd, nwkid, ep, payload))


def poll_fast_poll_stop(self, Sqn, nwkid, ep):

    # Fast Poll Stop to be called for Remote Devices
    self.log.logging( "PollControl", "Debug", "poll_fast_poll_stop %s/%s" % (nwkid, ep))
    cmd = "01"  # Fast Poll Stop ( no data)

    if nwkid not in self.ListOfDevices:
        self.log.logging( "PollControl", "Error", "Fast Poll Stop - nwkid: %s do not exist" % nwkid)
        return

    cluster_id = "0020"  # Poll Control Cluster
    cluster_frame = "11"
    payload = cluster_frame + Sqn + cmd
    raw_APS_request(self, nwkid, ep, "0020", "0104", payload)
    self.log.logging( "PollControl", "Debug","send Fast Poll Stop command 0x%s for %s/%s with payload: %s" % (cmd, nwkid, ep, payload))


def poll_set_long_poll_interval(self, Sqn, nwkid, ep, NewLongPollInterval=0x14):

    self.log.logging( "PollControl", "Debug", "poll_set_long_poll_interval %s/%s %s" % (nwkid, ep, NewLongPollInterval))
    cmd = "02"

    NewLongPollInterval = struct.pack("<L", NewLongPollInterval).hex()  # uint32, little-endian

    if nwkid not in self.ListOfDevices:
        self.log.logging( "PollControl", "Error", " - nwkid: %s do not exist" % nwkid)
        return
    cluster_id = "0020"  # Poll Control Cluster
    cluster_frame = "11"

    payload = cluster_frame + Sqn + cmd + NewLongPollInterval
    raw_APS_request(self, nwkid, ep, "0020", "0104", payload)
    self.log.logging( "PollControl", "Debug","Accept Fast Poll command 0x%s for %s/%s with payload: %s" % (cmd, nwkid, ep, payload))
    return


def poll_set_short_poll_interval(self, Sqn, nwkid, ep, NewShortPollInterval=0x2):

    self.log.logging( "PollControl", "Debug","poll_set_short_poll_interval %s/%s %s" % (nwkid, ep, NewShortPollInterval))
    cmd = "03"

    NewShortPollInterval = "%04x" % (struct.unpack(">H", struct.pack("H", int("%04x" % NewShortPollInterval, 16)))[0])

    if nwkid not in self.ListOfDevices:
        self.log.logging( "PollControl", "Error", " - nwkid: %s do not exist" % nwkid)
        return
    cluster_id = "0020"  # Poll Control Cluster
    cluster_frame = "11"

    payload = cluster_frame + Sqn + cmd + NewShortPollInterval
    raw_APS_request(self, nwkid, ep, "0020", "0104", payload)
    self.log.logging( "PollControl", "Debug", "Accept Fast Poll command 0x%s for %s/%s with payload: %s" % (cmd, nwkid, ep, payload))

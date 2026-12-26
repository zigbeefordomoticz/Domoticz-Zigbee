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

import binascii
import json
import time

import zigpy.types as t

from Modules.maskKeys import mask_keys
from Zigbee.encoder_tools import encapsulate_plugin_frame


def build_plugin_004D_frame_content(self, nwk, ieee, parent_nwk):  # join indication
    # No endian decoding as it will go directly to Decode004d
    self.log.logging("TransportPluginEncoder", "Debug", "build_plugin_004D_frame_content %s %s %s" % (nwk, ieee, parent_nwk), "%04x" % nwk)

    nwk = "%04x" % nwk
    ieee = "%016x" % t.uint64_t.deserialize(ieee.serialize())[0]
    frame_payload = nwk + ieee + "00"

    return encapsulate_plugin_frame("004d", frame_payload, "%02x" % 0x00)


def build_plugin_0302_frame_content(self,):
    # That correspond to PDM loaded on ZiGate (after a restart or a power Off/On)
    return encapsulate_plugin_frame("0302", "", "%02x" % 0x00)


def build_plugin_8002_frame_content(
    self,
    address,
    profile,
    cluster,
    src_ep,
    dst_ep,
    message,
    lqi=0x00,
    receiver=0x0000,
    src_addrmode=0x02,
    dst_addrmode=0x02,
):
    self.log.logging(
        "TransportPluginEncoder",
        "Debug",
        "build_plugin_8002_frame_content %s %s %s %s %s %s %s %s %s %s" % (address, profile, cluster, src_ep, dst_ep, message, lqi, receiver, src_addrmode, dst_addrmode), address,
    )

    if profile is None:
        return None

    payload = binascii.hexlify(message).decode("utf-8")
    ProfilID = "%04x" % profile
    ClusterID = "%04x" % cluster
    SourcePoint = "%02x" % src_ep
    DestPoint = "%02x" % dst_ep
    SourceAddressMode = "%02x" % src_addrmode
    if src_addrmode in (0x02, 0x01):
        SourceAddress = address
    elif src_addrmode == 0x03:
        SourceAddress = address
    DestinationAddressMode = "%02x" % dst_addrmode
    DestinationAddress = "%04x" % 0x0000
    Payload = payload

    self.log.logging(
        "TransportPluginEncoder",
        "Debug",
        "==> build_plugin_8002_frame_content - SourceAddr: %s message: %s" % (SourceAddress, message), address,
    )
    frame_payload = "00" + ProfilID + ClusterID + SourcePoint + DestPoint + SourceAddressMode + SourceAddress
    frame_payload += DestinationAddressMode + DestinationAddress + Payload

    return encapsulate_plugin_frame("8002", frame_payload, "%02x" % lqi)


def build_plugin_8009_frame_content(self, radiomodule):
    # Get Network State
    self.log.logging(
        "TransportPluginEncoder",
        "Debug",
        "build_plugin_8009_frame_content %s %s %s %s %s" % (self.app.state.node_info.nwk, self.app.state.node_info.ieee, self.app.state.network_info.extended_pan_id, self.app.state.network_info.pan_id, self.app.state.network_info.channel),
    )
    ieee = "%016x" % t.uint64_t.deserialize(self.app.state.node_info.ieee.serialize())[0]
    ext_panid = "%016x" % t.uint64_t.deserialize(self.app.state.network_info.extended_pan_id.serialize())[0]

    frame_payload = "%04x" % self.app.state.node_info.nwk
    frame_payload += ieee
    frame_payload += "%04x" % self.app.state.network_info.pan_id
    frame_payload += ext_panid
    frame_payload += "%02x" % self.app.state.network_info.channel
    return encapsulate_plugin_frame("8009", frame_payload, "00")


def build_plugin_8010_frame_content(Branch, Major, Version, full_version):
    return encapsulate_plugin_frame("8010", f"{Branch}{Major}{Version}{full_version}", "00")


def build_plugin_8011_frame_content(self, nwkid, cluster, sequence, status, lqi):

    lqi = lqi if lqi is not None else 0x00

    # Format components
    cluster_str = f"{cluster:04x}" if isinstance(cluster, int) else str(cluster)
    sequence_str = f"{sequence:02x}" if isinstance(sequence, int) else str(sequence)
    status_str = f"{status:02x}"
    lqi_hex = f"{lqi:02x}"
    padding = "00"

    # Construct payload with explicit padding
    frame_payload = f"{status_str}{nwkid}{padding}{cluster_str}{sequence_str}"
    
    self.log.logging(
        "TransportPluginEncoder",
        "Debug",
        "build_plugin_8011_frame_content Nwkid: %s Cluster: %s Sequence: %s Status: %02x LQI: %02x => : %s" % (
            nwkid, cluster_str, sequence_str, status, lqi, frame_payload
        ), nwkid
    )

    return encapsulate_plugin_frame("8011", frame_payload, lqi_hex)


def build_plugin_8014_frame_content(self, nwkid, payload):
    # Return status = 0x00 if not in pairing mode
    #        status = 0x01 if in pairing mode
    status = payload[2:4]
    if status != "00":
        buildPayload = status
    else:
        self.log.logging( "TransportPluginEncoder", "Debug", "build_plugin_8014_frame_content Nwkid: %s Timer: %s" %( nwkid, self.permit_to_join_timer), nwkid)
        buildPayload = "00"
        if ( 
            self.permit_to_join_timer["Timer"] 
            and self.permit_to_join_timer["Duration"]
            and (self.permit_to_join_timer["Timer"] + self.permit_to_join_timer["Duration"]) > time.time()
        ):
            buildPayload = "01"
    return encapsulate_plugin_frame("8014", buildPayload, "00")
    
def build_plugin_8015_frame_content( self, network_info):
    # Get list of active devices
    self.log.logging( "TransportPluginEncoder", "Debug", "build_plugin_8015_frame_content key_table %s" %mask_keys(network_info))
    buildPayload = ""
    for idx, (ieee, nwk) in enumerate(network_info.nwk_addresses.items()):
        nwk_hex = "%04x" % int(nwk.serialize()[::-1].hex(), 16)
        ieee_hex = "%016x" % int(ieee.serialize()[::-1].hex(), 16)

        # Attempt to get real LQI if available, fallback to 0x00
        lqi = 0x00
        if hasattr(network_info, 'lqi') and ieee in network_info.lqi:
            lqi = network_info.lqi[ieee]

        self.log.logging("TransportPluginEncoder", "Debug", "build_plugin_8015_frame_content nwk: %s ieee: %s" % (nwk_hex, ieee_hex), nwk_hex)
        buildPayload += "%02x" % idx + nwk_hex + ieee_hex + "ff" + "%02x" % lqi

    return encapsulate_plugin_frame("8015", buildPayload, "00")


def build_plugin_8043_frame_list_node_descriptor( self, epid, simpledescriptor):
    self.log.logging( "TransportPluginEncoder", "Debug", "build_plugin_8043_frame_list_node_descriptor %s %s" % ( epid, simpledescriptor))

    buildPayload = "00" + "00" + "0000" + "01"
    buildPayload += "%02x" %epid
    buildPayload += "%04x" %simpledescriptor.profile_id
    buildPayload += "%04x" %simpledescriptor.device_type
    buildPayload += "00"

    buildPayload += "%02x" %len(simpledescriptor.in_clusters)
    for in_cluster in simpledescriptor.in_clusters:
        buildPayload += "%04x" %in_cluster

    buildPayload += "%02x" %len(simpledescriptor.out_clusters)   
    for out_clusters in simpledescriptor.out_clusters:
        buildPayload += "%04x" %out_clusters
    return encapsulate_plugin_frame("8043", buildPayload, "00")


def build_plugin_8045_frame_list_controller_ep( self, ):
    nbEp = "%02x" %len((self.app.get_device(nwk=t.NWK(0x0000)).endpoints.keys()))
    self.log.logging( "TransportPluginEncoder", "Debug", "build_plugin_8045_frame_list_controller_ep %s %s" % ( nbEp, type(nbEp)))
    ep_list = "".join(
        "%02x" % ep_id
        for ep_id in self.app.get_device(nwk=t.NWK(0x0000)).endpoints.keys()
    )

    self.log.logging(
        "TransportPluginEncoder",
        "Debug",
        "build_plugin_8045_frame_list_controller_ep %s %s" % (
            nbEp, ep_list)  )

    buildPayload = "00" + "00" + "0000" + nbEp + ep_list
    return encapsulate_plugin_frame("8045", buildPayload, "00")   


def build_plugin_8047_frame_content(self, nwkid, payload):  # leave response
    self.log.logging("TransportPluginEncoder", "Debug", "build_plugin_8047_frame_content %s leave response %s" % ( nwkid, payload), nwkid)
    frame_payload = payload
    return encapsulate_plugin_frame("8047", frame_payload, "%02x" %0x00 )


def build_plugin_8048_frame_content(self, ieee):  # leave indication
    
    self.log.logging("TransportPluginEncoder", "Debug", "build_plugin_8048_frame_content %s leave_indication" % ( ieee))

    ieee = "%016x" % t.uint64_t.deserialize(ieee.serialize())[0]
    frame_payload = ieee
    frame_payload += "00"  # rejoin
    frame_payload += "00"  # remove children

    return encapsulate_plugin_frame("8048", frame_payload, "%02x" % 0x00)    


# Green Power frames (9exx). Plugin-only message types, no ZiGate equivalent.
GP_FRAME_VERSION = 1


def _gp_ieee(device):
    return "%016x" % t.uint64_t.deserialize(device.ieee.serialize())[0]


def _gp_int(value):
    return None if value is None else int(value)


def build_plugin_9e00_frame_content(self, device, recommissioned=False):  # Green Power device commissioned
    # The record carries the GPD security key: its payload is never logged
    self.log.logging("TransportPluginEncoder", "Debug", "build_plugin_9e00_frame_content %s recommissioned: %s" % (device.ieee, recommissioned), "%04x" % device.nwk)

    security_key = getattr(device, "security_key", None)
    record = {
        "v": GP_FRAME_VERSION,
        "ieee": _gp_ieee(device),
        "nwk": "%04x" % device.nwk,
        "application_id": _gp_int(device.application_id),
        "src_id": _gp_int(device.src_id),
        "device_id": _gp_int(device.device_id),
        "manufacturer_id": _gp_int(device.gpd_manufacturer_id),
        "model_id": _gp_int(device.gpd_model_id),
        "commands": [int(x) for x in device.commands],
        "server_clusters": [int(x) for x in device.server_cluster_ids],
        "client_clusters": [int(x) for x in device.client_cluster_ids],
        "switch_configuration": _gp_int(device.switch_configuration),
        "mac_seq_num_capability": bool(device.mac_seq_num_capability),
        "rx_on_capability": bool(getattr(device, "rx_on_capability", False)),
        "fixed_location": bool(getattr(device, "fixed_location", False)),
        "security_level": _gp_int(device.security_level),
        "security_key_type": _gp_int(device.security_key_type),
        "security_key": None if security_key is None else security_key.serialize().hex(),
        "frame_counter": _gp_int(device.frame_counter),
        "recommissioned": bool(recommissioned),
    }
    frame_payload = json.dumps(record, separators=(",", ":")).encode("utf-8").hex()
    return encapsulate_plugin_frame("9e00", frame_payload, "%02x" % (device.lqi or 0x00))


def build_plugin_9e01_frame_content(self, device, endpoint_id, command_id, command):  # Green Power command
    self.log.logging("TransportPluginEncoder", "Debug", "build_plugin_9e01_frame_content %s command: 0x%02x" % (device.ieee, command_id), "%04x" % device.nwk)

    frame_payload = _gp_ieee(device)
    frame_payload += "%04x" % device.nwk
    frame_payload += "%02x" % (endpoint_id or 0x00)
    frame_payload += "%02x" % command_id
    frame_payload += "%08x" % (device.frame_counter or 0)
    frame_payload += command.serialize().hex() if command is not None else ""
    return encapsulate_plugin_frame("9e01", frame_payload, "%02x" % (device.lqi or 0x00))


def build_plugin_9e02_frame_content(self, device):  # Green Power device removed
    self.log.logging("TransportPluginEncoder", "Debug", "build_plugin_9e02_frame_content %s" % device.ieee, "%04x" % device.nwk)

    frame_payload = _gp_ieee(device)
    frame_payload += "%04x" % device.nwk
    return encapsulate_plugin_frame("9e02", frame_payload, "%02x" % 0x00)


# 9e03 flags
GP_HEARD_KNOWN = 0x01          # the GPD is commissioned
GP_HEARD_WINDOW_OPEN = 0x02    # the commissioning window was open on reception
GP_HEARD_ENCRYPTED = 0x04      # not decrypted by the radio: the command id is ciphertext
GP_HEARD_VIA_PROXY = 0x08      # tunneled by a proxy (router), not received by the coordinator
GP_HEARD_RSSI = 0x10           # rssi field is meaningful


def build_plugin_9e03_frame_content(self, ieee, command_id, flags, proxy_nwk, rssi, lqi):  # Green Power frame heard
    # What a GPDF tells about the pairing in progress. Never its payload: a
    # Commissioning payload carries the GPD key
    frame_payload = "%016x" % ieee
    frame_payload += "%02x" % (command_id & 0xFF)
    frame_payload += "%02x" % flags
    frame_payload += "%04x" % (0xFFFF if proxy_nwk is None else proxy_nwk)
    frame_payload += "%02x" % ((rssi or 0) & 0xFF)
    return encapsulate_plugin_frame("9e03", frame_payload, "%02x" % (lqi or 0x00))


# 9e04 states
GP_WINDOW_CLOSED = 0x00
GP_WINDOW_OPENED = 0x01
GP_WINDOW_DISABLED = 0x02      # pairing opened, Green Power commissioning not: GreenPowerEnable off


def build_plugin_9e04_frame_content(self, state, seconds):  # Green Power commissioning window
    frame_payload = "%02x" % state
    frame_payload += "%04x" % (seconds & 0xFFFF)
    return encapsulate_plugin_frame("9e04", frame_payload, "%02x" % 0x00)

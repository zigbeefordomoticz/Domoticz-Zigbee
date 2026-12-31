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
    Module: readAttrbutes

    Description: 

"""


import time

from Modules.basicOutputs import (identifySend, read_attribute,
                                  send_zigatecmd_zcl_ack,
                                  send_zigatecmd_zcl_noack)
from Modules.macPrefix import DEVELCO_PREFIX, OWON_PREFIX, casaiaPrefix
from Modules.manufacturer_code import (PREFIX_MAC_LEN, PREFIX_MACADDR_CASAIA,
                                       PREFIX_MACADDR_DEVELCO,
                                       PREFIX_MACADDR_IKEA_TRADFRI,
                                       PREFIX_MACADDR_LEGRAND,
                                       PREFIX_MACADDR_LIVOLO,
                                       PREFIX_MACADDR_OPPLE,
                                       PREFIX_MACADDR_TUYA,
                                       PREFIX_MACADDR_WIZER_HOME,
                                       PREFIX_MACADDR_XIAOMI, TUYA_MANUF_CODE,
                                       is_made_by_tuya,
                                       is_tuya_magic_packet_required)
from Modules.tools import (check_datastruct, get_device_config_param,
                           get_deviceconf_parameter_value,
                           getListOfEpForCluster, is_ack_tobe_disabled,
                           is_attr_unvalid_datastruct, is_time_to_perform_work,
                           reset_attr_datastruct, set_isqn_datastruct,
                           set_status_datastruct, set_timestamp_datastruct)
from Modules.tuya import tuya_cmd_0x0000_0xf0
from Modules.zigateConsts import ZIGATE_EP
from Modules.zlinky import get_OPTARIF
from Zigbee.zclRawCommands import rawaps_read_attribute_req

ATTRIBUTES = {
    "0000": [ 0x0004, 0x0005, 0x0000, 0x0001, 0x0002, 0x0003, 0x0006, 0x0007, 0x000A, 0x000F, 0x0010, 0x0015, 0x4000, 0xF000, ],
    "0001": [0x0000, 0x0001, 0x0003, 0x0020, 0x0021, 0x0033, 0x0035],
    "0002": [0x000, 0x0001, 0x0002, 0x0003, 0x0010, 0x0011, 0x0012, 0x0013, 0x0014],
    "0003": [0x0000],
    "0004": [0x0000],
    "0005": [0x0001, 0x0002, 0x0003, 0x0004],
    "0006": [0x0000, 0x4001, 0x4002, 0x4003],
    "0008": [0x0000],
    "000a": [0x0000],
    "000c": [0x0051, 0x0055, 0x006F, 0xFF05],
    "0019": [0x0001, 0x0002, 0x0003, 0x0004, 0x0005, 0x0006, 0x0007, 0x0008, 0x0009, 0x000A],
    "0020": [0x0000, 0x0001, 0x0002, 0x0003, 0x0004, 0x0005, 0x0006],
    "0100": [0x0000, 0x0001, 0x0002, 0x0010, 0x0011],
    "0101": [0x0000,0x0001,0x0002,0x0010,0x0011,0x0012,0x0013,0x0014,0x0015,0x0016,0x0017,0x0018,0x0019,0x0020,0x0023,0x0025,0x0026,0x0027,0x0028,0x0030,0x0032,0x0034,0x0040,0x0042,0x0043,0xFFFD,],
    "0102": [0x0000,0x0001,0x0002,0x0003,0x0004,0x0007,0x0008,0x0009,0x000A,0x000B,0x0010,0x0011,0x0014,0x0017,0xFFFD,],
    "0201": [0x0000, 0x0008, 0x0010, 0x0011, 0x0012, 0x0014, 0x0015, 0x0016, 0x001B, 0x001C, 0x001F, 0xFD00],
    "0202": [0x0000, 0x0001],
    "0204": [0x0000, 0x0001, 0x0002],
    "0300": [0x0000, 0x0001, 0x0003, 0x0004, 0x0007, 0x0008, 0x400A],
    "0400": [0x0000],
    "0402": [0x0000],
    "0403": [0x0000],
    "0405": [0x0000],
    "0406": [0x0000, 0x0001, 0x0010, 0x0011, 0x0012],
    "0500": [0x0000, 0x0001, 0x0002],
    "0502": [0x0000],
    "0702": [0x0000, 0x0017, 0x0200, 0x0301, 0x0302, 0x0303, 0x0306, 0x0400],
    "0705": [0x0000, 0x0001, 0x0002, 0x0003, 0x0004, 0x0005, 0x0006, 0x0010, 0x0011, 0x0020, 0x0021, 0x0022, 0x0030, 0x0031, 0x0032, 0x0033, 0x0034, 0x0035, 0x0040, 0x0080],
    "070d": [0x0000, 0x0001],
    "000f": [0x0000, 0x0051, 0x0055, 0x006F, 0xFFFD],
    "0b01": [0x000D],
    "0b04": [ 0x0000, 0x0300, 0x030d, 0x0400, 0x0401, 0x0405, 0x0505, 0x0508, 0x050b, 0x050e, 0x0600, 0x0601, 0x0602, 0x0603, 0x0604, 0x0605],
    "0b05": [0x0000],  # Tuya
    "e000": [0xd001, 0xd002, 0xd003 ],
    "e001": [0xd010, 0xd011, 0xd030 ],  # Tuya TS004F
    "fcc0": [ ],                        # Aqara / Opple
    "fc01": [0x0000, 0x0001, 0x0002],  # Legrand Cluster
    "fc21": [0x0001],
    "fc40": [0x0000],   # Legrand
    "fc57": [ ],  # Ikea STARKVIND
    "fc7d": [ 0x0001, 0x0002, 0x0003, 0x0004, 0x0005, 0x0006, 0x0007, 0x0008],   # Ikea STARKVIND
    "ff66": [ 0x0000, 0x0002, 0x0003],   # Zlinky
    "ff42": [ ],  # GammaTronique TIC Meter
}

def get_max_read_attributes(self, nwkid=None):
    """
    Return the maximum number of attributes to read per request for a given Zigbee device.

    Priority order:
        1. Pairing mode
        2. Device-specific configuration (highest priority)
        3. Manufacturer override (based on IEEE prefix)
        4. Plugin default (safest fallback)
    """

    # --- Device details ---
    device = self.ListOfDevices.get(nwkid, {})
    ieee = device.get("IEEE", "")
    prefix = ieee[:PREFIX_MAC_LEN]

    # --- Pairing safety: always use the plugin default while pairing ---
    if device.get("PairingInProgress"):
        return get_device_config_param(self, nwkid, "ReadAttributeChunkWhenPairing") or 3

    # --- Plugin default (fallback) ---
    plugin_default_chunk = self.pluginconf.pluginConf.get("ReadAttributeChunk") or 3
    
    # --- If there is an explicit per-device config, it takes precedence ---
    device_chunk = get_device_config_param(self, nwkid, "ReadAttributeChunk")
    if device_chunk is not None:
        self.log.logging( ["ReadAttributes", "ReadAttributeMaxAttributes"], "Debug", f"get_max_read_attributes({nwkid}) 'per-device config' => {device_chunk}", nwkid=nwkid, )
        return device_chunk

    # Start with plugin default; may be overridden below
    final_chunk = plugin_default_chunk

    # Manufacturer-specific overrides (only used when no device_chunk)
    MANUFACTURER_CHUNK_OVERRIDE = {
        PREFIX_MACADDR_IKEA_TRADFRI: lambda d: d,      # use plugin default
        PREFIX_MACADDR_TUYA: lambda d: 4,              # Tuya -> 4
        PREFIX_MACADDR_LIVOLO: lambda d: 3,            # Livolo -> 3
        PREFIX_MACADDR_LEGRAND: lambda d: d,           # Legrand -> plugin default
        PREFIX_MACADDR_WIZER_HOME: lambda d: d,        # Wiser/Schneider -> plugin default
        PREFIX_MACADDR_DEVELCO: lambda d: min(d, 12),  # Develco -> min(default,12)
        PREFIX_MACADDR_CASAIA: lambda d: min(d, 8),    # Owon -> min(default,8)
    }

    for prefix_set, compute_func in MANUFACTURER_CHUNK_OVERRIDE.items():
        if prefix in prefix_set:
            final_chunk = compute_func(plugin_default_chunk)
            break

    # --- Step 5: Logging and return ---
    self.log.logging( ["ReadAttributes", "ReadAttributeMaxAttributes"], "Debug", f"get_max_read_attributes({nwkid}) => {final_chunk}/{plugin_default_chunk}", nwkid=nwkid, )

    return final_chunk


def ReadAttributeReq( self, addr, EpIn, EpOut, Cluster, ListOfAttributes, manufacturer_spec="00", manufacturer="0000", ackIsDisabled=True, checkTime=True, forceLen=False, maxReadAttributesByRequest=None):

    maxReadAttributesByRequest = maxReadAttributesByRequest or get_max_read_attributes( self, addr )

    if forceLen:
        normalizedReadAttributeReq(self, addr, EpIn, EpOut, Cluster, ListOfAttributes, manufacturer_spec, manufacturer, ackIsDisabled, force=True) 
        
    elif not isinstance(ListOfAttributes, list) or len(ListOfAttributes) <= maxReadAttributesByRequest:
        normalizedReadAttributeReq(self, addr, EpIn, EpOut, Cluster, ListOfAttributes, manufacturer_spec, manufacturer, ackIsDisabled)
    else:
        for shortlist in split_list(ListOfAttributes, wanted_parts=maxReadAttributesByRequest):
            normalizedReadAttributeReq(self, addr, EpIn, EpOut, Cluster, shortlist, manufacturer_spec, manufacturer, ackIsDisabled)


def read_manufacturer_specific_attributes(self, nwkid, ep_out, cluster):
    """ Request a Read Attributes of Manufacturer specific attributes defined in Config file for this cluster"""
    manufacturer_code, manufacturer_attributes = retreive_manufacturer_specifics_attributes(self, nwkid, cluster)
    if manufacturer_code and manufacturer_attributes:
        # Log the message
        attributes_str = " ".join(f"0x{num:04x}" for num in manufacturer_attributes)
        self.log.logging("ReadAttributes", "Debug", f"Request Manuf.Specific Attributes for cluster {cluster} for {nwkid} {ep_out} {attributes_str}", nwkid=nwkid)

        # Perform the Request
        ReadAttributeReq( self, nwkid, ZIGATE_EP, ep_out, cluster, manufacturer_attributes, manufacturer_spec="01", manufacturer=manufacturer_code, ackIsDisabled=is_ack_tobe_disabled(self, nwkid), checkTime=False, )


def split_list(list_in, wanted_parts=1):
    """
    Split the list of attrributes in wanted part
    """
    return [list_in[x : x + wanted_parts] for x in range(0, len(list_in), wanted_parts)]


def normalizedReadAttributeReq(self, addr, EpIn, EpOut, Cluster, ListOfAttributes, manufacturer_spec, manufacturer, ackIsDisabled, force=False):
    # Check if the device is unreachable
    device_health = self.ListOfDevices.get(addr, {}).get("Health")
    if device_health == "Not Reachable":
        return

    direction = "00"
    # Check if datastruct exists
    check_datastruct(self, "ReadAttributes", addr, EpOut, Cluster)

    # Ensure ListOfAttributes is always a list
    if not isinstance(ListOfAttributes, list):
        ListOfAttributes = [ListOfAttributes]

    lenAttr = 0
    Attr = ""
    attributeList = []

    # Logging received attributes
    self.log.logging("ReadAttributes", "Debug2", f"attributes: {ListOfAttributes}", nwkid=addr)

    # Process each attribute
    for x in ListOfAttributes:
        # Skip if the EpOut is 'f2' (GreenZigbee)
        if EpOut == 'f2':
            self.log.logging("ReadAttributes", "Debug", f"Skipping Read attribute on GreenZigbee Ep: {EpOut} Cluster: {Cluster} Attribute: {x}", nwkid=addr)
            continue

        Attr_ = f"{x:04x}"
        # Skip the attribute if needed
        if not force and skipThisAttribute(self, addr, EpOut, Cluster, Attr_):
            self.log.logging("ReadAttributes", "Debug", f"Skipping attribute {addr}/{EpOut} {Cluster} {Attr_}", nwkid=addr)
            continue

        # Reset attribute datastruct
        reset_attr_datastruct(self, "ReadAttributes", addr, EpOut, Cluster, Attr_)

        Attr += Attr_
        lenAttr += 1
        attributeList.append(Attr_)

    # If no attributes to read, return
    if lenAttr == 0:
        return

    # Log the final request details
    self.log.logging(
        "ReadAttributes",
        "Debug",
        f"-- normalizedReadAttrReq ---- addr = {addr} Cluster = {Cluster} Attributes = {', '.join(f'0x{num:04x}' for num in ListOfAttributes)}",
        nwkid=addr,
    )

    # Read attributes
    i_sqn = read_attribute(self, addr, EpIn, EpOut, Cluster, direction, manufacturer_spec, manufacturer, lenAttr, Attr, ackIsDisabled=ackIsDisabled)

    # Set ISQN for each attribute
    for x in attributeList:
        set_isqn_datastruct(self, "ReadAttributes", addr, EpOut, Cluster, x, i_sqn)

    # Set timestamp for the read attributes
    set_timestamp_datastruct(self, "ReadAttributes", addr, EpOut, Cluster, int(time.time()))


def skipThisAttribute(self, addr, EpOut, Cluster, Attr):
    if is_attr_unvalid_datastruct(self, "ReadAttributes", addr, EpOut, Cluster, Attr):
        return True
    if "Model" in self.ListOfDevices[addr]:
        return False
    if self.ListOfDevices[addr]["Model"] not in self.DeviceConf:
        return False
    model = self.ListOfDevices[addr]["Model"]
    if "ReadAttributes" not in self.DeviceConf[model]:
        return False
    if Cluster not in self.DeviceConf[model]["ReadAttributes"]:
        return False
    if Attr in self.DeviceConf[model]["ReadAttributes"][Cluster]:
        self.log.logging( "ReadAttributes", "Debug", "Skip Attribute 6 %s/%s %s %s" % (addr, EpOut, Cluster, Attr), addr)
        self.log.logging( "ReadAttributes", "Debug", "normalizedReadAttrReq - Skip Read Attribute due to DeviceConf Nwkid: %s Cluster: %s Attribute: %s" % (addr, Cluster, Attr), nwkid=addr, )
        return False
    return True


def retreive_attributes_from_zcl_standard( self, cluster):
    
    if cluster in self.readZclClusters and "Attributes" in self.readZclClusters[ cluster ]:
        return [ int(str_att, 16) for str_att in list( self.readZclClusters[cluster]["Attributes"].keys()) ]
    return ATTRIBUTES[ cluster ] if cluster in ATTRIBUTES else None


def retreive_ListOfAttributesByCluster(self, key, Ep, cluster):

    targetAttribute = retreive_attributes_based_on_configuration(self, key, cluster)
    if targetAttribute is not None:
        return targetAttribute

    targetAttribute = retreive_attributes_from_default_device_list(self, key, Ep, cluster)
    if targetAttribute is not None:
        return targetAttribute

    # Attribute based on default
    targetAttribute = retreive_attributes_from_default_plugin_list(self, key, Ep, cluster)
    if targetAttribute is not None:
        return targetAttribute
    return []


def retreive_attributes_based_on_configuration(self, key, cluster):
    model_name = self.ListOfDevices[key].get("Model")
    if model_name is None:
        return None
    if model_name not in self.DeviceConf:
        return None
    if "ReadAttributes" not in self.DeviceConf[model_name]:
        return None
    if cluster not in self.DeviceConf[model_name]["ReadAttributes"]:
        return None

    return [
        int(attr, 16)
        for attr in self.DeviceConf[model_name][
            "ReadAttributes"
        ][cluster]
    ]

def retreive_manufacturer_specifics_attributes(self, nwkid, cluster):
    model_name = self.ListOfDevices[nwkid].get("Model")
    if model_name is None:
        return None, None

    if model_name not in self.DeviceConf:
        return None, None

    manufacturer_clusters = self.DeviceConf[model_name].get("ManufacturerAttributes")
    manufacturer_code = self.DeviceConf[model_name].get("ManufacturerCode")

    if manufacturer_clusters is None or manufacturer_code is None:
        return None, None

    if cluster not in manufacturer_clusters:
        return None, None

    return manufacturer_code, [ int(attr, 16) for attr in manufacturer_clusters[ cluster ] ]
 

def retreive_attributes_from_default_device_list(self, key, Ep, cluster):

    if "Attributes List" not in self.ListOfDevices[key]:
        return None
    if "Ep" not in self.ListOfDevices[key]["Attributes List"]:
        return None
    if Ep not in self.ListOfDevices[key]["Attributes List"]["Ep"]:
        return None
    if cluster not in self.ListOfDevices[key]["Attributes List"]["Ep"][Ep]:
        return None

    self.log.logging("ReadAttributes", "Debug", "retreive_ListOfAttributesByCluster: Attributes from Attributes List", nwkid=key)
    targetAttribute = [
        int(attr, 16)
        for attr in self.ListOfDevices[key]["Attributes List"]["Ep"][Ep][
            cluster
        ]
    ]

    # Special Hacks
    if "Model" in self.ListOfDevices[key] and (
        (self.ListOfDevices[key]["Model"] == "SPE600" and cluster == "0702")
        or (self.ListOfDevices[key]["Model"] == "TS0302" and cluster == "0102")
    ):  # Zemismart Blind switch
        for addattr in retreive_attributes_from_zcl_standard( self, cluster):
            if addattr not in targetAttribute:
                targetAttribute.append(addattr)
    return targetAttribute


def retreive_attributes_from_default_plugin_list(self, key, Ep, cluster):

    targetAttribute = None
    targetAttribute = retreive_attributes_from_zcl_standard( self, cluster)
    if targetAttribute is None:
        self.log.logging( "ReadAttributes", "Debug", "retreive_ListOfAttributesByCluster: Missing Attribute for cluster %s" % cluster)
        targetAttribute = [0x0000]
        
    self.log.logging( "ReadAttributes", "Debug", "---- retreive_ListOfAttributesByCluster: List of Attributes for cluster %s : " % (
        cluster) + " ".join("0x{:04x}".format(num) for num in targetAttribute), nwkid=key,)

    return targetAttribute


def ping_tuya_device(self, key):

    PING_CLUSTER = "0000" 
    PING_ATTRIBUTE = "0001"
    self.log.logging("ReadAttributes", "Log", "Ping Tuya Devices - Key: %s" % (key), nwkid=key)
    return read_attribute( self, key, ZIGATE_EP, "01", PING_CLUSTER, "00", "00", "0000", "%02x" % (0x01), PING_ATTRIBUTE, ackIsDisabled=False, )


def ping_device_with_read_attribute(self, key):
    # In order to ping a device, we simply send a Read Attribute on Cluster 0x0000 and looking for Attribute 0x0000
    # This Cluster/Attribute is mandatory for each devices.
    PING_CLUSTER = "0000"
    PING_CLUSTER_ATTRIBUTE = "0000"

    self.log.logging("ReadAttributes", "Debug", "Ping Device Physical device - Key: %s" % (key), nwkid=key)

    if "Model" in self.ListOfDevices[key] and self.ListOfDevices[key]["Model"] in ("GL-B-007Z",):
        PING_CLUSTER = "0006"
        PING_CLUSTER_ATTRIBUTE = "0000"

    ListOfEp = getListOfEpForCluster(self, key, PING_CLUSTER)
    for EPout in ListOfEp:
        check_datastruct(self, "ReadAttributes", key, EPout, PING_CLUSTER)
        
        i_sqn = read_attribute( self, key, ZIGATE_EP, EPout, PING_CLUSTER, "00", "00", "0000", "%02x" % (0x01), PING_CLUSTER_ATTRIBUTE, ackIsDisabled=False, )

        set_isqn_datastruct(self, "ReadAttributes", key, EPout, PING_CLUSTER, PING_CLUSTER_ATTRIBUTE, i_sqn)
        # Let's ping only 1 EndPoint
        break

def ping_devices_via_group(self):
    
    if self.groupmgt is None or not self.pluginconf.pluginConf["pingViaGroup"]:
        return
    self.log.logging("ReadAttributes", "Log", "ping_devices_via_group")
    
    target_groupid = "%04x" %self.pluginconf.pluginConf["pingViaGroup"] 
    rawaps_read_attribute_req(self, target_groupid, "01", "01", "0000", "00", "00", "0000", "0000", groupaddrmode=True)
    
def ReadAttributeRequest_0000(self, key, fullScope=True):
    # Basic Cluster
    # The Ep to be used can be challenging, as if we are in the discovery process, the list of Eps is not yet none and it could even be that the Device has only 1 Ep != 01

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0000 - Key: %s , Scope: %s" % (key, fullScope), nwkid=key)
    EPout = "01"

    # Checking if Ep list is empty, in that case we are in discovery mode and
    # we don't really know what are the EPs we can talk to.
    if not fullScope or self.ListOfDevices[key]["Ep"] is None or self.ListOfDevices[key]["Ep"] == {}:
        ReadAttributeRequest_0000_for_pairing(self, key)
    else:
        ReadAttributeRequest_0000_for_general(self, key)


def ReadAttributeRequest_0000_for_pairing(self, key):
    self.log.logging("ReadAttributes", "Debug", "--> Not full scope", nwkid=key)
    self.log.logging("ReadAttributes", "Debug", "--> Build list of Attributes", nwkid=key)

    device_model = self.ListOfDevices[key].get("Model","")
    device_manufacturer = self.ListOfDevices[key].get("Manufacturer","")
    device_ieee = self.ListOfDevices[key].get("IEEE","")

    listAttributes = []
    ListOfEp = getListOfEpForCluster(self, key, "0000")
    self.log.logging("ReadAttributes", "Debug", "--> ListOfEp with 0x0000: %s" %str(ListOfEp), nwkid=key)
    if len(ListOfEp) == 0 and "Ep" in self.ListOfDevices[key]:
        for x in self.ListOfDevices[ key ]["Ep"]:
            ListOfEp.append( x )

    self.log.logging("ReadAttributes", "Debug", "--> Build list Eps for Cluster Basic %s" %str(ListOfEp), nwkid=key)

    # Do we Have Manufacturer
    if ListOfEp and device_manufacturer in [ {}, ""]:
        self.log.logging("ReadAttributes", "Debug", "Request Basic  Manufacturer via Read Attribute request: %s" % "0004", nwkid=key)
        if 0x0004 not in listAttributes:
            listAttributes.append(0x0004)

    # Do We have Model Name
    if ( ListOfEp and device_model in [ {}, ""] ):
        self.log.logging("ReadAttributes", "Debug", "Request Basic  Model Name via Read Attribute request: %s" % "0005", nwkid=key)
        if 0x0005 not in listAttributes:
            listAttributes.append(0x0005)

    # Check if Model Name should be requested
    if self.ListOfDevices[key]["Manufacturer"] == "1110":  # Profalux.
        if 0x0010 not in listAttributes:
            listAttributes.append(0x0010)

    elif self.ListOfDevices[key]["Manufacturer"] == "Legrand":
        self.log.logging("ReadAttributes", "Debug", "----> Adding: %s" % "f000", nwkid=key)
        if 0x4000 not in listAttributes:
            listAttributes.append(0x4000)
        if 0xF000 not in listAttributes:
            listAttributes.append(0xF000)
    
    if is_tuya_magic_packet_required(self, device_model, device_ieee):
        ReadAttributeRequest_0000_for_tuya(self, key)

    listAttributes = add_attributes_from_device_certified_conf(self, key, "0000", listAttributes)
    self.log.logging("ReadAttributes", "Log", "EP: %s Attributes: %s" % (self.ListOfDevices[key]["Ep"], str(listAttributes)), key)

    if len(ListOfEp) == 0:
        # We don't have yet any Endpoint information , we will then try several known Endpoint, and luckly we will get some answers
        self.log.logging( "ReadAttributes", "Debug", "Request Basic  via Read Attribute request: " + key + " EPout = " + "01, 02, 03, 06, 09, 0b", nwkid=key, )

        if ( device_ieee[: PREFIX_MAC_LEN] in PREFIX_MACADDR_XIAOMI or device_ieee[: PREFIX_MAC_LEN] in PREFIX_MACADDR_OPPLE):
            self.log.logging( "ReadAttributes", "Debug", "Request Basic  Opple : " + key + " EPout = " + "01, 02, 03, 06, 09, 0b", nwkid=key, )
            ReadAttributeReq(self, key, ZIGATE_EP, "01", "0000", listAttributes, ackIsDisabled=False, checkTime=False)

        elif ( device_ieee[: len(DEVELCO_PREFIX)] in DEVELCO_PREFIX):
            self.log.logging( "ReadAttributes", "Debug", "Request Basic  Develco : " + key + " EPout = " + "01, 02, 03, 06, 09, 0b", nwkid=key, )
            ReadAttributeReq(self, key, ZIGATE_EP, "02", "0000", listAttributes, ackIsDisabled=False, checkTime=False)
            
        elif device_ieee[:PREFIX_MAC_LEN] in PREFIX_MACADDR_TUYA:  
            self.log.logging( "ReadAttributes", "Debug", "Request Basic  Tuya : " + key + " EPout = " + "01", nwkid=key, )
            ReadAttributeReq(self, key, ZIGATE_EP, "01", "0000", listAttributes, ackIsDisabled=False, checkTime=False)
            ReadAttributeReq(self, key, ZIGATE_EP, "01", "0000", listAttributes, ackIsDisabled=False, checkTime=False)
            
        else:
            ReadAttributeReq(self, key, ZIGATE_EP, "01", "0000", listAttributes, ackIsDisabled=False, checkTime=False)
            ReadAttributeReq(self, key, ZIGATE_EP, "0b", "0000", listAttributes, ackIsDisabled=False, checkTime=False)  # Schneider
            ReadAttributeReq(self, key, ZIGATE_EP, "02", "0000", listAttributes, ackIsDisabled=False, checkTime=False)
            ReadAttributeReq(self, key, ZIGATE_EP, "03", "0000", listAttributes, ackIsDisabled=False, checkTime=False)
            ReadAttributeReq(self, key, ZIGATE_EP, "06", "0000", listAttributes, ackIsDisabled=False, checkTime=False)  # Livolo
            ReadAttributeReq(self, key, ZIGATE_EP, "09", "0000", listAttributes, ackIsDisabled=False, checkTime=False)

    else:
        for epout in ListOfEp:
            self.log.logging( "ReadAttributes", "Debug", "Request Basic via Read Attribute request: " + key + " EPout = " + epout + " Attributes: " + str(listAttributes), nwkid=key, )
            if epout == "01" and device_ieee[: len(DEVELCO_PREFIX)] == DEVELCO_PREFIX:
                self.log.logging( "ReadAttributes", "Debug", "skip ReadAttribute( 0000 ) because DEVELCO_PREFIX", key)
                # prevent doing a read attribute on Ep 0x01 for Develco
                continue

            if if_casaia_cms323( ListOfEp, device_ieee) and epout != "01":
                self.log.logging( "ReadAttributes", "Debug", "skip ReadAttribute( 0000 ) because CMS323", key)
                # Do only Ep 01
                continue

            ReadAttributeReq(self, key, ZIGATE_EP, epout, "0000", listAttributes, ackIsDisabled=False, checkTime=False)

def if_casaia_cms323( ListOfEp, ieee):
    if (
        ieee[: len(casaiaPrefix)] != casaiaPrefix
        and ieee[: len(OWON_PREFIX)] != OWON_PREFIX
    ):
        return False
   
    return "01" in ListOfEp and "02" in ListOfEp and "04" in ListOfEp

def add_attributes_from_device_certified_conf(self, key, cluster, listAttributes):

    attributes = retreive_attributes_based_on_configuration(self, key, cluster)
    if attributes is None:
        return listAttributes

    for attr in attributes:
        if int(str(attr), 16) not in listAttributes:
            listAttributes.append(int(attr, 16))  # pytype: disable=wrong-arg-types
    return listAttributes

def ReadAttributeRequest_0000_for_tuya(self, key):
    self.log.logging("ReadAttributes", "Status", "-- Magic packet read for tuya %s" %key, nwkid=key)
    listAttributes = [ 0x0004, 0x0000, 0x0001, 0x0005, 0x0007, 0xfffe] 
    ReadAttributeReq(self, key, ZIGATE_EP, "01", "0000", listAttributes, ackIsDisabled=False, checkTime=False, forceLen=True)
            

def ReadAttributeRequest_0000_for_general(self, key):

    self.log.logging("ReadAttributes", "Debug", "--> Full scope", nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0000")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0000"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if "Model" in self.ListOfDevices[key] and self.ListOfDevices[key]["Model"] != {}:
            if "lumi" in str(self.ListOfDevices[key]["Model"]):
                listAttributes.append(0xFF01)
                listAttributes.append(0xFF02)

            if "TS0302" in str(self.ListOfDevices[key]["Model"]):  # Inter Blind Zemismart
                listAttributes.append(0xFFFD)
                listAttributes.append(0xFFFE)
                listAttributes.append(0xFFE1)
                listAttributes.append(0xFFE2)
                listAttributes.append(0xFFE3)

        # Adjustement before request
        listAttrSpecific = []
        listAttrGeneric = []
        manufacturer_code = "0000"

        if self.ListOfDevices[key]['IEEE'][:PREFIX_MAC_LEN] in PREFIX_MACADDR_TUYA:
            self.log.logging("ReadAttributes", "Debug", "----> Tuya Hardware: %s" % "fffe", nwkid=key)
            tuya_attributes = [ 0x0004, 0x0000, 0x0001, 0x0005, 0x0007, 0xfffe]
            ReadAttributeReq( self, key, ZIGATE_EP, EPout, "0000", tuya_attributes, ackIsDisabled=is_ack_tobe_disabled(self, key), checkTime=False, )

            # Another brand with the same IEEE prefix: also read what its certified configuration asks for
            listAttributes = []
            if not is_made_by_tuya(self.ListOfDevices[key]):
                certified_attributes = retreive_attributes_based_on_configuration(self, key, "0000") or []
                listAttributes = [ attr for attr in certified_attributes if attr not in tuya_attributes ]

        if (
            ("Manufacturer" in self.ListOfDevices[key] and self.ListOfDevices[key]["Manufacturer"] == "105e")
            or ("Manufacturer Name" in self.ListOfDevices[key] and self.ListOfDevices[key]["Manufacturer Name"] == "Schneider Electric")
            or ("Model" in self.ListOfDevices[key] and self.ListOfDevices[key]["Model"] in ("EH-ZB-VAC"))
        ):
            # We need to break the Read Attribute between Manufacturer specifcs one and teh generic one
            manufacturer_code = "105e"
            for _attr in list(listAttributes):
                if _attr in (0xE000, 0xE001, 0xE002):
                    listAttrSpecific.append(_attr)
                else:
                    listAttrGeneric.append(_attr)
            del listAttributes
            listAttributes = listAttrGeneric
        
        elif "Manufacturer" in self.ListOfDevices[key] and self.ListOfDevices[key]["Manufacturer"] == "100b":
            manufacturer_code = "100b"
            for _attr in list(listAttributes):
                if _attr in (0x0033, ):
                    listAttrSpecific.append(_attr)
                else:
                    listAttrGeneric.append(_attr)
            del listAttributes
            listAttributes = listAttrGeneric

        if listAttributes:
            # self.log.logging( "ReadAttributes", 'Debug', "Request Basic  via Read Attribute request %s/%s %s" %(key, EPout, str(listAttributes)), nwkid=key)
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Basic  via Read Attribute request %s/%s " % (key, EPout)
                + " ".join("0x{:04x}".format(num) for num in listAttributes),
                nwkid=key,
            )
            ReadAttributeReq( self, key, ZIGATE_EP, EPout, "0000", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key), checkTime=False, )

        if listAttrSpecific:
            # self.log.logging( "ReadAttributes", 'Debug', "Request Basic  via Read Attribute request Manuf Specific %s/%s %s" %(key, EPout, str(listAttrSpecific)), nwkid=key)
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Basic  via Read Attribute request Manuf Specific %s/%s " % (key, EPout)
                + " ".join("0x{:04x}".format(num) for num in listAttrSpecific),
                nwkid=key,
            )
            ReadAttributeReq( self, key, ZIGATE_EP, EPout, "0000", listAttrSpecific, manufacturer_spec="01", manufacturer=manufacturer_code, ackIsDisabled=is_ack_tobe_disabled(self, key), checkTime=False, )


def ReadAttributeRequest_0001(self, key, force_disable_ack=None):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0001 - Key: %s " % key, nwkid=key)

    # Power Config
    ListOfEp = getListOfEpForCluster(self, key, "0001")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0001"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Power Config via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            if force_disable_ack:
                ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0001", listAttributes, ackIsDisabled=True)
            else:
                ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0001", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

def ReadAttributeRequest_0002(self, key, force_disable_ack=None):
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0002 - Key: %s " % key, nwkid=key)

    # Device Temperature
    ListOfEp = getListOfEpForCluster(self, key, "0002")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0002"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Device Temperature Config via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            if force_disable_ack:
                ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0002", listAttributes, ackIsDisabled=True)
            else:
                ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0002", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0006_0000(self, key):
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0006 focus on 0x0000 Key: %s " % key, nwkid=key)

    if get_deviceconf_parameter_value(self, self.ListOfDevices[key]["Model"], "DisableOnOffPolling"):
        return
    
    ListOfEp = getListOfEpForCluster(self, key, "0006")
    for EPout in ListOfEp:
        listAttributes = [0]
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0006", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0006_400x(self, key):
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0006 focus on 0x400x attributes- Key: %s " % key, nwkid=key)

    model = self.ListOfDevices[key].get("Model", "")
    ListOfEp = getListOfEpForCluster(self, key, "0006")
    for EPout in ListOfEp:
        listAttributes = []
        if get_deviceconf_parameter_value(self, model, "PowerOnOffStateAttribute8002", return_default=False):
            listAttributes.append(0x8002)
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "-----requesting Attribute 0x0006/0x8002 for PowerOn state for device : %s" % key,
                nwkid=key,
            )
        else:
            listAttributes.append(0x4003)
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "-----requesting Attribute 0x0006/0x4003 for PowerOn state for device : %s" % key,
                nwkid=key,
            )

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request OnOff 0x4000x attributes via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0006", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0006(self, key):
    # Cluster 0x0006

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0006 - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0006")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0006"):
            if get_deviceconf_parameter_value(self, self.ListOfDevices[key]["Model"], "DisableOnOffPolling") and iterAttr == 0x0000:
                continue

            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request OnOff status via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0006", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0008_0000(self, key):
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0008 focus on 0x0008/0000 Key: %s " % key, nwkid=key)
    if get_deviceconf_parameter_value(self, self.ListOfDevices[key]["Model"], "DisableLevelControlPolling"):
        return

    ListOfEp = getListOfEpForCluster(self, key, "0008")
    for EPout in ListOfEp:
        listAttributes = [0]
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0008", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0008(self, key):
    # Cluster 0x0008

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0008 - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0008")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0008"):
            if get_deviceconf_parameter_value(self, self.ListOfDevices[key]["Model"], "DisableLevelControlPolling") and iterAttr == 0x0000:
                continue
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Level Control via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0008", 0x0000, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0020(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0020 - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0020")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0020"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Polling via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0020", 0x0000)


def ReadAttributeRequest_000c(self, key):
    # Cluster 0x000c with attribute 0x0055 / Xiaomi Power and Metering
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_000c - Key: %s " % key, nwkid=key)

    
    
    ListOfEp = getListOfEpForCluster(self, key, "000c")
    for EPout in ListOfEp:
        listAttributes = retreive_ListOfAttributesByCluster(self, key, EPout, "000c")
        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request 0x000c info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "000c", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0019(self, key):
    # Cluster 0x000c with attribute 0x0055 / Xiaomi Power and Metering
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0019 - Key: %s " % key, nwkid=key)

    ListOfEp = getListOfEpForCluster(self, key, "0019")
    for EPout in ListOfEp:
        listAttributes = retreive_ListOfAttributesByCluster(self, key, EPout, "0019")
        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request 0x0019 info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0019", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0100(self, key):

    self.log.logging("ReadAttributes", "Debug", "Request shade Configuration status Read Attribute request: " + key, nwkid=key)

    ListOfEp = getListOfEpForCluster(self, key, "0100")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0100"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request 0x0100 info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0100", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0101(self, key):

    self.log.logging("ReadAttributes", "Debug", "Request Doorlock Read Attribute request: " + key, nwkid=key)

    ListOfEp = getListOfEpForCluster(self, key, "0101")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0101"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

            if listAttributes:
                self.log.logging(
                    "ReadAttributes",
                    "Debug",
                    "Request 0x0101 info via Read Attribute request: " + key + " EPout = " + EPout,
                    nwkid=key,
                )
                ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0101", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0101_0000(self, key):
    self.log.logging("ReadAttributes", "Debug", "Request DoorLock Read Attribute request: " + key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0101")
    for EPout in ListOfEp:
        listAttributes = [0x0000]
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0101", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0102(self, key):

    self.log.logging("ReadAttributes", "Debug", "Request Windows Covering status Read Attribute request: " + key, nwkid=key)

    ListOfEp = getListOfEpForCluster(self, key, "0102")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0102"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

            if listAttributes:
                self.log.logging(
                    "ReadAttributes",
                    "Debug",
                    "Request 0x0102 info via Read Attribute request: " + key + " EPout = " + EPout,
                    nwkid=key,
                )
                ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0102", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0102_0008(self, key):
    self.log.logging("ReadAttributes", "Debug", "Request Windows Covering status Read Attribute request: " + key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0102")
    for EPout in ListOfEp:
        listAttributes = [0x0008]
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0102", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))




def ReadAttributeRequest_0201(self, key):
    # Thermostat

    self.log.logging(["ReadAttributes", "Danfoss"], "Debug", "ReadAttributeRequest_0201 - Key: %s " % key, nwkid=key)
    _model_name = self.ListOfDevices[key].get("Model","")
    manufacturer = self.ListOfDevices[key].get("Manufacturer")
    manufacturer_name = self.ListOfDevices[key].get("Manufacturer Name")

    eps_list = getListOfEpForCluster(self, key, "0201")
    for ep_out in eps_list:
        attribute_list = []
        for attr in retreive_ListOfAttributesByCluster(self, key, ep_out, "0201"):
            if attr not in attribute_list:
                attribute_list.append(attr)

                if _model_name.find("Super TR") == 0:
                    self.log.logging("ReadAttributes", "Debug", "- req Attributes for  Super TR", nwkid=key)
                    attribute_list.append(0x0403)
                    attribute_list.append(0x0405)
                    attribute_list.append(0x0406)
                    attribute_list.append(0x0408)
                    attribute_list.append(0x0409)

        # Adjustement before request
        attr_spec_list = []
        appt_generic_list = []
        manufacturer_code = "0000"

        if manufacturer in ("105e","113c") or manufacturer_name in ("Schneider Electric", "OWON", "CASAIA"):
            # We need to break the Read Attribute between Manufacturer specifcs one and the generic one
            if manufacturer_name == "Schneider Electric":
                manufacturer_code = "105e"

            elif manufacturer_name in ("OWON", "CASAIA"):
                manufacturer_code = "113c"

            for _attr in list(attribute_list):
                if _attr in (0xE011, 0x0E20, 0xFD00):
                    appt_generic_list.append(_attr)
                else:
                    appt_generic_list.append(_attr)
            del attribute_list
            attribute_list = appt_generic_list

        elif manufacturer == "1246" or manufacturer_name == "Danfoss":
            manufacturer_code = "1246"
            for _attr in list(attribute_list):
                if _attr in (0x4000, 0x4010, 0x4011, 0x4015, 0x4020):
                    attr_spec_list.append(_attr)
                else:
                    appt_generic_list.append(_attr)
            del attribute_list
            attribute_list = appt_generic_list

        if attribute_list:
            self.log.logging( ["ReadAttributes", "Danfoss"], "Debug", "Request Thermostat via Read Attribute request %s/%s " % (key, ep_out) + " ".join("0x{:04x}".format(num) for num in attribute_list), nwkid=key, )
            ReadAttributeReq( self, key, ZIGATE_EP, ep_out, "0201", attribute_list, ackIsDisabled=is_ack_tobe_disabled(self, key), checkTime=False, )

        if attr_spec_list:
            self.log.logging( ["ReadAttributes", "Danfoss"], "Debug", "Request Thermostat via Read Attribute request Manuf Specific %s/%s " % (key, ep_out) + " ".join("0x{:04x}".format(num) for num in attr_spec_list), nwkid=key, )
            ReadAttributeReq( self, key, ZIGATE_EP, ep_out, "0201", attr_spec_list, manufacturer_spec="01", manufacturer=manufacturer_code, ackIsDisabled=is_ack_tobe_disabled(self, key), checkTime=False, )

        read_manufacturer_specific_attributes(self, key, ep_out, "0201")


def ReadAttributeRequest_thermostat_cool_setpoint(self, nwkid):
    """Request attribute 0x0011 (Occupied Cooling point)"""

    self.log.logging(
        "ReadAttributes", "Debug",
        f"ReadAttributeRequest_thermostat_cool_setpoint / 0x0011 - Key: {nwkid}",
        nwkid=nwkid
    )

    eps_list = getListOfEpForCluster(self, nwkid, "0201")

    attributes_list = [0x0011]  # Define attributes list before looping

    for EPout in eps_list:
        cluster_0201 = self.ListOfDevices.get(nwkid, {}).get("Ep", {}).get(EPout, {}).get("0201")
        if cluster_0201:
            ReadAttributeReq(self, nwkid, ZIGATE_EP, EPout, "0201", attributes_list, ackIsDisabled=is_ack_tobe_disabled(self, nwkid))


def ReadAttributeRequest_thermostat_unoccupied_heat_setpoint(self, nwkid):
    """Request attribute 0x0013 (Unoccupied Setpoint)"""

    self.log.logging(
        "ReadAttributes", "Debug",
        f"ReadAttributeRequest_thermostat_unoccupied_heat_setpoint / 0x0013 - Key: {nwkid}",
        nwkid=nwkid
    )

    eps_list = getListOfEpForCluster(self, nwkid, "0201")

    attributes_list = [0x0014]  # Define attributes list before looping

    for EPout in eps_list:
        cluster_0201 = self.ListOfDevices.get(nwkid, {}).get("Ep", {}).get(EPout, {}).get("0201")
        if cluster_0201:
            ReadAttributeReq(self, nwkid, ZIGATE_EP, EPout, "0201", attributes_list, ackIsDisabled=is_ack_tobe_disabled(self, nwkid))



def ReadAttributeRequest_0201_0012(self, nwkid):
    """ Request attribute 0x0012 (Occupied Setpoint)"""

    self.log.logging(
        ["ReadAttributes", "Danfoss"], "Debug",
        f"ReadAttributeRequest_0201_0012 / 0x0011 - Key: {nwkid}",
        nwkid=nwkid
    )

    eps_list = getListOfEpForCluster(self, nwkid, "0201")

    attributes_list = [0x0012]  # Define attributes list before looping

    for EPout in eps_list:
        cluster_0201 = self.ListOfDevices.get(nwkid, {}).get("Ep", {}).get(EPout, {}).get("0201")
        if cluster_0201:
            ReadAttributeReq(self, nwkid, ZIGATE_EP, EPout, "0201", attributes_list, ackIsDisabled=is_ack_tobe_disabled(self, nwkid))


def ReadAttributeRequest_0202(self, key):
    # Fan Control
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0202 - Key: %s " % key, nwkid=key)

    ListOfEp = getListOfEpForCluster(self, key, "0202")
    for EPout in ListOfEp:
        listAttributes = [0x0001]
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0202"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)
        if listAttributes:
            self.log.logging("ReadAttributes", "Debug", "Request 0202 %s/%s 0202 %s " % (key, EPout, listAttributes), nwkid=key)
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0202", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0204(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0204 - Key: %s " % key, nwkid=key)

    ListOfEp = getListOfEpForCluster(self, key, "0204")
    for EPout in ListOfEp:
        listAttributes = [0x0001]
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0204"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)
        if listAttributes:
            self.log.logging("ReadAttributes", "Debug", "Request 0204 %s/%s 0204 %s " % (key, EPout, listAttributes), nwkid=key)
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0204", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0300(self, key):
    # Cluster 0x0300 - Color Control

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0300 - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0300")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0300"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Color Temp infos via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0300", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

def ReadAttributeRequest_0300_Color_Capabilities(self, key):
    # Cluster 0x0300 - Color Control

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0300_Color_Capabilities - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0300")
    for EPout in ListOfEp:
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0300", [ 0x400A], ackIsDisabled=is_ack_tobe_disabled(self, key))
   
def ReadAttributeRequest_0400(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0400 - Key: %s " % key, nwkid=key)

    ListOfEp = getListOfEpForCluster(self, key, "0400")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0400"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Illuminance info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0400", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0402(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0402 - Key: %s " % key, nwkid=key)

    _model = "Model" in self.ListOfDevices[key]
    ListOfEp = getListOfEpForCluster(self, key, "0402")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0402"):
            if iterAttr not in listAttributes and (
                not _model
                or self.ListOfDevices[key]["Model"] != "lumi.light.aqcn02"
            ):
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Temperature info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            if 'Model' in self.ListOfDevices[key] and self.ListOfDevices[key]["Model"] in ( "TS0201-_TZ3000_qaaysllp",):
                tuya_cmd_0x0000_0xf0(self, key)
                ReadAttributeReq(self, key, ZIGATE_EP, 'ff', "0402", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

            else:
                ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0402", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0403(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0403 - Key: %s " % key, nwkid=key)
    _model = "Model" in self.ListOfDevices[key]
    ListOfEp = getListOfEpForCluster(self, key, "0403")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0403"):
            if iterAttr not in listAttributes and (
                not _model
                or self.ListOfDevices[key]["Model"] != "lumi.light.aqcn02"
            ):
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Pression Atm info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0403", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0405(self, key):
    
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0405 - Key: %s " % key, nwkid=key)
    _model = "Model" in self.ListOfDevices[key]
    ListOfEp = getListOfEpForCluster(self, key, "0405")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0405"):
            if iterAttr not in listAttributes and (
                not _model
                or self.ListOfDevices[key]["Model"] != "lumi.light.aqcn02"
            ):
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Humidity info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            if 'Model' in self.ListOfDevices[key] and self.ListOfDevices[key]["Model"] in ( "TS0201-_TZ3000_qaaysllp",):
                tuya_cmd_0x0000_0xf0(self, key)
                ReadAttributeReq(self, key, ZIGATE_EP, 'ff', "0405", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

            else:
                ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0405", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0406(self, key):

    manufacturer = "0000"
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0406 - Key: %s " % key, nwkid=key)
    _model = "Model" in self.ListOfDevices[key]
    ListOfEp = getListOfEpForCluster(self, key, "0406")
    for EPout in ListOfEp:
        listAttributes = []
        listAttrSpecific = []

        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0406"):
            if iterAttr not in listAttributes and (
                not _model
                or self.ListOfDevices[key]["Model"] != "lumi.light.aqcn02"
            ):
                listAttributes.append(iterAttr)

        # Adjustement before request
        listAttrSpecific = []
        listAttrGeneric = []
        if _model and self.ListOfDevices[key]["Model"] in ("SML001", "SML002"):
            manufacturer = "100b"
            # We need to break the Read Attribute between Manufacturer specifcs one and teh generic one
            for _attr in list(listAttributes):
                if _attr in (0x0030, 0x0031):
                    listAttrSpecific.append(_attr)
                else:
                    listAttrGeneric.append(_attr)
            del listAttributes
            listAttributes = listAttrGeneric

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Occupancy info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0406", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

        if listAttrSpecific:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Occupancy info  via Read Attribute request Manuf Specific %s/%s %s" % (key, EPout, str(listAttributes)),
                nwkid=key,
            )
            ReadAttributeReq(
                self,
                key,
                ZIGATE_EP,
                EPout,
                "0406",
                listAttrSpecific,
                manufacturer_spec="01",
                manufacturer=manufacturer,
                ackIsDisabled=True,
                checkTime=False,
            )


def ReadAttributeRequest_0406_0010(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0406/0010- Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0406")
    listAttributes = [0x0010]
    for EPout in ListOfEp:
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0406", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

def ReadAttributeRequest_0406_0012(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0406/0012- Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0406")
    listAttributes = [0x0012]
    for EPout in ListOfEp:
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0406", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

def ReadAttributeRequest_0406_0020(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0406/0020- Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0406")
    listAttributes = [0x0020]
    for EPout in ListOfEp:
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0406", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

def ReadAttributeRequest_0406_0022(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0406/0022- Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0406")
    listAttributes = [0x0022]
    for EPout in ListOfEp:
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0406", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

def ReadAttributeRequest_0406_philips_0030(self, key):
    manufacturer = "100b"
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0406/0030- Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0406")
    listAttrSpecific = [0x0030]
    for EPout in ListOfEp:
        ReadAttributeReq(
            self,
            key,
            ZIGATE_EP,
            EPout,
            "0406",
            listAttrSpecific,
            manufacturer_spec="01",
            manufacturer=manufacturer,
            ackIsDisabled=is_ack_tobe_disabled(self, key),
        )

def ReadAttributeRequest_0500(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0500 - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0500")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0500"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "ReadAttributeRequest_0500 - %s/%s - %s" % (key, EPout, listAttributes),
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0500", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0502(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0502 - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0502")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0502"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "ReadAttributeRequest_0502 - %s/%s - %s" % (key, EPout, listAttributes),
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0502", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0702(self, key):
    # Cluster 0x0702 Metering

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0702 - Key: %s " % key, nwkid=key)
    _manuf = "Manufacturer" in self.ListOfDevices[key]
    ListOfEp = getListOfEpForCluster(self, key, "0702")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0702"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        # Adjustement before request
        listAttrSpecific = []
        listAttrGeneric = []
        if _manuf and self.ListOfDevices[key]["Manufacturer"] in ("105e", "113c"):
            # We need to break the Read Attribute between Manufacturer specifcs one and teh generic one
            for _attr in list(listAttributes):
                if self.ListOfDevices[key]["Manufacturer"] == "105e" and _attr in (0xE200, 0xE201, 0xE202):
                    listAttrSpecific.append(_attr)
                elif self.ListOfDevices[key]["Manufacturer"] == "113c" and _attr in [ 0x2000, 0x2001, 0x2002, 0x2100, 0x2101, 0x2102, 0x2103, 0x3000, 0x3001, 0x3002, 0x3100, 0x3101, 0x3102, 0x3103, 0x4000, 0x4001, 0x4002, 0x4100, 0x4101, 0x4102, 0x4103 ]:
                    listAttrSpecific.append(_attr)
                else:
                    listAttrGeneric.append(_attr)
            del listAttributes
            listAttributes = listAttrGeneric

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Metering info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(
                self,
                key,
                ZIGATE_EP,
                EPout,
                "0702",
                listAttributes,
                ackIsDisabled=is_ack_tobe_disabled(self, key),
                checkTime=True,
            )

        if listAttrSpecific:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Metering info  via Read Attribute request Manuf Specific %s/%s %s" % (key, EPout, str(listAttrSpecific)),
                nwkid=key,
            )
            ReadAttributeReq(
                self,
                key,
                ZIGATE_EP,
                EPout,
                "0702",
                listAttrSpecific,
                manufacturer_spec="01",
                manufacturer=self.ListOfDevices[key]["Manufacturer"],
                ackIsDisabled=True,
                checkTime=False,
            )

def ReadAttributeRequest_0705(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0705 - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "0705")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0705"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "ReadAttributeRequest_0705 - %s/%s - %s" % (key, EPout, listAttributes),
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0705", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

def ReadAttributeRequest_070d(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_070d - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "070d")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "070d"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "ReadAttributeRequest_070d - %s/%s - %s" % (key, EPout, listAttributes),
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "070d", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

def ReadAttributeRequest_0702_0000(self, key):
    # Cluster 0x0702 Metering / Specific 0x0000
    ListOfEp = getListOfEpForCluster(self, key, "0702")
    for EPout in ListOfEp:
        listAttributes = [0x0000]
        self.log.logging("ReadAttributes", "Debug", "Request Summation on 0x0702 cluster: " + key + " EPout = " + EPout, nwkid=key)
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0702", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0702_0017(self, key):
    """
    Reads the InletTemperature (Attribute 0x0017) from the Metering cluster (0x0702).

    Parameters:
        self: The instance of the class.
        key: The network identifier for the device.
    """

    # Define the cluster and attribute
    cluster_id = "0702"
    attributes_list = [0x0017,]

    # Get the list of endpoints for the cluster
    endpoints = getListOfEpForCluster(self, key, cluster_id)
    for endpoint in endpoints:
        self.log.logging(
            "ReadAttributes",
            "Debug",
            f"Requesting InletTemperature (Attribute {attributes_list}) on cluster {cluster_id} for key {key}, EP = {endpoint}.",
            nwkid=key
        )

        # Send the read attribute request
        ReadAttributeReq(self, key, ZIGATE_EP, endpoint, cluster_id, attributes_list, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0702_multiplier_divisor(self, key):
    ListOfEp = getListOfEpForCluster(self, key, "0702")
    for EPout in ListOfEp:
        listAttributes = [0x0300, 0x0302, 0x0301]
        self.log.logging("ReadAttributes", "Debug", "Request ReadAttributeRequest_0702 requesting Multiplier/Divisor" + key + " EPout = " + EPout, nwkid=key)
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0702", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeReq_ZLinky(self, nwkid):
 
    EPout = "01"
    self.log.logging(["ReadAttributes", "ZLinky"], "Debug", "ReadAttributeReq_ZLinky: " + nwkid + " EPout = " + EPout, nwkid=nwkid)

    for cluster in ( "0702", "0b01", "0b04" ):
        self.log.logging(["ReadAttributes", "ZLinky"], "Debug", "ReadAttributeReq_ZLinky: " + nwkid + " EPout = " + EPout + " Cluster = " + cluster, nwkid=nwkid)
        listAttributes = retreive_ListOfAttributesByCluster(self, nwkid, EPout, cluster)
        ReadAttributeReq(self, nwkid, ZIGATE_EP, EPout, cluster, listAttributes, ackIsDisabled=False)


def read_attribute_zlinky_optarif(self, nwkid):
    EPout = "01"
    self.log.logging(["ReadAttributes", "ZLinky"], "Debug", "read_attribute_zlinky_optarif: " + nwkid + " EPout = " + EPout, nwkid=nwkid)
    ReadAttributeReq(self, nwkid, ZIGATE_EP, EPout, "ff66", [0x0000, 0x0200, 0x0201], ackIsDisabled=False)


def ReadAttributeReq_Scheduled_ZLinky(self, nwkid):
    # - La couleur du jour est déterminée au fur et à mesure de l'année et est diffusée par Edf la veille vers 12h.
    # - Une journée Tempo commence à 6h du matin jusqu'au lendemain même heure.
    # - Les heures creuses sont de 22h à 6h du matin, sur tout le territoire.
    # - Les Samedi et Jours fériés ne sont Jamais ''Rouge'' et les Dimanche toujours ''Bleu''.
    # - Une saison tempo est de Septembre à Août. Le 1er Septembre, le compteur de jour restant est remis à 0.

    # Purpose is to retreive the Color
    WORK_TO_BE_DONE = { 
        "ff66": [  
            0x0001,   # Couleur du lendemain 
            0x0200,   # LTARF ( Libellé tarif fournisseur en cours)
            0x0217,   # STGE to get next day color for Standard
        ],
        "0702": [ 
            0x0020,   # Periode Tarifaire en cours 
        ]
    }

    ep_out = "01"

    # Check if we already have the OPTARIF attribute to know which attribute we need to read for the color, if not request it for next time
    raw_optarif = get_OPTARIF(self, nwkid) or ""
    optarif = str(raw_optarif)[:2]

    if optarif is None or optarif not in { "BA", "HC", "HE", "EJ", "BB" }:
        self.log.logging(["ReadAttributes", "ZLinky"], "Log", f"ReadAttribute_ZLinkyIndex: {nwkid} unknown OPTARIF '{optarif}', Reading OPTARIF attribute to try to get it for next time",nwkid=nwkid)
        # Request missing OPTARIF attribute to try to get it for next time
        read_attribute_zlinky_optarif(self, nwkid)

    for cluster in WORK_TO_BE_DONE:
        self.log.logging(["ReadAttributes", "ZLinky"], "Debug", "ReadAttributeReq_Scheduled_ZLinky: %s cluster %s attribute: %s" %( nwkid, cluster, WORK_TO_BE_DONE[ cluster ]), nwkid=nwkid)
        ReadAttributeReq(self, nwkid, ZIGATE_EP, ep_out, cluster, WORK_TO_BE_DONE[ cluster ], ackIsDisabled=False)


def ReadAttributeReq_Scheduled_linky_mode(self, nwkid):
    ep_out = "01"
    self.log.logging(["ReadAttributes", "ZLinky"], "Debug", "ReadAttributeReq Linky Mode", nwkid)
    ReadAttributeReq(self, nwkid, ZIGATE_EP, ep_out, "ff66", [ 0x0300], ackIsDisabled=False)


def ReadAttributeRequest_0702_ZLinky_TIC(self, key):
    EPout = "01"

    TARIF_ATTRIBUTES = {
        "BA": [0x0020, 0x0100],
        "HC": [0x0020, 0x0100, 0x0102],
        "EJ": [0x0020, 0x0100, 0x0102],
    }
    DEFAULT_ATTRIBUTES = [0x0020, 0x0100, 0x0102, 0x0104, 0x0106, 0x0108, 0x010A]

    tarif = (
        self.ListOfDevices[key]["Ep"]["01"]
        .get("ff66", {})
        .get("0000", "")
    )

    # Find the first matching tarif prefix, fallback to default
    list_attributes = next(
        (attrs for prefix, attrs in TARIF_ATTRIBUTES.items() if prefix in tarif),
        DEFAULT_ATTRIBUTES,
    )

    self.log.logging(["ReadAttributes", "ZLinky"], "Debug", f"Request ZLinky infos on 0x0702 cluster: {key} EPout = {EPout}", nwkid=key)
    ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0702", list_attributes, ackIsDisabled=False)


def ReadAttribute_ZLinkyIndex(self, nwkid):
    INDEX_ATTRIBUTES = {
        "BA": [0x0100],
        "HC": [0x0100, 0x0102],
        "HE": [0x0100, 0x0102],
        "EJ": [0x0100, 0x0102],
        "BB": [0x0100, 0x0102, 0x0104, 0x0106, 0x0108, 0x010A],
    }
    EPout = "01"
    
    raw_optarif = get_OPTARIF(self, nwkid) or ""
    optarif = str(raw_optarif)[:2] if isinstance(raw_optarif, str) else ""

    if optarif is None or optarif not in INDEX_ATTRIBUTES:
        self.log.logging(["ReadAttributes", "ZLinky"], "Log", f"ReadAttribute_ZLinkyIndex: {nwkid} unknown OPTARIF '{optarif}', Reading OPTARIF attribute to try to get it for next time", nwkid=nwkid)
        # Request missing OPTARIF attribute to try to get it for next time
        read_attribute_zlinky_optarif(self, nwkid)
        return

    list_attributes = INDEX_ATTRIBUTES[optarif]
    self.log.logging(["ReadAttributes", "ZLinky"], "Debug", f"ReadAttribute_ZLinkyIndex: {nwkid} Cluster: 0702 Attributes: {list_attributes} Optarif: {optarif}", nwkid=nwkid)
    ReadAttributeReq(self, nwkid, ZIGATE_EP, EPout, "0702", list_attributes, ackIsDisabled=False)


def ReadAttributeRequest_0702_PC321(self, key):
    
    # Cluster 0x0702 Metering / Specific 0x0000
    ListOfEp = getListOfEpForCluster(self, key, "0702")
    EPout = "01"
    listAttributes = [ 
        0x2000, 0x2001, 0x2002,
        0x2100, 0x2101, 0x2102, 0x2103,
        0x3000, 0x3001, 0x3002,
        0x3100, 0x3101, 0x3102, 0x3103,
        0x4000, 0x4001, 0x4002,
        0x4100, 0x4101, 0x4102, 0x4103
    ]
    self.log.logging("ReadAttributes", "Debug", "Request PC321 Attributes on 0x0702 cluster: " + key + " EPout = " + EPout, nwkid=key)
    ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0702", listAttributes, manufacturer_spec="01",manufacturer="113c", ackIsDisabled=is_ack_tobe_disabled(self, key))
    

def ReadAttributeRequest_0b01(self, key):
    # Cluster 0x0b04 Metering

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0b04 - Key: %s " % key, nwkid=key)
    _manuf = "Manufacturer" in self.ListOfDevices[key]
    ListOfEp = getListOfEpForCluster(self, key, "0b01")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0b01"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Metering info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0b01", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0b04(self, key):
    # Cluster 0x0b04 Metering

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0b04 - Key: %s " % key, nwkid=key)
    _manuf = "Manufacturer" in self.ListOfDevices[key]
    ListOfEp = getListOfEpForCluster(self, key, "0b04")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0b04"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Metering info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0b04", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0b04_0505(self, key):
    # Cluster 0x0b04 Metering / Specific 0x0505 Attribute ( Voltage)
    ListOfEp = getListOfEpForCluster(self, key, "0b04")
    for EPout in ListOfEp:
        listAttributes = [0x0505]

        self.log.logging(
            "ReadAttributes",
            "Debug",
            "Request Metering Instant Power on 0x0b04 cluster: " + key + " EPout = " + EPout,
            nwkid=key,
        )
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0b04", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0b04_050b(self, key):
    # Cluster 0x0b04 Metering / Specific 0x050B Attribute ( Instant Power)
    ListOfEp = getListOfEpForCluster(self, key, "0b04")
    for EPout in ListOfEp:
        listAttributes = [0x050B]

        self.log.logging(
            "ReadAttributes",
            "Debug",
            "Request Metering Instant Power on 0x0b04 cluster: " + key + " EPout = " + EPout,
            nwkid=key,
        )
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0b04", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0b04_050b_0505_0508(self, key):
    # Cluster 0x0b04 Metering / Specific 0x050B Attribute ( Instant Power), 0x0505 ( Voltage), 0x058 (Current)
    # Use for Blitwolf Plug
    ListOfEp = getListOfEpForCluster(self, key, "0b04")
    for EPout in ListOfEp:
        listAttributes = [0x0505, 0x0508, 0x050B]
        self.log.logging(
            "ReadAttributes",
            "Debug",
            "Request Metering Instant Power on 0x0b04 cluster: " + key + " EPout = " + EPout,
            nwkid=key,
        )
        ReadAttributeReq( self, key, ZIGATE_EP, EPout, "0b04", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_0b05(self, key):
    # Cluster Diagnostic

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_0b05 - Key: %s " % key, nwkid=key)

    ListOfEp = getListOfEpForCluster(self, key, "0b05")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "0b05"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Diagnostic info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "0b05", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_000f(self, key):

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_000f - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "000f")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "000f"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging("ReadAttributes", "Debug", " Read Attribute request: " + key + " EPout = " + EPout, nwkid=key)
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "000f", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

def ReadAttributeRequest_e000(self, key):
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_e000 - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "e000")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "e000"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)
        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Legrand attributes info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "e000", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

def ReadAttributeRequest_e001(self, key):
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_e001 - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "e001")
    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "e001"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)
        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Legrand attributes info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "e001", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

def ReadAttributeRequest_fc00(self, key):
    pass

def ReadAttributeRequest_fcc0(self, key):
    # Cluster Aqara/Opple
    self.log.logging("ReadAttributes", "Log", "ReadAttributeRequest_fcc0 - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "fcc0")

    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "fcc0"):
            if iterAttr not in listAttributes:
                if iterAttr in ( 0x0102, 0x010c, 0x0152, 0x0142, 0x0144, 0x0146, 0x040a, 0xfff1 ):
                    read_attribute( self, key,ZIGATE_EP, "01", "fcc0", "00", "01", "115f", 0x01, "%04x" %iterAttr, ackIsDisabled=is_ack_tobe_disabled(self, key), )
                else:
                    listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Aqara/Oplle attributes info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            # ReadAttributeReq( self, key, ZIGATE_EP, EPout, "fc01", listAttributes, manufacturer_spec = '01', manufacturer = '1021', ackIsDisabled = is_ack_tobe_disabled(self, key))
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "fcc0", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

def ReadAttributeRequest_fc01(self, key):
    # Cluster Legrand
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_fc01 - Key: %s " % key, nwkid=key)
    ListOfEp = getListOfEpForCluster(self, key, "fc01")

    for EPout in ListOfEp:
        listAttributes = []
        for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "fc01"):
            if iterAttr not in listAttributes:
                listAttributes.append(iterAttr)

        if listAttributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                "Request Legrand attributes info via Read Attribute request: " + key + " EPout = " + EPout,
                nwkid=key,
            )
            # ReadAttributeReq( self, key, ZIGATE_EP, EPout, "fc01", listAttributes, manufacturer_spec = '01', manufacturer = '1021', ackIsDisabled = is_ack_tobe_disabled(self, key))
            ReadAttributeReq(self, key, ZIGATE_EP, EPout, "fc01", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_fc11(self, key):
    self.log.logging("ReadAttributes", "Debug", f"ReadAttributeRequest_fc11 - Key: {key}", nwkid=key)
    list_of_ep = getListOfEpForCluster(self, key, "fc11")

    for ep_out in list_of_ep:
        list_attributes = list(set(retreive_ListOfAttributesByCluster(self, key, ep_out, "fc11")))

        if list_attributes:
            self.log.logging(
                "ReadAttributes",
                "Debug",
                f"Request Legrand attributes info via Read Attribute request: {key} EPout = {ep_out}",
                nwkid=key,
            )
            ReadAttributeReq(self, key, ZIGATE_EP, ep_out, "fc11", list_attributes, ackIsDisabled=is_ack_tobe_disabled(self, key))

def ReadAttributeRequest_fc21(self, key):
    # Cluster PFX Profalux/ Manufacturer specific

    profalux = False
    if "Manufacturer" in self.ListOfDevices[key]:
        profalux = self.ListOfDevices[key]["Manufacturer"] == "1110" and self.ListOfDevices[key]["ZDeviceID"] in (
            "0200",
            "0202",
        )

    if profalux:
        self.log.logging("ReadAttributes", "Debug", "Request Profalux BSO via Read Attribute request: %s" % key, nwkid=key)
        read_attribute( self, key, ZIGATE_EP, "01", "fc21", "00", "01", "1110", 0x01, "0001", ackIsDisabled=is_ack_tobe_disabled(self, key), )

        # datas = "02" + key + ZIGATE_EP + '01' + 'fc21' + '00' + '01' + '1110' + '01' + '0001'
        # sendZigateCmd(self, "0100", datas )


def ReadAttributeRequest_fc40(self, key):
    # Cluster Legrand
    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_fc40 - Key: %s " % key, nwkid=key)
    EPout = "01"

    listAttributes = []
    for iterAttr in retreive_ListOfAttributesByCluster(self, key, EPout, "fc40"):
        if iterAttr not in listAttributes:
            listAttributes.append(iterAttr)

    if listAttributes:
        self.log.logging(
            "ReadAttributes",
            "Debug",
            "Request Legrand fc40 attributes info via Read Attribute request: " + key + " EPout = " + EPout,
            nwkid=key,
        )
        ReadAttributeReq(self, key, ZIGATE_EP, EPout, "fc40", listAttributes, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_ff66(self, key):
    # Cluster ZLinky

    self.log.logging("ReadAttributes", "Debug", "ReadAttributeRequest_ff66 - Key: %s " % key, nwkid=key)
    ep_out = "01"
    attribute_list = retreive_ListOfAttributesByCluster(self, key, ep_out, "ff66")
    self.log.logging(["ReadAttributes", "ZLinky"], "Debug", "ReadAttributeRequest_ff66 - Key: %s request %s" % (
        key, attribute_list), nwkid=key)

    ReadAttributeReq(self, key, ZIGATE_EP, ep_out, "ff66", attribute_list, ackIsDisabled=is_ack_tobe_disabled(self, key))


def refresh_zlinky_stge(self, key):

    self.log.logging("ReadAttributes", "Debug", "refresh_zlinky_stge - Key: %s " % key, nwkid=key)
    ep_out = "01"
    attribute_list = [ 0x0217 ]
    self.log.logging(["ReadAttributes", "ZLinky"], "Debug", "refresh_zlinky_stge - Key: %s request %s" % (
        key, attribute_list), nwkid=key)
    ReadAttributeReq(self, key, ZIGATE_EP, ep_out, "ff66", attribute_list, ackIsDisabled=is_ack_tobe_disabled(self, key))


def ReadAttributeRequest_fc7d(self, key):
    # Cluster IKEA
    self.log.logging("ReadAttributes", "Log", "ReadAttributeRequest_fc7d - Key: %s " % key, nwkid=key)
    EPout = "01"
    listAttributes = retreive_ListOfAttributesByCluster(self, key, EPout, "fc7d")
    self.log.logging("ReadAttributes", "Log", "ReadAttributeRequest_fc7d - Key: %s request %s" % (
        key, listAttributes), nwkid=key)
    ReadAttributeReq(self, key, ZIGATE_EP, EPout, "fc7d", listAttributes, manufacturer_spec="01", manufacturer="117c", ackIsDisabled=is_ack_tobe_disabled(self, key))


TIC_CLUSTERID = "ff42"

def read_attributes_gammatroniques_tic_meter(self, nwkid):
    """ Reading all RO attributes from TIC Meter"""
    mode_tic = self.ListOfDevices.get( nwkid, {}).get("GammaTroniques",{}).get('ModeTIC')
    read_ticmeter_manufacturer(self, nwkid, mode_tic, request='all')


def read_attributes_ticmeter_tarif(self, nwkid):
    """ Read attributes to TICMeter to collect all related attributes on tariff """
    mode_tic = self.ListOfDevices.get( nwkid, {}).get("GammaTroniques",{}).get('ModeTIC')
    read_ticmeter_manufacturer(self, nwkid, mode_tic, request='tariff')


def read_attributes_ticmeter_details(self, nwkid):

    mode_tic = self.ListOfDevices.get( nwkid, {}).get("GammaTroniques",{}).get('ModeTIC')
    read_ticmeter_manufacturer(self, nwkid, mode_tic, request='uptime')

    attributes = [
        0x0308,  # Identifiant
        0x0307,  # Point de Référence Mesure [Standard]
    ]
    self.log.logging(["ReadAttributes", "GammaTroniques"], "Debug", "read_attributes_ticmeter_details: %s cluster %s attribute: %s" %(
        nwkid, "0702", attributes ), nwkid=nwkid)
    ReadAttributeReq(self, nwkid, ZIGATE_EP, "01", "0702", attributes, ackIsDisabled=False)

    attributes_histo = [
        0x050A,	 # Intensité maximale,
        0x050D,	 # Puissance max soutirée Auj.,
        0x0911,	 # Tension moyenne Phase 2,
        0x0A0A,	 # Intensité maximale Phase 3,
    ]

    self.log.logging(["ReadAttributes", "GammaTroniques"], "Debug", "read_attributes_ticmeter_details: %s cluster %s attribute: %s" %(
        nwkid, "0b04", attributes ), nwkid=nwkid)
    ReadAttributeReq(self, nwkid, ZIGATE_EP, "01", "0b04", attributes_histo, ackIsDisabled=False)

    if mode_tic is None or mode_tic == 1:
        attributes_standard = [
            0x050A,	 # Intensité maximale,
            0x050B,	 # Point n courbe soutirée, [Standard]
            0x0511,	 # Tension moyenne Phase 1, [Standard]
            0x090A,	 # Intensité maximale Phase 2, [Standard]
            0x090B,	 # Point n-1 courbe soutirée, [Standard]
            0x090D,	 # Puissance max soutirée Auj. 2, [Standard]
            0x0A0D,	 # Puissance max soutirée Auj. 3, [Standard]
            0x0A11,	 # Tension moyenne Phase 3, [Standard]
        ]
        self.log.logging(["ReadAttributes", "GammaTroniques"], "Debug", "read_attributes_ticmeter_details: %s cluster %s attribute: %s" %(
            nwkid, "0b04", attributes ), nwkid=nwkid)
        ReadAttributeReq(self, nwkid, ZIGATE_EP, "01", "0b04", attributes_standard, ackIsDisabled=False)

    attributes = [
        0x000e,  # Puissance app de coupure
    ]
    self.log.logging(["ReadAttributes", "GammaTroniques"], "Debug", "read_attributes_ticmeter_details: %s cluster %s attribute: %s" %(
        nwkid, "0b01", attributes ), nwkid=nwkid)
    ReadAttributeReq(self, nwkid, ZIGATE_EP, "01", "0b01", attributes, ackIsDisabled=False)


TICMETER_FF42_HISTORIC = [
    0x0000,	 # Type de contrat,
    0x0002,  # Temps d'actualisation
    0x0004,
    0x0005,
    0x0006,
    0x0007,
    0x0008,	 # Présence des potentiels,
    0x0009,  # Horaire Heures Creuses,
    0x000A,	 # Registre de Statuts,
    0x002a,	 # Mode Electrique,
    0x002b,	 # Puissance Max contrat,
    0x002c,	 # Mode TIC,
    0x002d,	 # Temps de fonctionnement,
]

TICMETTER_FF42_STANDARD = [
    0x000B,	 # Date et heure Compteur, [Standard]
    0x0012,	 # Puissance max soutirée Hier, [Standard]
    0x0013,	 # Puissance max soutirée Hier 1, [Standard]
    0x0014,	 # Puissance max soutirée Hier 2, [Standard]
    0x0015,	 # Puissance max soutirée Hier 3, [Standard]
    0x0017,	 # Puissance max injectée Auj., [Standard]
    0x0018,	 # Puissance max injectée Hier, [Standard]
    0x0019,	 # Point n courbe injectée, [Standard]
    0x001a,	 # Point n-1 courbe injectée, [Standard]
    0x001c,	 # Début Pointe Mobile 1, [Standard]
    0x001d,	 # Fin Pointe Mobile 1, [Standard]
    0x001e,	 # Début Pointe Mobile 2, [Standard]
    0x001f,	 # Fin Pointe Mobile 2, [Standard]
    0x0020,	 # Début Pointe Mobile 3, [Standard]
    0x0021,	 # Fin Pointe Mobile 3, [Standard]
    0x0022,	 # Message court, [Standard]
    0x0023,	 # Message Ultra court, [Standard]
    0x0024,	 # Relais, [Standard]
    0x0025,	 # Index tarifaire en cours, [Standard]
    0x0026,	 # N° jours en cours fournisseur, [Standard]
    0x0027,	 # N° prochain jour fournisseur, [Standard]
    0x0028,	 # Profil du prochain jour, [Standard]
    0x0029,	 # Profil du prochain jour pointe, [Standard]
    0x002e,	 # Version de la TIC, [Standard]
    0x002F,	 # Heure Puissance max soutirée Auj, [Standard]
    0x0030,	 # Heure Puissance max soutirée Auj. 1,"smaxsn1_time" [Standard]
    0x0031,	 # Heure Puissance max soutirée Auj. 2,"smaxsn2_time" [Standard]
    0x0032,	 # Heure Puissance max soutirée Auj. 3,"smaxsn3_time" [Standard]
    0x0033,	 # Heure Puissance max soutirée Hier, [Standard]
    0x0034,	 # Heure Puissance max soutirée Hier 1,"maxs1-1_time",UINT64, [Standard]
    0x0035,	 # Heure Puissance max soutirée Hier 2,"maxs2-1_time" [Standard]
    0x0036,	 # Heure Puissance max soutirée Hier 3,"maxs3-1_time" [Standard]
    0x0037,	 # Heure Puissance max injectée Auj., [Standard]
    0x0038,	 # Heure Puissance max injectée Hier, [Standard]
]

TICMETER_UPTIME = [
    0x002c,  # Mode Tic
    0x002a,  # Mode Elec
    0x002d   # Up time

]

TICMETER_TARIFF = [
    0x000B,  # Date et heure compteur
    0x0000,  # Type de Contrat (OPTARIF)
    0x0039,  # Periode Tarifaire en cours
    0x0001,  # Preavis EJP
    0x003A,  # Couleur aujourd'hui
    0x0003   # Demain
]


def read_ticmeter_manufacturer(self, nwkid, tic_mode, request=None):
    self.log.logging( ["ReadAttributes", "GammaTroniques"], "Log", f"read_ticmeter_manufacturer: Nwkid: {nwkid} Tic_Mode: {tic_mode} Request: {request}", nwkid)
    if request == 'all':
        attributes_to_read = TICMETER_FF42_HISTORIC + TICMETTER_FF42_STANDARD if tic_mode is None or tic_mode == 1 else TICMETER_FF42_HISTORIC
    elif request == 'uptime':
        attributes_to_read = TICMETER_UPTIME
    elif request == 'tariff':
        attributes_to_read = TICMETER_TARIFF
    else:
        return

    self.log.logging( ["ReadAttributes", "GammaTroniques"], "Log", f"read_ticmeter_manufacturer: {nwkid} Cluster = {TIC_CLUSTERID} attributes={attributes_to_read}", nwkid=nwkid)
    ReadAttributeReq(self, nwkid, ZIGATE_EP, "01", TIC_CLUSTERID, attributes_to_read, ackIsDisabled=False, maxReadAttributesByRequest=1)


READ_ATTRIBUTES_REQUEST = {
    # Cluster : ( ReadAttribute function, Frequency )
    "0000": (ReadAttributeRequest_0000, "polling0000"),
    "0001": (ReadAttributeRequest_0001, "polling0001"),
    "0002": (ReadAttributeRequest_0002, "polling0002"),
    "0006": (ReadAttributeRequest_0006, "pollingONOFF"),
    "0008": (ReadAttributeRequest_0008, "pollingLvlControl"),
    "000c": (ReadAttributeRequest_000c, "polling000c"),
    #'000f' : ( ReadAttributeRequest_000f, 'polling000f' ),
    "0019": (ReadAttributeRequest_0019, "polling0019"),
    "0020": (ReadAttributeRequest_0020, "polling0020"),
    "0100": (ReadAttributeRequest_0100, "polling0100"),
    "0101": (ReadAttributeRequest_0101, "polling0101"),
    "0102": (ReadAttributeRequest_0102, "polling0102"),
    "0201": (ReadAttributeRequest_0201, "polling0201"),
    "0202": (ReadAttributeRequest_0202, "polling0202"),
    "0204": (ReadAttributeRequest_0204, "polling0204"),
    "0300": (ReadAttributeRequest_0300, "polling0300"),
    "0400": (ReadAttributeRequest_0400, "polling0400"),
    "0402": (ReadAttributeRequest_0402, "polling0402"),
    "0403": (ReadAttributeRequest_0403, "polling0403"),
    "0405": (ReadAttributeRequest_0405, "polling0405"),
    "0406": (ReadAttributeRequest_0406, "polling0406"),
    "0500": (ReadAttributeRequest_0500, "polling0500"),
    "0502": (ReadAttributeRequest_0502, "polling0502"),
    "0702": (ReadAttributeRequest_0702, "polling0702"),
    "0705": (ReadAttributeRequest_0705, "polling0702"),
    "070d": (ReadAttributeRequest_070d, "polling0702"),
    "0b01": (ReadAttributeRequest_0b01, "polling0b01"),
    "0b04": (ReadAttributeRequest_0b04, "polling0b04"),
    "0b05": (ReadAttributeRequest_0b05, "polling0b05"),
    "e000": (ReadAttributeRequest_e000, "polling0b05"),
    "e001": (ReadAttributeRequest_e001, "polling0b05"),
    "fcc0": (ReadAttributeRequest_fcc0, "pollingfcc0"),
    "fc01": (ReadAttributeRequest_fc01, "pollingfc01"),
    "fc11": (ReadAttributeRequest_fc11, "pollingfc11"),
    "fc21": (ReadAttributeRequest_fc21, "pollingfc21"),
    "fc40": (ReadAttributeRequest_fc40, "pollingfc40"),
    "fc7d": (ReadAttributeRequest_fc7d, "pollingfc7d"),
    "ff66": (ReadAttributeRequest_ff66, "pollingff66"),
    "ff42": (read_attributes_gammatroniques_tic_meter, "pollingff42"),
}

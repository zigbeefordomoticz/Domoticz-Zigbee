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
import contextlib
import struct

from Modules.pluginModels import (check_found_plugin_model,
                                  plugin_self_identifier)
from Modules.readAttributes import ReadAttributeRequest_0702_multiplier_divisor
from Modules.tools import get_deviceconf_parameter_value
from Modules.tools_datastruct import is_attr_unvalid_datastruct
from Modules.tools_log import device_for_log
from Modules.zlinky import is_zlinky_refined_model

# Common/ helpers

def decode_boolean(attribute_value):
    return attribute_value[:2]


def decode_8bit_bitmap(attribute_value):
    return int(attribute_value[:8], 16)


def decode_16bit_bitmap(attribute_value):
    return int(attribute_value[:4], 16)


def decode_uint8(attribute_value):
    return int(attribute_value[:2], 16)


def decode_16bit_uint(attribute_value):
    return struct.unpack("H", struct.pack("H", int(attribute_value[:4], 16)))[0]


def decode_zigbee_24bit_uint(attribute_value):
    return struct.unpack("I", struct.pack("I", int("0" + attribute_value, 16)))[0]


def decode_32bit_uint(attribute_value):
    return struct.unpack("I", struct.pack("I", int(attribute_value[:8], 16)))[0]


def decode_zigbee_48bit_uint(attribute_value):
    return struct.unpack("Q", struct.pack("Q", int(attribute_value, 16)))[0]


def decode_int8(attribute_value):
    return int(attribute_value, 16)


def decode_16bit_int(attribute_value):
    return struct.unpack("h", struct.pack("H", int(attribute_value[:4], 16)))[0]


#def decode_zigbee_24bit_int(attribute_value):
#    signed_int = struct.unpack("i", struct.pack("I", int("0" + attribute_value, 16)))[0]
#    if (signed_int & 0x00800000) != 0:
#        signed_int -= 0x01000000
#    return signed_int
def decode_zigbee_24bit_int(attribute_value: str) -> int:
    value = int(attribute_value, 16) & 0xFFFFFF  # force into 24 bits
    # check sign bit (0x800000 = 2^23)
    if value & 0x800000:
        return value - 0x1000000  # convert to negative
    return value

def decode_32bit_int(attribute_value):
    return struct.unpack("i", struct.pack("I", int(attribute_value[:8], 16)))[0]


def decode_zigbee_48bit_int(attribute_value):
    return struct.unpack("q", struct.pack("Q", int(attribute_value, 16)))[0]


def decode_8bit_enum(attribute_value):
    return int(attribute_value[:2], 16)


def decode_16bit_enum(attribute_value):
    return struct.unpack("h", struct.pack("H", int(attribute_value[:4], 16)))[0]


def decode_xiaomi_float(attribute_value):
    return struct.unpack("f", struct.pack("I", int(attribute_value, 16)))[0]


def _decode_caracter_string( attribute_value, handle_errors):
    """
    Decode a hexadecimal string representing a character string.

    Args:
        attribute_value (str): The hexadecimal representation of the character string.
        handle_errors (bool): Whether to handle decoding errors. If True, returns an empty string on error.
                             If False, attempts to decode and replaces invalid characters with '?'.

    Returns:
        str: The decoded character string.

    Notes:
        - If handle_errors is False, invalid characters are replaced with '?' in the decoded string.
        - Any trailing null bytes ('\x00') are stripped from the decoded string.
    """

    try:
        decode = binascii.unhexlify(attribute_value).decode("utf-8")
        
    except Exception as _:
        if handle_errors:  # If there is an error we force the result to '' This is used for 0x0000/0x0005
            decode = ""
        else:
            decode = binascii.unhexlify(attribute_value).decode("utf-8", errors="ignore").replace("\x00", "").strip()

    return decode.strip("\x00").strip() if decode else ""


def decoding_attribute_data( attribute_type, attribute_value, handle_errors=False):
    """
    Decode attribute values based on their attribute type.

    Args:
        attribute_type (str): The hexadecimal representation of the attribute type.
        attribute_value (str): The hexadecimal representation of the attribute value.
        handle_errors (bool, optional): Whether to handle errors gracefully. Defaults to False.

    Returns:
        Any: The decoded attribute value.

    Raises:
        NotImplementedError: If the attribute type is not supported.
    """

    if len(attribute_value) == 0:
        return ""
 
    decoding_functions = {
        0x00: attribute_value,
        0x10: decode_boolean,
        0x18: decode_8bit_bitmap,
        0x19: decode_16bit_bitmap,
        0x20: decode_uint8,
        0x21: decode_16bit_uint,
        0x22: decode_zigbee_24bit_uint,
        0x23: decode_32bit_uint,
        0x25: decode_zigbee_48bit_uint,
        0x28: decode_int8,
        0x29: decode_16bit_int,
        0x2A: decode_zigbee_24bit_int,
        0x2B: decode_32bit_int,
        0x2D: decode_zigbee_48bit_int,
        0x30: decode_8bit_enum,
        0x31: decode_16bit_enum,
        0x39: decode_xiaomi_float
    }
   
    if int(attribute_type, 16) == 0x00:
        return attribute_value

    if int(attribute_type, 16) in decoding_functions:
        return decoding_functions[int(attribute_type, 16)](attribute_value)
    
    if int(attribute_type, 16) in {0x41, 0x42, 0x43}:  # CharacterString
        return _decode_caracter_string( attribute_value, handle_errors)
    
    if int(attribute_type, 16) in { 0xe1, 0xe2, 0xe3 } :  # UTC
        return struct.unpack("i", struct.pack("I", int(attribute_value[:8], 16)))[0]
    return attribute_value


# Used by Cluster 0x0000

def handle_model_name( self, MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgAttType, MsgAttSize, device_model, rawvalue, value ):
    self.log.logging( [ "ZclClusters", "Pairing"], "Debug", "handle_model_name - %s / %s - %s %s %s %s %s - %s" % (
        MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgAttType, MsgAttSize, value, device_model), MsgSrcAddr, )
    
    reported_model_name = _cleanup_model_name( MsgAttType, rawvalue)
    self.log.logging( [ "ZclClusters", "Pairing"], "Debug", "handle_model_name - incoming_model_name after cleanup %s" % reported_model_name, MsgSrcAddr)

    incoming_model_name = _build_model_name( self, MsgSrcAddr, reported_model_name)
    self.log.logging( [ "ZclClusters", "Pairing"], "Debug", "handle_model_name - incoming_model_name after build model name %s" % incoming_model_name, MsgSrcAddr)
    
    # Here the Device is not yet provisioned
    self.ListOfDevices[MsgSrcAddr].setdefault("Model", {})

    self.log.logging( [ "ZclClusters", "Pairing"], "Debug", "handle_model_name - %s / %s - Recepion Model: >%s<" % (
        MsgClusterId, MsgAttrID, incoming_model_name), MsgSrcAddr, )
    if incoming_model_name == "":
        return

    if _provision_or_update_existing_device(self, MsgSrcAddr, incoming_model_name):
        # Device has been already provisionned. We update Model Name if needed
        # but nothing else.
        # If user when to benefit from the new Device conf, then it must remove widgets
        # and redo pairing from scratch
        return

    # We have at that stage, a potential new device, where ClusterType is empy (no Domoticz widgets associated)
    if self.ListOfDevices[MsgSrcAddr]["Model"] == incoming_model_name and self.ListOfDevices[MsgSrcAddr]["Model"] in self.DeviceConf:
        # This looks like a Duplicate, just drop
        self.log.logging([ "ZclClusters", "Pairing"], "Debug", "handle_model_name - %s / %s - no action" % (
            MsgClusterId, MsgAttrID), MsgSrcAddr)
        return

    if _is_generic_model_refined(self, MsgSrcAddr, reported_model_name, incoming_model_name):
        _drop_generic_model_configuration(self, MsgSrcAddr, incoming_model_name)

    elif self.ListOfDevices[MsgSrcAddr]["Model"] != incoming_model_name and self.ListOfDevices[MsgSrcAddr]["Model"] in self.DeviceConf:
        # We are getting a different Model Name, let's log an drop
        self.log.logging( [ "ZclClusters", "Pairing"], "Warning", "handle_model_name - %s / %s - no action: received Model Name %s while %s is registered" % (
            MsgClusterId, MsgAttrID, incoming_model_name, self.ListOfDevices[MsgSrcAddr]["Model"]), MsgSrcAddr, )
        return

    if self.ListOfDevices[MsgSrcAddr]["Model"] in ( "", {}):
        self.ListOfDevices[MsgSrcAddr]["Model"] = incoming_model_name
        
    elif self.ListOfDevices[MsgSrcAddr]["Model"] in self.DeviceConf:
        # We overwrite the incoming model with the existing one !!!
        incoming_model_name = self.ListOfDevices[MsgSrcAddr]["Model"]
        
    elif incoming_model_name in self.DeviceConf:
        self.ListOfDevices[MsgSrcAddr]["Model"] = incoming_model_name

    if _update_data_structutre_based_on_model_name( self, MsgSrcAddr, incoming_model_name) and self.iaszonemgt:
        self.iaszonemgt.force_IAS_registration_if_needed(MsgSrcAddr)


def _is_generic_model_refined(self, nwk_id, reported_model_name, incoming_model_name):
    """
    True when the Model registered for a device not yet provisioned is the bare
    reported model name (e.g. 'TS011F'), picked because the Manufacturer Name was
    not known yet, and the Manufacturer Name now points to another configuration
    (e.g. 'TS011F-din' through its 'Identifier' entry).

    The Basic cluster attributes 0x0004 and 0x0005 may arrive in either order. Without
    this, the configuration a device gets depends on that order (issue #2357).
    """
    device_info = self.ListOfDevices[nwk_id]
    registered_model_name = device_info.get("Model")
    manufacturer_name = device_info.get("Manufacturer Name")

    return (
        isinstance(registered_model_name, str)
        and registered_model_name == reported_model_name
        and registered_model_name != incoming_model_name
        and registered_model_name in self.DeviceConf
        and incoming_model_name in self.DeviceConf
        and isinstance(manufacturer_name, str)
        and manufacturer_name != ""
        and not _has_provisioned_endpoint(device_info)
    )


def _drop_generic_model_configuration(self, nwk_id, incoming_model_name):
    """
    Forget what the generic configuration set on a device not yet provisioned, so
    that _update_data_structutre_based_on_model_name() enrolls it again from the
    configuration of incoming_model_name. Ep is rebuilt there, from scratch.
    """
    device_info = self.ListOfDevices[nwk_id]
    generic_model_name = device_info["Model"]
    generic_conf = self.DeviceConf[generic_model_name]

    self.log.logging(
        ["ZclClusters", "Pairing"], "Status",
        f"{nwk_id} - Model {generic_model_name} replaced by {incoming_model_name} "
        f"now that Manufacturer Name {device_info['Manufacturer Name']} is known", nwk_id,
    )

    if "Param" in generic_conf and device_info.get("Param") == generic_conf["Param"]:
        del device_info["Param"]
    if "Type" in generic_conf and device_info.get("Type") == generic_conf["Type"]:
        del device_info["Type"]

    device_info.pop("ConfigSource", None)
    device_info["Model"] = incoming_model_name


def _update_data_structutre_based_on_model_name( self, MsgSrcAddr, model_name):
    # Let's see if this model is known in DeviceConf. If so then we will retreive already the Eps

    if model_name not in self.DeviceConf: 
        return False

    self.log.logging([ "ZclClusters", "Pairing"], "Debug", "_update_data_structutre_based_on_model_name Extract all info from Model : %s" % self.DeviceConf[model_name], MsgSrcAddr)

    if _config_source_is_deviceconf(self, MsgSrcAddr):
        self.log.logging([ "ZclClusters", "Pairing"], "Debug", "_update_data_structutre_based_on_model_name Not redoing the DeviceConf enrollement", MsgSrcAddr)
        return True

    self.ListOfDevices[MsgSrcAddr]["ConfigSource"] = "DeviceConf"

    if "Param" in self.DeviceConf[model_name]:
        self.ListOfDevices[MsgSrcAddr]["Param"] = dict(self.DeviceConf[model_name]["Param"])

    if "Type" in self.DeviceConf[model_name]:  # If type exist at top level : copy it
        self.ListOfDevices[MsgSrcAddr]["Type"] = self.DeviceConf[model_name]["Type"]

    if "Ep" in self.ListOfDevices.get(MsgSrcAddr, {}):
        self.log.logging([ "ZclClusters", "Pairing"], "Debug", "_update_data_structutre_based_on_model_name should Removing existing received Ep", MsgSrcAddr)

        if _has_non_empty_cluster_type(self.ListOfDevices.get(MsgSrcAddr, {})):
            existing_ct = {
                ep: ep_info["ClusterType"]
                for ep, ep_info in self.ListOfDevices[MsgSrcAddr]["Ep"].items()
                if ep_info.get("ClusterType") not in (None, "", {})
            }
            self.log.logging(
                ["ZclClusters", "Pairing"], "Warning",
                f"Prevent datastructure refresh - {MsgSrcAddr} Model '{model_name}' "
                f"(ConfigSource={self.ListOfDevices[MsgSrcAddr].get('ConfigSource')}): "
                f"Ep reset BLOCKED to protect provisioned ClusterType {existing_ct}",
                MsgSrcAddr,
            )
            return False

    self.log.logging(
        ["ZclClusters", "Pairing"], "Log",
        f"Allowing datastructure refresh - {MsgSrcAddr} Model '{model_name}': "
        f"resetting Ep (no provisioned ClusterType present)", MsgSrcAddr,
    )
    self.ListOfDevices[MsgSrcAddr]["Ep"] = {}
    self.log.logging(
        ["ZclClusters", "Pairing"], "Debug",
        "-- Record after Ep reset: %s" % device_for_log(self.ListOfDevices[MsgSrcAddr]), MsgSrcAddr,
    )

    return _upd_data_strut_based_on_model(self, MsgSrcAddr, model_name, None)


def _upd_data_strut_based_on_model(self, MsgSrcAddr, model_name, initial_ep):
    self.log.logging([ "ZclClusters", "Pairing"], "Log", f"-- _upd_data_strut_based_on_model {MsgSrcAddr} {model_name} {initial_ep}", MsgSrcAddr)

    device_info = self.ListOfDevices[MsgSrcAddr]
    device_conf = self.DeviceConf[model_name]

    for device_conf_ep, device_conf_ep_info in device_conf.get("Ep", {}).items():
        
        # 1_ Initialize ep based on device conf ep
        if device_conf_ep not in device_info["Ep"]:
            device_info["Ep"][device_conf_ep] = {}
            self.log.logging([ "ZclClusters", "Pairing"], "Log", "-- Create Endpoint %s in record %s" % (device_conf_ep, device_info["Ep"]), MsgSrcAddr)

        # 2_ Populate Cluster
        for cluster, cluster_info in device_conf_ep_info.items():
            # Create Cluster
            if cluster not in device_info["Ep"][device_conf_ep]:
                device_info["Ep"][device_conf_ep][cluster] = {}
                self.log.logging([ "ZclClusters", "Pairing"], "Debug", "----> Cluster: %s" % cluster, MsgSrcAddr)

            # Create Attributes. As we might have the cluster already created during pairing
            # and consequently might have already some attributes populated. Don't overwrite the attribute
            if initial_ep and device_conf_ep in initial_ep and cluster in initial_ep[device_conf_ep]:
                for attr, value in initial_ep[device_conf_ep][cluster].items():
                    if device_info["Ep"][device_conf_ep][cluster].get(attr):
                        continue

                    device_info["Ep"][device_conf_ep][cluster][attr] = value
                    self.log.logging([ "ZclClusters", "Pairing"], "Debug", "------> Cluster %s set with Attribute %s" % (cluster, attr), MsgSrcAddr)

        # 3_ Populate Ep/Type
        if "Type" in device_conf_ep_info:
            device_info["Ep"][device_conf_ep]["Type"] = device_conf_ep_info["Type"]

        # 4_ Populate ColorMode
        if "ColorMode" in device_conf_ep_info:
            if "ColorInfos" not in device_info:
                device_info["ColorInfos"] = {}
            device_info["ColorInfos"]["ColorMode"] = int(device_conf_ep_info["ColorMode"])

    self.log.logging([ "ZclClusters", "Pairing"], "Debug", "_handle_model_name Result based on DeviceConf is: %s" % device_for_log(device_info), MsgSrcAddr)
    return True


# Models whose variants are told apart by the Manufacturer code or the ZDeviceID
# rather than by the Manufacturer Name. An 'Identifier' entry in a configuration
# file can only express a (Model, Manufacturer Name) pair, so for these models
# PLUGIN_MODELS_MATRIX must be given a chance before a generic <Model>.json
# configuration is accepted - otherwise e.g. every SONOFF 66666 would take the
# generic 66666 config instead of 66666-temphumi (ZDeviceID 0302) or
# 66666-motion (ZDeviceID 0402).
MODELS_RESOLVED_BY_MATRIX_ONLY = ( "66666", )


def _config_source_is_deviceconf(self, nwk_id):
    return self.ListOfDevices.get(nwk_id, {}).get("ConfigSource") == "DeviceConf"


def _build_model_name( self, nwkid, modelName):

    self.log.logging([ "ZclClusters", "Pairing"], "Debug", f"_build_model_name  {modelName}", nwkid)

    manufacturer_name = self.ListOfDevices[nwkid].get("Manufacturer Name", "")
    manuf_code = self.ListOfDevices[nwkid].get("Manufacturer", "")
    zdevice_id = self.ListOfDevices[nwkid].get("ZDeviceID", None)

    self.log.logging([ "ZclClusters", "Pairing"], "Debug", f"_build_model_name  manufacturer_name: {manufacturer_name}", nwkid)
    self.log.logging([ "ZclClusters", "Pairing"], "Debug", f"_build_model_name  manuf_code: {manuf_code}", nwkid)
    self.log.logging([ "ZclClusters", "Pairing"], "Debug", f"_build_model_name  zdevice_id: {zdevice_id}", nwkid)

    # An unknown Manufacturer Name is stored as {} by some code paths, and only
    # a string can take part in the DeviceConf name lookups here after.
    if not isinstance(manufacturer_name, str):
        manufacturer_name = ""

    if manufacturer_name:
        # A configuration naming this exact (Model, Manufacturer Name) pair is
        # the most specific answer there is, so it comes first. Conf/Local-Devices
        # is loaded before the certified database, so a local file wins here -
        # including over the hardcoded PLUGIN_MODELS_MATRIX, which is only
        # consulted once every per-manufacturer lookup has missed.
        if modelName + '-' + manufacturer_name in self.DeviceConf:
            return modelName + '-' + manufacturer_name

        if modelName + manufacturer_name in self.DeviceConf:
            return modelName + manufacturer_name

        # Same thing, expressed as an (ModelName, ManufacturerName) tuple in the
        # 'Identifier' list of a configuration file instead of as a file name.
        plugin_identifier = plugin_self_identifier( self, modelName, manufacturer_name)
        if plugin_identifier:
            return plugin_identifier

        return check_found_plugin_model( self, modelName, manufacturer_name=manufacturer_name, manufacturer_code=manuf_code, device_id=zdevice_id)

    # The Manufacturer Name is not known yet: nothing above could be looked up.
    if modelName in MODELS_RESOLVED_BY_MATRIX_ONLY:
        #  https://github.com/Koenkk/zigbee2mqtt/issues/4338
        return check_found_plugin_model( self, modelName, manufacturer_name=manufacturer_name, manufacturer_code=manuf_code, device_id=zdevice_id)

    # Try to check if the Model name is in the DeviceConf list ( optimised devices)
    if modelName in self.DeviceConf:
        return modelName

    plugin_identifier = plugin_self_identifier( self, modelName, manufacturer_name)
    if plugin_identifier:
        return plugin_identifier

    return check_found_plugin_model( self, modelName, manufacturer_name=manufacturer_name, manufacturer_code=manuf_code, device_id=zdevice_id)


def _has_non_empty_cluster_type(device_info):
    """
    Returns True if at least one endpoint carries a non-empty 'ClusterType'
    mapping (i.e. real widgets are provisioned, not just an empty placeholder).

    An endpoint with "ClusterType": {} or "" is treated as NOT provisioned.
    """
    return any(
        isinstance(ep_info, dict) and ep_info.get("ClusterType") not in (None, "", {})
        for ep_info in device_info.get("Ep", {}).values()
    )


def _has_provisioned_endpoint(device_info):
    """
    Pure check: returns True if any endpoint already carries a 'ClusterType'
    mapping (i.e. widgets have been provisioned for this device).
    """
    return any(
        isinstance(ep_info, dict) and ep_info.get("ClusterType")
        for ep_info in device_info.get("Ep", {}).values()
    )


def _provision_or_update_existing_device(self, nwk_id, incoming_model_name):
    """
    If the device is already provisioned (at least one endpoint has a
    'ClusterType'), make sure its Model and configuration are up to date,
    and signal the caller to skip re-enrollment (which would wipe the Ep
    structure, including ClusterType).

    Parameters:
        nwk_id (str): The network ID of the device.
        model_name (str): The model name of the device.

    Returns:
        bool: True if the device is provisioned (caller should stop),
              False otherwise.
    """
    device_info = self.ListOfDevices.get(nwk_id, {})

    if not _has_provisioned_endpoint(device_info):
        # Not Widgets on Domoticz, we have a new device
        return False

    # Nothing to do if the model is unchanged.
    if device_info.get("Model") == incoming_model_name:
        self.log.logging(
            ["ZclClusters", "Pairing"], "Debug",
            f"{nwk_id} - {incoming_model_name} is already provisioned in Domoticz", nwk_id,
        )
        return True

    # A ZLinky reports 'ZLinky_TIC', while the plugin runs it with the configuration
    # of its Linky mode (Modules/zlinky.py). Going back to 'ZLinky_TIC' would reset
    # Param, and the next Linky mode read would move the Model up again, wiping the
    # ZLinky data on the way (meter address, subscribed power, ...).
    if is_zlinky_refined_model(device_info.get("Model"), incoming_model_name):
        self.log.logging(
            ["ZclClusters", "Pairing"], "Debug",
            f"{nwk_id} - keep Model {device_info.get('Model')}, refined from the reported {incoming_model_name}", nwk_id,
        )
        return True

    # reported model name changed: update in place without resetting the endpoints.
    self.log.logging(
        ["ZclClusters", "Pairing"], "Debug",
        f"{nwk_id} - Update Model Name to {incoming_model_name} (keeping existing Ep/ClusterType)", nwk_id,
    )
    device_info["Model"] = incoming_model_name

    if incoming_model_name in self.DeviceConf:
        device_info["ConfigSource"] = "DeviceConf"
        device_info["Param"] = dict(self.DeviceConf[incoming_model_name].get("Param", {}))
        device_info["CertifiedDevice"] = True

    return True


def _cleanup_model_name(msg_att_type, value):
    """
    Cleans up the model name by decoding attribute data and removing any null values or extra spaces.

    Parameters:
        msg_att_type (str): The message attribute type for decoding.
        value (str): The raw attribute value as a string.

    Returns:
        str: The cleaned-up model name.
    """

    # Find the index of the first "00" (null) in the value string
    null_index = value.find("00")

    # If no "00" found, use the entire string
    if null_index != -1:
        value = value[:null_index]

    # Decode the attribute data before processing
    attr_model_name = decoding_attribute_data(msg_att_type, value, handle_errors=True)

    return attr_model_name.replace("/", "").replace("  ", " ")


# Used by Cluster 0x0702
def _stored_attribute_to_int(self, nwk_id, cluster_id, attr_id, value, default=1):
    """
    Convert a multiplier/divisor attribute value stored in ListOfDevices[nwk_id]["Ep"] to an int.

    The generic ZCL path stores the decoded int, but the raw path (checkAndStoreAttributeValue with
    MsgClusterData, or databases from older releases) stores the raw hex string. Such a string must be
    decoded as hex: int("000a") raises and int("0010") silently returns 10 instead of 16.
    Returns default (and logs) when the value cannot be used, or is 0.
    """
    if value is None:
        return default

    result = None
    if isinstance(value, int) and not isinstance(value, bool):
        result = value
    elif isinstance(value, str):
        with contextlib.suppress(ValueError):
            result = int(value, 16)

    if result is None:
        self.log.logging(["ZclClusters", "Electric"], "Log", f"{nwk_id} cluster {cluster_id} attribute {attr_id}: unexpected stored value {value!r} ({type(value).__name__}), using {default}", nwk_id)
        return default

    return result or default


def compute_metering_conso(self, nwk_id, msg_src_ep, msg_cluster_id, msg_attr_id, raw_value):
    """
    Compute the metering consumption value based on device configuration.

    Parameters:
    - nwk_id (str): Network ID of the device.
    - msg_src_ep (str): Source endpoint of the message.
    - msg_cluster_id (str): Cluster ID of the message.
    - msg_attr_id (str): Attribute ID indicating the type of data.
    - raw_value (int or str): Raw metering value (hex string or integer).

    Returns:
    - float: Computed consumption value.
    """

    CONVERSION_FACTORS = {
        "kW": 1000,  # Convert to Watts
        "Unitless": 1  # No conversion needed
    }

    if isinstance(raw_value, str):
        raw_value = int(raw_value, 16)

    # Retrieve device data
    device_data = self.ListOfDevices.get(nwk_id, {})
    model_name = device_data.get("Model")
    cluster_data = device_data.get("Ep", {}).get(msg_src_ep, {}).get(msg_cluster_id, {})

    # Checking if we have some setting to overwrite the "0300", "0301", "0302" attributes
    unit_metering = get_deviceconf_parameter_value(self, model_name, "MeteringUnit")  # 0x0300
    sum_multiplier = get_deviceconf_parameter_value(self, model_name, "SummationMeteringMultiplier")  # 0x0301
    sum_divisor = get_deviceconf_parameter_value(self, model_name, "SummationMeteringDivisor")    # 0x0302

    power_multiplier = get_deviceconf_parameter_value(self, model_name, "PowerMeteringMultiplier")    # 0x0301
    power_divisor = get_deviceconf_parameter_value(self, model_name, "PowerMeteringDivisor")    # 0x0302


    # Determine unit of measurement, defaulting to "kW"
    unit = unit_metering or cluster_data.get("0300", "kW")

    conso = raw_value * CONVERSION_FACTORS.get(unit, 1000)  # Default to kW conversion
    if unit not in CONVERSION_FACTORS:
        self.log.logging(["ZclClusters", "Electric"], "Log", f"compute_metering_conso - Unknown {nwk_id}/{msg_src_ep} assuming kW", nwk_id)

    # Check for device-specific multiplier/divisor overrides
    multiplier, divisor = None, None
    if model_name:
        if msg_attr_id == "0000":
            multiplier = sum_multiplier
            divisor = sum_divisor

        elif msg_attr_id == "0400":
            multiplier = power_multiplier
            divisor = power_divisor

    # Attributes still to be read from the device: no DeviceConf override for this report,
    # nothing stored yet, and not already answered as unsupported
    missing_attributes = [
        attr_id
        for attr_id, override in (("0300", unit_metering), ("0301", multiplier), ("0302", divisor))
        if _metering_attribute_missing(self, nwk_id, msg_src_ep, msg_cluster_id, cluster_data, attr_id, override)
    ]

    # Retrieve default multiplier and divisor if not set
    multiplier = _stored_attribute_to_int(self, nwk_id, msg_cluster_id, "0301", cluster_data.get("0301")) if multiplier is None else multiplier
    divisor = _stored_attribute_to_int(self, nwk_id, msg_cluster_id, "0302", cluster_data.get("0302")) if divisor is None else divisor

    # Prevent division by zero (force minimum value of 1)
    divisor = divisor if divisor != 0 else 1  
    
    # Compute final consumption value
    conso = round((conso * multiplier) / divisor, 3)

    self.log.logging(["ZclClusters", "Electric"], "Debug",
                     f"compute_metering_conso - {nwk_id}/{msg_src_ep} Unit: {unit}, "
                     f"Multiplier: {multiplier}, Divisor: {divisor}, raw: {raw_value}, result: {conso}", nwk_id)

    if missing_attributes:
        self.log.logging(["ZclClusters", "Electric"], "Debug",
                         f"compute_metering_conso - {nwk_id}/{msg_src_ep} attribute {msg_attr_id} missing {missing_attributes}, requesting Unit/Multiplier/Divisor", nwk_id)
        ReadAttributeRequest_0702_multiplier_divisor(self, nwk_id)

    return conso


def _metering_attribute_missing(self, nwk_id, ep, cluster_id, cluster_data, attr_id, override):
    """
    Tell whether a 0x0702 unit/multiplier/divisor attribute must still be read from the device.

    It is not needed when the device configuration overrides it for the attribute being decoded,
    when a value is already stored, or when the device already answered the read with an error
    status (0x86 Unsupported Attribute): asking again would get the same answer on every report.
    """
    if override is not None or cluster_data.get(attr_id) is not None:
        return False
    return not is_attr_unvalid_datastruct(self, "ReadAttributes", nwk_id, ep, cluster_id, attr_id)


def compute_electrical_measurement_conso(self, nwk_id, src_ep, cluster_id, attr_id, raw_value):
    """
    Computes electrical measurement consumption using device-specific multipliers and divisors.

    Parameters:
        nwk_id (str): Network ID of the device.
        src_ep (str): Source endpoint.
        cluster_id (str): Cluster ID.
        attr_id (str): Attribute ID indicating the measurement type.
        raw_value (str | int): Raw measurement value, which may be a hex string.

    Returns:
        float: Computed consumption value, rounded to 3 decimal places.
    """

    self.log.logging(["ZclClusters", "Electric"], "Debug",
                     f"compute_electrical_measurement_conso - {nwk_id}/{src_ep} cluster_id: {cluster_id} attr_id: {attr_id} {raw_value} {type(raw_value)}",
                     nwk_id)

    MULTIPLIER_DIVISOR_MAPPING = {
        '0505': {'multiplier': '0600', 'divisor': '0601', 'custom': 'RMSVoltageDivisor'},   # RMS Voltage
        '0905': {'multiplier': '0600', 'divisor': '0601', 'custom': 'RMSVoltageDivisor'},   # RMS Voltage Phase 2
        '0a05': {'multiplier': '0600', 'divisor': '0601', 'custom': 'RMSVoltageDivisor'},   # RMS Voltage Phase 3

        '0508': {'multiplier': '0602', 'divisor': '0603', 'custom': 'RMSCurrentDivisor'},   # RMS Current
        '0908': {'multiplier': '0602', 'divisor': '0603', 'custom': 'RMSCurrentDivisor'},   # RMS Current Phase 2
        '0a08': {'multiplier': '0602', 'divisor': '0603', 'custom': 'RMSCurrentDivisor'},   # RMS Current Phase 3

        '050b': {'multiplier': '0604', 'divisor': '0605', 'custom': 'ActivePowerDivisor'},  # Active Power
        '050f': {'multiplier': '0604', 'divisor': '0605', 'custom': 'ActivePowerDivisor'},  # Puissance soutirée
        '090f': {'multiplier': '0604', 'divisor': '0605', 'custom': 'ActivePowerDivisor'},  # Puissance soutirée Phase 2
        '0a0f': {'multiplier': '0604', 'divisor': '0605', 'custom': 'ActivePowerDivisor'},  # Puissance soutirée Phase 3
        
        '0304': {'multiplier': '0604', 'divisor': '0605', 'custom': 'ActivePowerDivisor'},  # TotalActivePower 
        '0305': {'multiplier': '0604', 'divisor': '0605', 'custom': 'ActivePowerDivisor'},  # TotalReactivePower 
        '0306': {'multiplier': '0604', 'divisor': '0605', 'custom': 'ActivePowerDivisor'},  # TotalApparentPower
    }

    if isinstance(raw_value, str):
        raw_value = int(raw_value, 16)

    # Return early if attr_id is not in the mapping
    if attr_id not in MULTIPLIER_DIVISOR_MAPPING:
        self.log.logging(["ZclClusters", "Electric"], "Debug", f"compute_electrical_measurement_conso - {nwk_id}/{src_ep} attr_id: '{attr_id}' not found in Multiplier table", nwk_id)
        return None

    conso = raw_value
    mapping = MULTIPLIER_DIVISOR_MAPPING[attr_id]
    custom_divisor_key = mapping['custom']
    self.log.logging(["ZclClusters", "Electric"], "Debug", f"compute_electrical_measurement_conso - {nwk_id}/{src_ep} conso: {conso} mapping: {mapping} custom_div: {custom_divisor_key}", nwk_id)

    # Retrieve device data
    device_data = self.ListOfDevices.get(nwk_id, {})
    model_name = device_data.get("Model")
    cluster_data = device_data.get("Ep", {}).get(src_ep, {}).get(cluster_id, {})

    # Check for a custom divisor in the device configuration
    custom_divisor = get_deviceconf_parameter_value(self, model_name, custom_divisor_key)
    self.log.logging(["ZclClusters", "Electric"], "Debug", f"compute_electrical_measurement_conso - {nwk_id}/{src_ep} model_name: {model_name} custom_divisor: {custom_divisor}", nwk_id)
     
    if custom_divisor is not None and int(custom_divisor) != 0:
        custom_divisor = int(custom_divisor)
        self.log.logging(["ZclClusters", "Electric"], "Debug",
                         f"compute_electrical_measurement_conso - {nwk_id}/{src_ep} Custom Divisor: {custom_divisor}, raw: {raw_value}, result: {conso}",
                         nwk_id)
        return round(conso / custom_divisor, 3)

    # Retrieve multiplier and divisor from the device attribute list
    # (0 is replaced by 1, e.g. for Legrand Cable outlets)
    multiplier = _stored_attribute_to_int(self, nwk_id, cluster_id, mapping['multiplier'], cluster_data.get(mapping['multiplier']))
    divisor = _stored_attribute_to_int(self, nwk_id, cluster_id, mapping['divisor'], cluster_data.get(mapping['divisor']))

    conso = round((conso * multiplier) / divisor, 3)

    self.log.logging(["ZclClusters", "Electric"], "Debug",
                     f"compute_electrical_measurement_conso - {nwk_id}/{src_ep} Multiplier: {multiplier}, Divisor: {divisor}, raw: {raw_value}, result: {conso}",
                     nwk_id)

    return conso


# Used by Cluster 0x0102
def CurrentPositionLiftPercentage(self, nwk_id, src_ep, cluster_id, attr_id, raw_value):
    """
    Computes the corrected lift position percentage for a window covering device.

    Parameters:
        nwk_id (str): Network ID of the device.
        src_ep (str): Source endpoint.
        cluster_id (str): Cluster ID.
        attr_id (str): Attribute ID.
        raw_value (str | int): Raw lift percentage value, may be in hexadecimal format.

    Returns:
        int: Corrected lift position percentage (0-100) or None if ignored.
    """

    # Convert raw_value to an integer if it's a hex string
    if isinstance(raw_value, str):
        raw_value = int(raw_value, 16)

    # Retrieve device model
    device_model = self.ListOfDevices.get(nwk_id, {}).get("Model", "")

    # Check if the device configuration specifies to ignore the value ( for TS0302)
    if get_deviceconf_parameter_value(self, device_model, "IgnoreWindowsCoverringValue50"):
        return None

    # Default lift percentage
    lift_percentage = raw_value

    # Check if the shutter position should be inverted (for Legrand "Shutter switch with neutral")
    if get_deviceconf_parameter_value(self, device_model, "WindowsCoverringInverted"):
        lift_percentage = 0 if raw_value > 100 else 100 - raw_value

    # Check if Netatmo shutter inversion setting is enabled
    if self.ListOfDevices.get(nwk_id, {}).get("Param", {}).get("netatmoInvertShutter", False):
        lift_percentage = 0 if raw_value > 100 else 100 - raw_value

    # Log the corrected shutter position
    self.log.logging("ZclClusters", "Debug",
                     f"CurrentPositionLiftPercentage - {cluster_id} - {nwk_id}/{src_ep} - Shutter after correction value: {lift_percentage}",
                     nwk_id)

    return lift_percentage
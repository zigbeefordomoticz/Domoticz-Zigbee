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
    Module: tuyaTS0601.py

    Description: play around the Config file.

"""

import ast
import math
import struct
import time

from Modules.domoMaj import MajDomoDevice
from Modules.domoTools import Update_Battery_Device
from Modules.tools import (checkAndStoreAttributeValue, get_and_inc_ZCL_SQN,
                           get_device_config_param,
                           get_deviceconf_parameter_value, getAttributeValue,
                           mainPoweredDevice, twos_complement)
from Modules.tuyaTools import (get_tuya_attribute, store_tuya_attribute,
                               tuya_cmd)

# Generic functions

def ts0601_response(self, Devices, model_name, NwkId, Ep, dp, datatype, data):
    self.log.logging("Tuya0601", "Debug", "ts0601_response - %s %s %s %s %s" % (
        NwkId, model_name, dp, datatype, data), NwkId)
    
    dps_mapping = ts0601_extract_data_point_infos( self, model_name) 
    if dps_mapping is None:
        return False
    
    str_dp = "%02x" %dp
    if str_dp not in dps_mapping:
        self.log.logging("Tuya0601", "Log", "ts0601_response - warning/unknow dp %s %s %s %s %s" % (
            NwkId, str_dp, datatype, data, str(dps_mapping)), NwkId)
        store_tuya_attribute(self, NwkId, "UnknowDp_0x%02x_Dt_0x%02x" % (dp, datatype) , data)
        return False

    value = int(data, 16)
    # If we have a signed number in an unsigned, let's convert
    if len(data) <= 8:
        value = struct.unpack('>i', struct.pack('>I', value))[0]
    
    self.log.logging("Tuya0601", "Debug", "                - value: %s" % (value), NwkId)
    self.log.logging("Tuya0601", "Debug", "                - dps_mapping[ %s ]: %s (%s)" % (
        str_dp, dps_mapping[ str_dp ], type(dps_mapping[ str_dp ])), NwkId)
    
    if not isinstance( dps_mapping[ str_dp ], list):
        # We complex data point which provide multiple value
        return process_dp_item( self, Devices, model_name, NwkId, Ep, dp, datatype, data, dps_mapping[ str_dp ], value)

    for dps_mapping_item in dps_mapping[ str_dp ]:
        process_dp_item( self, Devices, model_name, NwkId, Ep, dp, datatype, data, dps_mapping_item, value)
    return True 


def process_dp_item( self, Devices, model_name, NwkId, Ep, dp, datatype, data, dps_mapping_item, value):
    if "EvalExp" in dps_mapping_item:
        value = evaluate_expression_with_data(self, NwkId, dps_mapping_item[ "EvalExp"], value)
    self.log.logging("Tuya0601", "Debug", "                - after evaluate_expression_with_data() value: %s" % (value), NwkId)

    if "store_tuya_value" in dps_mapping_item:
        store_tuya_attribute(self, NwkId, dps_mapping_item["store_tuya_value"], value)

    elif "store_tuya_attribute" in dps_mapping_item:
        store_tuya_attribute(self, NwkId, dps_mapping_item["store_tuya_attribute"], data)

    return sensor_type( self, Devices, NwkId, Ep, value, dp, datatype, data, dps_mapping_item )
   
    
def sensor_type( self, Devices, NwkId, Ep, value, dp, datatype, data, dps_mapping_item ):
    self.log.logging("Tuya0601", "Debug", "sensor_type - %s %s %s %s %s %s %s" % (
        NwkId, Ep, value, dp, datatype, data, dps_mapping_item), NwkId)

    if "sensor_type" not in dps_mapping_item:
        if "store_tuya_attribute" not in dps_mapping_item:
            store_tuya_attribute(self, NwkId, "UnknowDp_0x%02x_Dt_0x%02x" % (dp, datatype) , data)
        return True
    
    # we will overwrite the end point as, we have to force the domo update on a specific ep.add()
    domo_ep = dps_mapping_item.get("domo_ep", Ep)
    self.log.logging("Tuya0601", "Debug", "                - Ep to be used for domo update %s" %domo_ep, NwkId) 
  
    divisor = dps_mapping_item.get("domo_divisor", 1)
    value /= divisor

    rounding = dps_mapping_item.get("domo_round", 0)
    value = round(value, rounding) if rounding else int(value)
    
    self.log.logging("Tuya0601", "Debug", "                - after sensor_type() value: %s divisor: %s rounding: %s" % (value, divisor, rounding), NwkId)
   
    _sensor_type = dps_mapping_item[ "sensor_type"]
    return process_sensor_data(self, _sensor_type, dps_mapping_item, value, Devices, NwkId, domo_ep)


def ts0601_actuator( self, NwkId, command, value=None, ep=None):
    self.log.logging("Tuya0601", "Debug", "ts0601_actuator - requesting %s %s" %(
        command, value), NwkId)

    model_name = self.ListOfDevices[ NwkId ]["Model"] if "Model" in self.ListOfDevices[ NwkId ] else None
    if model_name is None:
        return
    
    dps_mapping = ts0601_extract_data_point_infos( self, model_name) 
    if dps_mapping is None:
        self.log.logging("Tuya0601", "Error", "ts0601_actuator - No DPS stanza in config file for %s %s %s" %(
            NwkId, model_name, command), NwkId)
        return False
    
    if command not in DP_ACTION_FUNCTION and command not in TS0601_COMMANDS:
        self.log.logging("Tuya0601", "Error", "ts0601_actuator - unknow command %s in core plugin" % command, NwkId)
        return False
    
    # Check if we have the command via a TS0601_DP
    str_dp = ts0601_actuator_dp( command, dps_mapping, ep=ep)
    if str_dp is None:
        self.log.logging("Tuya0601", "Error", "ts0601_actuator - unknow command %s in config file" % command, NwkId)
        return False

    if "action_Exp" in dps_mapping[ str_dp ]:
        # Correct Value to proper format
        value = evaluate_expression_with_data(self, NwkId, dps_mapping[ str_dp ]["action_Exp"], value)
        self.log.logging("Tuya0601", "Debug", "      corrected value: %s" % ( value ), NwkId)

    dp = int(str_dp, 16)

    self.log.logging("Tuya0601", "Debug", "ts0601_actuator - requesting %s %s %s" %(
        command, dp, value), NwkId)

    if command in TS0601_COMMANDS and isinstance(TS0601_COMMANDS[ command ], (list, tuple)):
        dt = TS0601_COMMANDS[ command ][1]
        ts0601_tuya_action(self, NwkId, "01", command, dp, dt, value)
        return

    func_source = None
    if command in TS0601_COMMANDS:
        func = TS0601_COMMANDS[ command ]
        func_source = "TS0601_COMMANDS"
    else:
        func = DP_ACTION_FUNCTION[ command ]
        func_source = "DP_ACTION_FUNCTION"

    if not callable( func ):
        # Huston we have a problem
        _context = {
            "Nwkid": NwkId,
            "Model":model_name,
            "command": command,
            "value": value,
            "dp": dp,
            "str_dp": str_dp,
            "dps_mapping": dps_mapping
        }
        self.log.logging("Tuya0601", "Error", "ts0601_actuator - don't get a callable function for nwkid: %s" %( NwkId ), nwkid=NwkId, context=_context)

        return

    if value is not None:
        func(self, NwkId, "01", dp, value )
    else:
        func(self, NwkId, "01", dp )


# Helpers
def process_sensor_data(self, _sensor_type, dps_mapping_item, value, Devices, NwkId, domo_ep):
    if _sensor_type in DP_SENSOR_FUNCTION:
        formatted_value = check_domo_format_req(self, dps_mapping_item, value)
        sensor_function = DP_SENSOR_FUNCTION[_sensor_type]
        sensor_function(self, Devices, NwkId, domo_ep, formatted_value)
        return True
    return False


def read_uint16_be(data, offset):
    # Use the format '>H' to specify big-endian (>) and 'H' for 16-bit unsigned integer.
    return struct.unpack_from('>H', data, offset)[0]


def read_uint8(data, offset):
    # Use indexing to get the byte at the specified offset
    # and convert it to an unsigned integer using ord().
    return ord(data[offset])


def evaluate_expression_with_data(self, nwkid, expression, value):
    """
    Evaluate a mathematical or type-casting expression safely with a given value.

    This function evaluates the provided `expression` using only a controlled
    set of Python built-ins and the variable `value`. Expressions that attempt
    to access hidden attributes (containing '__') are blocked. Errors in
    evaluation are logged, and the original `value` is returned on failure.

    Args:
        nwkid (str): The network ID or identifier of the device/cluster
                     associated with this evaluation, used for logging.
        expression (str): The formula or expression to evaluate. Can include
                          operations using `value` and whitelisted functions
                          (`int`, `float`, `round`, `str`, `bool`, `abs`, 
                          `min`, `max`).
        value (any): The input value that will be used in the expression as
                     the variable `value`.

    Returns:
        any: The result of the evaluated expression if successful; otherwise,
             returns the original `value`.
    """

    if "__" in expression:
        self.log.logging("ZclClusters", "Error", "evaluate_expression_with_data - NwkId: %s Forbidden expression %s" % (nwkid, expression), nwkid)
        return value

    try:
        safe_globals = {"__builtins__": {}}
        safe_locals = {
            "value": value,
            "int": int,
            "float": float,
            "round": round,
            "str": str,
            "bool": bool,
            "abs": abs,
            "min": min,
            "max": max,
        }

        return eval(expression, safe_globals, safe_locals)   # nosec B307

    except (NameError, SyntaxError, ValueError) as e:
        self.log.logging(
            "ZclClusters",
            "Error",
            "evaluate_expression_with_data - NwkId: %s Invalid formula '%s' with value %s (%s)"
            % (nwkid, expression, value, e), nwkid,
        )
        
    return value


def check_domo_format_req(self, dp_informations, value):
    format_map = {
        "str": str,
        "str_2digits": lambda v: f"{int(v):02d}",
        "str_4digits": lambda v: f"{int(v):04d}",
        "strhex": lambda v: f"{v:x}",
        "str2hex": lambda v: f"{v:02x}",
        "str4hex": lambda v: f"{v:04x}",
    }

    format_type = dp_informations.get("DomoDeviceFormat")
    return format_map.get(format_type, lambda v: v)(value)


def ts0601_extract_data_point_infos( self, model_name):
    return self.DeviceConf.get(model_name, {}).get("TS0601_DP")


def ts0601_actuator_dp( command, dps_mapping, ep=None):
    matching = [ dp for dp in dps_mapping if dps_mapping[dp].get("action_type") == command ]
    if not matching:
        return None
    if ep is not None:
        # Multi-gang / multi-widget devices: several datapoints share the same
        # action_type (e.g. "switch"). Pick the one whose domo_ep matches the
        # widget endpoint the command originated from.
        for dp in matching:
            if dps_mapping[dp].get("domo_ep", "01") == ep:
                return dp
    return matching[0]
    
# Sensors responses
def ts0601_motion(self, Devices, nwkid, ep, value):
    # Occupancy
    self.log.logging("Tuya0601", "Debug", "ts0601_motion - Occupancy %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Occupancy", value)

    MajDomoDevice(self, Devices, nwkid, ep, "0406", value )
    checkAndStoreAttributeValue(self, nwkid, "01", "0406", "0000", value)


def ts0601_vibration(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_vibration - vibration %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Vibration", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0006", int(value), Attribute_="Vibration" )


def ts0601_tilt(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_tilt - Tilt %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Tilt", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0006", int(value), Attribute_="Tilt" )


def ts0601_tuya_presence_state(self, Devices, nwkid, ep, value):
    # Presence State ( None, Present, Moving )
    self.log.logging("Tuya0601", "Debug", "ts0601_tuya_presence_state - state %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "presence_state", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0006", value )


def ts0601_illuminance(self, Devices, nwkid, ep, value):
    # Illuminance
    self.log.logging("Tuya0601", "Debug", "ts0601_illuminance - Illuminance %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Illuminance", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0400", value)
    checkAndStoreAttributeValue(self, nwkid, "01", "0400", "0000", value)


def ts0601_illuminance_20min_averrage(self, Devices, nwkid, ep, value):
    # Illuminance
    self.log.logging("Tuya0601", "Debug", "ts0601_illuminance - Illuminance %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Illuminance_20min_Average", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0400", value, Attribute_="ff00")
    checkAndStoreAttributeValue(self, nwkid, "01", "0400", "0000", value)


def ts0601_temperature(self, Devices, nwkid, ep, value):
    store_tuya_attribute(self, nwkid, "Temp", value)
    checkAndStoreAttributeValue(self, nwkid, "01", "0402", "0000", value)
    compensation = get_device_config_param( self, nwkid, "tempCompensation") or 0
    value += compensation
    MajDomoDevice(self, Devices, nwkid, ep, "0402", value)
    

def ts0601_humidity(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_humidity - humidity %s %s %s " % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Humi", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0405", value)


def ts0601_distance(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_distance - Distance %s %s %s " % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Distance", value)
    MajDomoDevice(self, Devices, nwkid, ep, "Distance", value)


def ts0601_battery(self, Devices, nwkid, ep, value ):
    self.log.logging("Tuya0601", "Debug", "ts0601_battery - Battery %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Battery", value)
    checkAndStoreAttributeValue(self, nwkid, "01", "0001", "0000", value)
    self.ListOfDevices[nwkid]["Battery"] = value
    Update_Battery_Device(self, Devices, nwkid, value)
    MajDomoDevice(self, Devices, nwkid, ep, "0001", value, Attribute_="0021",)
    store_tuya_attribute(self, nwkid, "BatteryStatus", value)


def ts0601_battery_state(self, Devices, nwkid, ep, value ):
    self.log.logging("Tuya0601", "Debug", "ts0601_battery_state - Battery %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "BatteryState", value)


def ts0601_tamper(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_tamper - Tamper %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Tamper", value)
    state = "01" if value != 0 else "00"
    MajDomoDevice(self, Devices, nwkid, ep, "0009", state)


def ts0601_charging_mode(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_charging_mode - Charging %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Tamper", value)
    state = "01" if value != 0 else "00"
    if state == "01":
        MajDomoDevice(self, Devices, nwkid, ep, "Notification", "Charging On")
    else:
        MajDomoDevice(self, Devices, nwkid, ep, "Notification", "Charging Off")


def ts0601_switch(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_switch - Switch%s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Switch", value)
    state = "01" if value != 0 else "00"
    MajDomoDevice(self, Devices, nwkid, ep, "0006", state)


def ts0601_dimmer(self, Devices, nwkid, ep, value):
    """ Dimmer value on a Tuya scale from 0 to 1000 """

    self.log.logging("Tuya0601", "Debug", "ts0601_dimmer - Dimmer %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Dimmer", value)
    # converter function maps Tuya's raw data (0–1000 scale) to the Zigbee level (0–255 scale) which is handled by domoMaj
    brightness = (value * 255) // 1000

    self.log.logging("Tuya0601", "Debug", "ts0601_dimmer - Dimmer %s %s %s brightness: %s" % (nwkid, ep, value, brightness), nwkid)
    MajDomoDevice(self, Devices, nwkid, ep, "0008", "%02x" % brightness)


def ts0601_level_percentage(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_level_percentage - Percentage%s %s %s" % (nwkid, ep, value), nwkid, )
    store_tuya_attribute(self, nwkid, "PercentLevel", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0008", "%02x" %value)


def ts0601_door(self, Devices, nwkid, ep, value):
    # Door Contact: 0x00 => Closed, 0x01 => Open
    self.log.logging( "Tuya0601", "Debug", "ts0601_door - Door Contact%s %s %s" % (nwkid, ep, value), nwkid, )
    MajDomoDevice(self, Devices, nwkid, "01", "0500", "%02x" %value )
    store_tuya_attribute(self, nwkid, "DoorContact", value)


def ts0601_co2ppm(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_co2ppm - CO2 ppm %s %s %s" % (nwkid, ep, value), nwkid, )
    store_tuya_attribute( self, nwkid, "CO2 ppm", value, )
    MajDomoDevice(self, Devices, nwkid, ep, "0402", value, Attribute_="0005")


def ts0601_mp25(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_mp25 - MP25 ppm %s %s %s" % (nwkid, ep, value), nwkid, )
    store_tuya_attribute( self, nwkid, "MP25", value, )
    MajDomoDevice(self, Devices, nwkid, ep, "042a", value,)


def ts0601_voc(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_voc - VOC ppm %s %s %s" % (nwkid, ep, value), nwkid, )
    store_tuya_attribute(self, nwkid, "VOC ppm", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0402", value, Attribute_="0003")


def ts0601_ch20(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_ch20 - CH2O ppm %s %s %s" % (nwkid, ep, value), nwkid, )
    store_tuya_attribute(self, nwkid, "CH2O ppm", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0402", value, Attribute_="0004")


def ts0601_current(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_current - Current %s %s %s" % (nwkid, ep, value), nwkid, )
    MajDomoDevice(self, Devices, nwkid, ep, "0b04", value, Attribute_="0508")
    checkAndStoreAttributeValue(self, nwkid, ep, "0b04", "0508", value)  # Store int
    store_tuya_attribute(self, nwkid, "Current_%s" %ep, value)


def ts0601_power_factor(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_power_factor - Power Factor %s %s %s" % (nwkid, ep, value), nwkid, )
    MajDomoDevice(self, Devices, nwkid, ep, "PWFactor", value)
    store_tuya_attribute(self, nwkid, "PowerFactor_%s" %ep, value)
 

def ts0601_summation_energy(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_summation_energy - Current Summation %s %s %s" % (nwkid, ep, value), nwkid, )
    previous_summation = getAttributeValue(self, nwkid, ep, "0702", "0000")
    current_summation = (previous_summation + value) if previous_summation else value
    self.log.logging( "Tuya0601", "Debug", "ts0601_summation_energy - Current Summation %s %s %s Prev Summation %s Total Summation %s" % (
        nwkid, ep, value, previous_summation, current_summation), nwkid, )
    MajDomoDevice(self, Devices, nwkid, ep, "0702", current_summation, Attribute_="0000")
    checkAndStoreAttributeValue(self, nwkid, ep, "0702", "0000", current_summation)  # Store int
    store_tuya_attribute(self, nwkid, "Energy_%s" %ep, value)


def ts0601_summation_energy_raw(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_summation_energy - Current Summation %s %s %s" % (nwkid, ep, value), nwkid, )
    MajDomoDevice(self, Devices, nwkid, ep, "0702", value, Attribute_="0000")
    checkAndStoreAttributeValue(self, nwkid, ep, "0702", "0000", value)  # Store int
    store_tuya_attribute(self, nwkid, "ConsumedEnergy_%s" %ep, value)


def ts0601_production_energy(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_production_energy - Production Energy %s %s %s" % (nwkid, ep, value), nwkid, )
    MajDomoDevice(self, Devices, nwkid, ep, "0702", value, Attribute_="0001")
    checkAndStoreAttributeValue(self, nwkid, ep, "0702", "0001", value)  # Store int
    store_tuya_attribute(self, nwkid, "ProducedEnergy_%s" %ep, value)


def ts0601_instant_power(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_instant_power - Instant Power %s %s %s" % (nwkid, ep, value), nwkid, )
    # Given Zigbee 24-bit integer and tuya store in two's complement form

    model_name = self.ListOfDevices[ nwkid ]["Model"] if "Model" in self.ListOfDevices[ nwkid ] else None

    signed_int = value

    rely_on_eval_expression = get_deviceconf_parameter_value( self, model_name, "RELY_ON_EVAL_EXP", return_default=False )
    self.log.logging( "Tuya0601", "Debug", "ts0601_instant_power - Rely on Eval Exp : %s" %( rely_on_eval_expression), nwkid)

    if not rely_on_eval_expression:
        signed_int = int( value )

        twocomplement_tst = int( get_deviceconf_parameter_value( self, model_name, "TWO_COMPLEMENT_TST", return_default="0" ),16)
        twocomplement_val = int( get_deviceconf_parameter_value( self, model_name, "TWO_COMPLEMENT_VAL", return_default="0" ),16)

        if twocomplement_tst:
            signed_int = signed_int - twocomplement_val if signed_int & twocomplement_tst else signed_int

        elif (signed_int & 0x00800000) != 0:  # Check the sign bit
            signed_int -= 0x01000000  # If negative, adjust to two's complement

        self.log.logging( "Tuya0601", "Debug", "ts0601_instant_power - Instant Power Two's Complement result signed_int: %s" %signed_int, nwkid)

    checkAndStoreAttributeValue(self, nwkid, ep, "0702", "0400", signed_int)
    MajDomoDevice(self, Devices, nwkid, ep, "0702", signed_int)
    store_tuya_attribute(self, nwkid, "InstantPower_%s" %ep, signed_int)  # Store str


def ts0601_voltage(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_voltage - Voltage %s %s %s" % (nwkid, ep, value), nwkid, )
    MajDomoDevice(self, Devices, nwkid, ep, "0001", value)
    store_tuya_attribute(self, nwkid, "Voltage_%s" %ep, value)


def ts0601_trv7_system_mode(self, Devices, nwkid, ep, value):
    # Auto 0, Manual 1, Off 2
    # Widget 0: Off, 1: Auto, 2: Manual
    DEVICE_WIDGET_MAP = {
        0: 1,
        1: 2,
        2: 0
    }
    if value > 2:
        self.log.logging("Tuya0601", "Error", "ts0601_trv7_system_mode - After Nwkid: %s/%s Invalid SystemMode: %s" % (nwkid, ep, value), nwkid)
        return
    
    self.log.logging("Tuya0601", "Debug", "ts0601_trv7_system_mode - After Nwkid: %s/%s SystemMode: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "SystemModel", value)
    if value not in DEVICE_WIDGET_MAP:
        self.log.logging("Tuya0601", "Error", "ts0601_trv7_system_mode - unexepected mode %s/%s mode: %s (%s)" %(
            nwkid, ep, value, type(value)), nwkid
        )
    widget_value = DEVICE_WIDGET_MAP[ value ]
    MajDomoDevice(self, Devices, nwkid, ep, "0201", widget_value, Attribute_="001c")
    checkAndStoreAttributeValue(self, nwkid, "01", "0201", "0012", widget_value)

WIDGET_BAB_1413Pro_E_RESPONSE = {
    # "LevelNames": "Off|Manual|Auto|Eco|Confort|Holidays",
    0x00: 2,
    0x01: 5,
    0x02: 1,
    0x03: 4,
    0x04: 3
    }

def ts0601_trv8_system_mode(self, Devices, nwkid, ep, value):
    # Manual: 0x02
    # Programming: 0x00
    # Eco: 0x04
    # Confort: 0x03
    # Holiday: 0x01

    if value > 4:
        self.log.logging("Tuya0601", "Error", "ts0601_trv8_system_mode - After Nwkid: %s/%s Invalid SystemMode: %s" % (nwkid, ep, value), nwkid)
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_trv8_system_mode - After Nwkid: %s/%s SystemMode: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "SystemModel", value)
    if value not in WIDGET_BAB_1413Pro_E_RESPONSE:
        self.log.logging("Tuya0601", "Error", "ts0601_trv8_system_mode - unexepected mode %s/%s mode: %s (%s)" %(
            nwkid, ep, value, type(value)), nwkid
        )
    widget_value = WIDGET_BAB_1413Pro_E_RESPONSE[ value ]
    MajDomoDevice(self, Devices, nwkid, ep, "0201", widget_value, Attribute_="001c")
    checkAndStoreAttributeValue(self, nwkid, "01", "0201", "0012", widget_value)


def ts0601_trv6_system_mode(self, Devices, nwkid, ep, value):
    # Auto 0, Manual 1, Off 2
    # Widget 0: Off, 1: Auto, 2: Manual
    
    if value > 2:
        self.log.logging("Tuya0601", "Error", "ts0601_trv6_system_mode - After Nwkid: %s/%s Invalid SystemMode: %s" % (nwkid, ep, value), nwkid)
        return
    
    self.log.logging("Tuya0601", "Debug", "ts0601_trv6_system_mode - After Nwkid: %s/%s SystemMode: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "SystemModel", value)
   
    MajDomoDevice(self, Devices, nwkid, ep, "0201", value, Attribute_="001c")
    checkAndStoreAttributeValue(self, nwkid, "01", "0201", "0012", value)


def ts0601_child_lock_mode(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_child_lock_mode - After Nwkid: %s/%s Child Lock Mode: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "KeypadLockout", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0204", value, Attribute_="0001")


def ts0601_sirene_switch(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_sirene_switch - After Nwkid: %s/%s Alarm: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Alarm", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0006", value)


def ts0601_tamper_switch(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_sirene_switch - After Nwkid: %s/%s Alarm: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Alarm", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0006", value)


def ts0601_sirene_level(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_sirene_level - Sound Level: %s" % value, nwkid)
    store_tuya_attribute(self, nwkid, "AlarmLevel", value)


def ts0601_sirene_duration(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_sirene_duration - After Nwkid: %s/%s Alarm: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "AlarmDuration", value)


def ts0601_sirene_melody(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_sirene_melody - After Nwkid: %s/%s Alarm: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "AlarmMelody", value)


def ts0601_setpoint(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_setpoint - After Nwkid: %s/%s Setpoint: %s" % (nwkid, ep, value), nwkid)
    MajDomoDevice(self, Devices, nwkid, ep, "0201", value, Attribute_="0012")
    checkAndStoreAttributeValue(self, nwkid, "01", "0201", "0012", round(float(value), 2))
    store_tuya_attribute(self, nwkid, "SetPoint", value)


def ts0601_heatingstatus(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_heatingstatus - After Nwkid: %s/%s HeatingStatus: %s" % (nwkid, ep, value), nwkid)
    MajDomoDevice(self, Devices, nwkid, ep, "0201", value, Attribute_="0124")
    store_tuya_attribute(self, nwkid, "HeatingMode", value)


def ts0601_valveposition(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_valveposition - Nwkid: %s/%s Valve position: %s" % (nwkid, ep, value), nwkid)
    MajDomoDevice(self, Devices, nwkid, ep, "0201", value, Attribute_="026d")
    store_tuya_attribute(self, nwkid, "ValvePosition", value)


def ts0601_calibration(self, Devices, nwkid, ep, value):
    self.log.logging( "Tuya0601", "Debug", "ts0601_calibration - Nwkid: %s/%s Calibration: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Calibration", value)


def ts0601_windowdetection(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "receive_windowdetection - Nwkid: %s/%s Window Open: %s" % (nwkid, ep, value), nwkid)
    MajDomoDevice(self, Devices, nwkid, ep, "0500", value)
    store_tuya_attribute(self, nwkid, "OpenWindow", value)


def ts0601_smoke_detection(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_smoke_detection - Nwkid: %s/%s Smoke State: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "SmokeState", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0500", value)


def ts0601_smoke_concentration(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_smoke_concentration - Nwkid: %s/%s Smoke Concentration: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "SmokePPM", value)
    MajDomoDevice(self, Devices, nwkid, ep, "042a", value)


def ts0601_phMeter(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_phMeter - Nwkid: %s/%s ph meter: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "PH", value)
    compensation = get_device_config_param( self, nwkid, "ph7Compensation") or 0
    value += compensation
    MajDomoDevice(self, Devices, nwkid, ep, "phMeter", value)


def ts0601_ec(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_ec - Nwkid: %s/%s EC: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Electric Conductivity", value)
    compensation = get_device_config_param( self, nwkid, "ecCompensation") or 0
    value += compensation
    MajDomoDevice(self, Devices, nwkid, ep, "ec", value)


def ts0601_orp(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_orp - Nwkid: %s/%s ORP: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Oxydation Reduction Potential", value)
    compensation = get_device_config_param( self, nwkid, "orpCompensation") or 0
    value += compensation

    MajDomoDevice(self, Devices, nwkid, ep, "orp", value)


def ts0601_freeChlorine(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_freeChlorine - Nwkid: %s/%s Free Chlorine: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Free chlorine", value)
    MajDomoDevice(self, Devices, nwkid, ep, "freeChlorine", value)


def ts0601_salinity(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_salinity - Nwkid: %s/%s Salinity: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Salinity", value)
    MajDomoDevice(self, Devices, nwkid, ep, "salinity", value)


def ts0601_tds(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_tds - Nwkid: %s/%s Total Dissolved Solids: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Total Dissolved Solids", value)
    MajDomoDevice(self, Devices, nwkid, ep, "tds", value)


def ts0601_phCalibration1(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_phCalibration1 - Nwkid: %s/%s phCalibration1: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "ph Calibration1", value)


def ts0601_phCalibration2(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_phCalibration2 - Nwkid: %s/%s phCalibration2: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "ph Calibration2", value)


def ts0601_ecCalibration(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_ecCalibration - Nwkid: %s/%s ecCalibration: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "ec Calibration", value)


def ts0601_orpCalibration(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_orpCalibration - Nwkid: %s/%s orpCalibration: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "orp Calibration", value)


def ts0601_water_consumption(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_water_consumption - Nwkid: %s/%s WaterConsumtpion: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "WaterConsumtpion", value)
    # The counter will be treated with the divider which is defined in the parameters in the application settings 
    # (menu setup-settings, tab counters). 
    # For example if the counter is set to "Water" and the value is passed as liters, 
    # the divider must set to 1000 (as the unit is m3). The device displays 2 values:
    # The status is the overall total volume (or counter).
    # The volume (or counter) of the day (in the top right corner).
    MajDomoDevice(self, Devices, nwkid, ep, "WaterCounter", value)


def ts0601_sensor_irrigation_mode(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_sensor_irrigation_mode - Nwkid: %s/%s Mode: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Mode", value)
    MajDomoDevice(self, Devices, nwkid, ep, "0008", value)


def ts0601_curtain_state(self, Devices, nwkid, ep, value):
    # 0x02: Off
    # 0x01: Stop
    # 0x00: Open
    self.log.logging("Tuya0601", "Debug", "ts0601_curtain_state - Nwkid: %s/%s State: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "CurtainState", value)
    STATE_TO_BLIND = {
        0x00: "01",  # Open
        0x02: "00",  # Closed/Off
    }

    if value in STATE_TO_BLIND:
        MajDomoDevice(self, Devices, nwkid, ep, "0006", STATE_TO_BLIND[ value ])


def ts0601_curtain_level(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_curtain_level - Nwkid: %s/%s Level: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "CurtainLevel", value)
    
    # It is a bit odd, but MajDomoDevice on "0008" expects an analog value between 0 to 255, so we need to convert the % into analog on a scale of 255
    analog_value = (value * 255) // 100
    self.log.logging("Tuya0601", "Debug", "ts0601_curtain_level - Nwkid: %s/%s Level: %s analog: %s" % (nwkid, ep, value, analog_value), nwkid)
    MajDomoDevice(self, Devices, nwkid, ep, "0008", analog_value)


def ts0601_curtain_calibration(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_curtain_calibration - Nwkid: %s/%s Mode: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "CurtainCalibrationMode", value)


def ts0601_curtain_motor_steering(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_curtain_motor_steering - Nwkid: %s/%s Steering: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "CurtainMotorSteering", value)


def ts0601_cleaning_reminder(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_cleaning_reminder - Nwkid: %s/%s Level: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "CleaningReminder", value)
    self.log.logging("Tuya0601", "Debug", "ts0601_cleaning_reminder - Nwkid: %s/%s Level: %s analog: %s" % (nwkid, ep, value, value), nwkid)
    MajDomoDevice(self, Devices, nwkid, ep, "0006", value)


def ts0601_rain_intensity(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_rain_intensity - Nwkid: %s/%s Level: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "RainIntensity", value)
    self.log.logging("Tuya0601", "Debug", "ts0601_rain_intensity - Nwkid: %s/%s Level: %s analog: %s" % (nwkid, ep, value, value), nwkid)
    MajDomoDevice(self, Devices, nwkid, ep, "RainIntensity", value)


def ts0601_vibration_tilt_x(self, Devices, nwkid, ep, coord_x):
    store_tuya_attribute(self, nwkid, "coord_x", coord_x)

    coord_y = get_tuya_attribute(self, nwkid, 'coord_y')
    coord_z = get_tuya_attribute(self, nwkid, 'coord_z')
    _ts0601_vibration_tilt(self, Devices, nwkid, ep, coord_x, coord_y, coord_z)


def ts0601_vibration_tilt_y(self, Devices, nwkid, ep, coord_y):
    store_tuya_attribute(self, nwkid, "coord_y", coord_y)

    coord_x = get_tuya_attribute(self, nwkid, 'coord_x')
    coord_z = get_tuya_attribute(self, nwkid, 'coord_z')
    _ts0601_vibration_tilt(self, Devices, nwkid, ep, coord_x, coord_y, coord_z)


def ts0601_vibration_tilt_z(self, Devices, nwkid, ep, coord_z):
    store_tuya_attribute(self, nwkid, "coord_z", coord_z)

    coord_x = get_tuya_attribute(self, nwkid, 'coord_x')
    coord_y = get_tuya_attribute(self, nwkid, 'coord_y')
    _ts0601_vibration_tilt(self, Devices, nwkid, ep, coord_x, coord_y, coord_z)


def _ts0601_vibration_tilt(self, Devices, nwkid, ep, coord_x, coord_y, coord_z):
    """
    Handle tilt and orientation calculations for a Tuya TS0601 vibration sensor.

    This function calculates:
      - The tilt angle (in degrees) from vertical (Z-axis), using the arccos of the normalized Z component.
      - The azimuthal angle (in degrees) on the XY plane, using atan2(Y/X).
      - The 3D magnitude (Euclidean norm) of the acceleration vector.

    The results are:
      - Logged for diagnostics
      - Stored as custom attributes ("VibrationTilt", "VibrationMagnitude")
      - Sent to Domoticz under the "Orientation" virtual device.

    Args:
        self: The class instance (expected to provide `log`, and attribute helpers like store_tuya_attribute).
        Devices: Domoticz Devices dictionary.
        nwkid (str): Zigbee network identifier.
        ep (str): Zigbee endpoint.
        coord_x (str or int): Acceleration component on X-axis (hex string or int).
        coord_y (str or int): Acceleration component on Y-axis (hex string or int).
        coord_z (str or int): Acceleration component on Z-axis (hex string or int).
    """
    self.log.logging("Tuya0601", "Debug", f"ts0601_vibration_tilt - Nwkid: {nwkid}/{ep} : {coord_x} {coord_y} {coord_z}", nwkid)

    tilt_angle_degrees = azimuthal_angle_degrees = magnitude = 0.0

    # Validate that all coordinates are present
    if coord_x is None or coord_y is None or coord_z is None:
        self.log.logging("Tuya0601", "Debug", f"ts0601_vibration_tilt - Missing X or Y or Z for Nwkid: {nwkid}/{ep}", nwkid)
        return

    # Convert hex strings to integers if needed
    coord_x = int(coord_x, 16) if isinstance(coord_x, str) else coord_x
    coord_y = int(coord_y, 16) if isinstance(coord_y, str) else coord_y
    coord_z = int(coord_z, 16) if isinstance(coord_z, str) else coord_z

    # Compute magnitude of the 3D vector
    magnitude = math.sqrt(coord_x**2 + coord_y**2 + coord_z**2)
    if magnitude > 0:
        # Tilt angle from vertical (Z-axis)
        cosine = max(-1.0, min(1.0, coord_z / magnitude))  # Clamp for safety
        tilt_angle_degrees = math.degrees(math.acos(cosine))
        
        # Azimuthal angle (on XY plane), useful for horizontal orientation
        azimuthal_angle = math.atan2(coord_y, coord_x)
        azimuthal_angle_degrees = math.degrees(azimuthal_angle)

        # Normalize to [0, 360)
        if azimuthal_angle_degrees < 0:
            azimuthal_angle_degrees += 360

    # Round results to integers for logging/storing
    magnitude = int(magnitude)
    tilt_angle_degrees = int(tilt_angle_degrees)
    azimuthal_angle_degrees = int(azimuthal_angle_degrees)

    self.log.logging(
        "Tuya0601", "Debug",
        f"ts0601_vibration_tilt - Nwkid: {nwkid}/{ep} X: {coord_x} Y: {coord_y} Z: {coord_z} "
        f"Tilt Angle: {tilt_angle_degrees}° Azimuthal Angle: {azimuthal_angle_degrees} Magnitude: {magnitude}", nwkid
    )

    store_tuya_attribute(self, nwkid, "VibrationTilt", tilt_angle_degrees)
    store_tuya_attribute(self, nwkid, "VibrationMagnitude", magnitude)

    MajDomoDevice(
        self, Devices, nwkid, ep, "Orientation",
        f"X: {coord_x} Y: {coord_y} Z: {coord_z}, Tilt: {tilt_angle_degrees}, "
        f"Azimuth: {azimuthal_angle_degrees}, Magnitude: {magnitude}",
        Attribute_="0508"
    )


def ts0601_liquid_state(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_liquid_state - Nwkid: %s/%s State: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "liquid_state", value)


def ts0601_liquid_depth(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_liquid_depth - Nwkid: %s/%s Depth: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "liquid_depth", value)
    MajDomoDevice(self, Devices, nwkid, ep, "LiquidDepth", value)


def ts0601_param_liquid_max_set(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_param_liquid_max_set - Nwkid: %s/%s liquid_max_set: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "liquid_max_set", value)
    _update_device_parameter(self, Devices, nwkid, "liquid_max_set", value)


def ts0601_param_liquid_mini_set(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_pparam_liquid_mini_set - Nwkid: %s/%s liquid_mini_set: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "liquid_mini_set", value)
    _update_device_parameter(self, Devices, nwkid, "liquid_mini_set", value)


def ts0601_liquid_installation_height(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_liquid_installation_height - Nwkid: %s/%s installation_height: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "liquid_installation_height", value)
    _update_device_parameter(self, Devices, nwkid, "liquid_installation_height", value)


def ts0601_liquid_depth_max(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_liquid_depth_max - Nwkid: %s/%s liquid_depth_max: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "liquid_depth_max", value)
    _update_device_parameter(self, Devices, nwkid, "liquid_depth_max", value)


def ts0601_liquid_level_percent(self, Devices, nwkid, ep, value):
    self.log.logging("Tuya0601", "Debug", "ts0601_liquid_level_percent - Nwkid: %s/%s liquid_level_percent: %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "liquid_level_percent", value)
    MajDomoDevice(self, Devices, nwkid, ep, "LiquidLevel", value)


def _update_device_parameter(self, Devices, nwkid, parameter, value):
    self.log.logging("Tuya0601", "Debug", "_update_device_parameter - Nwkid: %s/%s value: %s" % (nwkid, type(value), value), nwkid)

    device = self.ListOfDevices.get(nwkid)
    if not device:
        self.log.logging("Tuya0601", "Debug", f"_update_device_parameter - Unknown nwkid: {nwkid}", nwkid)
        return

    param = device.get("Param")
    if not isinstance(param, dict):
        self.log.logging("Tuya0601", "Debug", f"_update_device_parameter - 'Param' missing or invalid for nwkid: {nwkid}", nwkid)
        return

    # Optional: validate value, e.g. if it must be a float:
    if not isinstance(value, (int, float)):
        self.log.logging("Tuya0601", "Debug", f"_update_device_parameter - Invalid value type for nwkid: {nwkid}: {value}", nwkid)
        return

    # Update the parameter in the device's parameters
    prev_value = param.get(parameter)
    self.log.logging("Tuya0601", "Debug", f"_update_device_parameter - nwkid: {nwkid}: from: {prev_value} to {value}", nwkid)
    param[ parameter ] = value


DP_SENSOR_FUNCTION = {
    
    #"liquid_state": ts0601_liquid_state,
    #"liquid_depth": ts0601_liquid_depth,
    #"param_liquid_max_set": ts0601_param_liquid_max_set,
    #"param_liquid_mini_set": ts0601_param_liquid_mini_set,
    "liquid_installation_height": ts0601_liquid_installation_height,
    "liquid_depth_max": ts0601_liquid_depth_max,
    "liquid_level_percent": ts0601_liquid_level_percent,
    "liquid_depth": ts0601_liquid_depth,
    "liquid_state": ts0601_liquid_state,
    
    "curtain_state": ts0601_curtain_state,
    "curtain_level": ts0601_curtain_level,
    "curtain_calibration": ts0601_curtain_calibration,
    "curtain_motor_steering": ts0601_curtain_motor_steering,
    "motion": ts0601_motion,
    "illuminance": ts0601_illuminance,
    "illuminance_20min_average": ts0601_illuminance_20min_averrage,
    "temperature": ts0601_temperature,
    "setpoint": ts0601_setpoint,
    "humidity": ts0601_humidity,
    "distance": ts0601_distance,
    "battery": ts0601_battery,
    "batteryState": ts0601_battery_state,
    "tamper": ts0601_tamper,
    "vibration": ts0601_vibration,
    "tilt": ts0601_tilt,
    "charging_mode": ts0601_charging_mode,
    "switch": ts0601_switch,
    "dimmer": ts0601_dimmer,
    "door": ts0601_door,
    "lvl_percentage": ts0601_level_percentage,
    "co2": ts0601_co2ppm,
    "voc": ts0601_voc,
    "ch20": ts0601_ch20,
    "mp25": ts0601_mp25,
    "current": ts0601_current,
    "metering": ts0601_summation_energy,
    "cons_metering": ts0601_summation_energy_raw,
    "prod_metering": ts0601_production_energy,
    "power": ts0601_instant_power,
    "voltage": ts0601_voltage,
    "heatingstatus": ts0601_heatingstatus,
    "valveposition": ts0601_valveposition,
    "calibration": ts0601_calibration,
    "windowsopened": ts0601_windowdetection,
    "TRV6SystemMode": ts0601_trv6_system_mode,
    "TRV7SystemMode": ts0601_trv7_system_mode,
    "TRV8SystemMode": ts0601_trv8_system_mode,
    "KeypadLockout": ts0601_child_lock_mode,
    "TuyaAlarmDuration": ts0601_sirene_duration,
    "TuyaAlarmMelody": ts0601_sirene_melody,
    "TuyaAlarmLevel": ts0601_sirene_level,
    "TuyaAlarmSwitch": ts0601_sirene_switch,
    "TuyaTamperSwitch": ts0601_tamper_switch,
    "smoke_state": ts0601_smoke_detection,
    "smoke_ppm": ts0601_smoke_concentration,
    "water_consumption": ts0601_water_consumption,
    "power_factor": ts0601_power_factor,
    "presence_state": ts0601_tuya_presence_state,
    "phMeter": ts0601_phMeter,
    "ec": ts0601_ec,
    "orp": ts0601_orp,
    "freeChlorine": ts0601_freeChlorine,
    "salinity": ts0601_salinity,
    "tds": ts0601_tds,
    "phCalibration1": ts0601_phCalibration1,
    "phCalibration2": ts0601_phCalibration2,
    "ecCalibration": ts0601_ecCalibration,
    "orpCalibration": ts0601_orpCalibration,
    "cleaning_reminder": ts0601_cleaning_reminder,
    "rain_intensity": ts0601_rain_intensity,
    "vibration_tilt_x": ts0601_vibration_tilt_x,
    "vibration_tilt_y": ts0601_vibration_tilt_y,
    "vibration_tilt_z": ts0601_vibration_tilt_z,
}


def ts0601_tuya_cmd(self, NwkId, Ep, action, data):
    self.log.logging("Tuya0601", "Debug", "ts0601_tuya_cmd - %s %s %s %s" % (NwkId, Ep, action, data), NwkId)
    
    cluster_frame = "11"
    sqn = get_and_inc_ZCL_SQN(self, NwkId)

    self.log.logging("Tuya0601", "Debug", "ts0601_tuya_cmd - %s %s sqn: %s action: %s data: %s" % (NwkId, Ep, sqn, action, data), NwkId)
    tuya_cmd(self, NwkId, Ep, cluster_frame, sqn, "00", action, data)


def ts0601_tuya_action(self, NwkId, Ep, action, dp, dt, value):
    """
    Perform a Tuya action in a most generic way

    Args:
        NwkId: The network ID. (str)
        Ep: The endpoint. (str)
        action: The action to perform. (str for logging purposes)
        dp: The data point. ( int datapoint code)
        dt: The data type. ( str "01", "02", "04")
        value: The value to set. ( int corresponding to the number to be sent)

    Returns:
        None

    """   
    self.log.logging("Tuya0601", "Debug", "ts0601_tuya_action - %s %s/%s dp: %s dt: %s value: %s" % (action, NwkId, Ep, dp, dt, value), NwkId)
    if value is None:
        return

    if dt in ["01", "04"]:
        data_format = "%02x"

    elif dt == "02":
        data_format = "%08x"

    action = f"{dp:02x}{dt}"
    data = data_format % value
    self.log.logging("Tuya0601", "Debug", "ts0601_tuya_action - %s %s/%s action: %s data: %s" %(action, NwkId, Ep, action, data), NwkId)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_settings( self, NwkId, dps_mapping, param, value):
    """ Handle in a more generic way TS0601 settings, by extracting Data Type from the config """

    self.log.logging(["Tuya0601", "DeviceParameter"], "Debug", f"ts0601_settings  {NwkId}", NwkId)

    for key, dps_value in dps_mapping.items():
        self.log.logging(["Tuya0601", "DeviceParameter"], "Debug", f"ts0601_settings  {key}:{dps_value}", NwkId)
        if "action_type" in dps_value and dps_value["action_type"] == param:
            dt = dps_value[ "data_type"] if "data_type" in dps_value else None
            if dt:
                dp = int( key, 16)
                self.log.logging(["Tuya0601", "DeviceParameter"], "Debug", f"ts0601_settings  {param} {dp} {dt} {value}", NwkId)
                ts0601_tuya_action(self, NwkId, "01", param, dp, dt, value)
                return

    if param in TS0601_COMMANDS:
        self.log.logging(["Tuya0601", "DeviceParameter"], "Debug", f"sanity_check_of_param  {param} {value}", NwkId)
        ts0601_actuator(self, NwkId, param, value)


def ts0601_action_setpoint(self, NwkId, Ep, dp, value):
    # The Setpoint is coming in centi-degre (default)
    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_action_setpoint - %s Setpoint: %s" % (NwkId, value), NwkId)
    
    action = "%02x02" % dp
    data = "%08x" % value
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_max_setpoint_temp( self, NwkId, Ep, dp, value=None):
    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_max_setpoint_temp - %s Max SetPoint: %s" % (NwkId, value), NwkId)
    action = "%02x02" % dp
    data = "%08x" % value
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_min_setpoint_temp( self, NwkId, Ep, dp, value=None):
    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_min_setpoint_temp - %s Min SetPoint: %s" % (NwkId, value), NwkId)
    action = "%02x02" % dp
    data = "%08x" % value
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_antiscale(self, NwkId, Ep, dp, value=None):
    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_antiscale - %s AntiScale Mode: %s" % (NwkId, value), NwkId)
    action = "%02x01" % dp
    data = "%02x" % value
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_antifrost(self, NwkId, Ep, dp, value=None):
    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_antifrost - %s AntiFrost Mode: %s" % (NwkId, value), NwkId)
    action = "%02x01" % dp
    data = "%02x" % value
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_action_calibration_legacy(self, NwkId, Ep, dp, calibration=None):
    
    self.log.logging("Tuya0601", "Debug", "ts0601_action_calibration - %s Calibration: %s" % (NwkId, calibration), NwkId)

    target_calibration = 0
    target_calibration = int(self.ListOfDevices[NwkId].get("Param", {}).get("Calibration", 0))

    calibration = target_calibration if calibration is None else calibration
    
    action = "%02x02" % dp
    # determine which Endpoint
    if calibration < 0:
        calibration = ( 0xffffffff - calibration + 1 )
    data = "%08x" % calibration
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_action_calibration_corrected(self, NwkId, Ep, dp, calibration=None):

    self.log.logging("Tuya0601", "Debug", "ts0601_action_calibration_corrected - %s Calibration: %s" % (NwkId, calibration), NwkId)

    target_calibration = int(self.ListOfDevices[NwkId].get("Param", {}).get("Calibration", 0))
    calibration = target_calibration if calibration is None else calibration

    action = "%02x02" % dp
    data = "%08x" % twos_complement(calibration, 32)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_window_detection_mode( self, NwkId, Ep, dp, value=None):
    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_window_detection_mode - %s Window Detection mode: %s" % (NwkId, value), NwkId)
    action = "%02x01" % dp
    data = "%02x" % value
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_action_child_lock_mode( self, NwkId, Ep, dp, value=None):
    if value is None:
        return
    self.log.logging("Tuya0601", "Debug", "ts0601_action_child_lock_mode - %s ChildLock mode: %s" % (NwkId, value), NwkId)
    action = "%02x01" % dp
    data = "%02x" % value
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_action_trv7_system_mode(self, NwkId, Ep, dp, value=None):
    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_action_trv7_system_mode - %s System mode: %s" % (NwkId, value), NwkId)
    WIDGET_DEVICE_MAP = {
        1: 0,
        2: 1,
        0: 2
    }
    if value not in WIDGET_DEVICE_MAP:
        self.log.logging("Tuya0601", "Error", "ts0601_trv7_system_mode - unexepected mode %s/%s mode: %s (%s)" %(
            NwkId, Ep, value, type(value)), NwkId
        )
    device_value = WIDGET_DEVICE_MAP[ value ]
   
    action = "%02x04" % dp  # Mode
    data = "%02x" % (device_value)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_action_trv6_system_mode(self, NwkId, Ep, dp, value=None):
    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_action_trv6_system_mode - %s System mode: %s" % (NwkId, value), NwkId)
    WIDGET_DEVICE_MAP = {
        0: 2,
        1: 1,
        2: 0
    }
    if value not in WIDGET_DEVICE_MAP:
        self.log.logging("Tuya0601", "Error", "ts0601_action_trv6_system_mode - unexepected mode %s/%s mode: %s (%s)" %(
            NwkId, Ep, value, type(value)), NwkId
        )
    device_value = WIDGET_DEVICE_MAP[ value ]
   
    action = "%02x04" % dp  # Mode
    data = "%02x" % (device_value)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)

WIDGET_BAB_1413Pro_E_COMMAND = {
    # "LevelNames": "Off|Manual|Auto|Eco|Confort|Holidays",
    1: 0x02,
    2: 0x00,
    3: 0x04,
    4: 0x03,
    5: 0x01
    }



def ts0601_irrigation_mode(self, NwkId, Ep, dp, value=None):
    # 0 Capacity ( Litter )
    # 1 Duration ( Seconds)

    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_irrigation_mode - %s Switch Action: dp:%s value: %s" % (
        NwkId, dp, value), NwkId)
    device_value = value

    action = "%02x01" % dp  # Mode
    data = "%02x" % (device_value)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


SAFETY_MIN_SECS = 10
DURATION = 1


def check_irrigation_valve_target_value(value, mode):
    """Ensure a minimum duration is respected for irrigation in DURATION mode."""
    if 0 < value < SAFETY_MIN_SECS and mode == DURATION:
        return SAFETY_MIN_SECS
    return value


def ts0601_action_trv8_system_mode(self, NwkId, Ep, dp, value=None):
    # Manual: 0x02
    # Programming: 0x00
    # Eco: 0x04
    # Confort: 0x03
    # Holiday: 0x01

    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_action_trv6bis_system_mode - %s System mode: %s" % (NwkId, value), NwkId)
    if value not in WIDGET_BAB_1413Pro_E_COMMAND:
        self.log.logging("Tuya0601", "Error", "ts0601_action_trv6_system_mode - unexepected mode %s/%s mode: %s (%s)" %(
            NwkId, Ep, value, type(value)), NwkId
        )
    device_value = WIDGET_BAB_1413Pro_E_COMMAND[ value ]

    action = "%02x04" % dp  # Mode
    data = "%02x" % (device_value)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_action_siren_switch(self, NwkId, Ep, dp, value=None):
    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_action_siren_switch - %s Switch Action: dp:%s value: %s" % (
        NwkId, dp, value), NwkId)
    device_value = value
   
    action = "%02x01" % dp  # Mode
    data = "%02x" % (device_value)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_tamper_siren_switch(self, NwkId, Ep, dp, value=None):
    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_tamper_siren_switch - %s Tamper Switch Action: dp:%s value: %s" % (
        NwkId, dp, value), NwkId)
    device_value = value
   
    action = "%02x01" % dp  # Mode
    data = "%02x" % (device_value)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_action_switch(self, NwkId, Ep, dp, value=None):
    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_action_switch - %s Switch Action: dp:%s value: %s" % (
        NwkId, dp, value), NwkId)
    device_value = value

    action = "%02x01" % dp  # State
    data = "%02x" % (device_value)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_irrigation_valve_target( self, NwkId, Ep, dp, value=None):
    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_irrigation_valve_target - %s Switch Action: dp:%s value: %s" % (
        NwkId, dp, value), NwkId)

    mode = get_tuya_attribute(self, NwkId, 'Mode')
    if mode:
        mode = 1
    device_value = check_irrigation_valve_target_value(value, mode)

    action = "%02x02" % dp  # Irrigation Target (Time or Litters)
    data = "%08x" % (device_value)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_solar_siren_alarm_melody( self, NwkId, Ep, dp, melody=None):
    if melody is None:
        return
    self.log.logging("Tuya0601", "Debug", "ts0601_solar_siren_alarm_melody - %s Switch Action: dp:%s value: %s" % (
        NwkId, dp, melody), NwkId)
    if melody is None:
        return
    action = "%02x04" % dp  # I
    data = "%02x" % (melody)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_solar_siren_alarm_mode( self, NwkId, Ep, dp, mode=None):
    if mode is None:
        return
    self.log.logging("Tuya0601", "Debug", "ts0601_solar_siren_alarm_mode - %s Switch Action: dp:%s value: %s" % (
        NwkId, dp, mode), NwkId)
    if mode is None:
        return
    action = "%02x04" % dp  # I
    data = "%02x" % (mode)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_solar_siren_alarm_duration( self, NwkId, Ep, dp, duration=None):
    if duration is None:
        return
    self.log.logging("Tuya0601", "Debug", "ts0601_solar_siren_alarm_duration - %s Switch Action: dp:%s value: %s" % (
        NwkId, dp, duration), NwkId)
    action = "%02x02" % dp  # I
    data = "%08x" % (duration)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_curtain_state_cmd( self, NwkId, Ep, dp, openclose=None):
    if openclose is None:
        return
    self.log.logging("Tuya0601", "Debug", "ts0601_curtain_state_cmd - %s Switch Action: dp:%s value: %s" % (
        NwkId, dp, openclose), NwkId)
    action = "%02x04" % dp  # I
    data = "%02x" % (openclose)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_curtain_level_cmd( self, NwkId, Ep, dp, percent=None):
    if percent is None:
        return
    self.log.logging("Tuya0601", "Debug", "ts0601_curtain_level_cmd - %s Switch Action: dp:%s value: %s" % (
        NwkId, dp, percent), NwkId)
    action = "%02x02" % dp  # I
    data = "%08x" % (percent)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_curtain_calibration_cmd( self, NwkId, Ep, dp, mode=None):

    if mode is None:
        return
    self.log.logging("Tuya0601", "Debug", "ts0601_curtain_calibration_cmd - %ss dp:%s value: %s" % (
        NwkId, dp, mode), NwkId)
    action = "%02x01" % dp  # I
    data = "%02x" % (mode)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_curtain_motor_steering_cmd( self, NwkId, Ep, dp, mode=None):
    # mode 0x00: Forward
    # mode 0x01: Backward
    if mode is None:
        return
    self.log.logging("Tuya0601", "Debug", "ts0601_curtain_motor_steering_cmd - %s Switch Action: dp:%s value: %s" % (
        NwkId, dp, mode), NwkId)
    action = "%02x02" % dp  # I
    data = "%08x" % (mode)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_curtain_accurate_calibration_cmd( self, NwkId, Ep, dp, mode=None):
    # 0014/03/04/0001/00 - start the Prepare Calibration
    #     User to fully open the curtains
    #
    #     Close button to make the curtain rull to full close
    #
    # 00150/3/04/0001/01 - close the calibration

    if mode is None:
        return
    self.log.logging("Tuya0601", "Debug", "ts0601_curtain_accurate_calibration_cmd - %s Quick Calibration: dp:%s value: %s" % (
        NwkId, dp, mode), NwkId)
    action = "%02x04" % dp  # I
    data = "%02x" % (mode)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_curtain_quick_calibration_cmd( self, NwkId, Ep, dp, duration=None):

    if duration is None:
        return
    self.log.logging("Tuya0601", "Debug", "ts0601_curtain_quick_calibration_cmd - %s Quick Calibration: dp:%s value: %s" % (
        NwkId, dp, duration), NwkId)
    action = "%02x04" % dp  # I
    data = "%02x" % (duration)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_curtain_indicator_status(self, NwkId, Ep, dp, mode=None):
    # mode = 0x00 - On/off Status
    # mode = 0x01 - Switch Position
    # mode = 0x02 - Off
    if mode is None:
        return
    self.log.logging("Tuya0601", "Debug", "ts0601_curtain_indicator_status - %s Quick Calibration: dp:%s value: %s" % (
        NwkId, dp, mode), NwkId)
    action = "%02x04" % dp  # I
    data = "%02x" % (mode)
    ts0601_tuya_cmd(self, NwkId, Ep, action, data)


def ts0601_action_dimmer(self, nwkid, ep, dp, value=None):
    """ Call from command to set the dimmer value, it comes on a scale of 0 to 100 from domoticz """

    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_action_dimmer - Dimmer %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "Dimmer", value)

    # Convert to a scale of 0 - 1000 for the Tuya device
    brightness = int((value * 1000) / 100)

    action = "%02x02" %dp
    data = "%08x" % brightness
    ts0601_tuya_cmd(self, nwkid, ep, action, data)

    # Make sure to Switch on the switch if not yet done
    if value > 0:
        # Assuming Switch DP is 1
        ts0601_action_switch(self, nwkid, ep, 1, 1)
    else:
        ts0601_action_switch(self, nwkid, ep, 1, 0)

def ts0601_action_min_brightness(self, nwkid, ep, dp, value=None):
    """ Call from command to set the min brightness value, it comes on a scale of 0 to 100 from domoticz """

    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_action_min_brightness - Min Brightness %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "MinBrightness", value)

    # Convert to a scale of 0 - 1000 for the Tuya device
    brightness = int((value * 1000) / 100)

    action = "%02x02" %dp
    data = "%08x" % brightness
    ts0601_tuya_cmd(self, nwkid, ep, action, data)


def ts0601_action_max_brightness(self, nwkid, ep, dp, value=None):
    """ Call from command to set the max brightness value, it comes on a scale of 0 to 100 from domoticz """

    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_action_max_brightness - Max Brightness %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "MaxBrightness", value)

    # Convert to a scale of 0 - 1000 for the Tuya device
    brightness = int((value * 1000) / 100)

    action = "%02x02" %dp
    data = "%08x" % brightness
    ts0601_tuya_cmd(self, nwkid, ep, action, data)


def ts0601_action_switch_type(self, nwkid, ep, dp, value=None):
    """ Tuya Switch Type :
        toggle: 0    Seesaw Toogle Switch
        state: 1     Seesaw Sync Switch
        momentary: 2 Kick Back Switch
    """
    if value is None:
        return

    self.log.logging("Tuya0601", "Debug", "ts0601_action_switch_type - Type %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "SwitchType", value)

    action = "%02x04" % dp
    data = "%02x" % value
    ts0601_tuya_cmd(self, nwkid, ep, action, data)


def ts0601_action_vibration_sensitivity(self, nwkid, ep, dp, value=None):

    if value is None:
        return

    self.log.logging("Tuya0601", "Log", "ts0601_action_vibration_sensitivity - Sensitivity %s %s %s" % (nwkid, ep, value), nwkid)
    store_tuya_attribute(self, nwkid, "VibrationSensitivity", value)

    action = "%02x04" % dp
    data = "%02x" % value
    ts0601_tuya_cmd(self, nwkid, ep, action, data)


def ts0601_action_param_liquid_max_set(self, nwkid, ep, dp, value=None):
    self.log.logging("Tuya0601", "Debug", "ts0601_action_param_liquid_max_set - Nwkid: %s/%s liquid_max_set: %s" % (nwkid, ep, value), nwkid)
    if value == -1 or value is None:
        return
    action = "%02x02" %dp
    data = "%08x" % value
    ts0601_tuya_cmd(self, nwkid, ep, action, data)


def ts0601_action_param_liquid_mini_set(self, nwkid, ep, dp, value=None):
    self.log.logging("Tuya0601", "Debug", "ts0601_action_param_liquid_mini_set - Nwkid: %s/%s liquid_mini_set: %s" % (nwkid, ep, value), nwkid)
    if value == -1 or value is None:
        return
    action = "%02x02" %dp
    data = "%08x" % value
    ts0601_tuya_cmd(self, nwkid, ep, action, data)


def ts0601_action_liquid_installation_height(self, nwkid, ep, dp, value=None):
    self.log.logging("Tuya0601", "Debug", "ts0601_action_liquid_installation_height - Nwkid: %s/%s installation_height: %s" % (nwkid, ep, value), nwkid)
    if value == -1 or value is None:
        return
    action = "%02x02" %dp
    data = "%08x" % value
    ts0601_tuya_cmd(self, nwkid, ep, action, data)


def ts0601_action_liquid_depth_max(self, nwkid, ep, dp, value=None):
    self.log.logging("Tuya0601", "Debug", "ts0601_action_liquid_depth_max - Nwkid: %s/%s liquid_depth_max: %s" % (nwkid, ep, value), nwkid)
    if value == -1 or value is None:
        return
    action = "%02x02" %dp
    data = "%08x" % value
    ts0601_tuya_cmd(self, nwkid, ep, action, data)


def ts0601_action_liquid_level_percent(self, nwkid, ep, dp, value=None):
    self.log.logging("Tuya0601", "Debug", "ts0601_action_liquid_level_percent - Nwkid: %s/%s liquid_level_percent: %s" % (nwkid, ep, value), nwkid)
    if value == -1 or value is None:
        return
    action = "%02x02" %dp
    data = "%08x" % value
    ts0601_tuya_cmd(self, nwkid, ep, action, data)

SAMPLING_STEP = 5
SAMPLING_MIN_VAL = 5
SAMPLING_MAX_VAL = 1200
SAMPLING_RESEND_DELAY = 10      # seconds between two attempts: one per burst of reports
SAMPLING_RESEND_ATTEMPTS = 30

def normalize_sampling_interval(value):
    """ Return the sampling interval (seconds) as accepted by the device: a multiple of 5, between 5 and 1200 """
    seconds = int(value)
    if seconds <= 0:
        raise ValueError("sampling interval must be positive")

    stepped = round(seconds / SAMPLING_STEP) * SAMPLING_STEP
    return max(SAMPLING_MIN_VAL, min(SAMPLING_MAX_VAL, stepped))


def ts0601_sampling_interval(self, nwkid, ep, dp, value=None):
    self.log.logging("Tuya0601", "Debug", "ts0601_sampling_interval - Nwkid: %s/%s interval: %s" % (nwkid, ep, value), nwkid)

    if value is None:
        return

    try:
        interval = normalize_sampling_interval(value)
    except (TypeError, ValueError, OverflowError):
        self.log.logging(
            "Tuya0601", "Error", "ts0601_sampling_interval - %s: SamplingInterval %r is not a positive number of seconds, not sent" % (nwkid, value),
            nwkid, {"Error code": "TS0601-SAMPLING-01", "value": repr(value)})
        return

    if interval != int(value):
        self.log.logging(
            "Tuya0601", "Log", "ts0601_sampling_interval - %s: SamplingInterval %s sent as %s seconds (%s to %s, step %s)" % (
                nwkid, value, interval, SAMPLING_MIN_VAL, SAMPLING_MAX_VAL, SAMPLING_STEP), nwkid)

    action = "%02x02" %dp   # DataType 0x02
    data = "%08x" % interval
    ts0601_tuya_cmd(self, nwkid, ep, action, data)
    self.tuya_sampling_requests[ nwkid ] = {"interval": interval, "attempts": 0, "last": time.time()}


def ts0601_resend_sampling_interval(self, nwkid):
    """ Called on each Tuya frame received from a device, before anything is sent back to it.

    A battery device only listens for a fraction of a second after it has reported, and the
    SamplingInterval parameter is sent once, when it is changed: that command is usually lost.
    The device also goes back to its own interval when it rejoins. As long as the interval it
    reported is not the one of the parameter, send it again while the device is awake.
    """
    device = self.ListOfDevices.get(nwkid)
    if not device or device.get("Health") == "Disabled" or "SamplingInterval" not in (device.get("Param") or {}):
        return

    dps_mapping = ts0601_extract_data_point_infos( self, device.get("Model"))
    str_dp = ts0601_actuator_dp( "SamplingInterval", dps_mapping) if dps_mapping else None
    if str_dp is None or mainPoweredDevice(self, nwkid):
        return

    try:
        wanted = normalize_sampling_interval(device["Param"]["SamplingInterval"])
        reported = int(get_tuya_attribute(self, nwkid, dps_mapping[ str_dp ].get("store_tuya_attribute")), 16)
    except (TypeError, ValueError, OverflowError):
        # Not reported yet, or a parameter which is not usable (reported when it is sent)
        return

    if reported == wanted:
        self.tuya_sampling_requests.pop(nwkid, None)
        return

    request = self.tuya_sampling_requests.get(nwkid)
    attempts = 0
    if request and request["interval"] == wanted:
        attempts = request["attempts"]
        if attempts >= SAMPLING_RESEND_ATTEMPTS or time.time() < request["last"] + SAMPLING_RESEND_DELAY:
            return

    attempts += 1
    self.log.logging("Tuya0601", "Debug", "ts0601_resend_sampling_interval - %s reported %s seconds, expected %s, attempt %s" % (
        nwkid, reported, wanted, attempts), nwkid)
    ts0601_settings(self, nwkid, dps_mapping, "SamplingInterval", wanted)
    self.tuya_sampling_requests[ nwkid ] = {"interval": wanted, "attempts": attempts, "last": time.time()}

    if attempts == SAMPLING_RESEND_ATTEMPTS:
        self.log.logging("Tuya0601", "Log", "ts0601_resend_sampling_interval - %s still reports %s seconds instead of %s after %s attempts, giving up" % (
            nwkid, reported, wanted, attempts), nwkid)


TS0601_COMMANDS = {
    "liquid_max_set": ts0601_action_param_liquid_max_set,
    "liquid_mini_set": ts0601_action_param_liquid_mini_set,
    "liquid_installation_height": ts0601_action_liquid_installation_height,
    "liquid_depth_max": ts0601_action_liquid_depth_max,
    "SamplingInterval": ts0601_sampling_interval,
    "IndicatorStatus": ts0601_curtain_indicator_status,
    "CurtainState": ts0601_curtain_state_cmd,
    "CurtainLevel": ts0601_curtain_level_cmd,
    "CurtainCalibration": ts0601_curtain_calibration_cmd,
    "CurtainQuickCalibration": ts0601_curtain_quick_calibration_cmd,
    "CurtainAccurateCalibration": ts0601_curtain_accurate_calibration_cmd,
    "CurtainMotorSteering": ts0601_curtain_motor_steering_cmd,
    "TuyaPresenceSensitivity": ( None, "04"),
    "TuyaRadarSensitivity": (None, "04"),
    "TuyaRadarMaxRange": ( None, "02" ),
    "LargeMotionDetectionDistance": (None, "02"),
    "MediumMotionDetectionDistance": (None, "02"),
    "SmallDetectionDistance": (None, "02"),
    "LargeMotionDetectionSensitivity": (None, "04"),
    "MediumMotionDetectionSensitivity": (None, "04"),
    "SmallDetectionSensitivity": ( None, "04"),
    "TuyaFadingTime": ( None, "02"),
    "TuyaIlluminanceFrequency": (None, "02"),
    "TRV7WindowDetection": ts0601_window_detection_mode,
    "TRV7ChildLock": ts0601_action_child_lock_mode,
    "KeypadLockout": ts0601_action_child_lock_mode,
    "TuyaIrrigationTarget": ts0601_irrigation_valve_target,
    "TuyaIrrigationMode": ts0601_irrigation_mode,
    "TuyaAlarmMelody": ts0601_solar_siren_alarm_melody,
    "TuyaAlarmMode": ts0601_solar_siren_alarm_mode,
    "TuyaAlarmDuration": ts0601_solar_siren_alarm_duration,
    "MaxSetpointTemp": ts0601_max_setpoint_temp,
    "MinSetpointTemp": ts0601_min_setpoint_temp,
    "TuyaAntiscale": ts0601_antiscale,
    "TuyaAntifrost": ts0601_antifrost,
    "calibration": ts0601_action_calibration_legacy,
    "Calibration": ts0601_action_calibration_corrected,
    "PowerOnAfterOffOn": (None, "04"),
    "ReclosingAllowedTimes": (None, "02"),
    "ReclosingEnabled": (None, "01"),
    "RecloseRecover": (None, "02"),
    "PoweronDelay": (None, "02"),
    "switch": ts0601_action_switch,
    "dimmer": ts0601_action_dimmer,
    "SwitchType": ts0601_action_switch_type,
    "MinBrightness": ts0601_action_min_brightness,
    "MaxBrightness": ts0601_action_max_brightness,
    "VibrationSensitivity": ts0601_action_vibration_sensitivity
}


DP_ACTION_FUNCTION = {
    "switch": ts0601_action_switch,
    "setpoint": ts0601_action_setpoint,
    "calibration": ts0601_action_calibration_legacy,
    "Calibration": ts0601_action_calibration_corrected,
    "TRV6SystemMode": ts0601_action_trv6_system_mode,
    "TRV8SystemMode": ts0601_action_trv8_system_mode,
    "TRV7SystemMode": ts0601_action_trv7_system_mode,
    "TuyaAlarmSwitch": ts0601_action_siren_switch,
    "TuyaTamperSwitch": ts0601_tamper_siren_switch,
    "KeypadLockout": ts0601_action_child_lock_mode,
}

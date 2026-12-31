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
    Module: lumi.py
 
    Description: Lumi specifics handling
"""
import struct
import time
from math import atan, log10, pi, sqrt

from Modules.basicOutputs import (ZigatePermitToJoin, leaveRequest,
                                  read_attribute, write_attribute)
from Modules.domoMaj import MajDomoDevice
from Modules.domoTools import Update_Battery_Device
from Modules.readAttributes import ReadAttributeRequest_0b04_050b
from Modules.tools import (checkAndStoreAttributeValue,
                           get_deviceconf_parameter_value,
                           getListOfEpForCluster, is_ack_tobe_disabled,
                           mainPoweredDevice, voltage2batteryP)
from Modules.zigateConsts import MAX_LOAD_ZIGATE, SIZE_DATA_TYPE, ZIGATE_EP

XIAOMI_POWERMETER_EP = {
    "lumi.plug": "02",
    "lumi.ctrl_ln2": "03",
    "lumi.ctrl_ln2.aq1": "03",
    "lumi.plug.mmeu01": "15",
    "lumi.plug.maeu01": "01",
    "lumi.relay.c2acn01": "01",
    "lumi.switch.n1aeu1": "15"   # Xiaomi Aqara H1 1-gang (neutral wire) WS-EUK03
}

XIAOMI_OPPLE_CLUSTER = "fcc0"

def pollingLumiPower(self, key):
    """
    This fonction is call if enabled to perform any Manufacturer specific polling action
    The frequency is defined in the pollingLumiPower parameter (in number of seconds)
    """
    if self.busy or self.ControllerLink.loadTransmit() > MAX_LOAD_ZIGATE:
        return True

    if "Model" in self.ListOfDevices[key] and self.ListOfDevices[key]["Model"] == "lumi.plug.maeu01":
        ReadAttributeRequest_0b04_050b(self, key)
    return False


def xiaomi_leave(self, NWKID):

    if self.permitTojoin["Duration"] != 255:
        self.log.logging("Lumi", "Log", "------> switch zigate in pairing mode", NWKID)
        ZigatePermitToJoin(self, (1 * 60))

    # sending a Leave Request to device, so the device will send a leave
    self.log.logging("Lumi", "Log", "------> Sending a leave to Xiaomi battery devive: %s" % (NWKID), NWKID)
    leaveRequest(self, IEEE=self.ListOfDevices[NWKID]["IEEE"], Rejoin=True)


def setXiaomiVibrationSensitivity(self, key, sensitivity="medium"):

    VIBRATION_SENSIBILITY = {"high": 0x01, "medium": 0x0B, "low": 0x15}

    if sensitivity not in VIBRATION_SENSIBILITY:
        sensitivity = "medium"

    manuf_id = "115f"
    manuf_spec = "01"
    cluster_id = "%04x" % 0x0000
    attribute = "%04x" % 0xFF0D
    data_type = "20"  # Int8
    data = "%02x" % VIBRATION_SENSIBILITY[sensitivity]
    write_attribute(
        self,
        key,
        ZIGATE_EP,
        "01",
        cluster_id,
        manuf_id,
        manuf_spec,
        attribute,
        data_type,
        data,
        ackIsDisabled=is_ack_tobe_disabled(self, key),
    )


def enableOppleSwitch(self, nwkid):

    if nwkid not in self.ListOfDevices:
        return

    if "Model" not in self.ListOfDevices[nwkid]:
        return

    if (
        self.ListOfDevices[nwkid]["Model"]
        in ("lumi.remote.b686opcn01-bulb", "lumi.remote.b486opcn01-bulb", "lumi.remote.b286opcn01-bulb")
        and "Lumi" not in self.ListOfDevices[nwkid]
    ):
        self.ListOfDevices[nwkid]["Lumi"] = {"AqaraOppleBulbMode": True}
        return

    xiaomi_opple_mode(self, nwkid, mode=0x01)

def xiaomi_opple_mode(self, nwkid, mode=0x01):

    if nwkid not in self.ListOfDevices:
        return

    manuf_id = "115f"
    manuf_spec = "01"
    cluster_id = XIAOMI_OPPLE_CLUSTER
    Hattribute = "0009"
    data_type = "20"
    Hdata = "%02x" %mode

    self.log.logging("Lumi", "Debug", "Write xiaomi_opple_mode AQARA Wireless Switch: %s" % nwkid, nwkid)
    write_attribute( 
        self, nwkid, ZIGATE_EP, "01", cluster_id, manuf_id, manuf_spec, Hattribute, data_type, Hdata, 
        ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )
    
    
def enable_click_mode_aqara(self, nwkid, value=None):
    # 0x01: Fast
    # 0x02: Multi

    if nwkid not in self.ListOfDevices:
        return

    manuf_id = "115f"
    manuf_spec = "01"
    cluster_id = XIAOMI_OPPLE_CLUSTER
    Hattribute = "0125"
    data_type = "20"
    Hdata = "%02x" %value if value else "02"
    self.log.logging("Lumi", "Debug", "Write enable_click_mode_aqara AQARA Wireless Switch: %s" % nwkid, nwkid)
    write_attribute( 
        self, nwkid, ZIGATE_EP, "01", cluster_id, manuf_id, manuf_spec, Hattribute, data_type, Hdata, 
        ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )


def xiaomi_switch_power_outage_memory(self, nwkid, mode):
    # This recovers the on/off mode after power failure.
    # Mode: 0x00 Off
    #       0x01 On
    
    if nwkid not in self.ListOfDevices:
        return

    manuf_id = "115f"
    manuf_spec = "01"
    cluster_id = XIAOMI_OPPLE_CLUSTER
    Hattribute = "0201"
    data_type = "10"
    Hdata = "%02x" %mode

    for _ep in getListOfEpForCluster(self, nwkid, "0006"):
        self.log.logging("Lumi", "Debug", "Write xiaomi_switch_power_outage_memory AQARA Wireless Switch: %s/%s" % (nwkid, _ep), nwkid)
        write_attribute( 
            self, nwkid, ZIGATE_EP, _ep, cluster_id, manuf_id, manuf_spec, Hattribute, data_type, Hdata, 
            ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )


def xiaomi_led_disabled_night(self, nwkid, mode):
    # Mode: 0x00
    #       0x01
    if nwkid not in self.ListOfDevices:
        return

    manuf_id = "115f"
    manuf_spec = "01"
    cluster_id = XIAOMI_OPPLE_CLUSTER
    Hattribute = "0203"
    data_type = "10"
    Hdata = "%02x" %mode

    self.log.logging("Lumi", "Debug", "Write enable_scene_mode_aqara AQARA Wireless Switch: %s" % nwkid, nwkid)
    write_attribute( 
        self, nwkid, ZIGATE_EP, "01", cluster_id, manuf_id, manuf_spec, Hattribute, data_type, Hdata, 
        ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )


def xiaomi_flip_indicator_light(self, nwkid, mode):
    # Mode: 0x00 Off
    #       0x01 On
    if nwkid not in self.ListOfDevices:
        return

    manuf_id = "115f"
    manuf_spec = "01"
    cluster_id = XIAOMI_OPPLE_CLUSTER
    Hattribute = "00f0"
    data_type = "20"
    Hdata = "%02x" %mode

    self.log.logging("Lumi", "Debug", "Write enable_scene_mode_aqara AQARA Wireless Switch: %s" % nwkid, nwkid)
    write_attribute( 
        self, nwkid, ZIGATE_EP, "01", cluster_id, manuf_id, manuf_spec, Hattribute, data_type, Hdata, 
        ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )


def xiaomi_switch_operation_mode_opple_perline(self, nwkid, ep, mode):
    # Mode: 0x00 Decoupled
    #       0x01 Control_relay
    if nwkid not in self.ListOfDevices:
        return

    manuf_id = "115f"
    manuf_spec = "01"
    cluster_id = XIAOMI_OPPLE_CLUSTER
    Hattribute = "0200"
    data_type = "20"
    Hdata = "%02x" %mode
    self.log.logging("Lumi", "Debug", "Write xiaomi_switch_operation_mode_opple AQARA Wireless Switch: %s/%s mode: %s" % (nwkid, ep, mode), nwkid)
    write_attribute( self, nwkid, ZIGATE_EP, ep, cluster_id, manuf_id, manuf_spec, Hattribute, data_type, Hdata, ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )

   
def xiaomi_switch_operation_mode_opple(self, nwkid, mode):   
    for _ep in getListOfEpForCluster(self, nwkid, "0006"):
        xiaomi_switch_operation_mode_opple_perline(self, nwkid, _ep, mode)

def xiaomi_switch_operation_mode_opple_l1(self, nwkid, mode):   
    xiaomi_switch_operation_mode_opple_perline(self, nwkid, "01", mode)

def xiaomi_switch_operation_mode_opple_l2(self, nwkid, mode):   
    xiaomi_switch_operation_mode_opple_perline(self, nwkid, "02", mode)

def xiaomi_aqara_switch_mode_switch(self, nwkid, mode):
    # Mode: 0x04 Anti Flicker mode
    #       0x01 Quick mode
    if nwkid not in self.ListOfDevices:
        return

    manuf_id = "115f"
    manuf_spec = "01"
    cluster_id = XIAOMI_OPPLE_CLUSTER
    Hattribute = "0004"
    data_type = "21"
    Hdata = "%02x" %mode

    for _ep in getListOfEpForCluster(self, nwkid, "0006"):
        self.log.logging("Lumi", "Debug", "Write xiaomi_aqara_switch_mode_switch AQARA Wireless Switch: %s/%s" % (nwkid, _ep), nwkid)
        write_attribute( 
            self, nwkid, ZIGATE_EP, _ep, cluster_id, manuf_id, manuf_spec, Hattribute, data_type, Hdata, 
            ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )



def RTCZCGQ11LM_motion_opple_sensitivity(self, nwkid, param):

    if nwkid not in self.ListOfDevices:
        return

    manuf_id = "115f"
    manuf_spec = "01"
    cluster_id = XIAOMI_OPPLE_CLUSTER
    Hattribute = "010c"
    data_type = "20"
    Hdata = "%02x" %param

    self.log.logging("Lumi", "Debug", "Write Motion Sensitivity %s -> %s" % (nwkid, param), nwkid)
    write_attribute( self, nwkid, ZIGATE_EP, "01", cluster_id, manuf_id, manuf_spec, Hattribute, data_type, Hdata, ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )
    read_attribute( self, nwkid,ZIGATE_EP, "01", cluster_id, "00", manuf_spec, manuf_id, 0x01, "%04x" %int(Hattribute,16), ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )

  
def RTCZCGQ11LM_motion_opple_monitoring_mode(self, nwkid, param):

    if nwkid not in self.ListOfDevices:
        return

    manuf_id = "115f"
    manuf_spec = "01"
    cluster_id = XIAOMI_OPPLE_CLUSTER
    Hattribute = "0144"
    data_type = "20"
    Hdata = "%02x" %param

    self.log.logging("Lumi", "Debug", "Write Motion Monitoring Mode %s -> %s" % (nwkid, param), nwkid)
    write_attribute( self, nwkid, ZIGATE_EP, "01", cluster_id, manuf_id, manuf_spec, Hattribute, data_type, Hdata, ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )


def RTCZCGQ11LM_motion_opple_approach_distance(self, nwkid, param):

    if nwkid not in self.ListOfDevices:
        return

    manuf_id = "115f"
    manuf_spec = "01"
    cluster_id = XIAOMI_OPPLE_CLUSTER
    Hattribute = "0146"
    data_type = "20"
    Hdata = "%02x" %param

    self.log.logging("Lumi", "Debug", "Write Motion Approach Distance %s -> %s" % (nwkid, param), nwkid)
    write_attribute( self, nwkid, ZIGATE_EP, "01", cluster_id, manuf_id, manuf_spec, Hattribute, data_type, Hdata, ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )

def RTCGQ14LM_trigger_indicator(self, nwkid, param):
    if nwkid not in self.ListOfDevices:
        return

    manuf_id = "115f"
    manuf_spec = "01"
    cluster_id = XIAOMI_OPPLE_CLUSTER
    Hattribute = "0152"
    data_type = "20"
    Hdata = "%02x" %param

    self.log.logging("Lumi", "Debug", "Write Motion Approach Distance %s -> %s" % (nwkid, param), nwkid)
    write_attribute( self, nwkid, ZIGATE_EP, "01", cluster_id, manuf_id, manuf_spec, Hattribute, data_type, Hdata, ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )
    read_attribute( self, nwkid,ZIGATE_EP, "01", cluster_id, "00", manuf_spec, manuf_id, 0x01, "%04x" %int(Hattribute,16), ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )
    
def aqara_detection_interval(self, nwkid, param):
    if nwkid not in self.ListOfDevices:
        return

    manuf_id = "115f"
    manuf_spec = "01"
    cluster_id = XIAOMI_OPPLE_CLUSTER
    Hattribute = "0102"
    data_type = "20"
    Hdata = "%02x" %param

    self.log.logging("Lumi", "Debug", "Write Motion Approach Distance %s -> %s" % (nwkid, param), nwkid)
    write_attribute( self, nwkid, ZIGATE_EP, "01", cluster_id, manuf_id, manuf_spec, Hattribute, data_type, Hdata, ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )
    read_attribute( self, nwkid,ZIGATE_EP, "01", cluster_id, "00", manuf_spec, manuf_id, 0x01, "%04x" %int(Hattribute,16), ackIsDisabled=is_ack_tobe_disabled(self, nwkid), )
       
def lumiReadRawAPS(self, Devices, srcNWKID, srcEp, ClusterID, dstNWKID, dstEP, MsgPayload):

    if srcNWKID not in self.ListOfDevices:
        return

    self.log.logging(
        "Lumi",
        "Debug",
        "lumiReadRawAPS - Nwkid: %s Ep: %s, Cluster: %s, dstNwkid: %s, dstEp: %s, Payload: %s"
        % (srcNWKID, srcEp, ClusterID, dstNWKID, dstEP, MsgPayload),
        srcNWKID,
    )

    if "Model" not in self.ListOfDevices[srcNWKID]:
        return

    _ModelName = self.ListOfDevices[srcNWKID]["Model"]

    if _ModelName in ("lumi.remote.b686opcn01", "lumi.remote.b486opcn01", "lumi.remote.b286opcn01"):
        # Recompute Data in order to match with a similar content with 0x8085/0x8095

        fcf = MsgPayload[:2]  # uint8
        sqn = MsgPayload[2:4]  # uint8
        cmd = MsgPayload[4:6]  # uint8
        data = MsgPayload[6:]  # all the rest

        if ClusterID in ("0006", "0008", "0300"):
            Data = "00000000000000"
            Data += data
            AqaraOppleDecoding(self, Devices, srcNWKID, srcEp, ClusterID, _ModelName, Data)

        elif ClusterID == "0001":
            # 18780a2000201e
            # fcf: 18
            # sqn: 78
            # cmd: 0a
            # DataType: 20
            # Attribute: 0020
            # Value: 1e

            self.log.logging(
                "Lumi",
                "Debug",
                "lumiReadRawAPS - Nwkid: %s/%s Cluster: %s, Command: %s Payload: %s"
                % (srcNWKID, srcEp, ClusterID, cmd, data), srcNWKID,
            )


def AqaraOppleDecoding(self, Devices, nwkid, Ep, ClusterId, ModelName, payload):

    if "Model" not in self.ListOfDevices[nwkid]:
        return

    _ModelName = self.ListOfDevices[nwkid]["Model"]

    if ClusterId == "0006":  # Top row
        Command = payload[14:16]
        self.log.logging(
            "Lumi", "Debug", "AqaraOppleDecoding - Nwkid: %s, Ep: %s,  ON/OFF, Cmd: %s" % (nwkid, Ep, Command), nwkid
        )
        MajDomoDevice(self, Devices, nwkid, "01", "0006", Command)

    elif ClusterId == "0008":  # Middle row
        StepMode = payload[14:16]
        StepSize = payload[16:18]
        TransitionTime = payload[18:22]
        unknown = payload[22:26]

        OPPLE_MAPPING_4_6_BUTTONS = {
            "click_left": "00",
            "click_right": "01",
            "long_left": "02",
            "long_right": "03",
            "release": "04",
        }

        action = opal_actionFromCluster0008(StepMode) + opal_buttonFromCluster0008(StepSize)

        self.log.logging(
            "Lumi",
            "Debug",
            "AqaraOppleDecoding - Nwkid: %s, Ep: %s, LvlControl, StepMode: %s, StepSize: %s, TransitionTime: %s, unknown: %s action: %s"
            % (nwkid, Ep, StepMode, StepSize, TransitionTime, unknown, action),
            nwkid,
        )
        if action in OPPLE_MAPPING_4_6_BUTTONS:
            MajDomoDevice(self, Devices, nwkid, "02", "0006", OPPLE_MAPPING_4_6_BUTTONS[action])

    elif ClusterId == "0300":  # Botton row (need firmware)
        StepMode = payload[14:16]
        EnhancedStepSize = payload[16:20]
        TransitionTime = payload[20:24]
        ColorTempMinimumMired = payload[24:28]
        ColorTempMaximumMired = payload[28:32]
        unknown = payload[32:36]
        OPPLE_MAPPING_4_6_BUTTONS = {}

        if _ModelName == "lumi.remote.b686opcn01":  # Ok
            OPPLE_MAPPING_4_6_BUTTONS = {
                "click_left": "00",
                "click_right": "01",
                "long_left": "02",
                "long_right": "03",
                "release": "04",
            }
        elif _ModelName in ("lumi.remote.b486opcn01", "lumi.remote.b286opcn01"):  # Not seen, just assumption
            OPPLE_MAPPING_4_6_BUTTONS = {
                "click_left": "02",
                "click_right": "03",
            }
        else:
            return

        action = opal_actionFromCluster0300(StepMode, EnhancedStepSize)

        self.log.logging(
            "Lumi",
            "Debug",
            "AqaraOppleDecoding - Nwkid: %s, Ep: %s, ColorControl, StepMode: %s, EnhancedStepSize: %s, TransitionTime: %s, ColorTempMinimumMired: %s, ColorTempMaximumMired: %s action: %s"
            % (
                nwkid,
                Ep,
                StepMode,
                EnhancedStepSize,
                TransitionTime,
                ColorTempMinimumMired,
                ColorTempMaximumMired,
                action,
            ),
            nwkid,
        )

        if action in OPPLE_MAPPING_4_6_BUTTONS:
            MajDomoDevice(self, Devices, nwkid, "03", "0006", OPPLE_MAPPING_4_6_BUTTONS[action])

    return


def opal_actionFromCluster0008(StepMode):

    action = ""
    # Action
    if StepMode == "02":  # 1 Click
        action = "click_"
    elif StepMode == "01":  # Long Click
        action = "long_"
    elif StepMode == "03":  # Release
        action = "release"

    return action


def opal_buttonFromCluster0008(StepSize):

    # Button
    action = ""
    if StepSize == "00":  # Right
        action += "right"
    elif StepSize == "01":  # Left
        action += "left"

    return action


def opal_actionFromCluster0300(StepMode, EnhancedStepSize):

    action = ""
    if EnhancedStepSize == "4500":
        if StepMode == "01":
            action = "click_left"
        elif StepMode == "03":
            action = "click_right"

    elif EnhancedStepSize == "0f00":
        if StepMode == "01":
            action = "long_left"
        elif StepMode == "03":
            action = "long_right"
        elif StepMode == "00":
            action = "release"

    return action


def AqaraOppleDecoding0012(self, Devices, nwkid, Ep, ClusterId, AttributeId, Value):

    # Ep : 01 (left)
    # Value: 0x0001 - click
    #        0x0002 - Double click
    #        0x0003 - Tripple click
    #        0x0000 - Long Click
    #        0x00ff - Release

    OPPLE_MAPPING = {"0001": "01", "0002": "02", "0003": "03", "0000": "04", "00ff": "05"}
    if Value in OPPLE_MAPPING:
        MajDomoDevice(self, Devices, nwkid, Ep, "0006", OPPLE_MAPPING[Value])


def retreive4Tag(tag, chain):
    c = str.find(chain, tag) + 4
    return "" if c == 3 else chain[c : (c + 4)]


def retreive8Tag(tag, chain):
    c = str.find(chain, tag) + 4
    return "" if c == 3 else chain[c : (c + 8)]


def twos_comp(val, bits):
    """compute the 2's complement of int value val"""
    if (val & (1 << (bits - 1))) != 0:  # if sign bit is set e.g., 8bit: 128-255
        val = val - (1 << bits)  # compute negative value
    return val  # return positive value as is


def readXiaomiClusterv2(
    self, Devices, MsgSQN, MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgAttType, MsgAttSize, MsgClusterData
):

    XIAOMI_TAGS = {
        # ( Tag, Data Type)
        ("01", "21"): "BatteryLevel",  # Battery Level
        ("03", "20"): "DeviceTemp",  # Device Temp
        # ('05', '21'): 'RSSI', # RSSI db
        # ('06', '24'): 'LQI', # LQI
        ("0b", "21"): "LightLevel",  # Light Level
        ("64", "10"): "OnOff",  # OnOff lumi.ctrl_ln2 endpoint 01
        (
            "64",
            "20",
        ): "OnOff2",  # OnOff for Aqara Bulb / Current position lift for lumi.curtain /lumi.sensor_smoke/lumi.sensor_natgas
        ("64", "29"): "Temp",  # Temp
        ("65", "10"): "OnOff3",  # OnOff lumi.ctrl_ln2 endpoint 02
        ("65", "21"): "Humi",  # Humi
        ("66", "2b"): "Pressure",  # Pressure
        ("95", "39"): "Consumption",  # Consumption to be multiplied by 1000 to get Wh
        ("96", "39"): "Voltage",  # Voltage
        ("97", "39"): "Current",  # Current mA
        ("98", "39"): "Power",  # Power W
        ("9b", "10"): "ConsumerConnected",  # Consumer connected lumi.plug.mmeu01
    }

    for idx in range(len(MsgClusterData)):
        if (MsgClusterData[idx : idx + 2], MsgClusterData[idx + 2 : idx + 4]) in XIAOMI_TAGS:

            TagXiaomi = MsgClusterData[idx : idx + 2]
            dtype = MsgClusterData[idx + 2 : idx + 4]
            infos = XIAOMI_TAGS[(TagXiaomi, dtype)]

            self.log.logging( "Lumi", "Log", "Infos: %s Tag: %s Dtype: %s" % (infos, TagXiaomi, dtype), MsgSrcAddr)
            if dtype not in SIZE_DATA_TYPE:
                self.log.logging( "Lumi", "Log", "Unknown DType: %s for Tage: %s" % (dtype, TagXiaomi), MsgSrcAddr)
                continue

            nbByteToRead = 2 * SIZE_DATA_TYPE[dtype]
            svalue = MsgClusterData[idx + 4 : idx + 4 + nbByteToRead]

            self.log.logging( "Lumi", "Log", "----- svalue: %s" % (svalue), MsgSrcAddr)

            if dtype == "10":
                value = svalue

            elif dtype == "20":
                value = int(svalue)

            elif dtype == "21":
                value = struct.unpack(">H", struct.pack("H", int(svalue, 16)))[0]

            elif dtype == "24":  # 40Uint
                value = struct.unpack(">Q", struct.pack("Q", int(svalue, 16)))[0]

            elif dtype == "29":
                value = struct.unpack(">h", struct.pack("H", int(svalue, 16)))[0]

            elif dtype == "2b":
                value = struct.unpack(">i", struct.pack("I", int(svalue, 16)))[0]

            elif dtype == "39":
                value = struct.unpack(">f", struct.pack("I", int(svalue, 16)))[0]
            else:
                return

            self.log.logging("Lumi", "Log", "-----  value: %s" % (value), MsgSrcAddr)

def readLumiLock( self, Devices, MsgSQN, MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgAttType, MsgAttSize, MsgClusterData ):
    lumi_lock(self, Devices, MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgClusterData)


def lumi_lock(self, Devices, MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgClusterData):
    #  11 01 ff ffffffffff  Clé non autorisée    #     #
    #  11 07 ff ffffffffff  Anomalie (forçage de la serrure / clé mal introduit)

    #  12 01 01 ffffffffff  Clé autorisée (clé numéro 1)    #     #
    #  12 01 02 ffffffffff  Clé autorisée (clé numéro 2)    #     #
    #  12 11 01 ffffffffff  Clé est restée dans la serrure (clé numéro 1)
    #  12 11 02 ffffffffff  Clé est restée dans la serrure (clé numéro 2)

    #  13 11 01 ffffffffff  Ajout d'une clé (clé numéro 1)    #     #
    #  13 11 02 ffffffffff  Ajout d'une clé (clé numéro 2)    #     #

    #  16 01 ff ffffffffff  Suppression des clés

    LUMI_LOCK = {
        "1101": "Unauthorized",
        "1107": "Bad Insert",
        "1207": "Unlock all to neutral",
        "1601": "All Key Removed",
        "1201": "Autorized Key",
        "1211": "Key in lock",
        "1311": "New Key",
    }

    LUMI_LOCK_KEY = ("1201", "1211")

    lumilockData = MsgClusterData[:4]

    if lumilockData in LUMI_LOCK_KEY:
        lumilockData += MsgClusterData[4:6]

    self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s  LUMI LOCK %s lumilockData: %s" % (MsgSrcAddr, MsgSrcEp, MsgClusterData, lumilockData), MsgSrcAddr, )
    MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "LumiLock", lumilockData)

    checkAndStoreAttributeValue(self, MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgClusterData)
    store_lumi_attribute(self, MsgSrcAddr, "LumiLock", lumilockData)

def Lumi_lumi_motion_ac02(self, Devices, MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgClusterData):
    # Provides luminance and motion in the same message
    # When receiving message, this is because we got a motion
    
    _lux = int(MsgClusterData[4:8],16)
    _lux = 0 if _lux > 0xffdc else _lux
    self.log.logging( "Lumi", "Debug", "Lumi_lumi_motion_ac02 %s - %s/%s luminence: %s/%s" % (
        MsgClusterId, MsgSrcAddr, MsgSrcEp, MsgClusterData, _lux), MsgSrcAddr, )

    MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0400", str(_lux) )
    MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0406", "01" )
        
def readXiaomiCluster( self, Devices, MsgSQN, MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgAttType, MsgAttSize, MsgClusterData ):
    lumi_private_cluster(self, Devices, MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgClusterData)
    
def lumi_private_cluster(self, Devices, MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgClusterData):

    if "Model" not in self.ListOfDevices[MsgSrcAddr]:
        return
    model = self.ListOfDevices[MsgSrcAddr]["Model"]

    self.log.logging( "Lumi", "Debug", "   readXiaomiCluster %s/%s cluster: %s attribut: %s data: %s" %(
        MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgClusterData), MsgSrcAddr)
    
    if MsgClusterId == "fcc0" and MsgAttrID != "00f7":
        return lumi_cluster_fcc0(self, Devices, MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgClusterData)
    
    # Taging: https://github.com/dresden-elektronik/deconz-rest-plugin/issues/42#issuecomment-370152404
    # 0x0624 might be the LQI indicator and 0x0521 the RSSI dB
    
    sBatteryLvl = retreive4Tag("0121", MsgClusterData)  # 16BitUint
    sTemp2 = retreive4Tag("0328", MsgClusterData)  # Device Temperature (int8)
    sModeSwitch = retreive4Tag("0421", MsgClusterData)  # Mode Switch4: 'anti_flicker_mode', 1: 'quick_mode'
    stag04 = retreive4Tag("0424", MsgClusterData)
    sRSSI = retreive4Tag("0521", MsgClusterData)  # RSSI (16BitUint)
    sCountEvent = retreive4Tag("0541", MsgClusterData)
    sLQI = retreive4Tag("0624", MsgClusterData)  # LQI
    sLighLevel = retreive4Tag("0b21", MsgClusterData)  # 16BitUint

    sOnOff = retreive4Tag("6410", MsgClusterData)[:2]
    sOnOff2 = retreive4Tag("6420", MsgClusterData)[:2]  # OnOff for Aqara Bulb / Current position lift for lumi.curtain
    sTemp = retreive4Tag("6429", MsgClusterData)
    sOnOff3 = retreive4Tag("6510", MsgClusterData)  # On/off lumi.ctrl_ln2 EP 02 (Bool)
    sHumid = retreive4Tag("6521", MsgClusterData)  # 16BitUint
    sHumid2 = retreive4Tag("6529", MsgClusterData)
    sLevel = retreive4Tag("6520", MsgClusterData)[:2]  # Dim level for Aqara Bulb
    sPress = retreive8Tag("662b", MsgClusterData)

    sConsumption = retreive8Tag("9539", MsgClusterData)  # Cummulative Consumption
    sVoltage = retreive8Tag("9639", MsgClusterData)  # Voltage
    sCurrent = retreive8Tag("9739", MsgClusterData)  # Ampere
    sPower = retreive8Tag("9839", MsgClusterData)  # Power Watt
    sConsumerConnected = retreive4Tag("9b10", MsgClusterData)[:2]

    # "lumi.motion.ac01"
    # 0328180521010008213/ 6010a2100000c2014102001122000 652001/ 662003/ 672000/ 682000/ 692001/ 6a2001/ 6b2003
    sPresence = retreive4Tag("6520", MsgClusterData)[:2]
    sSensibility = retreive4Tag("6620", MsgClusterData)[:2]
    sMonitoringMode = retreive4Tag("6720", MsgClusterData)[:2]
    s68 = retreive4Tag("6820", MsgClusterData)[:2]
    sApproachDistance = retreive4Tag("6920", MsgClusterData)[:2]
    s6a = retreive4Tag("6a20", MsgClusterData)[:2]
    s6b = retreive4Tag("6b20", MsgClusterData)[:2]

    if self.ListOfDevices[MsgSrcAddr]["Model"] == "lumi.motion.ac02":
        # "lumi.motion.ac02"
        sIlluminence = retreive4Tag("6521", MsgClusterData)[:4]
        sDetectionInterval = retreive4Tag("6920", MsgClusterData)[:2]
        sMotionSensitivity = retreive4Tag("6a20", MsgClusterData)[:2]
        sTriggerIndicator = retreive4Tag("6b20", MsgClusterData)[:2]

        if sIlluminence != "":
            illuminance = struct.unpack("h", struct.pack(">H", int(sIlluminence, 16)))[0] 
            illuminance = 0 if illuminance > 0xffdc else illuminance
            store_lumi_attribute(self, MsgSrcAddr, "Illuminance", str( illuminance ) )
            MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0400", str( illuminance ))
            self.log.logging( "Lumi", "Debug", "ReadCluster - %s/%s Saddr: %s sIlluminence %s/%s" % (MsgClusterId, MsgAttrID, MsgSrcAddr, sIlluminence, illuminance), MsgSrcAddr, )

        if sDetectionInterval != "":
            store_lumi_attribute(self, MsgSrcAddr, "DetectionInterval", sDetectionInterval)
            self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s sDetectionInterval %s/%s" % (
                MsgClusterId, MsgAttrID, MsgSrcAddr, sDetectionInterval, int(sDetectionInterval,16)), MsgSrcAddr, )

        if sMotionSensitivity != "":
            store_lumi_attribute(self, MsgSrcAddr, "MotionSensitivity", sMotionSensitivity)
            self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s MotionSensitivity %s/%s" % (
                MsgClusterId, MsgAttrID, MsgSrcAddr, sMotionSensitivity, int(sMotionSensitivity,16)), MsgSrcAddr, )

        if sTriggerIndicator != "":
            store_lumi_attribute(self, MsgSrcAddr, "TriggerIndicator", sTriggerIndicator)
            self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s TriggerIndicator %s/%s" % (
                MsgClusterId, MsgAttrID, MsgSrcAddr, sTriggerIndicator, int(sTriggerIndicator,16)), MsgSrcAddr, )

    if self.ListOfDevices[MsgSrcAddr]["Model"] == "lumi.motion.ac01":
        if s68 != "":
            store_lumi_attribute(self, MsgSrcAddr, "s68", s68)
            self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s s68 %s/%s" % (MsgClusterId, MsgAttrID, MsgSrcAddr, s68, int(s68,16)), MsgSrcAddr, )
        if s6a != "":
            store_lumi_attribute(self, MsgSrcAddr, "s6a", s6a)
            self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s s6a %s/%s" % (MsgClusterId, MsgAttrID, MsgSrcAddr, s68, int(s68,16)), MsgSrcAddr, )
   
        if s6b != "":    
            store_lumi_attribute(self, MsgSrcAddr, "s6b", s6b)
            self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s s6b %s/%s" % (MsgClusterId, MsgAttrID, MsgSrcAddr, s68, int(s68,16)), MsgSrcAddr, )
   
        if sPresence != "":
            _PRESENCE = { 0: 'False', 1: 'True' }
            store_lumi_attribute(self, MsgSrcAddr, "Presence", sPresence)
            self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s Presence %s/%s" % (MsgClusterId, MsgAttrID, MsgSrcAddr, sPresence, MsgClusterData), MsgSrcAddr, )
            if int(sPresence,16) in _PRESENCE:
                self.log.logging( "Lumi", "Debug", "%s/%s RTCZCGQ11LM (lumi.motion.ac01) presence : %s" %(MsgSrcAddr, MsgSrcEp,_PRESENCE[ int(sPresence,16) ]), MsgSrcAddr )
                MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0406", sPresence)

        if sSensibility != "":
            store_lumi_attribute(self, MsgSrcAddr, "Sensibility", sSensibility)
            self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s sSensibility %s/%s" % (MsgClusterId, MsgAttrID, MsgSrcAddr, sSensibility, MsgClusterData), MsgSrcAddr, )

        if sMonitoringMode != "":
            _MONITORING_MODE = {0: 'Undirected', 1: 'Left_right'}
            store_lumi_attribute(self, MsgSrcAddr, "MonitoringMode", sMonitoringMode)
            self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s MonitoringMode %s/%s" % (MsgClusterId, MsgAttrID, MsgSrcAddr, sMonitoringMode, MsgClusterData), MsgSrcAddr, )
            if int(sMonitoringMode,16) in _MONITORING_MODE:
                self.log.logging( "Lumi", "Debug", "%s/%s RTCZCGQ11LM (lumi.motion.ac01) Monitoring mode : %s" %(MsgSrcAddr, MsgSrcEp,_MONITORING_MODE[ int(sMonitoringMode,16) ]), MsgSrcAddr )

        if sApproachDistance!= "": 
            _APPROCHING_DISTANCE = {0: 'Far', 1: 'Medium', 2: 'Near'}
            store_lumi_attribute(self, MsgSrcAddr, "ApprochingDistance", sApproachDistance)
            self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s ApprochingDistance %s/%s" % (MsgClusterId, MsgAttrID, MsgSrcAddr, sApproachDistance, MsgClusterData), MsgSrcAddr, )
            if int(sApproachDistance,16) in _APPROCHING_DISTANCE:
                self.log.logging( "Lumi", "Debug", "%s/%s RTCZCGQ11LM (lumi.motion.ac01) Approaching distance : %s" %(MsgSrcAddr, MsgSrcEp,_APPROCHING_DISTANCE[ int(sApproachDistance,16) ]), MsgSrcAddr )

    if self.ListOfDevices[MsgSrcAddr]["Model"] == "lumi.curtain.acn002":
        sBatteryLvl = retreive4Tag("6521", MsgClusterData)
        sHumid = ""

    if sCountEvent != "":
        value = int(sCountEvent, 16)
        store_lumi_attribute(self, MsgSrcAddr, "EventCounter", value)
        self.log.logging(
            "Lumi",
            "Debug",
            "lumi_private_cluster - %s/%s Saddr: %s Count of events sent %s/%s"
            % (MsgClusterId, MsgAttrID, MsgSrcAddr, sCountEvent, value),
            MsgSrcAddr,
        )

    if sTemp2 != "":
        self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s sTemp2 %s Temp2 %s" % (
            MsgClusterId, MsgAttrID, MsgSrcAddr, sTemp2, int(sTemp2, 16)), MsgSrcAddr,)
        store_lumi_attribute(self, MsgSrcAddr, "DeviceTemperature", round(int(sTemp2, 16) / 100, 1))

    if sConsumerConnected != "":
        self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s sConsumerConnected %s" % (
            MsgClusterId, MsgAttrID, MsgSrcAddr, sConsumerConnected), MsgSrcAddr,)
        store_lumi_attribute(self, MsgSrcAddr, "ConsumerConnected", sConsumerConnected)

    if sConsumption != "":
        # Consumption/Summation
        multiplier = get_deviceconf_parameter_value(self, self.ListOfDevices[MsgSrcAddr]["Model"], "SummationMeteringMultiplier")
        divisor = get_deviceconf_parameter_value(self, self.ListOfDevices[MsgSrcAddr]["Model"], "SummationMeteringDivisor")
        if multiplier is None:
            multiplier = 1000
        if divisor is None:
            divisor = 1

        consumption = (struct.unpack("f", struct.pack(">I", int(sConsumption, 16)))[0])
        consumption = round( (( consumption * multiplier ) / divisor ), 3)
        
        self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s sConsumption %s Consumption %s Multiplier: %s Divisor: %s" % (
            MsgClusterId, MsgAttrID, MsgSrcAddr, sConsumption, consumption, multiplier, divisor ), MsgSrcAddr, )
        store_lumi_attribute(self, MsgSrcAddr, "Consumption", consumption)
        
        EPforPower = get_xiaomi_metering_ep( self, MsgSrcAddr, MsgSrcEp, model )
        checkAndStoreAttributeValue(self, MsgSrcAddr, EPforPower, "0702", "0000", consumption)

    if sVoltage != "":
        divisor = get_deviceconf_parameter_value(self, self.ListOfDevices[MsgSrcAddr]["Model"], "RMSVoltageDivisor")
        multiplier = get_deviceconf_parameter_value(self, self.ListOfDevices[MsgSrcAddr]["Model"], "RMSVoltageMultiplier")
        if multiplier is None:
            multiplier = 1
        if divisor is None:
            divisor = 1
        voltage = struct.unpack("f", struct.pack(">I", int(sVoltage, 16)))[0]
        voltage = round( (( voltage * multiplier ) / divisor ), 3)
        
        self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s Voltage %s multiplier %s divisor %s" % (
            MsgClusterId, MsgAttrID, MsgSrcAddr, voltage, multiplier, divisor ), MsgSrcAddr )
        checkAndStoreAttributeValue(self, MsgSrcAddr, MsgSrcEp, "0001", "0000", voltage)
        store_lumi_attribute(self, MsgSrcAddr, "Voltage", voltage)
        # Update Voltage ( cluster 0001 )
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0001", voltage)

    if sCurrent != "":
        divisor = get_deviceconf_parameter_value(self, self.ListOfDevices[MsgSrcAddr]["Model"], "RMSCurrentDivisor")
        multiplier = get_deviceconf_parameter_value(self, self.ListOfDevices[MsgSrcAddr]["Model"], "RMSCurrentMultiplier")
        if multiplier is None:
            multiplier = 1
        if divisor is None:
            divisor = 1

        current = struct.unpack("f", struct.pack(">I", int(sCurrent, 16)))[0]
        current = round( (( current * multiplier ) / divisor ), 3 )

        self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s Courant %s %s multiplier %s divisor %s" % (
            MsgClusterId, MsgAttrID, MsgSrcAddr, sCurrent, current, multiplier, divisor ), MsgSrcAddr )

        store_lumi_attribute(self, MsgSrcAddr, "Current", current)
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0b04", current, Attribute_="0508" )

    if sPower != "":
        multiplier = get_deviceconf_parameter_value(self, self.ListOfDevices[MsgSrcAddr]["Model"], "PowerMeteringMultiplier")
        divisor = get_deviceconf_parameter_value(self, self.ListOfDevices[MsgSrcAddr]["Model"], "PowerMeteringDivisor")
        if multiplier is None:
            multiplier = 1
        if divisor is None:
            divisor = 1

        # Instant Power
        power = struct.unpack("f", struct.pack(">I", int(sPower, 16)))[0]
        power = round( (( power * multiplier ) / divisor ), 3)
        if power > 0x7FFFFFFFFFFFFFFF:
            self.log.logging( "Lumi", "Error", "lumi_private_cluster - %s/%s Saddr: %s sPower %s Power %s (Overflow)" % (MsgClusterId, MsgAttrID, MsgSrcAddr, sPower, power), MsgSrcAddr,
                {"Error code": "LUMI-POWER-01", "Cluster": MsgClusterId, "Attribute": MsgAttrID, "sPower": sPower, "Power": power, "Multiplier": multiplier, "Divisor": divisor}, )
            return
        self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s sPower %s Power %s multiplier %s divisor %s" % (
            MsgClusterId, MsgAttrID, MsgSrcAddr, sPower, power, multiplier, divisor ), MsgSrcAddr )

        store_lumi_attribute(self, MsgSrcAddr, "Power", power)
        
        EPforPower = get_xiaomi_metering_ep( self, MsgSrcAddr, MsgSrcEp, model )
        checkAndStoreAttributeValue(self, MsgSrcAddr, EPforPower, "0702", "0400", str(power))

        MajDomoDevice(self, Devices, MsgSrcAddr, EPforPower, "0702", str(power))

    if sLighLevel != "":
        value = struct.unpack(">H", struct.pack("H", int(sLighLevel, 16)))[0]
        if model in ("lumi.sensor_motion", "lumi.sensor_motion.aq2"):
            # Lux
            store_lumi_attribute(self, MsgSrcAddr, "Lux", value)
            MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0400", str(value))
        else:
            self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s Light Level: %s" % (MsgClusterId, MsgAttrID, MsgSrcAddr, value), MsgSrcAddr, )

    if sRSSI != "":
        # RSSI = struct.unpack('>H',struct.pack('H',int(sRSSI,16)))[0]
        RSSI = int(sRSSI[:2], 16) - 256

        self.log.logging( "Lumi", "Debug", "lumi_private_cluster - %s/%s Saddr: %s RSSI: %s/%s" % (MsgClusterId, MsgAttrID, MsgSrcAddr, sRSSI, RSSI), MsgSrcAddr, )
        store_lumi_attribute(self, MsgSrcAddr, "RSSI dB", RSSI)

    if sLQI != "":
        LQI = int(sLQI, 16)
        self.log.logging(
            "Lumi",
            "Debug",
            "lumi_private_cluster  - %s/%s Saddr: %s LQI: %s/%s" % (MsgClusterId, MsgAttrID, MsgSrcAddr, sLQI, LQI),
            MsgSrcAddr,
        )
        store_lumi_attribute(self, MsgSrcAddr, "LQI", sLQI)

    if ( sBatteryLvl != "" and self.ListOfDevices[MsgSrcAddr]["MacCapa"] != "8e" and self.ListOfDevices[MsgSrcAddr]["MacCapa"] != "84" and self.ListOfDevices[MsgSrcAddr]["PowerSource"] != "Main" ):
        voltage = "%s%s" % (str(sBatteryLvl[2:4]), str(sBatteryLvl[:2]))
        voltage = int(voltage, 16)
        ValueBattery = voltage2batteryP(voltage, 3150, 2750)
        self.log.logging(
            "Lumi",
            "Debug",
            "lumi_private_cluster - %s/%s Saddr: %s Battery: %s Voltage: %s MacCapa: %s PowerSource: %s"
            % ( MsgClusterId, MsgAttrID, MsgSrcAddr, ValueBattery, voltage, self.ListOfDevices[MsgSrcAddr]["MacCapa"], self.ListOfDevices[MsgSrcAddr]["PowerSource"], ), MsgSrcAddr, )
        self.ListOfDevices[MsgSrcAddr]["Battery"] = ValueBattery
        self.ListOfDevices[MsgSrcAddr]["BatteryUpdateTime"] = int(time.time())
        Update_Battery_Device(self, Devices, MsgSrcAddr, ValueBattery)
        checkAndStoreAttributeValue(self, MsgSrcAddr, MsgSrcEp, "0001", "0000", voltage)
        store_lumi_attribute(self, MsgSrcAddr, "BatteryVoltage", voltage)

    if sTemp != "":
        Temp = struct.unpack("h", struct.pack(">H", int(sTemp, 16)))[0]
        if Temp != -10000:
            ValueTemp = round(Temp / 100, 1)
            self.log.logging( "Lumi", "Debug", "lumi_private_cluster - 0000/ff01 Saddr: " + str(MsgSrcAddr) + " Temperature : " + str(ValueTemp), MsgSrcAddr, )
            MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0402", ValueTemp)
            checkAndStoreAttributeValue(self, MsgSrcAddr, MsgSrcEp, "0402", "0000", ValueTemp)

    if sHumid != "":
        ValueHumid = struct.unpack("H", struct.pack(">H", int(sHumid, 16)))[0]
        ValueHumid = round(ValueHumid / 100, 1)
        self.log.logging("Lumi","Debug","lumi_private_cluster - 0000/ff01 Saddr: " + str(MsgSrcAddr) + " Humidity : " + str(ValueHumid),MsgSrcAddr,)
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0405", ValueHumid)
        checkAndStoreAttributeValue(self, MsgSrcAddr, MsgSrcEp, "0405", "0000", ValueHumid)

    if sHumid2 != "":
        Humid2 = struct.unpack("h", struct.pack(">H", int(sHumid2, 16)))[0]
        ValueHumid2 = round(Humid2 / 100, 1)
        self.log.logging(
            "Lumi",
            "Debug",
            "lumi_private_cluster - 0000/ff01 Saddr: " + str(MsgSrcAddr) + " Humidity2 : " + str(ValueHumid2),
            MsgSrcAddr,
        )

    if sPress != "":
        Press = "%s%s%s%s" % (str(sPress[6:8]), str(sPress[4:6]), str(sPress[2:4]), str(sPress[:2]))
        try:
            ValuePress = round((struct.unpack("i", struct.pack("i", int(Press, 16)))[0]) / 100, 1)

        except Exception as e:
            self.log.logging("Lumi","Error","lumi_private_cluster - 0000/ff01 Saddr: %s Wrong Atmospheric Pressure: orig: %s, convert: %s Error: %s"% (MsgSrcAddr, sPress, Press, e),MsgSrcAddr,)
            return

        self.log.logging(
            "Lumi",
            "Debug",
            "lumi_private_cluster - 0000/ff01 Saddr: " + str(MsgSrcAddr) + " Atmospheric Pressure : " + str(ValuePress),
            MsgSrcAddr,
        )
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0403", ValuePress)
        checkAndStoreAttributeValue(self, MsgSrcAddr, MsgSrcEp, "0403", "0000", sPress)

    if sOnOff != "" and self.ListOfDevices[MsgSrcAddr]["Model"] not in ( "lumi.sensor_wleak.aq1", "lumi.sensor_motion.aq2", ):
            self.log.logging( "Lumi", "Debug", "lumi_private_cluster - 0000/ff01 Saddr: %s sOnOff: %s" % (MsgSrcAddr, sOnOff), MsgSrcAddr )
            MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0006", sOnOff)
            checkAndStoreAttributeValue(self, MsgSrcAddr, MsgSrcEp, "0006", "0000", sOnOff)

    # mainPoweredDevice(), not MacCapa == "8e": a MainPoweredDevice model that announced
    # itself as an end device (lumi.light.aqcn02) is kept at MacCapa 84.
    if sOnOff2 != "" and mainPoweredDevice(self, MsgSrcAddr) and self.ListOfDevices[MsgSrcAddr]["Model"] not in ("lumi.sensor_wleak.aq1",):
        self.log.logging( "Lumi", "Debug", "lumi_private_cluster - 0000/ff01 Saddr: %s sOnOff2: %s" % (MsgSrcAddr, sOnOff2), MsgSrcAddr )
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0006", sOnOff2)
        checkAndStoreAttributeValue(self, MsgSrcAddr, MsgSrcEp, "0006", "0000", sOnOff)

    if sLevel != "":
        self.log.logging( "Lumi", "Debug", "lumi_private_cluster - 0000/ff01 Saddr: %s sLevel: %s" % (MsgSrcAddr, sLevel), MsgSrcAddr )
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0008", sLevel)
        checkAndStoreAttributeValue(self, MsgSrcAddr, MsgSrcEp, "0008", "0000", sLevel)


def lumi_cluster_fcc0(self, Devices, MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgClusterData):

    if MsgAttrID == "0112":   # Motion
        store_lumi_attribute(self, MsgSrcAddr, "Presence", MsgClusterData)
        self.log.logging( "Lumi", "Debug", "lumi_private_cluster %s - %s/%s Presence: %s" % (MsgClusterId, MsgSrcAddr, MsgSrcEp, MsgClusterData), MsgSrcAddr, )
        if "Model" in self.ListOfDevices[ MsgSrcAddr ] and self.ListOfDevices[ MsgSrcAddr ]["Model"] == 'lumi.motion.ac02':
            Lumi_lumi_motion_ac02(self, Devices, MsgSrcAddr, MsgSrcEp, MsgClusterId, MsgAttrID, MsgClusterData)
        else: 
            MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0406", MsgClusterData)

    elif MsgAttrID == "0142":   # Presence
        store_lumi_attribute(self, MsgSrcAddr, "Presence", MsgClusterData)
        self.log.logging( "Lumi", "Debug", "lumi_private_cluster %s - %s/%s Presence: %s" % (MsgClusterId, MsgSrcAddr, MsgSrcEp, MsgClusterData), MsgSrcAddr, )
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "0406", MsgClusterData)

    elif MsgAttrID == "0143":   # Presence Event
        # enter, leave, left_enter, right_leave, right_enter, left_leave, approach, away.
        store_lumi_attribute(self, MsgSrcAddr, "Presence_event", MsgClusterData)
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgSrcEp, "000c", int(MsgClusterData,16))
        
    elif MsgAttrID == "0144":   # Monitoring mode
        store_lumi_attribute(self, MsgSrcAddr, "Monitoring_mode", MsgClusterData)
        self.log.logging( "Lumi", "Debug", "lumi_private_cluster %s - %s/%s Monitoring Mode: %s" % (MsgClusterId, MsgSrcAddr, MsgSrcEp, MsgClusterData), MsgSrcAddr, )

    elif MsgAttrID == "0146":   # Approching distance
        store_lumi_attribute(self, MsgSrcAddr, "Approching_distance", MsgClusterData)
        self.log.logging( "Lumi", "Debug", "lumi_private_cluster %s - %s/%s Approching distance: %s" % (MsgClusterId, MsgSrcAddr, MsgSrcEp, MsgClusterData), MsgSrcAddr, )

    elif MsgAttrID == "0151":  # Event in a region
        # Region Manned (labelled "People exists" on the choose trigger condition selection);
        # Region Unmanned (also labelled "People exists" on the selection);
        # Region In;
        # Region Leave.
        # 01 In, 02 Leave, 04: Manned, 08 Unmanned
        store_lumi_attribute(self, MsgSrcAddr, "Event_in_region" , MsgClusterData)
    else:
        self.log.logging( "Lumi", "Debug", "lumi_private_cluster %s - %s/%s Unknown attribute: %s value %s" % (MsgClusterId, MsgSrcAddr, MsgSrcEp, MsgAttrID, MsgClusterData), MsgSrcAddr, )
        store_lumi_attribute(self, MsgSrcAddr, MsgAttrID , MsgClusterData)


def get_xiaomi_metering_ep( self, nwkid, ep, model ):
    xiaomi_meter_ep = get_deviceconf_parameter_value(self, self.ListOfDevices[nwkid]["Model"], "XIAOMI_METER_EP")
    if xiaomi_meter_ep:
        return xiaomi_meter_ep
    return XIAOMI_POWERMETER_EP[model] if model in XIAOMI_POWERMETER_EP else ep


def cube_decode(self, value, MsgSrcAddr):
    "https://github.com/sasu-drooz/Domoticz-Zigate/wiki/Aqara-Cube-decoding"
    value = int(value, 16)
    if value == "" or value is None:
        return value

    if value == 0x0000:
        self.log.logging("Lumi", "Debug", "cube action: " + "Shake", MsgSrcAddr)
        value = "10"
    elif value == 0x0002:
        self.log.logging("Lumi", "Debug", "cube action: " + "Wakeup", MsgSrcAddr)
        value = "20"
    elif value == 0x0003:
        self.log.logging("Lumi", "Debug", "cube action: " + "Drop", MsgSrcAddr)
        value = "30"
    elif value & 0x0040 != 0:
        face = value ^ 0x0040
        face1 = face >> 3
        face2 = face ^ (face1 << 3)
        self.log.logging("Lumi", "Debug", "cube action: " + "Flip90_{}{}".format(face1, face2), MsgSrcAddr)
        value = "40"
    elif value & 0x0080 != 0:
        face = value ^ 0x0080
        self.log.logging("Lumi", "Debug", "cube action: " + "Flip180_{}".format(face), MsgSrcAddr)
        value = "50"
    elif value & 0x0100 != 0:
        face = value ^ 0x0100
        self.log.logging("Lumi", "Debug", "cube action: " + "Push/Move_{}".format(face), MsgSrcAddr)
        value = "60"
    elif value & 0x0200 != 0:  # double_tap
        face = value ^ 0x0200
        self.log.logging("Lumi", "Debug", "cube action: " + "Double_tap_{}".format(face), MsgSrcAddr)
        value = "70"
    else:
        self.log.logging("Lumi", "Debug", "cube action: Not expected value %s" % value, MsgSrcAddr)
    return value


def decode_vibr(value):  # Decoding XIAOMI Vibration sensor
    if value == "" or value is None:
        return value
    if value == "0001":
        return "20"  # Take/Vibrate/Shake
    if value == "0002":
        return "10"  # Tilt / we will most-likely receive 0x0503/0x0054 after
    if value == "0003":
        return "30"  # Drop
    return "00"


def decode_vibrAngle(rawData):

    value = int(rawData, 16)
    x = value & 0xFFFF
    y = (value >> 16) & 0xFFFF
    z = (value >> 32) & 0xFFF

    x2 = x * x
    y2 = y * y
    z2 = z * z

    angleX = angleY = angleZ = 0
    if z2 + y2 != 0:
        angleX = round(atan(x / sqrt(z2 + y2)) * 180 / pi)
    if x2 + z2 != 0:
        angleY = round(atan(y / sqrt(x2 + z2)) * 180 / pi)
    if x2 + y2 != 0:
        angleZ = round(atan(z / sqrt(x2 + y2)) * 180 / pi)
    return (angleX, angleY, angleZ)


def store_lumi_attribute(self, NwkId, Attribute, Value):
    self.ListOfDevices[NwkId].setdefault("LUMI", {})[Attribute] = Value

LUMI_DEVICE_PARAMETERS = {
    "vibrationAqarasensitivity": setXiaomiVibrationSensitivity,
    "AqaraOpple_switch_power_outage_memory": xiaomi_switch_power_outage_memory,
    "AqaraOpple_led_disabled_night": xiaomi_led_disabled_night,
    "AqaraOpple_flip_indicator_light": xiaomi_flip_indicator_light,
    "AqaraOpple_switch_operation_mode_opple": xiaomi_switch_operation_mode_opple,
    "AqaraOpple_switch_operation_mode_opple_l1": xiaomi_switch_operation_mode_opple_l1,
    "AqaraOpple_switch_operation_mode_opple_l2": xiaomi_switch_operation_mode_opple_l2,
    "AqaraOpple_aqara_switch_mode_switch": xiaomi_aqara_switch_mode_switch,
    "AqaraOppleMode": xiaomi_opple_mode,
    "AqaraDetectionInterval": aqara_detection_interval,
    "AqaraMultiClick": enable_click_mode_aqara,
    "RTCZCGQ11LMMotionSensibility": RTCZCGQ11LM_motion_opple_sensitivity,
    "RTCZCGQ11LMApproachDistance": RTCZCGQ11LM_motion_opple_approach_distance,
    "RTCZCGQ11LMMonitoringMode": RTCZCGQ11LM_motion_opple_monitoring_mode,
    "RTCGQ14LMTriggerIndicator": RTCGQ14LM_trigger_indicator,
}
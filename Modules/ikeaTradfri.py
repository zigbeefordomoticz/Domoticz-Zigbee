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
    Module: ikeaTradfri.py

    Description: 

"""

from Modules.basicOutputs import write_attribute
from Modules.domoMaj import MajDomoDevice
from Modules.domoTools import lastSeenUpdate
from Modules.tools import (extract_info_from_8085, get_cluster_attribute_value,
                           updSQN)
from Modules.zigateConsts import ZIGATE_EP


def ikeaReadRawAPS(self, Devices, srcNWKID, srcEp, ClusterID, dstNWKID, dstEP, MsgPayload):
    """Function called when raw APS indication are received for a schneider device - it then decide how to handle it
    Arguments:
        Devices {[type]} -- list of devices
        srcNWKID {[type]} -- id of the device that generated the request
        srcEp {[type]} -- Endpoint of the device that generated the request
        ClusterID {[type]} -- cluster Id of the device that generated the request
        dstNWKID {[type]} -- Id of the device that should receive the request
        dstEP {[type]} -- Endpoint of the device that should receive the request
        MsgPayload {[type]} -- [description]
    """
    self.log.logging("Ikea", "Debug", f"Ikea Read Raw APS nwkid: {srcNWKID} ep: {srcEp} , clusterId: {ClusterID}, dstnwkid: {dstNWKID}, dstep: {dstEP}, payload: {MsgPayload}", srcNWKID)
    

def ikea_openclose_remote(self, Devices, NwkId, Ep, command, Data, Sqn):


    if self.ListOfDevices[NwkId]["Status"] != "inDB":
        return

    updSQN(self, NwkId, Sqn)
    lastSeenUpdate(self, Devices, NwkId=NwkId)

    if command == "00":  # Close/Down
        MajDomoDevice(self, Devices, NwkId, Ep, "0006", "00")
    elif command == "01":  # Open/Up
        MajDomoDevice(self, Devices, NwkId, Ep, "0006", "01")
    elif command == "02":  # Stop
        MajDomoDevice(self, Devices, NwkId, Ep, "0006", "02")


def ikea_remote_control_8085(self, Devices, MsgSrcAddr, MsgEP, MsgClusterId, MsgCmd, unknown_):
    """
    Decode and process events from the IKEA Remote Control (model 8085).

    The function maps Zigbee cluster/command values to high-level actions
    such as 'hold_down', 'click_up', etc. It updates the internal
    `ListOfDevices` structure and informs Domoticz of the action through
    `MajDomoDevice`.

    Parameters
    ----------
    Devices : dict
        Domoticz device list passed by the plugin framework.
    MsgSrcAddr : str
        Zigbee source address of the device.
    MsgEP : str
        Endpoint identifier.
    MsgClusterId : str
        Cluster ID (e.g., "0008").
    MsgCmd : str
        Command ID sent by the device.
    unknown_ : Any
        Additional data from the Zigbee frame (logged if unhandled).

    Behavior
    --------
    - For cluster "0008", maps MsgCmd to a semantic action.
    - Handles special case: when MsgCmd == "07" (release_up)
      following a previous "hold_down".
    - Stores the last selector in: ListOfDevices[src]["Ep"][ep][cluster]["0000"].
    - Sends the action to Domoticz via MajDomoDevice.
    - Logs detailed debug information.
    """

    self.log.logging(
        "Ikea", "Debug",
        f"ikea_remote_control_8085 - {MsgSrcAddr} {MsgEP} {MsgClusterId} {MsgCmd} {unknown_}",
        MsgSrcAddr
    )

    TYPE_ACTIONS = {
        "01": "hold_down",
        "02": "click_down",
        "03": "release_down",
        "05": "hold_up",
        "06": "click_up",
        "07": "release_up",
    }

    # --- Access or initialize nested structure safely ---
    dev = self.ListOfDevices.setdefault(MsgSrcAddr, {})
    ep = dev.setdefault("Ep", {}).setdefault(MsgEP, {})
    cluster = ep.setdefault(MsgClusterId, {})        # Current cluster
    cluster_0005 = ep.setdefault("0005", {})

    # --- Main decoding for cluster 0008 ---
    if MsgClusterId == "0008" and MsgCmd in TYPE_ACTIONS:

        prev_selector = cluster.get("0000")

        # Special case: release_up after hold_down
        if MsgCmd == "07" and prev_selector == "hold_down":
            selector = "release_down"
            cluster_0005["0000"] = ""  # Reset
        else:
            selector = TYPE_ACTIONS[MsgCmd]

        self.log.logging("Ikea", "Debug", f"Decode8085 - Selector: {selector}", MsgSrcAddr)

        MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, "rmt1", selector)

        # Store last selected action
        cluster["0000"] = selector
        return

    # --- Unknown or unhandled case ---
    self.log.logging(
        "Ikea", "Log",
        f"ikea_remote_control_8085 - Addr: {MsgSrcAddr}, Ep: {MsgEP}, Cluster: {MsgClusterId}, Cmd: {MsgCmd}, Unknown: {unknown_}", MsgSrcAddr
    )

    cluster["0000"] = f"Cmd: {MsgCmd}, {unknown_}"


def ikea_remote_control_80A7( self, Devices, MsgSrcAddr, MsgEP, MsgClusterId, MsgCmd, MsgDirection, unkown_ ):
    
    # Ikea Remote 5 buttons round.
    #  ( cmd, directioni, cluster )
    #  ( 0x07, 0x00, 0005 )  Click right button
    #  ( 0x07, 0x01, 0005 )  Click left button
    
    self.log.logging("Ikea", "Debug", "ikea_remote_control_80A7 - %s %s %s %s %s %s" % (
        MsgSrcAddr, MsgEP, MsgClusterId, MsgCmd, MsgDirection, unkown_), MsgSrcAddr)
    
    TYPE_DIRECTIONS = {"00": "right", "01": "left", "02": "middle"}
    TYPE_ACTIONS = {"07": "click", "08": "hold", "09": "release"}
    
    if "Model" not in self.ListOfDevices[MsgSrcAddr]:
        return

    if MsgClusterId == "0005" and MsgDirection not in TYPE_DIRECTIONS:
        # Might be in the case of Release Left or Right
        self.log.logging( "Ikea", "Log", "Decode80A7 - Addr: %s, Ep: %s, Cluster: %s, Cmd: %s, Direction: %s, Unknown_ %s" % (
            MsgSrcAddr, MsgEP, MsgClusterId, MsgCmd, MsgDirection, unkown_), MsgSrcAddr, )
        self.ListOfDevices[MsgSrcAddr]["Ep"][MsgEP][MsgClusterId]["0000"] = "Cmd: %s, Direction: %s, %s" % ( MsgCmd, MsgDirection, unkown_, )

    elif MsgClusterId == "0005" and MsgCmd in TYPE_ACTIONS:
        selector = TYPE_DIRECTIONS[MsgDirection] + "_" + TYPE_ACTIONS[MsgCmd]
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, "rmt1", selector)
        self.ListOfDevices[MsgSrcAddr]["Ep"][MsgEP][MsgClusterId]["0000"] = selector
        self.log.logging("Ikea", "Debug", "Decode80A7 - selector: %s" % selector, MsgSrcAddr)

        if self.groupmgt and TYPE_DIRECTIONS[MsgDirection] in ( "right", "left", ):
            self.groupmgt.manageIkeaTradfriRemoteLeftRight(MsgSrcAddr, TYPE_DIRECTIONS[MsgDirection])


def ikea_remoteN2_control_80A7(self, Devices, MsgSrcAddr, MsgEP, MsgClusterId, MsgCmd, MsgDirection, unknown_):
    """
    Decode and process events from the IKEA Remote N2 (model 80A7).

    This handler interprets cluster "0005" commands from the N2 remote and
    converts them into semantic actions such as 'right_click', 'left_hold',
    'right_release', etc.
    The last selector is saved in `ListOfDevices[src]["Ep"][ep][cluster]["0000"]`
    and the action is forwarded to Domoticz via `MajDomoDevice`.

    Parameters
    ----------
    Devices : dict
        Domoticz devices structure.
    MsgSrcAddr : str
        Zigbee source address.
    MsgEP : str
        Endpoint.
    MsgClusterId : str
        Cluster ID (should be "0005" for this handler).
    MsgCmd : str
        Zigbee command ID.
    MsgDirection : str
        Direction field ("00" or "01").
    unknown_ : Any
        Extra frame data for logging in unhandled cases.

    Behavior
    --------
    - Only cluster "0005" is processed; others are ignored.
    - Handles mapping of (MsgCmd, MsgDirection) to left/right click/hold.
    - Handles long press initiation (Cmd "09").
    - Handles release logic based on previously stored selector.
    - Integrates with group management if enabled.
    """

    self.log.logging(
        "Ikea", "Debug",
        f"ikea_remoteN2_control_80A7 - {MsgSrcAddr} {MsgEP} {MsgClusterId} "
        f"{MsgCmd} {MsgDirection} {unknown_}",
        MsgSrcAddr
    )

    # Only process cluster 0005 for this remote
    if MsgClusterId != "0005":
        return

    # --- Ensure dictionary structure exists ---
    dev = self.ListOfDevices.setdefault(MsgSrcAddr, {})
    ep = dev.setdefault("Ep", {}).setdefault(MsgEP, {})
    cluster = ep.setdefault(MsgClusterId, {})

    # Mapping from (Cmd, Direction) → Action
    N2_ACTIONS = {
        ("07", "00"): "right_click",
        ("08", "00"): "right_hold",
        ("07", "01"): "left_click",
        ("08", "01"): "left_hold",
    }

    prev_selector = cluster.get("0000")

    # --- Special handling for Cmd == 09 ---
    if MsgCmd == "09":
        # Long click starting → block 8095 actions
        if MsgDirection == "00":
            cluster["0000"] = "long"
            return

        # Release from hold state
        if prev_selector == "left_hold":
            selector = "left_release"
            cluster["0000"] = ""
        elif prev_selector == "right_hold":
            selector = "right_release"
            cluster["0000"] = ""
        else:
            # Unexpected release without a known hold state
            return

    # --- Normal click/hold actions ---
    elif (MsgCmd, MsgDirection) in N2_ACTIONS:
        selector = N2_ACTIONS[(MsgCmd, MsgDirection)]

    # --- Unknown/unhandled command ---
    else:
        self.log.logging(
            "Ikea", "Error",
            f"ikea_remoteN2_control_80A7 - {MsgSrcAddr}/{MsgEP} Unknown: "
            f"{MsgCmd} {MsgDirection} {unknown_}",
            MsgSrcAddr
        )
        return

    # --- Notify Domoticz ---
    MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, "rmt1", selector)
    cluster["0000"] = selector

    self.log.logging("Ikea", "Debug",
        f"ikea_remoteN2_control_80A7 - selector: {selector}", MsgSrcAddr)

    # --- Group management (optional) ---
    if self.groupmgt:
        if "right" in selector:
            self.groupmgt.manageIkeaTradfriRemoteLeftRight(MsgSrcAddr, "right")
        elif "left" in selector:
            self.groupmgt.manageIkeaTradfriRemoteLeftRight(MsgSrcAddr, "left")


def ikea_remote_control_8095(self, Devices, MsgSrcAddr, MsgEP, MsgClusterId, MsgCmd, unknown_):
    """
    Handle IKEA Remote Control 8095 Zigbee commands.

    This function decodes and processes commands coming from the IKEA remote control
    (model 8095), updating Domoticz device states accordingly. It includes robust
    error checking to prevent crashes due to missing or malformed device data.

    Args:
        Devices (dict): Domoticz devices dictionary.
        MsgSrcAddr (str): Source network address of the device.
        MsgEP (str): Endpoint identifier.
        MsgClusterId (str): Zigbee cluster ID (e.g. "0006" for On/Off).
        MsgCmd (str): Command ID within the cluster.
        unknown_ (str): Additional command payload or diagnostic info.
    """

    # --- Sanity checks --------------------------------------------------------
    if not MsgSrcAddr or MsgSrcAddr not in self.ListOfDevices:
        self.log.logging("Ikea", "Error", f"Invalid or unknown source address: {MsgSrcAddr}", MsgSrcAddr)
        return

    device = self.ListOfDevices.get(MsgSrcAddr, {})
    ep_data = device.get("Ep", {}).get(MsgEP)

    if ep_data is None:
        self.log.logging("Ikea", "Error", f"Missing endpoint {MsgEP} for device {MsgSrcAddr}", MsgSrcAddr)
        return

    if ep_data.get("0005", {}).get("0000") == "long":
        return

    self.log.logging("Ikea", "Debug", f"ikea_remote_control_8095 - Command: {MsgCmd}", MsgSrcAddr)

    handled = False
    if MsgClusterId == "0006":
        if MsgCmd == "02":
            MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, "rmt1", "toggle")
            handled = True
        elif MsgCmd == "00":
            MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, "rmt1", "click_down")
            handled = True
        elif MsgCmd == "01":
            MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, "rmt1", "click_up")
            handled = True

    if not handled:
        self.log.logging(
            "Ikea", "Log",
            f"Decode8095 - Addr: {MsgSrcAddr}, Ep: {MsgEP}, Cluster: {MsgClusterId}, "
            f"Cmd: {MsgCmd}, Unknown: {unknown_}", MsgSrcAddr
        )

        ep_data.setdefault(MsgClusterId, {})["0000"] = f"Cmd: {MsgCmd}, {unknown_}"


def ikea_remote_switch_8085(self, Devices, MsgSrcAddr, MsgEP, MsgClusterId, MsgCmd, unknown_):
    """
    Handle IKEA Remote Switch 8085 Zigbee commands.

    This function decodes commands from the IKEA 8085 remote switch and updates
    the corresponding Domoticz device state. It includes robust validation and
    error handling to avoid crashes from missing or malformed device data.

    Args:
        Devices (dict): Domoticz devices dictionary.
        MsgSrcAddr (str): Source network address of the device.
        MsgEP (str): Endpoint identifier.
        MsgClusterId (str): Zigbee cluster ID (e.g., "0008" for Level Control).
        MsgCmd (str): Command ID within the cluster.
        unknown_ (str): Additional payload or diagnostic info.
    """

    # --- Validate presence of device and endpoint ----------------------------
    if not MsgSrcAddr or MsgSrcAddr not in self.ListOfDevices:
        self.log.logging("Ikea", "Error", f"Unknown source address: {MsgSrcAddr}", MsgSrcAddr)
        return

    device = self.ListOfDevices.get(MsgSrcAddr, {})
    ep_data = device.get("Ep", {}).get(MsgEP)
    if ep_data is None:
        self.log.logging("Ikea", "Error", f"Missing endpoint {MsgEP} for device {MsgSrcAddr}", MsgSrcAddr)
        return

    self.log.logging("Ikea", "Debug", f"ikea_remote_switch_8085 - Cluster: {MsgClusterId}, Cmd: {MsgCmd}", MsgSrcAddr)

    if MsgClusterId == "0008":  # Level Control Cluster
        if MsgCmd == "05":      # Push Up
            MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, "0006", "02")
        elif MsgCmd == "01":    # Push Down
            MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, "0006", "03")
        elif MsgCmd == "07":    # Release Up/Down
            MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, "0006", "04")
        else:
            self.log.logging("Ikea", "Log",
                             f"Unhandled command in Cluster 0008: {MsgCmd} (Addr: {MsgSrcAddr}, Ep: {MsgEP})", MsgSrcAddr)
    else:
        self.log.logging("Ikea", "Log",
                         f"Unhandled cluster: {MsgClusterId} (Cmd: {MsgCmd}, Addr: {MsgSrcAddr}, Ep: {MsgEP})", MsgSrcAddr)

    ep_data.setdefault(MsgClusterId, {})["0000"] = MsgCmd


def ikea_remote_switch_8095(self, Devices, MsgSrcAddr, MsgEP, MsgClusterId, MsgCmd, unknown_):
    """
    Handle IKEA Remote Switch 8095 Zigbee commands.

    This function forwards the received command to Domoticz and updates the
    internal device state safely. It includes validation to avoid crashes
    due to missing device or endpoint structures.

    Args:
        Devices (dict): Domoticz devices dictionary.
        MsgSrcAddr (str): Source network address of the device.
        MsgEP (str): Endpoint identifier.
        MsgClusterId (str): Zigbee cluster ID.
        MsgCmd (str): Command ID within the cluster.
        unknown_ (str): Additional payload or diagnostic info.
    """

    # --- Validate existence of device and endpoint ---------------------------
    device = self.ListOfDevices.get(MsgSrcAddr)
    if not device:
        self.log.logging("Ikea", "Error", f"Unknown source address: {MsgSrcAddr}", MsgSrcAddr)
        return

    ep_data = device.get("Ep", {}).get(MsgEP)
    if ep_data is None:
        self.log.logging("Ikea", "Error", f"Missing endpoint {MsgEP} for device {MsgSrcAddr}", MsgSrcAddr)
        return

    MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, "0006", MsgCmd)
    self.log.logging("Ikea", "Debug", f"ikea_remote_switch_8095 - Sent command {MsgCmd} from {MsgSrcAddr}/{MsgEP}", MsgSrcAddr)

    ep_data.setdefault(MsgClusterId, {})["0000"] = f"Cmd: {MsgCmd}, {unknown_}"


def ikea_wireless_dimer_8085( self, Devices, MsgSrcAddr,MsgEP, MsgClusterId, MsgCmd, unknown_, MsgData ):

    TYPE_ACTIONS = {
        None: "",
        "01": "moveleft",
        "02": "click",
        "03": "stop",
        "04": "OnOff",
        "05": "moveright",
        "06": "Step 06",
        "07": "stop",
    }
    DIRECTION = {None: "", "00": "left", "ff": "right"}

    step_mod, up_down, step_size, transition = extract_info_from_8085(MsgData)

    selector = None

    if step_mod == "01":
        # Move left
        self.log.logging(
            "Ikea",
            "Debug",
            "Decode8085 - =====> turning left step_size: %s transition: %s" % (step_size, transition),
            MsgSrcAddr,
        )
        self.ListOfDevices[MsgSrcAddr]["Ep"][MsgEP][MsgClusterId]["0000"] = "moveup"
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, MsgClusterId, "moveup")

    elif step_mod == "04" and up_down == "00" and step_size == "00" and transition == "01":
        # Off
        self.log.logging(
            "Ikea",
            "Debug",
            "Decode8085 - =====> turning left step_size: %s transition: %s" % (step_size, transition),
            MsgSrcAddr,
        )
        self.ListOfDevices[MsgSrcAddr]["Ep"][MsgEP][MsgClusterId]["0000"] = "off"
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, MsgClusterId, "off")

    elif step_mod == "04" and up_down == "ff" and step_size == "00" and transition == "01":
        # On
        self.log.logging(
            "Ikea",
            "Debug",
            "Decode8085 - =====> turning right step_size: %s transition: %s" % (step_size, transition),
            MsgSrcAddr,
        )
        self.ListOfDevices[MsgSrcAddr]["Ep"][MsgEP][MsgClusterId]["0000"] = "on"
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, MsgClusterId, "on")

    elif step_mod == "05":
        # Move Right
        self.log.logging(
            "Ikea",
            "Debug",
            "Decode8085 - =====> turning Right step_size: %s transition: %s" % (step_size, transition),
            MsgSrcAddr,
        )
        self.ListOfDevices[MsgSrcAddr]["Ep"][MsgEP][MsgClusterId]["0000"] = "movedown"
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, MsgClusterId, "movedown")

    elif step_mod == "07":
        # Stop Moving
        self.log.logging(
            "Ikea",
            "Debug",
            "Decode8085 - =====> Stop moving step_size: %s transition: %s" % (step_size, transition),
            MsgSrcAddr,
        )
    else:
        self.log.logging(
            "Ikea",
            "Log",
            "Decode8085 - =====> Unknown step_mod: %s up_down: %s step_size: %s transition: %s" % (step_mod, up_down, step_size, transition),
            MsgSrcAddr,
        )


def ikea_motion_sensor_8095(self, Devices, MsgSrcAddr,MsgEP, MsgClusterId, MsgCmd, unknown_ ):
    if MsgClusterId == "0006" and MsgCmd == "42":  # Motion Sensor On
        MajDomoDevice(self, Devices, MsgSrcAddr, MsgEP, "0406", "01")
    else:
        self.log.logging(
            "Ikea",
            "Log",
            "Decode8095 - Addr: %s, Ep: %s, Cluster: %s, Cmd: %s, Unknown: %s " % ( MsgSrcAddr, MsgEP, MsgClusterId, MsgCmd, unknown_), MsgSrcAddr,
        )
    self.ListOfDevices[MsgSrcAddr]["Ep"][MsgEP][MsgClusterId]["0000"] = "Cmd: %s, %s" % (MsgCmd, unknown_)


def ikea_air_purifier_mode( self, NwkId, Ep, mode ):
    # Cluster 0xfc7d
    # Attribute 0x0006
    self.log.logging( "Ikea", "Log", "ikea_air_purifier_mode %s/%s mode: %s" % (
        NwkId, Ep, mode), NwkId, )

    if mode not in ( 0, 1, 10, 20, 30, 40, 50 ):
        return
    write_attribute( self, NwkId, ZIGATE_EP, Ep, 'fc7d', '117c', '01', '0006', '20', '%02x' %mode, ackIsDisabled=False )


def ikea_air_purifier_cluster(self, Devices, NwkId, Ep, ClusterId, AttributeId, Data):
    
    self.log.logging( "Ikea", "Log", "ikea_air_purifier_cluster %s/%s %s %s %s" % ( NwkId, Ep, ClusterId, AttributeId, Data), NwkId, )

    if ClusterId != "fc7d":
        return
    
    if AttributeId == "0001":
        # Replace Filter
        self.log.logging( "Ikea", "Log", " -- Replace Filter: %s" % ( Data), NwkId, )
        # Let send Alarm with 100% usage
        if int(Data,16) == 0x01:
            MajDomoDevice(self, Devices, NwkId, Ep, "0009", 100)
        
    elif AttributeId == "0002":
        # Filter Life time
        self.log.logging( "Ikea", "Log", " -- Filter Life time: %s" % ( Data), NwkId, )
        
    elif AttributeId == "0003":
        # Led Indication
        self.log.logging( "Ikea", "Log", " --  Led Indication: %s" % ( Data), NwkId, )
        
    elif AttributeId == "0004":
        # PM25
        value = int( Data, 16)
        if value != 0xffff:
            self.log.logging( "Ikea", "Log", " --  PM25: %s --> %s" % ( Data, value), NwkId, )
            MajDomoDevice(self, Devices, NwkId, Ep, "042a", value)
        
    elif AttributeId == "0005":
        # Locked
        self.log.logging( "Ikea", "Log", " --  Locked: %s" % ( Data), NwkId, )
        
    elif AttributeId == "0006":
        self.log.logging( "Ikea", "Log", " --  Mode: %s" % ( Data), NwkId, )
        mode = int( Data, 16 )
        if mode == 0:
            # Switch Off
            MajDomoDevice(self, Devices, NwkId, Ep, "0202", 0, Attribute_="0006", )
            MajDomoDevice(self, Devices, NwkId, Ep, "0202", 0, Attribute_="0007", )
        elif mode == 1:
            MajDomoDevice(self, Devices, NwkId, Ep, "0202", 1, Attribute_="0006", )
        elif 10 <= mode <= 50:
            level = int((( mode // 10 ) ) + 1)
            MajDomoDevice(self, Devices, NwkId, Ep, "0202", level, Attribute_="0006", )

    elif AttributeId == "0007":
        # Fan Speed should vary from 1 to 50
        fan_speed = convert_fan_speed_into_level( int(Data,16)  )
        
        self.log.logging( "Ikea", "Log", " --  Fan Speed: %s => %s" % ( Data, fan_speed), NwkId, )
        MajDomoDevice(self, Devices, NwkId, Ep, "0202", fan_speed, Attribute_="0007", ) 

    elif AttributeId == "0008":
        # Filter runtime
        runtime = int(Data,16)
        lifetime = get_cluster_attribute_value( self, NwkId, Ep, ClusterId, "0002")
        if lifetime is not None:
            lifetime = int(lifetime,16)
            percentage = 100 * runtime // lifetime
            MajDomoDevice(self, Devices, NwkId, Ep, "0009", int(percentage))
        self.log.logging( "Ikea", "Log", " --  Filter runtime: %s / %s" % ( runtime, lifetime), NwkId, )
    

def convert_fan_speed_into_level( fan_speed ):
    
    return round( ((fan_speed * 100 ) / 50 ), 1 )
    

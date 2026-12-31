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

import json
from time import time

from Classes.GroupMgtv2.GrpErrorCodes import GroupRequestError
from Classes.WebServer.headerResponse import (prepResponseMessage,
                                              setupHeadersResponse)
from Modules.domoticzAbstractLayer import (domo_read_Device_Idx,
                                           domo_read_Name, domoticz_error_api)
from Modules.tools import mainPoweredDevice

GROUP_ERROR_STATUS = {
    "GROUP_ID_INVALID": "400 BAD REQUEST",
    "GROUP_ID_RESERVED": "400 BAD REQUEST",
    "GROUP_ID_IN_USE": "409 CONFLICT",
}

# As in GroupsManagement: the same status, from before it exists
GROUP_STATUS_STARTING = "Starting"

LIST_CLUSTERTYPE_FOR_GROUPS = ( 
    "LvlControl", "Switch", "Plug",
    "SwitchAQ2", "DSwitch", "Button", "DButton",
    "LivoloSWL", "LivoloSWR",
    "ColorControlRGB", "ColorControlWW", "ColorControlRGBWW", "ColorControlFull", "ColorControl",
    "VenetianInverted", "Venetian",
    "WindowCovering",
    "Curtain", "CurtainInverted",
    "VanneInverted", "Vanne",
    "BlindInverted", "Blind",
    "BSO-Volet", "BSO-Orientation",
    "FanControl", "CAC221ACMode",
)


  
def rest_zGroup_lst_avlble_dev(self, verb, data, parameters):

    _response = prepResponseMessage(self, setupHeadersResponse())

    if verb != "GET":
        return _response

    device_lst = [ _coordinator_infos(self) ]

    for nwkid in self.ListOfDevices:
        if nwkid == "0000":
            # Done just before entering in the loop
            continue

        if not _is_ikea_round_remote_or_battery_enabled_or_main_powered(self, nwkid):
            self.logging("Debug", "rest_zGroup_lst_avlble_dev - %s not a Main Powered device." % nwkid, nwkid)
            continue

        if not is_ready_for_widget_infos(self, nwkid):
            self.logging("Debug", "rest_zGroup_lst_avlble_dev - %s not all infos available skiping." % nwkid, nwkid)
            continue
        
        device_entry = self.ListOfDevices[nwkid]
        device_entry_endpoints = self.ListOfDevices[nwkid]["Ep"]

        _device = {"_NwkId": nwkid, "WidgetList": []}
        for ep in device_entry_endpoints:
            if _is_ikea_round_remote(self, nwkid, ep):
                widgetID = ""
                for iterDev in device_entry_endpoints["01"]["ClusterType"]:
                    if device_entry_endpoints["01"]["ClusterType"][iterDev] == "Ikea_Round_5b":
                        widgetID = iterDev
                        widget = _build_device_widgetList_infos( self, widgetID, ep, self.ListOfDevices[nwkid]["ZDeviceName"] )
                        _device["WidgetList"].extend( widget )
                if _device not in device_lst:
                    device_lst.append(_device)

                continue  # Next Ep, as we can have only 1 Ikea round per group

            if is_cluster_not_for_group( self, nwkid, ep):
                continue

            if "ClusterType" in device_entry_endpoints[ep]:
                clusterType = device_entry_endpoints[ep]["ClusterType"]
                for widgetID in clusterType:
                    if clusterType[widgetID] not in LIST_CLUSTERTYPE_FOR_GROUPS:
                        continue

                    widget = _build_device_widgetList_infos( self, widgetID, ep, self.ListOfDevices[nwkid]["ZDeviceName"] )
                    _device["WidgetList"].extend( widget )

        if "ClusterType" in device_entry:
            # Legacy device-level ClusterType is not tied to a specific endpoint.
            # Use the device's main endpoint (prefer "01") rather than the leaked
            # `ep` left over from the loop above.
            device_level_ep = "01" if "01" in device_entry_endpoints else next(iter(device_entry_endpoints), "01")
            clusterType = device_entry["ClusterType"]

            for widgetID in clusterType:
                if clusterType[widgetID] not in LIST_CLUSTERTYPE_FOR_GROUPS:
                    continue

                widget = _build_device_widgetList_infos( self, widgetID, device_level_ep, self.ListOfDevices[nwkid]["ZDeviceName"] )
                _device["WidgetList"].extend( widget)

        if _device not in device_lst:
            device_lst.append(_device)

    self.logging("Debug", "Response: %s" % device_lst)
    _response["Data"] = json.dumps(device_lst, sort_keys=True)

    return _response


def is_ready_for_widget_infos(self, nwkid):
    return "Ep" in self.ListOfDevices[nwkid] and "ZDeviceName" in self.ListOfDevices[nwkid] and "IEEE" in self.ListOfDevices[nwkid]


def _is_ikea_round_remote_or_battery_enabled_or_main_powered(self, nwkid):
    """
    Check if Main Powered, GroupOnBattery is enabled or we have an Ikea Round 5B

    Whether a device is main powered is decided by mainPoweredDevice(), the helper the
    rest of the group code already uses (GrpServices, GrpWebServices), instead of a
    MacCapa test of its own. A device can be main powered with MacCapa 84, or announce
    itself as battery while being main powered without neutral, which the DeviceConf
    MainPoweredDevice flag corrects. Testing MacCapa == "8e" here kept such devices out
    of the group WebUI unless GroupOnBattery was enabled, which is not what that setting
    is for.
    """
    return (
        mainPoweredDevice(self, nwkid)
        or self.pluginconf.pluginConf["GroupOnBattery"]
        or "Type" in self.ListOfDevices[nwkid] and self.ListOfDevices[nwkid]["Type"] == "Ikea_Round_5b"
    )


def _is_ikea_round_remote(self, nwkid, ep):
    return "Type" in self.ListOfDevices[nwkid] and self.ListOfDevices[nwkid]["Type"] == "Ikea_Round_5b" and ep == "01" and "ClusterType" in self.ListOfDevices[nwkid]["Ep"]["01"]


def _coordinator_infos(self):
    _device = {"_NwkId": "0000", "WidgetList": []}
    _widget = {
        "_ID": "",
        "Name": "",
        "IEEE": "0000000000000000",
        "Ep": "01",
        "ZDeviceName": "Zigate (Coordinator)",
    }
    _device["WidgetList"].append(_widget)
    if self.ControllerData and "IEEE" in self.ControllerData:
        _widget["IEEE"] = self.ControllerData["IEEE"]
        _device["_NwkId"] = self.ControllerData["Short Address"]

    return _device


def is_cluster_not_for_group( self, nwkid, ep):

    return (
        "ClusterType" not in self.ListOfDevices[nwkid]
        and "ClusterType" not in self.ListOfDevices[nwkid]["Ep"][ep]
        and "0004" not in self.ListOfDevices[nwkid]["Ep"][ep]
        and "0006" not in self.ListOfDevices[nwkid]["Ep"][ep]
        and "0008" not in self.ListOfDevices[nwkid]["Ep"][ep]
        and "0102" not in self.ListOfDevices[nwkid]["Ep"][ep]
        and "0201" not in self.ListOfDevices[nwkid]["Ep"][ep]
        and "0202" not in self.ListOfDevices[nwkid]["Ep"][ep]
    )

      
def _build_device_widgetList_infos( self, widgetID, ep, ZDeviceName ):
    self.logging("Debug", f"_build_device_widgetList_infos - for WidgetIdx {widgetID} ep {ep} Zname {ZDeviceName}")
    # One lookup in the widget index by its idx, instead of a scan of every widget, each
    # with its own scan of the index: the scans made this request quadratic in the number
    # of widgets, which kept it long enough to meet an index rebuild.
    try:
        widget_idx = int(widgetID)
    except (TypeError, ValueError):
        return []

    widget_info = self.ListOfDomoticzWidget.get(widget_idx)
    if widget_info is None:
        return []

    device_ieee = widget_info["DeviceID"]
    unit = widget_info["Unit"]
    if domo_read_Device_Idx(self, self.Devices, device_ieee, unit) != widget_idx:
        # Gone from Domoticz since the last index rebuild
        return []

    return [{
        "_ID": widget_idx,
        "Name": domo_read_Name(self, self.Devices, device_ieee, unit),
        "IEEE": device_ieee,
        "Ep": ep,
        "ZDeviceName": ZDeviceName,
    }]


def rest_rescan_group(self, verb, data, parameters):

    _response = prepResponseMessage(self, setupHeadersResponse())
    _response["Headers"]["Content-Type"] = "application/json; charset=utf-8"
    if verb != "GET":
        return _response
    if self.groupmgt:
        self.groupmgt.ScanAllDevicesForGroupMemberShip()
        self.groupmgt.request_widgets_restore()
    else:
        domoticz_error_api("rest_rescan_group Group not enabled!!!")
    action = {"Name": "Full Scan", "TimeStamp": int(time())}
    _response["Data"] = json.dumps(action, sort_keys=True)

    return _response


def rest_scan_devices_for_group(self, verb, data, parameter):
    # wget --method=PUT --body-data='[ "0000", "0001", "0002", "0003" ]' http://127.0.0.1:9442/rest-zigate/1/ScanDeviceForGrp

    _response = prepResponseMessage(self, setupHeadersResponse())
    _response["Data"] = None
    if self.groupmgt is None:
        # Group is not enabled!
        return _response

    if verb != "PUT":
        # Only Put command with a Valid JSON is allow
        return _response

    if data is None:
        return _response

    if len(parameter) != 0:
        return _response

    # We receive a JSON with a list of NwkId to be scaned
    data = data.decode("utf8")
    data = json.loads(data)
    self.logging("Debug", "rest_scan_devices_for_group - Trigger GroupMemberShip scan for devices: %s " % (data))
    self.groupmgt.ScanDevicesForGroupMemberShip(data)
    self.groupmgt.request_widgets_restore()
    action = {"Name": "Scan of device requested.", "TimeStamp": int(time())}
    _response["Data"] = json.dumps(action, sort_keys=True)
    return _response


def group_management_status(self):
    """
    The status of Group Management, None when it is not enabled.

    The web server is up long before the plugin starts Group Management, which it does
    once the radio is there, so no object does not mean it is off. A setting turned on
    while the plugin runs only counts after the restart it asks for: until then nothing
    is starting.
    """
    if self.groupmgt:
        return self.groupmgt.GroupStatus
    if self.pluginconf.pluginConf.get("enablegroupmanagement") and not self.restart_needed["RestartNeeded"]:
        return GROUP_STATUS_STARTING
    return None


def rest_zGroup(self, verb, data, parameters):

    _response = prepResponseMessage(self, setupHeadersResponse())
    _response["Data"] = {}

    self.logging("Debug", f"rest_zGroup {verb} {data} {parameters}")
    if self.groupmgt is None:
        if group_management_status(self) == GROUP_STATUS_STARTING:
            # Not a fault: a WebUI page open during the start asks for the groups
            self.logging("Log", "Group Management is not yet ready: the plugin is still starting")
        else:
            domoticz_error_api("Group Management is not enabled")
        return _response

    if verb == "GET":
        return _zgroup_get(self, parameters)

    if verb == "PUT":
        return _zgroup_put( self, data, parameters)

    # Unsupported verb: return the prepared (empty) response rather than None.
    return _response


def _zgroup_put( self, data, parameters):
    _response = prepResponseMessage(self, setupHeadersResponse())
    _response["Data"] = {}

    if len(parameters) == 0:
        data = data.decode("utf8")
        try:
            self.groupmgt.process_web_request(json.loads(data))
        except GroupRequestError as e:
            self.logging("Log", f"zgroup_put refused: {e.code}")
            _response["Status"] = GROUP_ERROR_STATUS[e.code]
            _response["Data"] = json.dumps({"error": e.code})

    return _response


def _zgroup_get(self, parameters):
    self.logging("Debug", f"zgroup_get - {parameters}")
    _response = prepResponseMessage(self, setupHeadersResponse())

    if self.groupmgt.ListOfGroups is None:
        return _response
    
    zgroup_lst = []
    for itergrp, group_info in self.groupmgt.ListOfGroups.items():
        self.logging("Debug", f"_zgroup_get - {itergrp} {group_info}")
        if len(parameters) == 1 and itergrp != parameters[0]:
            continue

        zgroup = {
            "_GroupId": itergrp,
            "GroupName": group_info.get("Name", ""),
            "Devices": [],
        }
        for itemDevice in group_info.get("Devices", []):
            if len(itemDevice) == 2:
                dev, ep = itemDevice
                ieee = self.ListOfDevices.get(dev, {}).get("IEEE", "")
            elif len(itemDevice) == 3:
                dev, ep, ieee = itemDevice
            else:
                self.logging("Error", "_zgroup_get - Group %s skipping malformed device entry: %s" % (itergrp, itemDevice))
                continue
            zgroup["Devices"].append( {"_NwkId": dev, "Ep": ep, "IEEE": ieee} )

        zgroup["Cluster"] = group_info.get("Cluster", "")
        zgroup["WidgetStyle"] = group_info.get("WidgetStyle", "")
        zgroup["Switchtype"] = group_info.get("Switchtype", "")
        zgroup["Subtype"] = group_info.get("Subtype", "")
        zgroup["prev_nValue"] = group_info.get("prev_nValue", "")
        zgroup["prev_sValue"] = group_info.get("prev_sValue", "")
        zgroup["nValue"] = group_info.get("nValue", "")
        zgroup["sValue"] = group_info.get("sValue", "")
        if "Tradfri Remote" in group_info:
            tradfri_remote = group_info["Tradfri Remote"]
            zgroup["Devices"].append({
                "_NwkId": tradfri_remote.get("Device Addr", ""),
                "Ep": tradfri_remote.get("Ep", ""),
                "IEEE": tradfri_remote.get("IEEE", ""),
            })

        self.logging("Debug", f"Processed Group: {itergrp} {zgroup}")
    
        zgroup_lst.append(zgroup)
        
    _response["Data"] = json.dumps(zgroup_lst, sort_keys=True)
    return _response
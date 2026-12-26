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
import time

from Classes.WebServer.headerResponse import (prepResponseMessage,
                                              setupHeadersResponse)
from Modules.pluginDbAttributes import (STORE_CONFIGURE_REPORTING,
                                        STORE_CUSTOM_CONFIGURE_REPORTING,
                                        STORE_READ_CONFIGURE_REPORTING)
from Modules.zigateConsts import SIZE_DATA_TYPE, analog_value

# What the WebUI edits in a reporting configuration. Anything else (the manufacturer code) is kept as it is.
EDITED_FIELDS = ("DataType", "MinInterval", "MaxInterval", "TimeOut", "Change")


def rest_cfgrpt_ondemand(self, verb, data, parameters):
    # Trigger a Cfg Reporting on a specific Device

    _response = prepResponseMessage(self, setupHeadersResponse())
    if self.ControllerData and self.configureReporting is None or verb != "GET" or len(parameters) != 1:
        self.logging("Error", f"rest_cfgrpt_ondemand incorrect request {verb} {data} {parameters}")
        return _response

    if self.ControllerData and parameters[0] not in self.ListOfDevices:
        self.logging("Error", "rest_cfgrpt_ondemand requested on %s doesn't exist" % parameters[0])
        return _response

    if self.ControllerData:
        self.configureReporting.cfg_reporting_on_demand(parameters[0])

    self.logging("Debug", f"rest_cfgrpt_ondemand requested on {parameters[0]}")

    _response["Data"] = json.dumps({"status": "Configure Reporting requested"}, )
    return _response


def rest_cfgrpt_read(self, verb, data, parameters):
    """Reporting configuration held by the device.

    PUT cfgrpt-read/<nwkid>: ask the device. It answers later, and only if it is awake.
    GET cfgrpt-read/<nwkid>: what it answered so far, one record per endpoint, cluster and attribute.
    """
    _response = prepResponseMessage(self, setupHeadersResponse())

    if len(parameters) != 1 or parameters[0] == "0000" or parameters[0] not in self.ListOfDevices:
        self.logging("Log", f"rest_cfgrpt_read - [CFGR0201] unknown device {verb} {parameters}")
        _response["Status"] = "404 NOT FOUND"
        _response["Data"] = json.dumps({"Error": "UNKNOWN_DEVICE"})
        return _response

    nwkid = parameters[0]
    if verb == "GET":
        _response["Data"] = json.dumps(read_reporting_records(self, nwkid))
        return _response

    if self.configureReporting is None:
        self.logging("Log", f"rest_cfgrpt_read - [CFGR0202] configure reporting not ready {verb} {parameters}", nwkid)
        _response["Status"] = "503 SERVICE UNAVAILABLE"
        _response["Data"] = json.dumps({"Error": "NOT_READY"})
        return _response

    asked = self.configureReporting.read_reporting_configuration_on_demand(nwkid)
    _response["Data"] = json.dumps({"Attributes": asked, "TimeStamp": int(time.time())})
    return _response


def read_reporting_records(self, nwkid):
    stored = self.ListOfDevices[nwkid].get(STORE_READ_CONFIGURE_REPORTING) or {}
    records = []
    # Copies: an answer of the device can be stored while we are reading
    for ep, clusters in list(stored.get("Ep", {}).items()):
        for cluster, attributes in list(clusters.items()):
            for attribute, info in list(attributes.items()):
                records.append({"Ep": ep, "ClusterId": cluster, "Attribute": attribute, **info})

    return {"TimeStamp": stored.get("TimeStamp"), "Records": records}


def rest_cfgrpt_ondemand_with_config(self, verb, data, parameters ):


    self.logging("Debug", f"rest_cfgrpt_ondemand_with_config  {verb} {data} {parameters}")
    
    _response = prepResponseMessage(self, setupHeadersResponse())
    _response["Data"] = None

    if verb not in ("GET", "PUT", "DELETE"):
        # Only Put command with a Valid JSON is allow
        self.logging("Error", f"rest_cfgrpt_ondemand_with_config incorrect request only PUT allowed {verb} {data} {parameters}")
        return _response

    if self.ControllerData and self.configureReporting is None:
        self.logging("Debug", f"rest_cfgrpt_ondemand_with_config configureReporting not ready yet !!!{verb} {data} {parameters}")
        return _response

    if verb == "PUT":
        if self.ControllerData:
            return rest_cfgrpt_ondemand_with_config_put(self, verb, data, parameters , _response)
        return fake_cfgrpt_ondemand_with_config_put(self, verb, data, parameters , _response)
    
    if verb == "DELETE":
        return rest_cfgrpt_ondemand_with_config_delete(self, verb, data, parameters , _response)

    if verb == "GET":
        if self.ControllerData:
            return rest_cfgrpt_ondemand_with_config_get(self, verb, data, parameters , _response)
        return fake_cfgrpt_ondemand_with_config_get(self, verb, data, parameters , _response)

    return _response 
        
def rest_cfgrpt_ondemand_with_config_delete(self, verb, data, parameters , _response):
    self.logging("Debug", f"rest_cfgrpt_ondemand_with_config_delete  {verb} {data} {parameters}")

    if len(parameters) != 1:
        self.logging("Error", f"rest_cfgrpt_ondemand_with_config_delete incorrect request existing parameters !!! {verb} {data} {parameters}")
        return _response
    
    deviceId = parameters[0]
    if deviceId not in self.ListOfDevices:
        self.logging("Error", f"rest_cfgrpt_ondemand_with_config_delete unknown devices NwkId: {deviceId} !!! ")
        return _response
    
    if STORE_CUSTOM_CONFIGURE_REPORTING in self.ListOfDevices[ deviceId ]:
        del self.ListOfDevices[ deviceId ][ STORE_CUSTOM_CONFIGURE_REPORTING ]
        
    if STORE_READ_CONFIGURE_REPORTING in self.ListOfDevices[ deviceId ]:
        del self.ListOfDevices[ deviceId ][ STORE_READ_CONFIGURE_REPORTING ]
        
    if STORE_CONFIGURE_REPORTING in self.ListOfDevices[ deviceId ]:
        del self.ListOfDevices[ deviceId ][ STORE_CONFIGURE_REPORTING ]

    action = {"Name": "Reset Configure reporting records removed", "TimeStamp": int(time.time())}
    _response["Data"] = json.dumps(action, sort_keys=True)
    return _response


def rest_cfgrpt_ondemand_with_config_get(self, verb, data, parameters , _response):
    
    self.logging("Debug", f"rest_cfgrpt_ondemand_with_config_get  {verb} {data} {parameters}")
    deviceId = parameters[0]
    cfg_rpt_record = get_cfg_rpt_record( self, deviceId )

    self.logging("Debug", f"rest_cfgrpt_ondemand_with_config_get  {cfg_rpt_record}")
    _response["Data"] = convert_to_json( self, cfg_rpt_record )
    
    return _response

def fake_cfgrpt_ondemand_with_config_get(self, verb, data, parameters , _response):
    cluster_list = [{"ClusterId": "0702", "Attributes": [{"Attribute": "0000", "Infos": [{"DataType": "25", "MinInterval": "0005", "MaxInterval": "012C", "TimeOut": "0000", "Change": "0000000000000001"}]}]}, {"ClusterId": "0b04", "Attributes": [{"Attribute": "0505", "Infos": [{"DataType": "21", "MinInterval": "0001", "MaxInterval": "0005", "TimeOut": "0000", "Change": "0001"}]}, {"Attribute": "0508", "Infos": [{"DataType": "21", "MinInterval": "0001", "MaxInterval": "012C", "TimeOut": "0000", "Change": "0001"}]}, {"Attribute": "050b", "Infos": [{"DataType": "29", "MinInterval": "0001", "MaxInterval": "0005", "TimeOut": "0000", "Change": "0001"}]}]}]
    _response["Data"] = json.dumps(  cluster_list )
    return _response


def rest_cfgrpt_ondemand_with_config_put(self, verb, data, parameters , _response):
    # wget --method=PUT \
    #      --body-data='{ 
    #               "Nwkid": nwkid, 
    #               "Clusters":
    #                    [
    #                        {
    #                            "ClusterId": "0006", 
    #                            "Attributes": [
    #                                {
    #                                    "Attribute": "0000", 
    #                                    "Infos": [{"DataType": "10"}, {"MinInterval": "0001"}, {"MaxInterval": "012C"}, {"TimeOut": "0FFF"}, {"Change": "01"}]}]}, 
    #                        {
    #                            "ClusterId": "0702", 
    #                            "Attributes": [
    #                                {
    #                                    "Attribute": "0000", 
    #                                    "Infos": [{"DataType": "25"}, {"MinInterval": "FFFF"}, {"MaxInterval": "0000"}, {"TimeOut": "0000"}, {"Change": "000000000000000a"}]}]},
    #                        {
    #                            "ClusterId": "0b04", 
    #                            "Attributes": [
    #                                {
    #                                    "Attribute": "0505", 
    #                                    "Infos": [{"DataType": "21"}, {"MinInterval": "0005"}, {"MaxInterval": "012C"}, {"TimeOut": "0000"}, {"Change": "000a"}]}, 
    #                                {
    #                                    "Attribute": "0508", 
    #                                    "Infos": [{"DataType": "21"}, {"MinInterval": "0005"}, {"MaxInterval": "012C"}, {"TimeOut": "0000"}, {"Change": "000a"}]},
    #                                {
    #                                    "Attribute": "050b", "Infos": [{"DataType": "29"}, {"MinInterval": "0005"}, {"MaxInterval": "012C"}, {"TimeOut": "0000"}, {"Change": "000a"}]}]}]
    #                    }' \
    #     http://127.0.0.1:9442/rest-zigate/1/cfgrpt-ondemand-config

    # Put the device specific configure reporting to the device infos
    self.logging("Debug", f"rest_cfgrpt_ondemand_with_config_put  {verb} {data} {parameters}")
    if data is None:
        self.logging("Error", f"rest_cfgrpt_ondemand_with_config incorrect request no data !!! {verb} {data} {parameters}")
        return _response
    if len(parameters) != 0:
        self.logging("Error", f"rest_cfgrpt_ondemand_with_config incorrect request existing parameters !!! {verb} {data} {parameters}")
        return _response
    # We receive a JSON 
    data = data.decode("utf8")
    data = json.loads(data)
    if "Nwkid" not in data and "Clusters" not in data:
        self.logging("Error", f"rest_cfgrpt_ondemand_with_config missing infos in data %s !!! {verb} {data} {parameters}")
        return _response
    nwkid = data[ "Nwkid"]
    cluster_config_reporting = {}
    cluster_list = data[ "Clusters" ]
    if nwkid not in self.ListOfDevices:
        self.logging("Error", f"rest_cfgrpt_ondemand_with_config unknown devices NwkId: {nwkid} !!! ", nwkid)
        return _response

    if STORE_CUSTOM_CONFIGURE_REPORTING in self.ListOfDevices[ nwkid ]:
        self.logging("Debug", f"rest_cfgrpt_ondemand_with_config will override Config Reporting for {nwkid} !!! ", nwkid)

    # Sanity check on the cluster list
    self.logging("Debug", f"rest_cfgrpt_ondemand_with_config_put  let's do the work on {cluster_list} for {nwkid}", nwkid)
    for cluster_info in cluster_list:
        if "ClusterId" not in cluster_info:
            continue
        cluster_config_reporting[ cluster_info["ClusterId"] ] = {}
        if "Attributes" not in cluster_info:
            continue
        cluster_config_reporting[ cluster_info["ClusterId"] ]["Attributes"] = {}
        attributes_list = cluster_info[ "Attributes"]
        
        for attribute in attributes_list:
            if "Attribute" not in attribute:
                continue
            cluster_config_reporting[ cluster_info["ClusterId"] ]["Attributes"][ attribute[ "Attribute"] ] = fields_not_edited(
                self, nwkid, cluster_info["ClusterId"], attribute[ "Attribute"])
            # All data are sent by the Frontend in hex. We need to make sure they are store in the proper format
            for info in attribute["Infos"]:
                if "MinInterval" in info:
                    cluster_config_reporting[ cluster_info["ClusterId"] ]["Attributes"][ attribute[ "Attribute"] ]["MinInterval"] = "%04x" %int(info["MinInterval"],16)
                if "MaxInterval" in info:
                    cluster_config_reporting[ cluster_info["ClusterId"] ]["Attributes"][ attribute[ "Attribute"] ]["MaxInterval"] = "%04x" % int(info["MaxInterval"],16)
                if "TimeOut" in info:
                    cluster_config_reporting[ cluster_info["ClusterId"] ]["Attributes"][ attribute[ "Attribute"] ]["TimeOut"] = "%04x" %int(info["TimeOut"],16)
                if "DataType" in info:
                    cluster_config_reporting[ cluster_info["ClusterId"] ]["Attributes"][ attribute[ "Attribute"] ]["DataType"] = "%02x" % int(info["DataType"],16)
                    if "Change" in info and analog_value(int(info["DataType"], 16)):
                        cluster_config_reporting[ cluster_info["ClusterId"] ]["Attributes"][ attribute[ "Attribute"] ]["Change"] = datatype_formating( self, info["Change"], info["DataType"] )
                        
    self.ListOfDevices[ nwkid ][ STORE_CUSTOM_CONFIGURE_REPORTING ] = cluster_config_reporting
    action = {"Name": "Configure reporting record updated", "TimeStamp": int(time.time())}

    _response["Data"] = json.dumps(action, sort_keys=True)
    return _response


def fake_cfgrpt_ondemand_with_config_put(self, verb, data, parameters , _response):
    action = {"Name": "Configure reporting record updated", "TimeStamp": int(time.time())}
    _response["Data"] = json.dumps(action, sort_keys=True)
    return _response

def convert_to_json( self, data ):
    """
    Convert a nested cluster-attribute dictionary into a JSON string with a structured list format.
    
    Args:
        data (dict or None): Input dictionary containing clusters and their attributes.

    Returns:
        str: JSON string representing clusters and their attributes.
    """
    # {"0006": {"Attributes": {"0000": {"DataType": "10", "MinInterval": "0001", "MaxInterval": "012C", "TimeOut": "0FFF", "Change": "01"}}}, 
    #  "0702": {"Attributes": {"0000": {"DataType": "25", "MinInterval": "FFFF", "MaxInterval": "0000", "TimeOut": "0000", "Change": "000000000000000a"}}}, 
    #  "0b04": {"Attributes": {"0505": {"DataType": "21", "MinInterval": "0005", "MaxInterval": "012C", "TimeOut": "0000", "Change": "000a"},
    #                          "0508": {"DataType": "21", "MinInterval": "0005", "MaxInterval": "012C", "TimeOut": "0000", "Change": "000a"}, 
    #                          "050b": {"DataType": "29", "MinInterval": "0005", "MaxInterval": "012C", "TimeOut": "0000", "Change": "000a"}}}}
    self.logging("Debug", f"convert_to_json Data {data}")
    
    if not data:
        self.logging("Debug", "convert_to_json received None or empty data")
        return json.dumps([])
    if not isinstance(data, dict):
        self.logging("Error", f"convert_to_json expected a dict but got {type(data).__name__}")
        return json.dumps([])
        
    cluster_list = []

    for cluster in data:
        if "Attributes" not in data[ cluster ]:
            continue

        cluster_info = {"ClusterId": cluster, "Attributes": []}
        for attribute in data[ cluster ]["Attributes"]:
            infos = {item: data[cluster]["Attributes"][attribute][item] for item in data[cluster]["Attributes"][attribute]}
            attributes_info = {"Attribute": attribute, "Infos": [ infos ] }
            cluster_info[ "Attributes"].append( attributes_info )

        cluster_list.append( cluster_info )
    return json.dumps(  cluster_list )

               
def get_cfg_rpt_record(self, NwkId):

    if STORE_CUSTOM_CONFIGURE_REPORTING in self.ListOfDevices[NwkId]:
        return self.ListOfDevices[NwkId][ STORE_CUSTOM_CONFIGURE_REPORTING ]

    if (
        "Model" in self.ListOfDevices[NwkId]
        and self.ListOfDevices[NwkId]["Model"] != {}
        and self.ListOfDevices[NwkId]["Model"] in self.DeviceConf
        and "ConfigureReporting" in self.DeviceConf[self.ListOfDevices[NwkId]["Model"]]
    ):
        return self.DeviceConf[ self.ListOfDevices[NwkId]["Model"]]["ConfigureReporting" ]

    return None


def fields_not_edited(self, nwkid, cluster, attribute):
    device = self.ListOfDevices[nwkid]
    fields = {}
    for record in (
        self.DeviceConf.get(device.get("Model") or "", {}).get("ConfigureReporting"),
        device.get(STORE_CUSTOM_CONFIGURE_REPORTING),
    ):
        attributes = ((record or {}).get(cluster) or {}).get("Attributes") or {}
        fields.update({key: value for key, value in (attributes.get(attribute) or {}).items() if key not in EDITED_FIELDS})

    return fields


def datatype_formating( self, value, data_type):
    
    if data_type not in SIZE_DATA_TYPE:
            
        return value

    if SIZE_DATA_TYPE[ data_type ] == 1:
        return "%02x" %int( value, 16)
    if SIZE_DATA_TYPE[ data_type ] == 2:
        return "%04x" %int( value, 16)
    if SIZE_DATA_TYPE[ data_type ] == 3:
        return "%06x" %int( value, 16)
    if SIZE_DATA_TYPE[ data_type ] == 4:
        return "%08x" %int( value, 16)
    if SIZE_DATA_TYPE[ data_type ] == 5:
        return "%010x" %int( value, 16)
    if SIZE_DATA_TYPE[ data_type ] == 6:
        return "%012x" %int( value, 16)
    if SIZE_DATA_TYPE[ data_type ] == 7:
        return "%014x" %int( value, 16)
    if SIZE_DATA_TYPE[ data_type ] == 8:
        return "%016x" %int( value, 16)

    self.logging("Error", f"datatype_formating  unknown Data data_type {data_type} for value {value}")
    return value

        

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

from Classes.WebServer.headerResponse import (prepResponseMessage,
                                              setupHeadersResponse)
from Modules.bindings import webBind, webUnBind
from Modules.domoticzAbstractLayer import (domoticz_error_api,
                                           domoticz_log_api,
                                           domoticz_status_api)
from Modules.zigateConsts import ZCL_CLUSTERS_ACT

MATRIX_MANUFACTURER_NAME = {
    "117c": "IKEA of Sweden",
    "1246": "Danfoss",
    "1015": "Develco",
    "1015": "frient A/S",
    "1189": "LEDVANCE",
    "bbaa": "OSRAM",
    "110C": "OSRAM",
    "1021": "Legrand",
    "100b": "Philips",
    "105e": "Schneider Electric",
    "1078": "Computime",
    "1037": "LiXee",
    "1037": "Eurotronics",
    "1286": "Sonoff",
    "0084": "Lumi",
    "db15": "Lumi",
    "1037": "Lumi",
    "1224": "Namron"
}


def rest_ota_firmware_list(self, verb, data, parameters):

    _response = prepResponseMessage(self, setupHeadersResponse())
    _response["Data"] = None

    if self.OTA and verb == "GET" and len(parameters) == 0:
        if self.fake_mode():
            _response["Data"] = fake_rest_ota_firmware_list()
            return _response

        # A firmware file dropped into OTAFirmware/ shows up without restarting the plugin
        self.OTA.rescan_firmware_folders()
        _response["Data"] = json.dumps(self.OTA.restapi_list_of_firmware(), sort_keys=True)

    return _response


def fake_rest_ota_firmware_list():

    return json.dumps(
        [
            {
                "Ikea": [
                    {
                        "ApplicationBuild": "09",
                        "ApplicationRelease": "76",
                        "FileName": "10035534-2.1-TRADFRI-bulb-ws-gu10-2.3.050.ota.ota.signed",
                        "ImageType": "2203",
                        "ManufCode": "117c",
                        "StackBuild": "33",
                        "StackRelease": "06",
                        "Version": "76090633",
                    },
                    {
                        "ApplicationBuild": "06",
                        "ApplicationRelease": "73",
                        "FileName": "10038562-2.1-TRADFRI-sy5882-bulb-ws-2.0.029.ota.ota.signed",
                        "ImageType": "4204",
                        "ManufCode": "117c",
                        "StackBuild": "25",
                        "StackRelease": "96",
                        "Version": "73069625",
                    },
                    {
                        "ApplicationBuild": "06",
                        "ApplicationRelease": "76",
                        "FileName": "159701-2.1-TRADFRI-wireless-dimmer-2.3.028.ota.ota.signed",
                        "ImageType": "11c2",
                        "ManufCode": "117c",
                        "StackBuild": "33",
                        "StackRelease": "86",
                        "Version": "76068633",
                    },
                    {
                        "ApplicationBuild": "06",
                        "ApplicationRelease": "74",
                        "FileName": "10043101-3.1-TRADFRI-dimmer-2.1.024.ota.ota.signed",
                        "ImageType": "11ca",
                        "ManufCode": "117c",
                        "StackBuild": "33",
                        "StackRelease": "46",
                        "Version": "74064633",
                    },
                    {
                        "ApplicationBuild": "05",
                        "ApplicationRelease": "75",
                        "FileName": "10005778-10.1-TRADFRI-onoff-shortcut-control-2.2.010.ota.ota.signed",
                        "ImageType": "11c5",
                        "ManufCode": "117c",
                        "StackBuild": "33",
                        "StackRelease": "06",
                        "Version": "75050633",
                    },
                    {
                        "ApplicationBuild": "06",
                        "ApplicationRelease": "73",
                        "FileName": "10039874-1.0-TRADFRI-motion-sensor-2-2.0.022.ota.ota.signed",
                        "ImageType": "11c8",
                        "ManufCode": "117c",
                        "StackBuild": "25",
                        "StackRelease": "26",
                        "Version": "73062625",
                    },
                    {
                        "ApplicationBuild": "05",
                        "ApplicationRelease": "76",
                        "FileName": "159699-5.1-TRADFRI-remote-control-2.3.014.ota.ota.signed",
                        "ImageType": "11c1",
                        "ManufCode": "117c",
                        "StackBuild": "33",
                        "StackRelease": "46",
                        "Version": "76054633",
                    },
                    {
                        "ApplicationBuild": "09",
                        "ApplicationRelease": "76",
                        "FileName": "10046695-1.1-TRADFRI-light-unified-w-2.3.050.ota.ota.signed",
                        "ImageType": "4103",
                        "ManufCode": "117c",
                        "StackBuild": "33",
                        "StackRelease": "06",
                        "Version": "76090633",
                    },
                    {
                        "ApplicationBuild": "09",
                        "ApplicationRelease": "76",
                        "FileName": "159695-2.1-TRADFRI-bulb-ws-1000lm-2.3.050.ota.ota.signed",
                        "ImageType": "2202",
                        "ManufCode": "117c",
                        "StackBuild": "33",
                        "StackRelease": "06",
                        "Version": "76090633",
                    },
                    {
                        "ApplicationBuild": "09",
                        "ApplicationRelease": "76",
                        "FileName": "10040611-3.2-TRADFRI-sy5882-unified-2.3.050.ota.ota.signed",
                        "ImageType": "4205",
                        "ManufCode": "117c",
                        "StackBuild": "33",
                        "StackRelease": "06",
                        "Version": "76090633",
                    },
                    {
                        "ApplicationBuild": "25",
                        "ApplicationRelease": "65",
                        "FileName": "159700-TRADFRI-motion-sensor-1.2.214.ota.ota.signed",
                        "ImageType": "11c4",
                        "ManufCode": "117c",
                        "StackBuild": "74",
                        "StackRelease": "45",
                        "Version": "65254574",
                    },
                    {
                        "ApplicationBuild": "06",
                        "ApplicationRelease": "73",
                        "FileName": "191100-4.1-TRADFRI-sy5882-driver-ws-2.0.029.ota.ota.signed",
                        "ImageType": "4203",
                        "ManufCode": "117c",
                        "StackBuild": "25",
                        "StackRelease": "96",
                        "Version": "73069625",
                    },
                    {
                        "ApplicationBuild": "09",
                        "ApplicationRelease": "76",
                        "FileName": "10035514-2.1-TRADFRI-bulb-ws-2.3.050.ota.ota.signed",
                        "ImageType": "2201",
                        "ManufCode": "117c",
                        "StackBuild": "33",
                        "StackRelease": "06",
                        "Version": "76090633",
                    },
                    {
                        "ApplicationBuild": "26",
                        "ApplicationRelease": "65",
                        "FileName": "159698-TRADFRI-driver-lp-1.2.224.ota.ota.signed",
                        "ImageType": "4201",
                        "ManufCode": "117c",
                        "StackBuild": "75",
                        "StackRelease": "45",
                        "Version": "65264575",
                    },
                    {
                        "ApplicationBuild": "06",
                        "ApplicationRelease": "73",
                        "FileName": "10005777-6.1-TRADFRI-control-outlet-2.0.024.ota.ota.signed",
                        "ImageType": "1101",
                        "ManufCode": "117c",
                        "StackBuild": "25",
                        "StackRelease": "46",
                        "Version": "73064625",
                    },
                    {
                        "ApplicationBuild": "25",
                        "ApplicationRelease": "65",
                        "FileName": "159696-TRADFRI-bulb-w-1000lm-1.2.214.ota.ota.signed",
                        "ImageType": "2101",
                        "ManufCode": "117c",
                        "StackBuild": "74",
                        "StackRelease": "45",
                        "Version": "65254574",
                    },
                    {
                        "ApplicationBuild": "04",
                        "ApplicationRelease": "75",
                        "FileName": "10037603-3.1-TRADFRI-signal-repeater-2.2.005.ota.ota.signed",
                        "ImageType": "1102",
                        "ManufCode": "117c",
                        "StackBuild": "33",
                        "StackRelease": "56",
                        "Version": "75045633",
                    },
                    {
                        "ApplicationBuild": "04",
                        "ApplicationRelease": "75",
                        "FileName": "10037585-5.1-TRADFRI-connected-blind-2.2.009.ota.ota.signed",
                        "ImageType": "1187",
                        "ManufCode": "117c",
                        "StackBuild": "33",
                        "StackRelease": "96",
                        "Version": "75049633",
                    },
                    {
                        "ApplicationBuild": "28",
                        "ApplicationRelease": "65",
                        "FileName": "159495-TRADFRI-transformer-1.2.245.ota.ota.signed",
                        "ImageType": "4101",
                        "ManufCode": "117c",
                        "StackBuild": "74",
                        "StackRelease": "55",
                        "Version": "65285574",
                    },
                    {
                        "ApplicationBuild": "26",
                        "ApplicationRelease": "65",
                        "FileName": "159697-TRADFRI-driver-hp-1.2.224.ota.ota.signed",
                        "ImageType": "4202",
                        "ManufCode": "117c",
                        "StackBuild": "75",
                        "StackRelease": "45",
                        "Version": "65264575",
                    },
                    {
                        "ApplicationBuild": "05",
                        "ApplicationRelease": "66",
                        "FileName": "10035515-TRADFRI-bulb-cws-1.3.013.ota.ota.signed",
                        "ImageType": "2801",
                        "ManufCode": "117c",
                        "StackBuild": "74",
                        "StackRelease": "35",
                        "Version": "66053574",
                    },
                    {
                        "ApplicationBuild": "09",
                        "ApplicationRelease": "76",
                        "FileName": "10047227-1.2-TRADFRI-cv-cct-unified-2.3.050.ota.ota.signed",
                        "ImageType": "4206",
                        "ManufCode": "117c",
                        "StackBuild": "33",
                        "StackRelease": "06",
                        "Version": "76090633",
                    },
                ],
                "Legrand": [
                    {
                        "ApplicationBuild": "26",
                        "ApplicationRelease": "53",
                        "FileName": "NLV-34.fw",
                        "ImageType": "0013",
                        "ManufCode": "1021",
                        "StackBuild": "05",
                        "StackRelease": "42",
                        "Version": "53264205",
                    }
                ],
                "Schneider": [
                    {
                        "ApplicationBuild": "08",
                        "ApplicationRelease": "a5",
                        "FileName": "EH_ZB_SNP_R_04_01_14_VACT.zigbee",
                        "ImageType": "0001",
                        "ManufCode": "105e",
                        "StackBuild": "10",
                        "StackRelease": "01",
                        "Version": "a5080110",
                    },
                    {
                        "ApplicationBuild": "08",
                        "ApplicationRelease": "a5",
                        "FileName": "EH_VAC_R_04_00_02.zigbee",
                        "ImageType": "0002",
                        "ManufCode": "105e",
                        "StackBuild": "04",
                        "StackRelease": "00",
                        "Version": "a5080004",
                    },
                ],
            }
        ],
        sort_keys=True,
    )


def rest_ota_devices_for_manufcode(self, verb, data, parameters):

    _response = prepResponseMessage(self, setupHeadersResponse())
    _response["Data"] = None

    if self.OTA is None or verb != "GET" or len(parameters) != 1:
        return _response

    if self.fake_mode():
        _response["Data"] = fake_rest_ota_devices_for_manufcode()
        return _response

    manuf_code = parameters[0]
    device_list = []
    for x in self.ListOfDevices:
        if "Manufacturer" not in self.ListOfDevices[x] and "Manufacturer Name" not in self.ListOfDevices[x]:
            continue

        compatible = False
        if (
            manuf_code in MATRIX_MANUFACTURER_NAME
            and "Manufacturer Name" in self.ListOfDevices[x]
            and MATRIX_MANUFACTURER_NAME[manuf_code] == self.ListOfDevices[x]["Manufacturer Name"]
        ):
            compatible = True

        if not compatible and self.ListOfDevices[x].get("Manufacturer") != manuf_code and not _queried_with_manufcode(self.ListOfDevices[x], manuf_code):
            continue

        domoticz_log_api("Found device: %s" % x)

        device_information = get_device_informations(self, x)
        # The firmware files of this code the device must never get (Schneider Wiser Heat legacy
        # models, Classes/OTA.py): the WebUI does not offer them for this device
        device_information["ExcludedFiles"] = self.OTA.restapi_excluded_files(x, manuf_code)
        device_list.append(device_information)
    _response["Data"] = json.dumps(device_list, sort_keys=True)
    return _response


def _queried_with_manufcode(device, manuf_code):
    """True when the device asked for an image with this manufacturer code (hex string).

    It is the code its firmware files carry, and "Manufacturer" may be another one: it is set to 1037
    for every LUMI device (Modules/manufacturer_code.py) while Aqara firmware carries 115f (issue #2436).
    """
    ota_client = device.get("OTAClient", {})
    queries = [ota_client, *ota_client.get("Images", {}).values()]
    return manuf_code.upper() in {_hex_field(query.get("ManufacturerCode"), 4) for query in queries}


def get_device_informations(self, Nwkid):
    time_update = LastImageVersion = LastImageType = ""
    ep = "01"
    for y in self.ListOfDevices[Nwkid]["Ep"]:
        if "0019" in self.ListOfDevices[Nwkid]["Ep"][y]:
            ep = y
            break
    device_name = model_name = swbuild_3 = swbuild_1 = ""
    if "ZDeviceName" in self.ListOfDevices[Nwkid] and self.ListOfDevices[Nwkid]["ZDeviceName"] != {}:
        device_name = self.ListOfDevices[Nwkid]["ZDeviceName"]
    if "Model" in self.ListOfDevices[Nwkid] and self.ListOfDevices[Nwkid]["Model"] != {}:
        model_name = self.ListOfDevices[Nwkid]["Model"]
    if "SWBUILD_3" in self.ListOfDevices[Nwkid] and self.ListOfDevices[Nwkid]["SWBUILD_3"] != {}:
        swbuild_3 = self.ListOfDevices[Nwkid]["SWBUILD_3"]
    if "SWBUILD_1" in self.ListOfDevices[Nwkid] and self.ListOfDevices[Nwkid]["SWBUILD_1"] != {}:
        swbuild_1 = self.ListOfDevices[Nwkid]["SWBUILD_1"]
    # Classes/OTA.py records each completed upgrade under "OTAUpgrade" ({timestamp: {Time, Version, Type}});
    # "OTA" is only read as a fallback for older device entries.
    upgrades = self.ListOfDevices[Nwkid].get("OTAUpgrade") or self.ListOfDevices[Nwkid].get("OTA")
    if isinstance(upgrades, dict) and upgrades:
        latest = upgrades[max(upgrades, key=int)]
        time_update = latest.get("Time", "")
        LastImageVersion = latest.get("Version", "")
        LastImageType = latest.get("Type", "")

    # What the device reported in its last Query Next Image Request
    ota_client = self.ListOfDevices[Nwkid].get("OTAClient", {})
    image_type = _hex_field(ota_client.get("ImageType"), 4)
    current_version = _hex_field(ota_client.get("CurrentImageVersion"), 8)
    # One entry per image the device asked for: a device may hold several (Classes/OTA.py query_next_image_request)
    images = [
        {"ImageType": image_type_key.upper(), "ManufCode": _hex_field(queried.get("ManufacturerCode"), 4), "CurrentFileVersion": _hex_field(queried.get("CurrentImageVersion"), 8)}
        for image_type_key, queried in sorted(ota_client.get("Images", {}).items())
    ]

    return {
        "Nwkid": Nwkid,
        "Ep": ep,
        "DeviceName": device_name,
        "SWBUILD_1": swbuild_1,
        "SWBUILD_3": swbuild_3,
        "LastUpdate": time_update,
        "LastUpdateVersion": LastImageVersion,
        "LastImageType": LastImageType,
        # Names read by the WebUI (Domoticz-Zigbee-UI src/app/shared/models/firmware.ts)
        "OTALastTime": time_update,
        "OTAVersion": LastImageVersion,
        "OTAType": LastImageType,
        "ImageType": image_type,
        "CurrentFileVersion": current_version,
        "Images": images,
    }

def _hex_field(value, width):
    """An OTAClient field as upper-case hex, "" if missing or unreadable.

    Classes/OTA.py stores integers; device entries written by the former ZiGate
    code (Modules/inRawAps.py) still hold hex strings such as "2203".
    """
    if isinstance(value, str):
        try:
            value = int(value, 16)
        except ValueError:
            return ""
    if not isinstance(value, int):
        return ""
    return "%0*X" % (width, value)


def fake_rest_ota_devices_for_manufcode():
    return json.dumps(
        [
            {"DeviceName": "Chambre", "Ep": "01", "Nwkid": "6d8c", "SWBUILD_1": "20151006091c090", "SWBUILD_3": ""},
            {"DeviceName": "Bureau", "Ep": "0b", "Nwkid": "fd8e", "SWBUILD_1": "", "SWBUILD_3": "2.2.005"},
            {"DeviceName": "Placard", "Ep": "07", "Nwkid": "6e87", "SWBUILD_1": "09-30-2018", "SWBUILD_3": ""},
            {"DeviceName": "Tracteur", "Ep": "01", "Nwkid": "775e", "SWBUILD_1": "2.3.050", "SWBUILD_3": "1.2.214"},
            {
                "DeviceName": "Patatte",
                "Ep": "06",
                "Nwkid": "45ef",
                "SWBUILD_1": "20160331",
                "SWBUILD_3": "",
                "LastUpdate": "2020-06-08 10:02:54",
                "LastUpdateVersion": "02015120",
                "LastImageType": "0027",
            },
            {"DeviceName": "Boum", "Ep": "01", "Nwkid": "2812", "SWBUILD_1": "SNP.R.04.01.14", "SWBUILD_3": ""},
        ],
        sort_keys=True,
    )


def rest_ota_firmware_update(self, verb, data, parameter):

    # wget --method=PUT --body-data='{
    # 	"NwkId": "0a90",
    # 	"Ep": "0b",
    # 	"Brand": "Schneider",
    # 	"FileName": "EH_ZB_SNP_R_04_01_14_VACT.zigbee"
    # }' http://127.0.0.1:9440/rest-zigate/1/ota-firmware-update
    _response = prepResponseMessage(self, setupHeadersResponse())
    _response["Data"] = None

    if self.OTA is None:
        # OTA is not enabled!
        return _response

    if verb == "DELETE":
        # DELETE /ota-firmware-update/<NwkId>: cancel the firmware update of that device
        return rest_ota_firmware_cancel(self, _response, parameter)

    if verb != "PUT":
        # Only Put command with a Valid JSON is allow
        return _response

    if data is None:
        return _response

    if len(parameter) != 0:
        return _response

    # We receive a JSON with a list of NwkId to be scaned
    data = data.decode("utf8")

    self.logging("Debug", "rest_ota_firmware_update - Data received  %s " % (data))

    data = json.loads(data)
    self.logging("Debug", "rest_ota_firmware_update - Trigger OTA upgrade  %s " % (data))

    # Check
    for x in data:
        if "Brand" not in x or "FileName" not in x or "NwkId" not in x or "Ep" not in x or "ForceUpdate" not in x:
            _context = {"Error code": "OTA0401", "Request": x}
            if self.log:
                self.log.logging("WebServer", "Error", "rest_ota_firmware_update - Missing key parameters  %s " % (data), x.get("NwkId") if isinstance(x, dict) else None, _context)
            _response["Data"] = json.dumps({"Error": "Missing attributes"}, sort_keys=True)
            return _response

    self.logging("Debug", "rest_ota_firmware_update - data: %s" % (data))

    # One {"NwkId", "Status", "Reason"} per device: the WebUI can tell which requests were rejected
    results = self.OTA.restapi_firmware_update(data) if self.OTA else []

    action = {"Name": "OTA requested.", "TimeStamp": int(time()), "Results": results or []}
    _response["Data"] = json.dumps(action, sort_keys=True)
    return _response


def rest_ota_firmware_cancel(self, _response, parameter):
    """Cancel the queued or running firmware update of one device, from the WebUI.

    Answers {"Name", "TimeStamp", "Results": [{"NwkId", "Status": "Cancelled" | "Rejected", "Reason"}]},
    the shape of the PUT answer.
    """
    if len(parameter) != 1:
        return _response

    nwkid = parameter[0]
    if self.OTA.cancel_current_firmware_update(nwkid):
        result = {"NwkId": nwkid, "Status": "Cancelled", "Reason": None}
    else:
        result = {"NwkId": nwkid, "Status": "Rejected", "Reason": "No firmware update queued or in progress for this device"}

    _response["Data"] = json.dumps({"Name": "OTA cancelled.", "TimeStamp": int(time()), "Results": [result]}, sort_keys=True)
    return _response


def rest_ota_firmware_available(self, verb, data, parameters):
    """The newer firmware found in the online indexes and still to download: one whose file is
    already in OTAFirmware/ is left out, the update is then started from Admin > Firmware."""

    _response = prepResponseMessage(self, setupHeadersResponse())
    _response["Headers"]["Content-Type"] = "application/json; charset=utf-8"

    if verb == "GET":
        if self.OTA:
            # A firmware file dropped into OTAFirmware/ leaves the list without restarting the plugin
            self.OTA.rescan_firmware_folders()

        _fwAvail = []
        # Iterate over devices
        for device_key, device_data in self.ListOfDevices.items():
            # Skip processing for device with key "0000"
            if device_key == "0000":
                continue

            ota_update = device_data.get("OTAUpdate")
            if ota_update is None:
                continue

            # One entry per image type. Older plugins stored the image type as an int, so
            # after a restart the same firmware could sit under both 1249 and "1249"; the key
            # written last comes last, and wins.
            ota_update = {str(fwtype): update_info for fwtype, update_info in ota_update.items()}

            # Retrieve device-level information
            zdevice_name = device_data.get("ZDeviceName")
            model = device_data.get("Model", "Unknown")
            manufacturer_name = device_data.get("Manufacturer Name", "Unknown")
            manufacturer_id = device_data.get("Manufacturer", "Unknown")
            ieee = device_data.get("IEEE", "Unknown")

            # Process firmware updates
            for fwtype, update_info in ota_update.items():
                current_version = update_info.get("currentversion", "N/A")
                newest_version = update_info.get("newestversion", "N/A")
                url = update_info.get("url", "N/A")

                if self.OTA and self.OTA.restapi_firmware_downloaded(device_key, fwtype, newest_version):
                    continue

                device = {
                    'nwkid': device_key,
                    'zdevicename': zdevice_name,
                    'model': model,
                    'manufacturername': manufacturer_name,
                    'manufacturerid': manufacturer_id,
                    'ieee': ieee,
                    'fwtype': fwtype,
                    'currentversion': current_version,
                    'newestversion': newest_version,
                    'url': url,
                }

                self.logging("Debug", f"Processing OTA update for {zdevice_name}: {device}")
                _fwAvail.append(device)

        # Log collected firmware availability information
        self.logging("Debug", f"Collected OTA firmware availability: {_fwAvail}")

        # Include firmware data in the response
        _response["Data"] = json.dumps(_fwAvail, sort_keys=True)

    return _response
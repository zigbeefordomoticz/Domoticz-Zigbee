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



from Modules.casaia import CASAIA_MANUF_CODE, casaiaReadRawAPS
from Modules.domoMaj import MajDomoDevice
from Modules.heiman import heimanReadRawAPS
from Modules.ias_ace_commands import handle_ias_ace_command
from Modules.ikeaTradfri import ikea_openclose_remote, ikeaReadRawAPS
from Modules.legrand_netatmo import legrandReadRawAPS
from Modules.livolo import livoloReadRawAPS
from Modules.lumi import lumiReadRawAPS
from Modules.orvibo import orviboReadRawAPS
from Modules.philips import philipsReadRawAPS
from Modules.pollControl import receive_poll_cluster
from Modules.schneider_wiser import schneiderReadRawAPS
from Modules.tuya import tuyaReadRawAPS
from Modules.tuyaTools import tuya_manufacturer_device
from Modules.zosungIR import zosung_ir_read_raw_aps

# Requires Zigate firmware > 3.1d
def sonoff_read_raw_aps(self, Devices, srcnwkid, srcep, cluster, dstnwkid, dstep, payload):
    # Imported lazily: DevicesModules pulls in every custom_* module, keep it out of the startup import chain
    from DevicesModules.custom_sonoff import sonoffReadRawAPS
    sonoffReadRawAPS(self, Devices, srcnwkid, srcep, cluster, dstnwkid, dstep, payload)


CALLBACK_TABLE = {
    # Manuf : ( callbackDeviceAwake_xxxxx function )
    "117c": ikeaReadRawAPS,
    "105e": schneiderReadRawAPS,
    "1021": legrandReadRawAPS,
    "120b": heimanReadRawAPS,
    "115f": lumiReadRawAPS,
    "100b": philipsReadRawAPS,
    "1002": tuyaReadRawAPS,
    "1286": sonoff_read_raw_aps,
    CASAIA_MANUF_CODE: casaiaReadRawAPS,
}

CALLBACK_TABLE2 = {
    # Manufacturer Name
    "IKEA of Sweden": ikeaReadRawAPS,
    "LIVOLO": livoloReadRawAPS,
    "欧瑞博": orviboReadRawAPS,
    "Legrand": legrandReadRawAPS,
    "Schneider": schneiderReadRawAPS,
    "Schneider Electric": schneiderReadRawAPS,
    "LUMI": lumiReadRawAPS,
    "Philips": philipsReadRawAPS,
    "OWON": casaiaReadRawAPS,
    "CASAIA": casaiaReadRawAPS,
    "HEIMAN": heimanReadRawAPS,
    "SONOFF": sonoff_read_raw_aps,
}


def _log_default_response(self, srcnwkid, srcep, cluster, data):
    """ZCL Default Response (general command 0x0b). Payload: command identifier (1 byte), status (1 byte)."""
    command_id = data[:2]
    status = data[2:4]
    log_level = "Debug" if status == "00" else "Log"
    self.log.logging( "inRawAPS", log_level, "inRawAps %s/%s Cluster %s Default Response to command 0x%s, status 0x%s" % (
        srcnwkid, srcep, cluster, command_id, status), srcnwkid, )


def inRawAps( self, Devices, srcnwkid, srcep, cluster, dstnwkid, dstep, Sqn, GlobalCommand, ManufacturerCode, Command, Data, payload, ):

    """
    This function is called by Decode8002
    """

    if srcnwkid not in self.ListOfDevices:
        self.log.logging( "inRawAPS", "Error", "inRawAps Nwkid: %s Ep: %s Cluster: %s ManufCode: %s Cmd: %s Data: %s not found in ListOfDevices !!" % (
            srcnwkid, srcep, cluster, ManufacturerCode, Command, Data), srcnwkid, )
        return

    self.log.logging( "inRawAPS", "Debug", "inRawAps Nwkid: %s Ep: %s Cluster: %s ManufCode: %s Cmd: %s Data: %s" % (
        srcnwkid, srcep, cluster, ManufacturerCode, Command, Data), srcnwkid, )

    model_name = self.ListOfDevices[srcnwkid].get("Model", "")

    if cluster == "0020":  # Poll Control ( Not implemented in firmware )
        # self.log.logging("inRawAPS","Log","Cluster 0020 -- POLL CLUSTER")
        receive_poll_cluster(self, srcnwkid, srcep, cluster, dstnwkid, dstep, Sqn, ManufacturerCode, Command, Data)
        return

    if cluster == "0019":  # OTA Cluster
        if self.OTA and Command == "01":
            # Query Next Image Request
            self.OTA.query_next_image_request(srcnwkid, srcep, Sqn, Data)
        return

    if cluster == "0500":  # IAS Cluster
        # "00":
        # "01" # inRawAps 56ba/23 Cluster 0500 Manuf: None Command: 01 Data: 0d001510 Payload: 1922010d001510
        # 0x00  Zone Enroll Response
        # 0x01  Initiate Normal Operation Mode
        # 0x02  Initiate Test Mode

        enroll_response_code = Data[:2]
        zone_id = Data[2:4]

        if Command == "00":
            pass

        elif Command == "01":
            pass

        elif Command == "02":
            pass

        return

    if cluster == "0501":  # IAS ACE
        handle_ias_ace_command( self, Devices, srcnwkid, srcep, Sqn, model_name, Command, Data )
        return

    if cluster == "0300":  # Color Control
        if Command == "0a":  # Move to Color Temperature
            color_temp_mired = payload[8:10] + payload[6:8]
            transition_time = payload[12:14] + payload[10:12]
            # self.log.logging("inRawAPS","Log","Move to Color Temp - Command: %s Temp_Mired: %s TransitionTime: %s" %(Command, color_temp_mired, transition_time))
            if model_name == "tint-Remote-white":
                COLOR_SCENE_WHITE = {
                    "022b": "09",
                    "01dc": "10",
                    "01a1": "11",
                    "0172": "12",
                    "00fa": "13",
                    "00c8": "14",
                    "0099": "15",
                }
                if color_temp_mired in COLOR_SCENE_WHITE:
                    MajDomoDevice(self, Devices, srcnwkid, srcep, "0008", COLOR_SCENE_WHITE[color_temp_mired])

        elif Command == "4b":  # Move Color Temperature
            move_mode = payload[6:8]
            rate = payload[10:12] + payload[8:10]
            color_temp_min_mireds = payload[14:16] + payload[12:14]
            color_temp_max_mireds = payload[18:20] + payload[16:18]
            # self.log.logging("inRawAPS","Log","Move Color Temperature - Command: %s mode: %s rate: %s min_mired: %s max_mired: %s" %(
            #    Command, move_mode, rate, color_temp_min_mireds, color_temp_max_mireds))
            if model_name == "tint-Remote-white":
                if move_mode == "01":  # Down
                    MajDomoDevice(self, Devices, srcnwkid, srcep, "0008", "16")

                elif move_mode == "03":  # Up
                    MajDomoDevice(self, Devices, srcnwkid, srcep, "0008", "17")

        elif Command == "47":  # Stop Move Step
            # self.log.logging("inRawAPS","Log","Stop Move Step - Command: %s" %Command)
            if model_name == "tint-Remote-white":
                MajDomoDevice(self, Devices, srcnwkid, srcep, "0008", "18")

        else:
            self.log.logging("inRawAPS", "Log", "Unknown Color Control Command: %s" % Command, srcnwkid)

        return

    if cluster == "0102":  # Window Covering
        if model_name == "TRADFRI openclose remote":
            ikea_openclose_remote(self, Devices, srcnwkid, srcep, Command, Data, Sqn)
            return

        if Command == "00":  # Up/Open
            self.log.logging("inRawAPS", "Log", "Window Covering - Up/Open Command", srcnwkid)

        elif Command == "01":  # Down / Close
            self.log.logging("inRawAPS", "Log", "Window Covering - Down/Close Command", srcnwkid)

        elif Command == "02":  # Stop
            self.log.logging("inRawAPS", "Log", "Window Covering - Stop Command", srcnwkid)

        elif Command == "04":  # Go To Lift Value
            self.log.logging("inRawAPS", "Log", "Window Covering - Go To Lift value Command %s" % Data[0:], srcnwkid)

        elif Command == "05":  # Go To Lift Percentage
            self.log.logging("inRawAPS", "Log", "Window Covering - Go To Lift percentage Command %s" % Data[0:], srcnwkid)

        elif Command == "07":  # Go to Tilt Value
            self.log.logging("inRawAPS", "Log", "Window Covering - Go To Tilt value Command %s" % Data[0:], srcnwkid)

        elif Command == "08":  # Go to Tilt Percentage
            self.log.logging("inRawAPS", "Log", "Window Covering - Go To Tilt percentage Command %s" % Data[0:], srcnwkid)

        else:
            self.log.logging("inRawAPS", "Log", "Unknown Window Covering Command: %s" % Command, srcnwkid)

    if cluster == "0201":  # Thermostat
        if Command == "00":  # Setpoint Raise/Lower
            # Data: 06020100004006a4016c075802400658024006fc036c0764054006
            # Mode ( 0x00 Heat, 0x01 Coll, 0x02 Both) / Amount ( signed 8 bit int)
            self.log.logging( "inRawAPS", "Debug", "inRawAps - Cluster 0201 Command 00 (Setpoint Raise/Lower) Data %s" %Data, srcnwkid)

        elif Command == "01":  # Set Weekly Schedule
            self.log.logging( "inRawAPS", "Debug", "inRawAps - Cluster 0201 Command 01 (Set Weekly Schedule) Data %s" %Data, srcnwkid)

        elif Command == "02":  # Get weekly Schedule
            self.log.logging( "inRawAPS", "Debug", "inRawAps - Cluster 0201 Command 02 (Get weekly Schedule) Data %s" %Data, srcnwkid)

        elif Command == "03":  # Clear Weekly schedule
            self.log.logging( "inRawAPS", "Debug", "inRawAps - Cluster 0201 Command 03 (Clear Weekly schedule) Data %s" %Data, srcnwkid)

        elif Command == "04":  # Get Relay status Log
            self.log.logging( "inRawAPS", "Debug", "inRawAps - Cluster 0201 Command 04 (Get Relay status Log) Data %s" %Data, srcnwkid)

    if "Manufacturer" not in self.ListOfDevices[srcnwkid]:
        return

    manuf = str(self.ListOfDevices[srcnwkid]["Manufacturer"]) if "Manufacturer" in self.ListOfDevices[srcnwkid] else ""
    manuf_name = self.ListOfDevices[srcnwkid]["Manufacturer Name"] if "Manufacturer Name" in self.ListOfDevices[srcnwkid] else ""

    self.log.logging( "inRawAPS", "Debug", "inRawAps Nwkid: %s Ep: %s Cluster: %s ManufCode: %s manuf: %s manuf_name: %s Cmd: %s Data: %s" % (
        srcnwkid, srcep, cluster, ManufacturerCode, manuf, manuf_name, Command, Data), srcnwkid, )

    if (
        cluster in ["ed00", "e004"]
        and manuf in {"1002"}
        and model_name
        in [
            "TS1201-ircode",
        ]
    ):
        zosung_ir_read_raw_aps(self, Devices, srcnwkid, srcep, cluster, payload)
        return

    func = None
    if manuf in CALLBACK_TABLE:
        func = CALLBACK_TABLE[manuf]

    elif manuf_name in CALLBACK_TABLE2:
        func = CALLBACK_TABLE2[manuf_name]

    elif tuya_manufacturer_device(self, srcnwkid):
        func = tuyaReadRawAPS

    elif GlobalCommand and Command == "0b":
        # Default Response from a device with no manufacturer handler (e.g. Profalux answering a Move to Level):
        # nothing to process, only a failure status is worth reporting.
        _log_default_response(self, srcnwkid, srcep, cluster, Data)

    else:
        self.log.logging( "inRawAPS", "Log", "inRawAps %s/%s Cluster %s Manuf: %s/%s Command: %s Data: %s Payload: %s not processed !!!" % (
            srcnwkid, srcep, cluster, manuf, manuf_name, Command, Data, payload), srcnwkid, )

    if func:
        func(self, Devices, srcnwkid, srcep, cluster, dstnwkid, dstep, payload)



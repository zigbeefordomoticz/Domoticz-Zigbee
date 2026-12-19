#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Implementation of Zigbee for Domoticz plugin.
#
# This file is part of Zigbee for Domoticz plugin. https://github.com/zigbeefordomoticz/Domoticz-Zigbee
# (C) 2015-2024
#
# Initial authors: badz & pipiche38
#
# SPDX-License-Identifier:    GPL-3.0 license

"""
    Module: z_IAS.py
    Description: IAS Zone management
"""


import struct
import time

from Modules.bindings import bindDevice
from Modules.sendZigateCommand import raw_APS_request
from Modules.tools import get_and_inc_ZCL_SQN, getEpForCluster, get_deviceconf_parameter_value
from Modules.zigateConsts import ZIGATE_EP
from Zigbee.zclCommands import (zcl_ias_wd_command_squawk,
                                zcl_ias_wd_command_start_warning,
                                zcl_ias_zone_enroll_response,
                                zcl_read_attribute, zcl_write_attribute)
from Zigbee.zdpCommands import zdp_simple_descriptor_request

# Synopsys
#

# Auto-Enroll-Response ( CasaIA/Owon)
# -------------------------
#
# Node -> Host : Simple Desc riptor Request Response
#   - If 0x0500 in then Host -> Node :  Read Attribute Request ( 0x0500 / 0x0000, 0x0001, 0x0002 )
#
# Node -> Host Receiving the Read Attribute Response on 0x0500 / 0x0000, 0x0001, 0x0002 )
#              if ZoneState: Note Enrolled ( 0x0000 )
#                       Host -> Node :  Write Attribute IAS_CIE ( 0x0500 / 0x0010 )
#
# Node -> Host : Receiving ZCL IAS Zone: Zone Enrollement Request ( 0x0500 - Command 0x01 )
# Host -> Node : Send ZCL IAS Zone: Zone Enrollment Response ( 0x0500 - Command 0x00 with Status = 0x00 ; Zone Id: 0x01
#
# Host -> Node :  Read Attribute Request ( 0x0500 / 0x0000, 0x0001, 0x0002 )

# A Match_Desc_rsp received later than this (seconds) is not taken for an answer to our request
MATCH_DESC_REQUEST_LIFETIME = 300

ENROLL_RESPONSE_OK_CODE = 0x00
# Status of an Ep once its Zone Enroll Response is sent. It becomes "Enrolled" when the device reports
# ZoneState 0x01 (IAS_CIE_service_discovery_response): the response can be lost, a sleepy device can miss it.
ENROLL_RESPONSE_SENT = "Enroll Response sent"
ZONE_ID = 0x00

IAS_ATTRIBUT_ZONE_STATE = "0000"
IAS_ATTRIBUT_ZONE_TYPE = "0001"
IAS_ATTRIBUT_ZONE_STATUS = "0002"

ZONE_STATE = {
    '00': 'Not enrolled',
    '01': 'Enrolled'
}

ZONE_TYPE = {
    '0000': 'Standard CIE 0x000d Motion sensor',
    '0015': 'Contact switch',
    '0016': 'Door/Window handle',
    '0028': 'Fire sensor',
    '002a': 'Water sensor',
    '002b': 'Carbon Monoxide (CO) sensor',
    '002c': 'Personal emergency device',
    '002d': 'Vibration/Movement sensor',
    '010f': 'Remote Control',
    '0115': 'Key fob 0x021d Keypad',
    '021d': 'Keypad',
    '0225': 'Standard Warning Device',
    '0226': 'Glass break sensor',
    '0229': 'Security repeater',
    'ffff': 'Invalid Zone type'
}


STROBE_LEVEL = {"Low": 0x00, "Medium": 0x01}

SIRENE_MODE = ("both", "siren", "strobe", "stop")

WARNING_DEVICE_MODES = {
    "both": (0x01, 0x01),
    "siren": (0x00, 0x01),
    "stop": (0x00, 0x00),
    "strobe": (0x01, 0x00)
}

SIREN_MODES = {
    "both": (STROBE_LEVEL["Low"], 0x02, 0x01),
    "siren": (0x00, 0x00, 0x02),
    "stop": (0x00, 0x00, 0x00),
    "strobe": (STROBE_LEVEL["Low"], 0x01, 0x00)
}

strobe_mode = 0x00


class IAS_Zone_Management:
    
    def __init__(self, pluginconf, ZigateComm, ListOfDevices, IEEE2NWK, DeviceConf, log, zigbee_communitation, FirmwareVersion, readZclClusters, pairing_in_progress, ZigateIEEE=None):
        self.ListOfDevices = ListOfDevices
        self.IEEE2NWK = IEEE2NWK
        self.DeviceConf = DeviceConf
        self.ControllerLink = ZigateComm
        self.ControllerIEEE = None
        if ZigateIEEE:
            self.ControllerIEEE = ZigateIEEE
        self.pluginconf = pluginconf
        self.log = log
        self.zigbee_communication = zigbee_communitation
        self.readZclClusters = readZclClusters
        self.FirmwareVersion = FirmwareVersion
        self.pairing_in_progress = pairing_in_progress
        # Our Match_Desc_req on cluster 0x0500 waiting for a response. ( NwkId, SQN ): time of the request
        self.match_desc_requests = {}


    def logging(self, logType, message, nwkid=None, context=None):
        self.log.logging("IAS", logType, message, nwkid, context)


    def setZigateIEEE(self, ZigateIEEE):
        self.logging("Debug", f"setZigateIEEE - Set Zigate IEEE: {ZigateIEEE}")
        self.ControllerIEEE = ZigateIEEE


    def match_descriptor_request_sent(self, nwkid, sqn):
        # To be called before the Match_Desc_req is sent, so that the response cannot come first
        now = time.time()
        for key, sent_at in list(self.match_desc_requests.items()):
            if now - sent_at > MATCH_DESC_REQUEST_LIFETIME:
                self.match_desc_requests.pop(key, None)
        self.match_desc_requests[(nwkid, sqn)] = now


    def is_match_descriptor_response_expected(self, nwkid, sqn):
        # A Match_Desc_rsp does not tell which cluster was asked for, only the SQN links it to our request.
        # One request, one response: the request is forgotten, and a copy of the response is not expected.
        sent_at = self.match_desc_requests.pop((nwkid, sqn), None)
        return sent_at is not None and time.time() - sent_at <= MATCH_DESC_REQUEST_LIFETIME


    def IAS_write_CIE_after_match_descriptor( self, nwkid, ep):
        set_IAS_CIE_Address(self, nwkid, ep)


    def IAS_device_enrollment(self, NwkId):
        # This is coming from the plugin.
        # Let's see first if anything has to be done
        _model_name = self.ListOfDevices[NwkId].get("Model", "")
        if (
            get_deviceconf_parameter_value(self, _model_name, "CIE_NOT_TRIGGER_ENROLMENT")
            or _model_name in ("MOSZB-140", "SMSZB-120")
            ):
            self.logging("Log", f"IAS device Enrollment for {NwkId} skipped as Frient/Develco device - Model: {_model_name} ", NwkId)
            # Frient trigger itself the Device Enrollment
            return
        
        self.force_IAS_registration_if_needed( NwkId)

        ias_ep_list = getEpForCluster(self, NwkId, "0500", strict=True)
        self.logging("Debug", f"IAS device Enrollment for {NwkId} on {ias_ep_list}, type: {type(ias_ep_list)} ", NwkId)
        self.logging("Debug", "IAS_EP_LIST: %s" %str(ias_ep_list), NwkId)
        if not ias_ep_list:
            return

        if is_device_enrollment_completed(self, NwkId):
            self.logging("Log", f"IAS device Enrollment for {NwkId} already completed", NwkId)
            return

        self.logging("Debug", f"IAS device Enrollment for {NwkId} on {ias_ep_list}, type: {type(ias_ep_list)} ", NwkId)
        if "IAS" not in self.ListOfDevices[ NwkId ]:
            self.ListOfDevices[NwkId]["IAS"] = {}
        if "Auto-Enrollment" not in self.ListOfDevices[NwkId]["IAS"]:
            self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"] = {}
        if "Status" not in self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]:

            self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Status"] = "Enrollment In Progress"
        if "Ep" not in self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]:
            self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Ep"] ={}

        if self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Status"] == "Enrolled":
            return

        self.logging("Debug", f"IAS device Enrollment for {NwkId} - IAS_EP: {ias_ep_list}, Ep: {self.ListOfDevices[NwkId]['IAS']['Auto-Enrollment']['Ep']}", NwkId)
        for ep in list(ias_ep_list):
            self.logging("Debug", f"IAS device Enrollment for {NwkId} - Checking Ep: {ep}", NwkId)
            if self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Ep"] != {} and ep in self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Ep"]:
                continue

            self.logging("Debug", f"IAS device Enrollment for {NwkId} - start Enrollment on Ep: {ep}", NwkId)
            self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Ep"][str(ep)] = {"Status": "Service Discovery", "TimeStamp": time.time()}
            IAS_CIE_service_discovery( self, NwkId, str(ep))

        if is_device_enrollment_completed(self, NwkId):
            self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Status"] = "Enrolled"


    def force_IAS_registration_if_needed(self, NwkId):
        # Usally call when Model Name is define, so we can immediatly check if CIE needs to be writen on the device
        # This has been required for Lidl PIR

        if "Param" not in self.ListOfDevices[NwkId] or "ForceIASRegistrationEp" not in self.ListOfDevices[NwkId]["Param"]:
            return

        Epout = self.ListOfDevices[NwkId]["Param"]["ForceIASRegistrationEp"]
        self.logging("Log", f"setZigateIEEE - Set Zigate IEEE: {self.ControllerIEEE}", NwkId)
        set_IAS_CIE_Address(self, NwkId, Epout)
        del self.ListOfDevices[NwkId]["Param"]["ForceIASRegistrationEp"]


    def IAS_CIE_service_discovery_response(self, NwkId, ep, Data):
        self.logging("Debug", f"IAS device Enrollment for {NwkId} - received a Read Attribute Response on Discovery Request for Ep: {ep}", NwkId)
        attributes = retreive_attributes(self, Data)
        self.logging("Debug", f"         Attributes : {attributes}", NwkId)

        zone_state_attr = attributes.get(IAS_ATTRIBUT_ZONE_STATE, {})
        zone_state_status = zone_state_attr.get("Status")

        if zone_state_status is None:
            self.logging("Debug", f"IAS device Enrollment for {NwkId} - Attribute {IAS_ATTRIBUT_ZONE_STATE} not found in {attributes}", NwkId)
            return

        if zone_state_status != "00":
            self.logging("Debug", f"IAS device Enrollment for {NwkId} - Attribute {IAS_ATTRIBUT_ZONE_STATE} Status: {zone_state_status}", NwkId)
            return

        zone_state_value = zone_state_attr.get("Value")
        if zone_state_value is None:
            return

        if zone_state_value == "00":
            # Not Enrolled, let's start the process
            self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Ep"][ep]["Status"] = "set IAS CIE Address"
            set_IAS_CIE_Address(self, NwkId, ep)
        elif zone_state_value == "01":
            # Enrolled, let's req the IAS ICE address
            check_IAS_CIE_Address(self, NwkId, ep)
            self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Ep"][ep]["Status"] = "Enrolled"

        if is_device_enrollment_completed(self, NwkId):
            self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Status"] = "Enrolled"


    def IAS_zone_enroll_request(self, NwkId, Ep, ZoneType, sqn):
        self.logging("Debug", f"IAS device Enrollment Request for {NwkId}/{Ep} ZoneType: {ZoneType}", NwkId)

        if NwkId not in self.ListOfDevices:
            return

        if is_device_enrollment_completed(self, NwkId):
            self.logging("Debug", f"IAS device Enrollment Request for {NwkId}/{Ep} ZoneType: {ZoneType} already completed", NwkId)
            IAS_Zone_enrollment_response(self, NwkId, Ep, sqn, ZONE_ID)
            return

        # Receiving an Enrollment Request
        if ( 
            "IAS" not in self.ListOfDevices[ NwkId ]
            or "Auto-Enrollment" not in self.ListOfDevices[ NwkId ]["IAS"]
            or "Ep" not in self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"] 
            or Ep not in self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]["Ep"]
            or self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]["Ep"][ Ep ]["Status"] != "Wait for Enrollment request"
        ):
            # We are receiving a spontenous Enrollment Request (Frient/Develco)
            # Process will be fast and Quick
            if "IAS" not in self.ListOfDevices[ NwkId ]:
                self.ListOfDevices[ NwkId ]["IAS"] = {}
            if "Auto-Enrollment" not in self.ListOfDevices[ NwkId ]["IAS"]:
                self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"] = {"Status": {}}
            if "Ep" not in self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]:
                self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]["Ep"] = {}
            if Ep not in self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]["Ep"]:
                self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]["Ep"][ Ep ] = {}

            # We are may be in an Auto-Enrollment by the device ( Frient )
            self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]["Ep"][ Ep ]["Status"] = ENROLL_RESPONSE_SENT
            self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]["Ep"][ Ep ]["ZoneId"] = "%02x" %ZONE_ID
            IAS_Zone_enrollment_response(self, NwkId, Ep, sqn, ZONE_ID)
            check_IAS_CIE_Address(self, NwkId, Ep)
            IAS_CIE_service_discovery( self, NwkId, Ep)
            if Ep not in self.ListOfDevices[NwkId]["Ep"] or self.ListOfDevices[NwkId]["Ep"][ Ep ] in ( "", {}):
                # If we get the enrollment at the begin, it will then define the End Point, and we won't request it
                zdp_simple_descriptor_request(self, NwkId, Ep)
            
            bindDevice(self, self.ListOfDevices[ NwkId ]['IEEE'], Ep, "0500")
            if is_device_enrollment_completed(self, NwkId):
                self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Status"] = "Enrolled2"
            return

        if self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]["Ep"][ Ep ]["Status"] in ( "Enrolled", "Enrolled2"):
            self.logging("Debug", f"IAS device Enrollment Request for {NwkId}/{Ep} already Enrolled !!!", NwkId)
            check_IAS_CIE_Address(self, NwkId, Ep)
            return
        
        self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]["Ep"][ Ep ]["Status"] = ENROLL_RESPONSE_SENT
        self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]["Ep"][ Ep ]["ZoneId"] = "%02x" %ZONE_ID
        IAS_Zone_enrollment_response(self, NwkId, Ep, sqn, ZONE_ID)
        check_IAS_CIE_Address(self, NwkId, Ep)
        IAS_CIE_service_discovery( self, NwkId, Ep)
        bindDevice(self, self.ListOfDevices[ NwkId ]['IEEE'], Ep, "0500")
        if is_device_enrollment_completed(self, NwkId):
            self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Status"] = "Enrolled"


    def IAS_zone_enroll_request_response(self, NwkId, Ep, EnrollResponseCode, ZoneId):
        self.logging("Debug", f"IAS device Enrollment Request Response for {NwkId}/{Ep} Response: {EnrollResponseCode} ZoneId: {ZoneId}", NwkId)
        if ( 
            NwkId not in self.ListOfDevices 
            and "IAS" not in self.ListOfDevices[ NwkId ] 
            and "Auto-Enrollment" not in self.ListOfDevices[ NwkId ]["IAS"] 
            and "Ep" not in self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"] 
            and Ep not in self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]["Ep"]
        ):
            self.logging("Error", f"IAS device Enrollment Request Response for {NwkId}/{Ep} Response: {EnrollResponseCode} ZoneId: {ZoneId}", NwkId)
            return
        
        if EnrollResponseCode == "%02x" %ENROLL_RESPONSE_OK_CODE:
            self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]["Ep"][ Ep ]["Status"] = "Enrolled"
        if is_device_enrollment_completed(self, NwkId):
            self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Status"] = "Enrolled"
            self.ListOfDevices[NwkId]["IAS"]["ZoneId"] = ZoneId

    def IAS_CIE_write_response(self, NwkId, Ep, Status):
        # We are receiving a Write Attribute response
        self.logging("Debug", f"IAS CIE write Response for {NwkId}/{Ep}  Status: {Status}", NwkId)

        def _get_enrollment_ep():
            return (
                self.ListOfDevices
                .get(NwkId, {})
                .get("IAS", {})
                .get("Auto-Enrollment", {})
                .get("Ep", {})
                .get(Ep)
            )

        enrollment_ep = _get_enrollment_ep()

        if enrollment_ep is None:
            self.logging("Debug", f"IAS CIE write Response for {NwkId}/{Ep} but not expected (missing path)", NwkId)
            return

        if enrollment_ep.get("Status") != "set IAS CIE Address":
            self.logging("Debug", f"IAS CIE write Response for {NwkId}/{Ep} but not expected "
                                   f"(unexpected status: {enrollment_ep.get('Status')!r})", NwkId)
            return

        # We got the confirmation. Now we have to wait for the Enrollment Request
        if Status == "00":
            self.logging("Debug", f"IAS CIE write Response for {NwkId}/{Ep}  Waiting for Enrollment request", NwkId)
            enrollment_ep["Status"] = "Wait for Enrollment request"


    def IASWD_enroll(self, NwkId, Epout):
        data_type = "%02X" % 0x21
        data = "%04X" % 0xFFFE
        zcl_write_attribute( self, NwkId, ZIGATE_EP, Epout, "0502", "00", "0000", "0000", data_type, data, ackIsDisabled=False )


    def IAS_WD_Maximum_duration(self, NwkId, Epout, duration):
        data_type = "21"
        duration = "%04x" %duration
        zcl_write_attribute( self, NwkId, ZIGATE_EP, Epout, "0502", "00", "0000", "0000", data_type, duration, ackIsDisabled=False )


    def write_IAS_WD_Squawk(self, NwkId, ep, SquawkMode):
        SQUAWKMODE = {"disarmed": 0b00000000, "armed": 0b00000001}

        if SquawkMode not in SQUAWKMODE:
            self.logging("Error", "_write_IAS_WD_Squawk - %s/%s Unknown Squawk Mode: %s" % (NwkId, ep, SquawkMode), NwkId)

        self.logging(
            "Debug",
            "write_IAS_WD_Squawk - %s/%s - Squawk Mode: %s >%s<" % (NwkId, ep, SquawkMode, SQUAWKMODE[SquawkMode]), NwkId,
        )
        if SquawkMode == 'disarmed':
            squawk_mode = 0x01
            strobe = 0x00
            squawk_level = 0x00
            
        elif SquawkMode == 'armed':
            squawk_mode = 0x00
            strobe = 0x01
            squawk_level = 0x01
        
        zcl_ias_wd_command_squawk(self, ZIGATE_EP, ep, NwkId, squawk_mode, strobe, squawk_level, ackIsDisabled=False)


    def warningMode(self, NwkId, ep, mode="both", siren_level=0x01, warning_duration=0x01, strobe_duty=0x32, strobe_level=0x00):
        self.logging("Debug", f"warningMode {mode} {siren_level} {warning_duration} {strobe_duty} {strobe_level}", NwkId)
        
        if mode in ( "siren", "both") and "Param" in self.ListOfDevices[ NwkId ] and "sirenLevel" in self.ListOfDevices[ NwkId ]["Param"]:
            siren_level = self.ListOfDevices[ NwkId ]["Param"]["sirenLevel"]  

        if mode in ( "strobe", "both") and "Param" in self.ListOfDevices[ NwkId ] and "strobeDutyCycle" in self.ListOfDevices[ NwkId ]["Param"]:    
            strobe_duty = self.ListOfDevices[ NwkId ]["Param"]["strobeDutyCycle"] 
    
        strobe_mode, warning_mode, strobe_level, warning_duration = ias_sirene_mode( self, NwkId , mode , warning_duration)
        
        self.logging("Debug", f"warningMode - Mode: {warning_mode}, Duration: {warning_duration}, Duty: {strobe_duty}, Level: {strobe_level}", NwkId)

        zcl_ias_wd_command_start_warning(self, ZIGATE_EP, ep, NwkId, warning_mode, strobe_mode, siren_level, warning_duration, strobe_duty, strobe_level, groupaddrmode=False, ackIsDisabled=False)


    def siren_both(self, NwkId, ep):
        self.logging("Debug", "Device Alarm On ( Siren + Strobe)", NwkId)
        self.warningMode(NwkId, ep, "both")


    def siren_only(self, NwkId, ep):
        self.logging("Debug", "Device Alarm On (Siren)", NwkId)
        self.warningMode(NwkId, ep, "siren")


    def strobe_only(self, NwkId, ep):
        self.logging("Debug", "Device Alarm On ( Strobe)", NwkId)
        self.warningMode(NwkId, ep, "strobe")


    def alarm_on(self, NwkId, ep):
        self.siren_both(NwkId, ep)

    def alarm_off(self, NwkId, ep):
        self.logging("Debug", "Device Alarm Off", NwkId)
        self.warningMode(NwkId, ep, "stop")

    def iaswd_develco_warning(self, NwkId, ep, sirenonoff):

        if sirenonoff not in ( "00", "01"):
            return 

        cmd = "00"
        Cluster = "0502"
        cluster_frame = 0b00010001
        sqn = get_and_inc_ZCL_SQN(self, NwkId)

        # Warnindg mode , Strobe, Sirene Level
        if "Param" not in self.ListOfDevices[ NwkId ] or "AlarmDuration" not in self.ListOfDevices[ NwkId ]["Param"]:
            warningduration = 0x0a
        else:
            warningduration = int(self.ListOfDevices[ NwkId ]["Param"]["AlarmDuration"])

        payload = "%02x" % cluster_frame + sqn + cmd + sirenonoff + "%04x" %struct.unpack(">H", struct.pack("H", warningduration))[0]
        raw_APS_request(self, NwkId, ep, Cluster, "0104", payload, zigpyzqn=sqn, zigate_ep=ZIGATE_EP, ackIsDisabled=False)
        return sqn


def ias_sirene_mode( self, NwkId , mode, warning_duration ):
    self.logging("Debug", f"ias_sirene_mode - {NwkId} Mode: {mode}, Duration: {warning_duration}", NwkId)
    
    strobe_mode = warning_mode = strobe_level = 0x00

    if self.ListOfDevices[NwkId].get("Model") == "WarningDevice":
        strobe_mode, warning_mode = WARNING_DEVICE_MODES.get(mode, (0x00, 0x00))

    elif mode in SIRENE_MODE:
        strobe_level, strobe_mode, warning_mode = SIREN_MODES.get(mode, (0x00, 0x00, 0x00))

    self.logging("Debug", f"ias_sirene_mode - before checking param {NwkId} warning_mode: {warning_mode}, strobe_mode: {strobe_mode}, strobe_level: {strobe_level}", NwkId)
    if "Param" in self.ListOfDevices[NwkId]:
        if "alarmDuration" in self.ListOfDevices[NwkId]["Param"]:
            warning_duration = int(self.ListOfDevices[NwkId]["Param"]["alarmDuration"])

        if mode == "strobe" and "alarmStrobeCode" in self.ListOfDevices[NwkId]["Param"]:
            strobe_mode = int(self.ListOfDevices[NwkId]["Param"]["alarmStrobeCode"])

        if mode in ("siren","both") and "alarmSirenCode" in self.ListOfDevices[NwkId]["Param"]:
            warning_mode = int(self.ListOfDevices[NwkId]["Param"]["alarmSirenCode"])

        if mode in ("strobe", "both") and "strobeLevel" in self.ListOfDevices[ NwkId ]["Param"]:
            strobe_level = self.ListOfDevices[ NwkId ]["Param"]["strobeLevel"]
            
        self.logging("Debug", f"ias_sirene_mode - after checking param {NwkId} warning_mode: {warning_mode}, strobe_mode: {strobe_mode}, strobe_level: {strobe_level}, warning_duration: {warning_duration}", NwkId)     

    return strobe_mode, warning_mode, strobe_level, warning_duration


def format_list_attributes( self, ListOfAttributes):
    if not isinstance(ListOfAttributes, list):
        # We received only 1 attribute
        Attr = "%04x" % (ListOfAttributes)
        lenAttr = 1
    else:
        lenAttr = len(ListOfAttributes)
        Attr = "".join("%04x" % (x) for x in ListOfAttributes)
    return lenAttr, Attr

# Host -> Node
        
def set_IAS_CIE_Address(self, NwkId, Epout):
    # If the IAS CIE determines it wants to enroll the IAS Zone server, 
    # it SHALL send a Write Attribute command on the IAS Zone server’s IAS_CIE_Address attribute with its IEEE address.
    self.logging("Debug", f"Write Attribute command on the IAS Zone server’s IAS_CIE_Address for {NwkId}/{Epout}", NwkId)
    if not self.ControllerIEEE:
        self.logging("Error", "readConfirmEnroll - Zigate IEEE not yet known", NwkId)
        return
    cluster_id = "%04x" % 0x0500
    attribute = "%04x" % 0x0010
    data_type = "F0"  # ZigBee_IeeeAddress = 0xf0
    data = str(self.ControllerIEEE)
    zcl_write_attribute( self, NwkId, ZIGATE_EP, Epout, cluster_id, "00", "0000", attribute, data_type, data, ackIsDisabled=False )
  
  
def check_IAS_CIE_Address(self, NwkId, Epout):
    self.logging("Debug", f"Request IAS CIE Address of the device {NwkId}/{Epout}", NwkId)
    lenAttr, attributes = format_list_attributes( self, 0x010)
    zcl_read_attribute(self, NwkId, ZIGATE_EP, Epout, "0500", "00", "00", "0010", lenAttr, attributes, ackIsDisabled=False)


def IAS_CIE_service_discovery( self, NwkId, Epout):
    # IAS CIE MAY perform service discovery
    # request Zone Information
    self.logging("Debug", f"IAS CIE service discovery, look for Zone Information {NwkId}/{Epout}", NwkId)
    if not self.ControllerIEEE:
        self.logging("Error", "readConfirmEnroll - Zigate IEEE not yet known", NwkId)
        return
    lenAttr, attributes = format_list_attributes( self, [0x0000, 0x0001, 0x0002])
    zcl_read_attribute(self, NwkId, ZIGATE_EP, Epout, "0500", "00", "00", "0000", lenAttr, attributes, ackIsDisabled=False)


def IAS_Zone_enrollment_response(self, NwkId, Ep, sqn, ZoneID):
    # On receipt, the IAS Zone server SHALL change its ZoneState attribute to 0x01 (enrolled).
    # The Ep is taken as enrolled only when the device reports it, see ENROLL_RESPONSE_SENT.
    self.logging("Debug", f"IAS Zone_enroll_response for {NwkId}/{Ep}", NwkId)
    if not self.ControllerIEEE:
        self.logging("Error", "IASZone_enroll_response_zoneIDzoneID - Zigate IEEE not yet known", NwkId)
        return
    zcl_ias_zone_enroll_response(self, NwkId, ZIGATE_EP, Ep, "%02x" %ENROLL_RESPONSE_OK_CODE, "%02x" %ZoneID, sqn=sqn, ackIsDisabled=False)


def retreive_attributes(self, MsgData):
    
    attributes ={}
    idx = 12
    while idx < len(MsgData):
        MsgAttrID = MsgAttStatus = MsgAttType = MsgAttSize = MsgClusterData = ""
        MsgAttrID = MsgData[idx : idx + 4]
        attributes[ MsgAttrID ] = {}
        idx += 4
        MsgAttStatus = MsgData[idx : idx + 2]
        attributes[ MsgAttrID ]["Status"] = MsgAttStatus
        idx += 2
        if MsgAttStatus == "00":
            MsgAttType = MsgData[idx : idx + 2]
            idx += 2
            MsgAttSize = MsgData[idx : idx + 4]
            idx += 4
            size = int(MsgAttSize, 16) * 2
            MsgClusterData = MsgData[idx : idx + size]
            attributes[ MsgAttrID ]["Value"] = MsgClusterData
            idx += size
        elif len(MsgData[idx:]) == 6:
            # crap, lets finish it
            self.logging("Debug", "Crap Data: %s len: %s" %(MsgData[idx:], len(MsgData[idx:])))
            idx += 6
    
    return attributes


def is_device_enrollment_completed(self, NwkId):
    
    if "IAS" not in self.ListOfDevices[NwkId]:
        return False
    if "Auto-Enrollment" not in self.ListOfDevices[NwkId]["IAS"]:
        return False
    if "Ep" not in self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]:
        return False
    if "Status" in self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"] and self.ListOfDevices[ NwkId ]["IAS"]["Auto-Enrollment"]["Status"] == "Enrolled":
        return True

    return not any(("Status" in self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Ep"][x] and self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Ep"][x]["Status"] not in ("Enrolled", "Enrolled2")) for x in self.ListOfDevices[NwkId]["IAS"]["Auto-Enrollment"]["Ep"])

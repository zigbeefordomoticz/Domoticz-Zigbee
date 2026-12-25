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
import os
import struct
import time

from Modules.basicOutputs import write_attribute
from Modules.casaiaFeed import CASAIA_FEED
from Modules.domoMaj import MajDomoDevice
from Modules.sendZigateCommand import raw_APS_request
from Modules.tools import (get_and_inc_ZCL_SQN, is_ack_tobe_disabled,
                           retreive_cmd_payload_from_8002)
from Modules.tools_log import device_for_log
from Modules.zigateConsts import ZIGATE_EP

CASAIA_MANUF_CODE = "113c"
CASAIA_MANUF_CODE_BE = "3c11"
CASAIA_AC201_CLUSTER = "ffad"
CASAIA_AC211_CLUSTER = "ffac"
CASAIA_CONFIG_FILENAME = "Casa.ia.json"
DEFAULT_IRCODE = "28"

DEVICE_TYPE = "00"
DEVICE_ID = "01"

# One-key pairing: the device listens to the A/C remote, and answers with the pairing codes matching it.
# Commands and payloads as published in zigbee-herdsman-converters, src/devices/owon.ts (AC221)
ONE_KEY_PAIRING_CLUSTERS = {
    "AC201A": CASAIA_AC201_CLUSTER,
    "AC221": CASAIA_AC211_CLUSTER,
    "CAC221": CASAIA_AC211_CLUSTER,
}
ONE_KEY_PAIRING_CMD = "52"
ONE_KEY_PAIRING_RESULT_CMD = "80"
ONE_KEY_PAIRING_ACTIONS = {"start": "01", "stop": "00"}

# Last one-key pairing of each device, by IEEE. In memory only: nothing is added to the device database.
ONE_KEY_PAIRING_STATE = {}

IR_CODE_SEARCH_CLUSTERS = {
    "AC201A": CASAIA_AC201_CLUSTER,
    "AC211": CASAIA_AC211_CLUSTER,
    "AC221": CASAIA_AC211_CLUSTER,
    "CAC221": CASAIA_AC211_CLUSTER,
}
IR_CODE_LIST_MODELS = ("AC201A",)
IR_CODE_LIST_CMD = "50"
IR_CODE_LIST_STATUS_CMD = "70"
IR_CODE_LIST_BRAND = "0100"
IR_CODE_LIST_GROUP = "01"
IR_CODE_LIST_AUTO = "00"
IR_CODE_LIST_MAX = 30
IR_CODE_LIST_LAST_CODE = 1200
IR_CODE_LIST_ENDED = "03"
IR_CODE_LIST_STATUS = {
    "00": "exited",
    "01": "running",
    "02": "paused",
    "03": "ended",
    "04": "ended",
    "05": "ended",
}
IR_CODE_SEARCH_CMD = "40"
IR_CODE_SEARCH_STATUS_CMD = "60"
IR_CODE_SEARCH_ACTIONS = {
    "start": 0xE000,
    "stop": 0xF000,
    "previous": 0xF001,
    "resume": 0xF002,
    "next": 0xF003,
    "save": 0xF004,
    "cancel": 0xF005,
}
IR_CODE_SEARCH_REVERSED_STEPS = {"AC201A": {"previous": "next", "next": "previous"}}
IR_CODE_SEARCH_STATUS = {
    "00": "exited",
    "02": "running",
    "03": "paused",
    "05": "running",
    "06": "paused",
    "23": "ended",
    "26": "ended",
}
IR_CODE_SEARCH_DENIED = "70"
IR_CODE_SEARCH_CONFIRMED_BY = {
    "start": "running",
    "resume": "running",
    "stop": "paused",
    "save": "exited",
    "cancel": "exited",
}
IR_CODE_SEARCH_STATE = {}

# Pairing
# Hub               Device
# Cmd Data          Cmd Data
# 0x00 00    --->
#            <---   0x00 0001ffff02ffff03ffff04ffff05ffff
# 0x11 00    --->
#            <---   0x11 000000
# 0x12 000000 --->
#             <---  0x12 0000000000
# 0x06 000000 --->
#             <---  0x06 0000000000


# Sending IR Code
# 0x01 00014d03 -->
#
AC201_COMMAND = {
    "Off": "0100",  # Ok 6/11
    "On": "0101",  # Ok 6/11
    "Cool": "0103",  # Ok 6/11
    "Heat": "0104",  # Ok 6/11
    "Fan": "0107",  # Ok 7/11
    "Dry": "0108",  # Ok 7/11
    "HeatSetpoint": "02",  # Heat Setpoint Ok 7/11
    "CoolSetpoint": "03",  # Cool Setpoint Ok 7/11
    "FanLow": "0401",  # Ok 6/11
    "FanMedium": "0402",  # Ok 6/11
    "FanHigh": "0403",  # Ok 6/11
    "FanAuto": "0405",  # Ok 6/11
}


def pollingCasaia(self, NwkId):
    # This fonction is call if enabled to perform any Manufacturer specific polling action
    # The frequency is defined in the pollingSchneider parameter (in number of seconds)
    if "Model" in self.ListOfDevices[NwkId] and self.ListOfDevices[NwkId]["Model"] == "AC201A":
        self.log.logging("CasaIA", "Debug", "pollingCasaia %s" % (NwkId), NwkId)
        AC201_read_AC_status_request(self, NwkId)
    return False


def callbackDeviceAwake_Casaia(self, Devices, NwkId, EndPoint, cluster):
    # This is fonction is call when receiving a message from a Manufacturer battery based device.
    # The function is called after processing the readCluster part

    self.log.logging("CasaIA", "Debug", "callbackDeviceAwake_Casaia %s/%s cluster: %s" % (NwkId, EndPoint, cluster), NwkId)


def casaiaReadRawAPS(self, Devices, NwkId, srcEp, ClusterId, dstNWKID, dstEP, MsgPayload):

    self.log.logging(
        "CasaIA",
        "Debug",
        "casaiaReadRawAPS - Nwkid: %s Ep: %s, Cluster: %s, dstNwkid: %s, dstEp: %s, Payload: %s"
        % (NwkId, srcEp, ClusterId, dstNWKID, dstEP, MsgPayload),
        NwkId,
    )

    if NwkId not in self.ListOfDevices:
        self.log.logging(
            "CasaIA",
            "Error",
            "%s not found in Database" % NwkId,
            NwkId,
            {
                "Error code": "CASAIA-READRAW-01",
                "Ep": srcEp,
                "Cluster": ClusterId,
                "Payload": MsgPayload,
                "Known devices": len(self.ListOfDevices),
            },
        )
        return

    if "Model" not in self.ListOfDevices[NwkId]:
        return
    _Model = self.ListOfDevices[NwkId]["Model"]
    (
        default_response,
        GlobalCommand,
        Sqn,
        ManufacturerCode,
        Command,
        Data,
    ) = retreive_cmd_payload_from_8002(MsgPayload)
    if ClusterId in (CASAIA_AC201_CLUSTER, CASAIA_AC211_CLUSTER):
        if GlobalCommand and Command == "0b" and Data[:2] in (IR_CODE_SEARCH_CMD, IR_CODE_LIST_CMD):
            ir_code_search_default_response(self, NwkId, Data)
            return
        if not GlobalCommand and Command == IR_CODE_SEARCH_STATUS_CMD:
            ir_code_search_status(self, NwkId, Data)
            return
        if GlobalCommand and Command == "0b" and Data[:2] == ONE_KEY_PAIRING_CMD:
            one_key_pairing_default_response(self, NwkId, Data)
            return
        if not GlobalCommand and Command == ONE_KEY_PAIRING_CMD:
            one_key_pairing_response(self, NwkId, Data)
            return
        if not GlobalCommand and Command == ONE_KEY_PAIRING_RESULT_CMD:
            one_key_pairing_result(self, NwkId, Data)
            return

    if ClusterId == CASAIA_AC201_CLUSTER:
        # AC201
        if not GlobalCommand and Command == IR_CODE_LIST_CMD:
            ir_code_list_response(self, NwkId, Data)
            return
        if not GlobalCommand and Command == IR_CODE_LIST_STATUS_CMD:
            ir_code_list_status(self, NwkId, Data)
            return

        if Command == "00":
            AC201_read_multi_pairing_response(self, Devices, NwkId, srcEp, Data)

        elif Command == "02":
            AC201_read_AC_status_response(self, Devices, NwkId, srcEp, Data)

        elif Command in ["11", "12"]:
            AC201_read_learned_data_group_status_request(self, NwkId)

    elif ClusterId == CASAIA_AC211_CLUSTER:
        # AC211
        if GlobalCommand:
            return

        if Command == "00":
            AC211_ReadPairingCodeResponse(self, Devices, NwkId, srcEp, Data)

        elif Command == "01":
            AC211_ReadLearnedStatesResponse(self, Devices, NwkId, srcEp, Data)


def casaia_swing_OnOff(self, NwkId, OnOff):

    if "Model" in self.ListOfDevices[NwkId] and self.ListOfDevices[NwkId]["Model"] in ("AC211", "AC221", "CAC221"):
        casaia_check_irPairing(self, NwkId)

    if OnOff not in ("00", "01"):
        return
    EPout = get_ffad_endpoint(self, NwkId)

    write_attribute(
        self,
        NwkId,
        ZIGATE_EP,
        EPout,
        "0201",
        CASAIA_MANUF_CODE,
        "01",
        "fd00",
        "10",
        OnOff,
        ackIsDisabled=is_ack_tobe_disabled(self, NwkId),
    )
    self.log.logging("CasaIA", "Debug", "swing_OnOff ++++ %s/%s OnOff: %s" % (NwkId, EPout, OnOff), NwkId)


def casaia_setpoint(self, NwkId, setpoint):

    if "Model" in self.ListOfDevices[NwkId] and self.ListOfDevices[NwkId]["Model"] in ("AC211", "AC221", "CAC221"):
        casaia_check_irPairing(self, NwkId)

    if "Model" in self.ListOfDevices[NwkId] and self.ListOfDevices[NwkId]["Model"] == "AC201A":
        self.log.logging("CasaIA", "Debug", "casaia_setpoint %s SetPoint: %s" % (NwkId, setpoint), NwkId)

        if str(check_hot_cold_setpoint(self, NwkId)) == "Heat":
            write_AC201_status_request(self, NwkId, "HeatSetpoint", setpoint)
        elif str(check_hot_cold_setpoint(self, NwkId)) == "Cool":
            write_AC201_status_request(self, NwkId, "CoolSetpoint", setpoint)
        else:
            AC201_read_AC_status_request(self, NwkId)


def casaia_system_mode(self, NwkId, Action):

    if "Model" in self.ListOfDevices[NwkId] and self.ListOfDevices[NwkId]["Model"] in ("AC211", "AC221", "CAC221"):
        casaia_check_irPairing(self, NwkId)

    if "Model" in self.ListOfDevices[NwkId] and self.ListOfDevices[NwkId]["Model"] == "AC201A":
        self.log.logging("CasaIA", "Debug", "casaia_system_mode %s Action: %s" % (NwkId, Action), NwkId)
        write_AC201_status_request(self, NwkId, Action)


def casaia_pairing(self, NwkId):

    if "Model" in self.ListOfDevices[NwkId]:
        if self.ListOfDevices[NwkId]["Model"] == "AC201A":
            casaia_AC201_pairing(self, NwkId)

        elif self.ListOfDevices[NwkId]["Model"] in ("AC211", "AC221", "CAC221"):
            casaia_AC211_pairing(self, NwkId)


def casaia_check_irPairing(self, NwkId):

    if "Model" in self.ListOfDevices[NwkId]:
        if self.ListOfDevices[NwkId]["Model"] == "AC201A":
            return casaia_AC201_check_irPairing(self, NwkId)
        elif self.ListOfDevices[NwkId]["Model"] in ("AC211", "AC221", "CAC221"):
            casaia_AC211_pairing(self, NwkId)


def casaia_AC201_check_irPairing(self, NwkId):
    # Check if then irCode is correctly set on the device
    self.log.logging("CasaIA", "Debug", "casaia_check_irPairing %s" % (NwkId), NwkId)

    if "CASA.IA" not in self.ListOfDevices[NwkId]:
        self.log.logging(
            "CasaIA",
            "Error",
            "casaia_check_irPairing - %s No CASA.IA Attributes" % NwkId,
            NwkId,
            {"Error code": "CASAIA-CHKPAIRING-01"},
        )
        AC201_read_AC_status_request(self, NwkId)
        return None

    if DEVICE_ID not in self.ListOfDevices[NwkId]["CASA.IA"]:
        self.log.logging(
            "CasaIA",
            "Error",
            "casaia_check_irPairing - %s No DEVICE_ID Attributes" % NwkId,
            NwkId,
            {"Error code": "CASAIA-CHKPAIRING-02"},
        )
        AC201_read_AC_status_request(self, NwkId)
        return None

    if "IRCode" not in self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID]:
        self.log.logging(
            "CasaIA",
            "Error",
            "casaia_check_irPairing - %s No IRCode Attributes" % NwkId,
            NwkId,
            {"Error code": "CASAIA-CHKPAIRING-03"},
        )
        AC201_read_AC_status_request(self, NwkId)
        return None

    if self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID]["IRCode"] in (0x0, 0xFFFF):
        self.log.logging(
            "CasaIA",
            "Error",
            "casaia_check_irPairing - %s IRCode %s not in place"
            % (NwkId, self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID]["IRCode"]),
            NwkId,
            {"Error code": "CASAIA-CHKPAIRING-04"},
        )
        return None

    if "ModuleIRCode" in self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID] and int(
        self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID]["ModuleIRCode"], 16
    ) == int(self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID]["IRCode"], 16):
        return True

    if "ModuleIRCode" not in self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID]:
        AC201_read_AC_status_request(self, NwkId)
        AC201_read_multi_pairing_code_request(self, NwkId)

    if "Model" in self.ListOfDevices[NwkId]:
        if self.ListOfDevices[NwkId]["Model"] in ("AC201A", "AC201"):
            casaia_ac201_ir_pairing(self, NwkId)
            AC201_read_AC_status_request(self, NwkId)
            return True

        else:
            self.log.logging(
                "CasaIA",
                "Error",
                "casaia_check_irPairing %s unexpected model: %s" % (NwkId, self.ListOfDevices[NwkId]["Model"]),
                NwkId,
            )

    return None


def casaia_AC211_check_irPairing(self, NwkId):
    # Check if then irCode is correctly set on the device
    self.log.logging("CasaIA", "Debug", "casaia_check_irPairing %s" % (NwkId), NwkId)

    if "CASA.IA" not in self.ListOfDevices[NwkId]:
        self.log.logging(
            "CasaIA",
            "Error",
            "casaia_check_irPairing - %s No CASA.IA Attributes" % NwkId,
            NwkId,
            {"Error code": "CASAIA-CHKPAIRING-01"},
        )
        AC211_ReadPairingCodeRequest(self, NwkId)
        return None

    if DEVICE_ID not in self.ListOfDevices[NwkId]["CASA.IA"]:
        self.log.logging(
            "CasaIA",
            "Error",
            "casaia_check_irPairing - %s No DEVICE_ID Attributes" % NwkId,
            NwkId,
            {"Error code": "CASAIA-CHKPAIRING-02"},
        )
        AC211_ReadPairingCodeRequest(self, NwkId)
        return None

    if "IRCode" not in self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID]:
        self.log.logging(
            "CasaIA",
            "Error",
            "casaia_check_irPairing - %s No IRCode Attributes" % NwkId,
            NwkId,
            {"Error code": "CASAIA-CHKPAIRING-03"},
        )
        AC211_ReadPairingCodeRequest(self, NwkId)
        return None

    if self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID]["IRCode"] in (0x0, 0xFFFF):
        self.log.logging(
            "CasaIA",
            "Error",
            "casaia_check_irPairing - %s IRCode %s not in place"
            % (NwkId, self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID]["IRCode"]),
            NwkId,
            {"Error code": "CASAIA-CHKPAIRING-04"},
        )
        return None

    if "ModuleIRCode" in self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID] and int(
        self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID]["ModuleIRCode"], 16
    ) == int(self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID]["IRCode"]):
        return True

    if "ModuleIRCode" not in self.ListOfDevices[NwkId]["CASA.IA"][DEVICE_ID]:
        AC211_ReadPairingCodeRequest(self, NwkId)

    if "Model" in self.ListOfDevices[NwkId]:
        if self.ListOfDevices[NwkId]["Model"] in ("AC211", "AC221", "CAC221"):
            self.log.logging("CasaIA", "Debug", "casaia_check_irPairing - %s Send IR Pairing code" % NwkId, NwkId)

            casaia_ac211_ir_pairing(self, NwkId)
            AC211_ReadPairingCodeRequest(self, NwkId)

        else:
            self.log.logging(
                "CasaIA",
                "Error",
                "casaia_check_irPairing %s unexpected model: %s" % (NwkId, self.ListOfDevices[NwkId]["Model"]),
                NwkId,
            )

    return None


def restart_plugin_reset_ModuleIRCode(self, nwkid=None):

    self.log.logging("CasaIA", "Debug", "casaia_check_irPairing %s " % nwkid, nwkid)
    list_of_device_to_reset = (
        [
            nwkid,
        ]
        if nwkid
        else list(self.ListOfDevices.keys())
    )

    for x in list_of_device_to_reset:
        
        if "CASA.IA" not in self.ListOfDevices[x]:
            continue
        if DEVICE_ID not in self.ListOfDevices[x]["CASA.IA"]:
            continue
        self.log.logging("CasaIA", "Log", "casaia_check_irPairing reseting %s " % x, nwkid)
        if "ModuleIRCode" in self.ListOfDevices[x]["CASA.IA"][DEVICE_ID]:
            self.ListOfDevices[x]["CASA.IA"][DEVICE_ID]["ModuleIRCode"] = "0000"


# Model Specifics
#####################################################################################
def casaia_AC211_pairing(self, NwkId):
    # Call during the Zigbee pairing process
    self.log.logging("CasaIA", "Debug", "casaia_AC211_pairing %s" % (NwkId), NwkId)

    if casaia_AC211_check_irPairing(self, NwkId):
        return

    # 0x00
    AC211_ReadPairingCodeRequest(self, NwkId)

    # 0x01
    AC211_ReadLearnedStatesRequest(self, NwkId)

    # 0x20
    casaia_ac211_ir_pairing(self, NwkId)

    # 0x00
    AC211_ReadPairingCodeRequest(self, NwkId)


def casaia_ac211_ir_pairing(self, NwkId):
    self.log.logging("CasaIA", "Debug", "casaia_ac211_ir_pairing %s" % (NwkId), NwkId)
    pac_code = get_pac_code(self, self.ListOfDevices[NwkId]["IEEE"])
    self.log.logging("CasaIA", "Debug", "casaia_ac211_ir_pairing %s IRCode: %s" % (NwkId, pac_code), NwkId)
    if pac_code and int(pac_code, 16) not in (0x0000, 0xFFFF):
        AC211_WritePairingCodeRequest(self, NwkId, pac_code)


def casaia_AC201_pairing(self, NwkId):
    # Call during the Zigbee pairing process
    self.log.logging("CasaIA", "Debug", "casaia_AC201_pairing %s" % (NwkId), NwkId)

    # Read Existing Pairing Infos: Command 0x00
    AC201_read_multi_pairing_code_request(self, NwkId)

    # In case we have already the IRCode
    casaia_check_irPairing(self, NwkId)

    # Read Current AC Status
    AC201_read_AC_status_request(self, NwkId)


def casaia_ac201_ir_pairing(self, NwkId):
    self.log.logging("CasaIA", "Debug", "casaia_ac201_ir_pairing %s" % (NwkId), NwkId)
    pac_code = get_pac_code(self, self.ListOfDevices[NwkId]["IEEE"])
    self.log.logging("CasaIA", "Debug", "casaia_ac201_ir_pairing %s IRCode: %s" % (NwkId, pac_code), NwkId)
    if pac_code and int(pac_code, 16) not in (0x0, 0xFFFF):
        AC201_write_multi_pairing_code_request(self, NwkId, pac_code)
    else:
        self.log.logging(
            "Casaia",
            "Error",
            "casaia_ac201_ir_pairing - %s IRCode %s not in place" % (NwkId, pac_code),
            NwkId,
            {"Error code": "CASAIA-ACPAIRING-01"},
        )


def casaia_ac201_fan_control(self, NwkId, Level):

    if Level == 10:
        casaia_system_mode(self, NwkId, "FanAuto")
    elif Level == 20:
        casaia_system_mode(self, NwkId, "FanLow")
    elif Level == 30:
        casaia_system_mode(self, NwkId, "FanMedium")
    elif Level == 40:
        casaia_system_mode(self, NwkId, "FanHigh")


# 0xFFAC Client to Server
#####################################################################################
def AC211_ReadPairingCodeRequest(self, NwkId):
    # Command  0x00
    # determine which Endpoint
    EPout = get_ffad_endpoint(self, NwkId)
    sqn = get_and_inc_ZCL_SQN(self, NwkId)
    cluster_frame = "01"
    device_type = DEVICE_TYPE  # Device type
    cmd = "00"
    payload = cmd + device_type
    ffac_send_manuf_specific_cmd(self, NwkId, payload)
    # payload = cluster_frame + sqn + cmd + device_type
    # raw_APS_request(self, NwkId, EPout, "ffac", "0104", payload, zigate_ep=ZIGATE_EP)
    self.log.logging(
        "CasaIA", "Debug", "AC211_read_multi_pairing_code_request ++++ %s payload: %s" % (NwkId, payload), NwkId
    )


def AC211_ReadLearnedStatesRequest(self, NwkId):
    # Command 0x01
    cmd = "01"
    payload = cmd
    ffac_send_manuf_specific_cmd(self, NwkId, payload)
    self.log.logging("CasaIA", "Debug", "AC211_command_01_request ++++ %s payload: %s" % (NwkId, payload), NwkId)


def AC211_EnterSearchModeRequest(self, NwkId, parameter):
    # Command 0x40
    cmd = "40"
    payload = cmd + "%04x" % struct.unpack("H", struct.pack(">H", int(parameter)))[0]
    ffac_send_manuf_specific_cmd(self, NwkId, payload)
    self.log.logging("CasaIA", "Debug", "AC211_command_40_request ++++ %s payload: %s" % (NwkId, payload), NwkId)


def AC211_WritePairingCodeRequest(self, NwkId, pairing_code_value):
    # Command 0x20
    pairing_code = "%04x" % struct.unpack("H", struct.pack(">H", int(pairing_code_value)))[0]
    cmd = "20"
    payload = cmd + pairing_code
    ffac_send_manuf_specific_cmd(self, NwkId, payload)
    self.log.logging("CasaIA", "Log", "AC211_WritePairingCodeRequest ++++ %s payload: %s" % (NwkId, payload), NwkId)


# One-key pairing (0xFFAC)
#####################################################################################
def one_key_pairing_request(self, NwkId, action):
    """Start or stop the one-key pairing. Returns False when the device or the action is not supported."""
    device = self.ListOfDevices.get(NwkId)
    if device is None or device.get("Model") not in ONE_KEY_PAIRING_CLUSTERS or action not in ONE_KEY_PAIRING_ACTIONS:
        return False

    if action == "start":
        # Forget the codes of the previous attempt
        ONE_KEY_PAIRING_STATE[device["IEEE"]] = {}
    _update_one_key_pairing(self, NwkId, Request=action)

    on_ac201 = ONE_KEY_PAIRING_CLUSTERS[device["Model"]] == CASAIA_AC201_CLUSTER
    target = DEVICE_TYPE + DEVICE_ID if on_ac201 else ""
    payload = ONE_KEY_PAIRING_CMD + target + ONE_KEY_PAIRING_ACTIONS[action]
    self.log.logging("CasaIA", "Log", "one_key_pairing_request - %s %s payload: %s" % (NwkId, action, payload), NwkId)
    _feed(self, NwkId, "pairing", "request", payload, Action=action)
    if on_ac201:
        ffad_send_manuf_specific_cmd(self, NwkId, payload)
    else:
        ffac_send_manuf_specific_cmd(self, NwkId, payload)
    return True


def one_key_pairing_state(self, NwkId):
    return ONE_KEY_PAIRING_STATE.get(self.ListOfDevices[NwkId]["IEEE"], {})


def one_key_pairing_response(self, NwkId, data):
    # Command 0x52: 00 when the request is accepted
    self.log.logging("CasaIA", "Log", "one_key_pairing_response - %s data: %s" % (NwkId, data), NwkId)
    status = "accepted" if data[-2:] == "00" else "refused"
    _update_one_key_pairing(self, NwkId, Status=status, RawResponse=data)
    _feed(self, NwkId, "pairing", status, ONE_KEY_PAIRING_CMD + data)


def one_key_pairing_default_response(self, NwkId, data):
    # Default Response to command 0x52: command id, status. A failure means the firmware does not support it.
    status = data[2:4]
    self.log.logging("CasaIA", "Log", "one_key_pairing_default_response - %s status: 0x%s" % (NwkId, status), NwkId)
    if status != "00":
        _update_one_key_pairing(self, NwkId, Status="refused", DefaultResponse=status)
        _feed(self, NwkId, "pairing", "refused", "0b" + data)


def one_key_pairing_result(self, NwkId, data):
    # Command 0x80: number of codes (uint8), then each code (uint16, little-endian)
    count = int(data[:2], 16) if len(data) >= 2 else 0
    codes = []
    for idx in range(2, 2 + 4 * count, 4):
        code = data[idx : idx + 4]
        if len(code) < 4:
            break
        # In decimal, as "IRCode" is
        codes.append(str(int(code[2:4] + code[0:2], 16)))

    self.log.logging(
        "CasaIA", "Log", "one_key_pairing_result - %s count: %s codes: %s data: %s" % (NwkId, count, codes, data), NwkId
    )
    _update_one_key_pairing(self, NwkId, Status="completed", Count=count, Codes=codes, RawResult=data)
    _feed(self, NwkId, "pairing", "result", ONE_KEY_PAIRING_RESULT_CMD + data, Codes=codes)


def ir_code_search_request(self, NwkId, action, code=None, codes=None):
    device = self.ListOfDevices.get(NwkId)
    if device is None or device.get("Model") not in IR_CODE_SEARCH_CLUSTERS or action not in IR_CODE_SEARCH_ACTIONS:
        return False
    if code is not None and (action != "start" or type(code) is not int or not 0 <= code < 0xFFFF):
        return False
    by_blocks = code is not None and device["Model"] in IR_CODE_LIST_MODELS
    if by_blocks and code > IR_CODE_LIST_LAST_CODE:
        return False
    if codes is not None and (action != "start" or code is not None or not _is_ir_code_list(device["Model"], codes)):
        return False

    sent_action = IR_CODE_SEARCH_REVERSED_STEPS.get(device["Model"], {}).get(action, action)
    payload = IR_CODE_SEARCH_CMD + struct.pack("<H", IR_CODE_SEARCH_ACTIONS[sent_action]).hex()
    if by_blocks:
        payload = _ir_code_list_payload(_ir_code_block(code))
    elif code is not None:
        payload += struct.pack("<H", code).hex()
    if codes is not None:
        payload = _ir_code_list_payload(codes)

    if action == "start":
        IR_CODE_SEARCH_STATE[device["IEEE"]] = {"NextCode": code + IR_CODE_LIST_MAX} if by_blocks else {}
    _update_ir_code_search(self, NwkId, Action=action, Status="requested")

    self.log.logging("CasaIA", "Log", "ir_code_search_request - %s %s payload: %s" % (NwkId, action, payload), NwkId)
    requested = {} if code is None else {"Code": str(code)}
    if codes is not None:
        requested["Codes"] = [str(x) for x in codes]
    _feed(self, NwkId, "search", "request", payload, Action=action, **requested)
    if IR_CODE_SEARCH_CLUSTERS[device["Model"]] == CASAIA_AC201_CLUSTER:
        ffad_send_manuf_specific_cmd(self, NwkId, payload)
        if action == "save":
            AC201_read_AC_status_request(self, NwkId)
    else:
        ffac_send_manuf_specific_cmd(self, NwkId, payload, cluster_frame="05")
        if action == "save":
            AC211_ReadPairingCodeRequest(self, NwkId)
    return True


def _is_ir_code_list(model, codes):
    return (
        model in IR_CODE_LIST_MODELS
        and isinstance(codes, list)
        and 0 < len(codes) <= IR_CODE_LIST_MAX
        and all(type(code) is int and 0 <= code < 0xFFFF for code in codes)
    )


def _ir_code_block(first):
    return list(range(first, min(first + IR_CODE_LIST_MAX, IR_CODE_LIST_LAST_CODE + 1)))


def _ir_code_list_payload(codes):
    payload = IR_CODE_LIST_CMD + DEVICE_TYPE + DEVICE_ID + IR_CODE_LIST_BRAND + IR_CODE_LIST_GROUP + IR_CODE_LIST_AUTO
    return payload + struct.pack("<%dH" % len(codes), *codes).hex()


def _ir_code_next_block(self, NwkId):
    state = ir_code_search_state(self, NwkId)
    first = state.get("NextCode")
    if first is None or first > IR_CODE_LIST_LAST_CODE or state.get("Action") not in ("start", "resume"):
        return False
    payload = _ir_code_list_payload(_ir_code_block(first))
    self.log.logging("CasaIA", "Log", "ir_code_next_block - %s from %s payload: %s" % (NwkId, first, payload), NwkId)
    _update_ir_code_search(self, NwkId, Search="running", NextCode=first + IR_CODE_LIST_MAX)
    _feed(self, NwkId, "search", "request", payload, Action="start", Code=str(first))
    ffad_send_manuf_specific_cmd(self, NwkId, payload)
    return True


def ir_code_list_response(self, NwkId, data):
    accepted = data[-2:] == "00"
    self.log.logging("CasaIA", "Log", "ir_code_list_response - %s data: %s" % (NwkId, data), NwkId)
    if accepted:
        _update_ir_code_search(self, NwkId, Status="accepted", Search="running")
    else:
        _update_ir_code_search(self, NwkId, Status="refused")
    _feed(self, NwkId, "search", "accepted" if accepted else "refused", IR_CODE_LIST_CMD + data)


def ir_code_list_status(self, NwkId, data):
    search = IR_CODE_LIST_STATUS.get(data[-2:], "unknown")
    self.log.logging("CasaIA", "Log", "ir_code_list_status - %s %s data: %s" % (NwkId, search, data), NwkId)
    if data[-2:] == IR_CODE_LIST_ENDED and _ir_code_next_block(self, NwkId):
        return
    _set_ir_code_search_status(self, NwkId, search, IR_CODE_LIST_STATUS_CMD, data)


def ir_code_search_state(self, NwkId):
    return IR_CODE_SEARCH_STATE.get(self.ListOfDevices[NwkId]["IEEE"], {})


def ir_code_search_default_response(self, NwkId, data):
    status = data[2:4]
    self.log.logging("CasaIA", "Log", "ir_code_search_default_response - %s status: 0x%s" % (NwkId, status), NwkId)
    _update_ir_code_search(self, NwkId, Status="accepted" if status == "00" else "refused", DefaultResponse=status)
    state = ir_code_search_state(self, NwkId)
    action = state.get("Action")
    if status == "00" and action in IR_CODE_SEARCH_CONFIRMED_BY:
        _update_ir_code_search(self, NwkId, Search=IR_CODE_SEARCH_CONFIRMED_BY[action])
    elif status == IR_CODE_SEARCH_DENIED and action == "stop" and state.get("Search") == "running":
        _update_ir_code_search(self, NwkId, Search="exited")
    _feed(self, NwkId, "search", "accepted" if status == "00" else "refused", "0b" + data)


def ir_code_search_status(self, NwkId, data):
    search = IR_CODE_SEARCH_STATUS.get(data[:2], "unknown")
    self.log.logging("CasaIA", "Log", "ir_code_search_status - %s %s data: %s" % (NwkId, search, data), NwkId)
    _set_ir_code_search_status(self, NwkId, search, IR_CODE_SEARCH_STATUS_CMD, data)


def _set_ir_code_search_status(self, NwkId, search, command, data):
    _update_ir_code_search(self, NwkId, Search=search, RawStatus=data)
    state = ir_code_search_state(self, NwkId)
    if state.get("Status") == "requested" and IR_CODE_SEARCH_CONFIRMED_BY.get(state.get("Action")) == search:
        _update_ir_code_search(self, NwkId, Status="accepted")
    _feed(self, NwkId, "search", search, command + data)


def ir_code_search_saved(self, NwkId, code):
    state = ir_code_search_state(self, NwkId)
    if state.get("Action") != "save" or state.get("Status") not in ("requested", "accepted"):
        return
    if code in (0x0000, 0xFFFF):
        _update_ir_code_search(self, NwkId, Status="not saved")
        _feed(self, NwkId, "search", "not-saved")
        return
    store_casaia_attribute(self, NwkId, "IRCode", str(code), device_id=DEVICE_ID)
    self.log.logging("CasaIA", "Log", "ir_code_search_saved - %s IRCode: %s" % (NwkId, code), NwkId)
    _update_ir_code_search(self, NwkId, Status="saved", Code=str(code))
    _feed(self, NwkId, "search", "saved", Code=str(code))


def casaia_ir_tools(self):
    devices = {}
    for nwkid, device in list(self.ListOfDevices.items()):
        model = device.get("Model")
        tools = {}
        if model in ONE_KEY_PAIRING_CLUSTERS:
            tools["Pairing"] = dict(one_key_pairing_state(self, nwkid))
        if model in IR_CODE_SEARCH_CLUSTERS:
            tools["Search"] = dict(ir_code_search_state(self, nwkid))
            tools["StartCode"] = True
            tools["CodeList"] = IR_CODE_LIST_MAX if model in IR_CODE_LIST_MODELS else 0
        if tools:
            devices[device["IEEE"]] = {"NwkId": nwkid, **tools}
    return devices


def _feed(self, NwkId, tool, event, payload=None, **fields):
    if payload is not None:
        fields["Payload"] = payload
    CASAIA_FEED.add(NwkId=NwkId, IEEE=self.ListOfDevices[NwkId]["IEEE"], Tool=tool, Event=event, **fields)


def _update_ir_code_search(self, NwkId, **values):
    state = IR_CODE_SEARCH_STATE.setdefault(self.ListOfDevices[NwkId]["IEEE"], {})
    state.update(values, TimeStamp=int(time.time()))


def _update_one_key_pairing(self, NwkId, **values):
    state = ONE_KEY_PAIRING_STATE.setdefault(self.ListOfDevices[NwkId]["IEEE"], {})
    state.update(values, TimeStamp=int(time.time()))


# 0xFFAD Client to Server
#####################################################################################
def AC201_read_multi_pairing_code_request(self, NwkId):
    # Command  0x00
    # determine which Endpoint
    if "Model" in self.ListOfDevices[NwkId] and self.ListOfDevices[NwkId]["Model"] in (
        "AC211",
        "AC221",
        "CAC221",
    ):
        return

    EPout = get_ffad_endpoint(self, NwkId)
    sqn = get_and_inc_ZCL_SQN(self, NwkId)

    cluster_frame = "01"
    device_type = DEVICE_TYPE  # Device type
    cmd = "00"

    payload = cluster_frame + sqn + cmd + device_type
    raw_APS_request(self, NwkId, EPout, "ffad", "0104", payload, zigate_ep=ZIGATE_EP)
    self.log.logging(
        "CasaIA", "Debug", "AC201_read_multi_pairing_code_request ++++ %s payload: %s" % (NwkId, payload), NwkId
    )


def AC201_write_multi_pairing_code_request(self, NwkId, pairing_code_value):
    # Command 0x01
    device_type = DEVICE_TYPE
    device_id = DEVICE_ID

    pairing_code = "%04x" % struct.unpack("H", struct.pack(">H", int(pairing_code_value)))[0]
    cmd = "01"
    payload = cmd + device_type + device_id + pairing_code
    ffad_send_manuf_specific_cmd(self, NwkId, payload)
    self.log.logging(
        "CasaIA", "Debug", "AC201_write_multi_pairing_code_request ++++ %s payload: %s" % (NwkId, payload), NwkId
    )


def AC201_read_AC_status_request(self, NwkId):
    # Command 0x02

    if "Model" in self.ListOfDevices[NwkId] and self.ListOfDevices[NwkId]["Model"] in (
        "AC211",
        "AC221",
        "CAC221",
    ):
        return
    self.log.logging("CasaIA", "Debug", "AC201_read_AC_status_request NwkId: %s" % (NwkId), NwkId)
    device_type = DEVICE_TYPE
    device_id = DEVICE_ID
    cmd = "02"
    payload = cmd + device_type + device_id
    ffad_send_manuf_specific_cmd(self, NwkId, payload)
    self.log.logging("CasaIA", "Debug", "AC201_read_AC_status_request ++++ %s payload: %s" % (NwkId, payload), NwkId)


def write_AC201_status_request(self, NwkId, Action, setpoint=None):
    # Command 0x03

    self.log.logging(
        "CasaIA",
        "Debug",
        "write_AC201_status_request NwkId: %s Action: %s Setpoint: %s" % (NwkId, Action, setpoint),
        NwkId,
    )

    if casaia_check_irPairing(self, NwkId) is None:
        return

    if Action not in AC201_COMMAND:
        self.log.logging(
            "CasaIA",
            "Error",
            "write_AC201_status_request - %s Unknow action: %s" % (NwkId, Action),
            NwkId,
            {"Error code": "CASAIA-AC201STREQ-01"},
        )
        return
    if Action in ("HeatSetpoint", "CoolSetpoint") and setpoint is None:
        self.log.logging(
            "CasaIA",
            "Error",
            "write_AC201_status_request - %s Setpoint without a setpoint value !" % (NwkId),
            NwkId,
            {"Error code": "CASAIA-AC201STREQ-02"},
        )
        return

    # Command 0x03
    device_type = "00"  # Device type
    device_id = DEVICE_ID
    command = AC201_COMMAND[Action]
    if Action in ("HeatSetpoint", "CoolSetpoint"):
        command += "%04x" % struct.unpack("H", struct.pack(">H", setpoint))[0]

    cmd = "03"
    payload = cmd + device_type + device_id + command

    ffad_send_manuf_specific_cmd(self, NwkId, payload)
    self.log.logging("CasaIA", "Debug", "write_AC201_status_request ++++ %s payload: %s" % (NwkId, payload), NwkId)
    AC201_read_AC_status_request(self, NwkId)


def AC201_read_learned_data_group_status_request(self, NwkId):
    # Command 0x11
    EPout = get_ffad_endpoint(self, NwkId)
    sqn = get_and_inc_ZCL_SQN(self, NwkId)
    device_type = "00"  # Device type
    cluster_frame = "05"
    cmd = "11"
    payload = cluster_frame + CASAIA_MANUF_CODE_BE + sqn + cmd + device_type
    raw_APS_request(self, NwkId, EPout, "ffad", "0104", payload, zigate_ep=ZIGATE_EP)
    self.log.logging(
        "CasaIA",
        "Debug",
        "AC201_read_learned_data_group_status_request ++++ %s/%s payload: %s" % (NwkId, EPout, payload),
        NwkId,
    )


def AC201_read_learned_data_group_name_request(self, NwkId):
    # Command 0x12
    device_type = DEVICE_TYPE
    group_bitmap = "0000"

    cmd = "12"
    payload = cmd + device_type + group_bitmap
    ffad_send_manuf_specific_cmd(self, NwkId, payload)

    self.log.logging(
        "CasaIA", "Debug", "AC201_read_learned_data_group_name_request ++++ %s payload: %s" % (NwkId, payload), NwkId
    )


def AC201_command_mysterious(self, NwkId, magic):
    # Command 0x06

    cmd = "06"
    payload = cmd + magic
    ffad_send_manuf_specific_cmd(self, NwkId, payload)

    self.log.logging("CasaIA", "Debug", "AC201_command_mysterious ++++ %s payload: %s" % (NwkId, payload), NwkId)


# 0xFFAC Server to Client
#####################################################################################
def AC211_ReadPairingCodeResponse(self, Devices, NwkId, Ep, payload):
    # Command 0x00
    # ffff
    self.log.logging("CasaIA", "Debug", "AC211_read_multi_pairing_response %s payload: %s" % (NwkId, payload), NwkId)
    pairing_code = payload[2:4] + payload[0:2]
    store_casaia_attribute(self, NwkId, "ModuleIRCode", pairing_code, device_id=DEVICE_ID)
    if len(pairing_code) == 4:
        ir_code_search_saved(self, NwkId, int(pairing_code, 16))


def AC211_ReadLearnedStatesResponse(self, Devices, NwkId, Ep, payload):
    # Command 0x01
    # 00
    self.log.logging("CasaIA", "Debug", "AC211_command_01_response %s payload: %s" % (NwkId, payload), NwkId)
    value = payload[0:2]
    store_casaia_attribute(self, NwkId, "LearnedState", value, device_id=DEVICE_ID)


# 0xFFAD Server to Client
#####################################################################################
def AC201_read_multi_pairing_response(self, Devices, NwkId, Ep, payload):
    # Command 0x00
    # 00 01 ffff 02 ffff 03 ffff 04 ffff 05 ffff
    self.log.logging("CasaIA", "Debug", "read_multi_pairing_response %s payload: %s" % (NwkId, payload), NwkId)

    device_type = payload[0:2]
    store_casaia_attribute(self, NwkId, "DeviceType", device_type)
    idx = 2
    while idx < len(payload):
        device_id = payload[idx : idx + 2]
        idx += 2
        pairing_code = payload[idx : idx + 4]
        store_casaia_attribute(self, NwkId, "ModuleIRCode", pairing_code, device_id=device_id)
        idx += 4


def AC201_read_AC_status_response(self, Devices, NwkId, Ep, payload):
    # Command 0x02

    self.log.logging("CasaIA", "Debug", "read_AC_status_response %s payload: %s" % (NwkId, payload), NwkId)

    status = payload[0:2]
    device_type = payload[2:4]
    device_id = payload[4:6]
    pairing_code = struct.unpack("H", struct.pack(">H", int(payload[6:10], 16)))[0]
    current_temp = struct.unpack("H", struct.pack(">H", int(payload[10:14], 16)))[0]
    system_mode = payload[14:16]
    heat_setpoint = struct.unpack("H", struct.pack(">H", int(payload[16:20], 16)))[0]
    cool_stepoint = struct.unpack("H", struct.pack(">H", int(payload[20:24], 16)))[0]
    fan_mode = payload[24:26]

    self.log.logging(
        "CasaIA",
        "Debug",
        "read_AC_status_response Status: %s device_type: %s device_id: %s pairing_code: %s current_temp: %s system_mode: %s heat_setpoint: %s cool_setpoint: %s fan_mode: %s"
        % (
            status,
            device_type,
            device_id,
            pairing_code,
            current_temp,
            system_mode,
            heat_setpoint,
            cool_stepoint,
            fan_mode,
        ),
        NwkId,
    )

    store_casaia_attribute(self, NwkId, "DeviceType", device_type)
    store_casaia_attribute(self, NwkId, "ModuleIRCode", str(pairing_code), device_id=device_id)
    store_casaia_attribute(self, NwkId, "DeviceStatus", status, device_id=device_id)
    if device_id == DEVICE_ID:
        ir_code_search_saved(self, NwkId, pairing_code)
    store_casaia_attribute(self, NwkId, "CurrentTemp", current_temp, device_id=device_id)
    store_casaia_attribute(self, NwkId, "SystemMode", system_mode, device_id=device_id)
    store_casaia_attribute(self, NwkId, "HeatSetpoint", heat_setpoint, device_id=device_id)
    store_casaia_attribute(self, NwkId, "CoolSetpoint", cool_stepoint, device_id=device_id)
    store_casaia_attribute(self, NwkId, "FanMode", fan_mode, device_id=device_id)

    # Update Current Temperature Widget
    temp = round(current_temp / 100, 1)
    self.log.logging("CasaIA", "Debug", "read_AC_status_response Status: %s request Update Temp: %s" % (NwkId, temp), NwkId)
    MajDomoDevice(self, Devices, NwkId, Ep, "0402", temp)

    # Update Fan Mode
    self.log.logging(
        "CasaIA", "Debug", "read_AC_status_response Status: %s request Update Fan Mode: %s" % (NwkId, fan_mode), NwkId
    )
    if system_mode == "00":
        MajDomoDevice(self, Devices, NwkId, Ep, "0202", "00")
    else:
        MajDomoDevice(self, Devices, NwkId, Ep, "0202", fan_mode)

    # Update SetPoint
    if str(check_hot_cold_setpoint(self, NwkId)) == "Heat":
        setpoint = str(round(heat_setpoint / 100, 1))
        self.log.logging(
            "CasaIA",
            "Debug",
            "read_AC_status_response Status: %s request Update Setpoint: %s" % (NwkId, setpoint),
            NwkId,
        )
        MajDomoDevice(self, Devices, NwkId, Ep, "0201", setpoint, Attribute_="0012")

    elif str(check_hot_cold_setpoint(self, NwkId)) == "Cool":
        setpoint = str(round(cool_stepoint / 100, 1))
        self.log.logging(
            "CasaIA",
            "Debug",
            "read_AC_status_response Status: %s request Update Setpoint: %s" % (NwkId, setpoint),
            NwkId,
        )
        MajDomoDevice(self, Devices, NwkId, Ep, "0201", setpoint, Attribute_="0012")

    # Update System Mode
    self.log.logging(
        "CasaIA",
        "Debug",
        "read_AC_status_response Status: %s request Update System Mode: %s" % (NwkId, system_mode),
        NwkId,
    )
    MajDomoDevice(self, Devices, NwkId, Ep, "0201", system_mode, Attribute_="001c")


def AC201_read_learned_data_group_status_request_response(self, Devices, NwkId, srcEp, payload):
    # Command 0x11
    device_type = payload[0:2]
    status = payload[2:6]


def AC201_read_learned_data_group_name_request_response(self, Devices, NwkId, srcEp, payload):
    # Cmmand 0x12
    device_type = payload[0:2]
    group_bitmap = payload[2:6]
    status = payload[6:8]
    group_num = payload[8:10]
    group_name = payload[10:34]
    store_casaia_attribute(self, NwkId, "GroupBitmap", group_bitmap)
    store_casaia_attribute(self, NwkId, "GroupNum", group_num)
    store_casaia_attribute(self, NwkId, "GroupName", group_name)


# Internal


def check_hot_cold_setpoint(self, NwkId):
    system_mode = get_casaia_attribute(self, NwkId, "SystemMode", device_id=DEVICE_ID)
    if system_mode == "04":
        return "Heat"
    if system_mode == "03":
        return "Cool"
    return None


def ffac_send_manuf_specific_cmd(self, NwkId, payload, cluster_frame="15"):

    # cluster_frame = "05" # Disable default response False
    # cluster_frame = "15" # Disable default response True
    sqn = get_and_inc_ZCL_SQN(self, NwkId)
    EPout = get_ffac_endpoint(self, NwkId)

    data = cluster_frame + CASAIA_MANUF_CODE_BE + sqn
    data += payload
    raw_APS_request(self, NwkId, EPout, "ffac", "0104", data, zigate_ep=ZIGATE_EP)


def ffad_send_manuf_specific_cmd(self, NwkId, payload):

    cluster_frame = "05"
    sqn = get_and_inc_ZCL_SQN(self, NwkId)
    EPout = get_ffad_endpoint(self, NwkId)

    data = cluster_frame + CASAIA_MANUF_CODE_BE + sqn
    data += payload
    raw_APS_request(self, NwkId, EPout, "ffad", "0104", data, zigate_ep=ZIGATE_EP)


def get_ffad_endpoint(self, NwkId):
    EPout = "01"
    for tmpEp in self.ListOfDevices[NwkId]["Ep"]:
        if "ffad" in self.ListOfDevices[NwkId]["Ep"][tmpEp]:
            EPout = tmpEp
            break
    return EPout


def get_ffac_endpoint(self, NwkId):
    EPout = "01"
    for tmpEp in self.ListOfDevices[NwkId]["Ep"]:
        if "ffac" in self.ListOfDevices[NwkId]["Ep"][tmpEp]:
            EPout = tmpEp
            break
    return EPout


def store_casaia_attribute(self, NwkId, Attribute, Value, device_id=None):
    self.log.logging("CasaIA", "Debug", "store_casaia_attribute %s %s %s %s" % (NwkId, Attribute, Value, device_id), NwkId)
    if "CASA.IA" not in self.ListOfDevices[NwkId]:
        self.ListOfDevices[NwkId]["CASA.IA"] = {}
    if device_id:
        if device_id not in self.ListOfDevices[NwkId]["CASA.IA"]:
            self.ListOfDevices[NwkId]["CASA.IA"][device_id] = {}

        self.ListOfDevices[NwkId]["CASA.IA"][device_id][Attribute] = Value

    else:
        self.ListOfDevices[NwkId]["CASA.IA"][Attribute] = Value


def get_casaia_attribute(self, NwkId, Attribute, device_id=None):

    if "CASA.IA" not in self.ListOfDevices[NwkId]:
        self.log.logging(
            "CasaIA",
            "Debug",
            "get_casaia_attribute - %s CASA.IA not found in %s" % (NwkId, device_for_log(self.ListOfDevices[NwkId])),
            NwkId,
        )
        return None
    if device_id:
        if Attribute not in self.ListOfDevices[NwkId]["CASA.IA"][device_id]:
            self.log.logging(
                "CasaIA",
                "Debug",
                "get_casaia_attribute (1) - %s Attribute: %s not found in %s"
                % (NwkId, self.ListOfDevices[NwkId]["CASA.IA"][device_id], Attribute),
                NwkId,
            )
            return None
        return self.ListOfDevices[NwkId]["CASA.IA"][device_id][Attribute]
    if Attribute not in self.ListOfDevices[NwkId]["CASA.IA"]:
        self.log.logging(
            "CasaIA",
            "Debug",
            "get_casaia_attribute (2) - %s Attribute: %s not found in %s"
            % (NwkId, self.ListOfDevices[NwkId]["CASA.IA"], Attribute),
            NwkId,
        )
        return None
    return self.ListOfDevices[NwkId]["CASA.IA"][Attribute]


def open_casa_config(self):  # OK 6/11/2020

    casaiafilename = self.pluginconf.pluginConf["pluginConfig"] + "/" + CASAIA_CONFIG_FILENAME
    self.CasaiaPAC = {}
    if os.path.isfile(casaiafilename):
        with open(casaiafilename, "rt") as handle:
            try:
                self.CasaiaPAC = json.load(handle)
            except json.decoder.JSONDecodeError as e:
                res = "Failed"
                self.log.logging(
                    "CasaIA",
                    "Error",
                    "loadJsonDatabase poorly-formed %s, not JSON: %s" % (self.pluginConf["filename"], e),
                )


def get_pac_code(self, ieee):

    nwkid = self.IEEE2NWK[ieee]
    if "CASA.IA" not in self.ListOfDevices[nwkid]:
        return set_pac_default_code( self, nwkid )

    if DEVICE_ID not in self.ListOfDevices[nwkid]["CASA.IA"]:
        return set_pac_default_code( self, nwkid )

    if "IRCode" not in self.ListOfDevices[nwkid]["CASA.IA"][DEVICE_ID]:
        return set_pac_default_code( self, nwkid )

    if int(self.ListOfDevices[nwkid]["CASA.IA"][DEVICE_ID]["IRCode"], 16) in {0x0, 0xFFFF}:
        return set_pac_default_code( self, nwkid )

    return self.ListOfDevices[nwkid]["CASA.IA"][DEVICE_ID]["IRCode"]

def set_pac_default_code( self, nwkid ):
    
    if "CASA.IA" not in self.ListOfDevices[nwkid]:
        self.ListOfDevices[nwkid]["CASA.IA"] = {}
    if DEVICE_ID not in self.ListOfDevices[nwkid]["CASA.IA"]:
        self.ListOfDevices[nwkid]["CASA.IA"][DEVICE_ID] = {}
    if "IRCode" not in self.ListOfDevices[nwkid]["CASA.IA"][DEVICE_ID]:
        self.ListOfDevices[nwkid]["CASA.IA"][DEVICE_ID]["IRCode"] = DEFAULT_IRCODE
    return DEFAULT_IRCODE

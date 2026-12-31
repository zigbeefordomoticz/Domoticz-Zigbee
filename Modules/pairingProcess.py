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
    Module: pairingProcess.py

    Description: Manage all actions done during the onHeartbeat() call

"""

import time

from Modules.basicOutputs import getListofAttribute, identifyEffect
from Modules.bindings import bindDevice, reWebBind_Clusters, unbindDevice
from Modules.casaia import casaia_pairing
from Modules.domoCreate import CreateDomoDevice
from Modules.domoticzAbstractLayer import is_device_ieee_in_domoticz_db
from Modules.domoTools import CLUSTER_TO_TYPE
from Modules.livolo import livolo_bind
from Modules.lumi import enable_click_mode_aqara, enableOppleSwitch
from Modules.manufacturer_code import (PREFIX_MAC_LEN, PREFIX_MACADDR_OPPLE,
                                       is_tuya_magic_packet_required,
                                       PREFIX_MACADDR_WIZER_LEGACY,
                                       PREFIX_MACADDR_XIAOMI)
from Modules.orvibo import OrviboRegistration
from Modules.profalux import profalux_fake_deviceModel, profalux_model_has_own_config
from Modules.readAttributes import (READ_ATTRIBUTES_REQUEST, ReadAttributeReq,
                                    ReadAttributeRequest_0000,
                                    ReadAttributeRequest_0000_for_tuya,
                                    ReadAttributeRequest_0300,
                                    read_attributes_gammatroniques_tic_meter,
                                    read_attributes_ticmeter_details,
                                    read_attributes_ticmeter_tarif)
from Modules.schneider_wiser import (WISER_LEGACY_MODEL_NAME_PREFIX,
                                     schneider_wiser_registration,
                                     wiser_home_lockout_thermostat,
                                     wiser_set_thermostat_default_temp)
from Modules.thermostats import thermostat_Calibration, thermostat_Setpoint
from Modules.tools import (get_device_config_param,
                           get_deviceconf_parameter_value,
                           get_status_datastruct, getListOfEpForCluster,
                           is_fake_ep)
from Modules.tools_log import device_for_log
from Modules.tuya import (tuya_cmd_ts004F, tuya_command_f0,
                          tuya_lighting_color_control, tuya_polling,
                          tuya_registration)
from Modules.tuyaConst import TUYA_eTRV_MODEL
from Modules.tuyaSiren import tuya_sirene_registration
from Modules.tuyaTools import tuya_TS0121_registration
from Modules.tuyaTRV import tuya_eTRV_registration
from Modules.zb_tables_management import mgmt_rtg
from Modules.zigateConsts import CLUSTERS_LIST, ZIGATE_EP
from Zigbee.zdpCommands import (zdp_active_endpoint_request,
                                zdp_node_descriptor_request,
                                zdp_simple_descriptor_request)
from Zigbee.zdpRawCommands import zdp_raw_match_desc_req_0500


# A battery device can fall asleep before it gives its Model Name. Seconds during which the plugin keeps asking for it,
# before it creates the widgets from the clusters only, and seconds between 2 requests.
MODEL_NAME_WAIT = 120
MODEL_NAME_RETRY = 30


def processNotinDBDevices(self, Devices, NWKID, status, RIA):

    # Starting V 4.1.x
    # 0x0043 / List of EndPoints is requested at the time we receive the End Device Annocement
    # 0x0045 / EndPoint Description is requested at the time we recice the List of EPs.
    # In case Model is defined and is in DeviceConf, we will short cut the all process and go to the Widget creation
    if status in ("UNKNOW", "erasePDM", "provREQ", "notDB"):
        return

    HB_ = int(self.ListOfDevices[NWKID]["Heartbeat"])
    self.log.logging( "Pairing", "Debug", "processNotinDBDevices - NWKID: %s, Status: %s, RIA: %s, HB_: %s " % (NWKID, status, RIA, HB_), NWKID, )

    if status not in ("004d", "0043", "0045", "8045", "8043") and "Model" in self.ListOfDevices[NWKID]:
        return

    if "PairingInProgress" not in self.ListOfDevices[NWKID] or not self.ListOfDevices[NWKID]["PairingInProgress"]:
        self.ListOfDevices[NWKID]["PairingInProgress"] = True

    knownModel = False
    if self.ListOfDevices[NWKID]["Model"] not in ({}, ""):
        self.log.logging("Pairing", "Status", "[%s] NEW OBJECT: %s Model Name: %s" % (
            RIA, NWKID, self.ListOfDevices[NWKID]["Model"]), NWKID)
        # Let's check if this Model is known
        if "Manufacturer Name" in self.ListOfDevices[NWKID] and self.ListOfDevices[NWKID]["Manufacturer Name"] not in ({}, ""):
            self.log.logging("Pairing", "Status", "[%s] NEW OBJECT: %s Manufacturer Name: %s" % (
                RIA, NWKID, self.ListOfDevices[NWKID]["Manufacturer Name"]), NWKID)
        if self.ListOfDevices[NWKID]["Model"] in self.DeviceConf:
            knownModel = True
            status = "CreateDB"  # Fast track

    self.log.logging("Pairing", "Debug", "[%s] NEW OBJECT: %s Model Name: %s knownModel: %s status: %s" % (RIA, NWKID, self.ListOfDevices[NWKID]["Model"], knownModel, status), NWKID)

    if knownModel and self.ListOfDevices[NWKID]["Model"] == "TI0001":
        # https://zigate.fr/forum/topic/livolo-compatible-zigbee/#postid-596
        livolo_bind(self, NWKID, "06")

    if knownModel and "NoDeviceInterview" in self.DeviceConf[self.ListOfDevices[NWKID]["Model"]] and self.DeviceConf[self.ListOfDevices[NWKID]["Model"]]["NoDeviceInterview"]:
        status = "CreateDB"

    if RIA > 2 and status in ("0043", "8043") and wait_for_model_name(self, Devices, NWKID):
        return

    if status == "8043":  # We have at least receive 1 EndPoint
        status = interview_state_8043(self, NWKID, RIA, knownModel, status)
        if status != "CreateDB" and RIA <= 2:
            return

    if knownModel and RIA > 3 and status not in ("UNKNOW", "inDB"):
        # We have done several retry to get Ep ... but we known the Model
        self.log.logging(
            "Pairing",
            "Debug",
            "processNotinDB - Try several times to get all informations, let's use the Model now " + str(NWKID), NWKID,
        )
        status = "CreateDB"

    if status != "CreateDB" and RIA == 4 and do_we_have_key_clusters( self, NWKID ):
        # Looks like we are ready to give up, but as we have cluster which translate into Widget, let's move
        status = "CreateDB"
        
    if status in ("CreateDB", "8043"):
        # We do a request_node_description in case of unknown.
        request_node_descriptor(self, NWKID, RIA=None, status=None)
        interview_state_createDB(self, Devices, NWKID, RIA, status)

    if status != "CreateDB":
        if HB_ > 2 and not knownModel and status in ("004d", "0045"):
            # We will re-request EndPoint List ( 0x0045)
            interview_state_004d(self, NWKID, RIA, status)

        elif HB_ > 1 and not knownModel and status in ("0043",):
            # We will re-request EndPoint List ( 0x0043)
            interview_state_8045(self, NWKID, RIA, status)

        elif RIA > 5 and status not in ("UNKNOW", "inDB"):  # We have done several retry
            status = interview_timeout(self, Devices, NWKID, RIA, status)

        else:
            self.ListOfDevices[NWKID]["RIA"] = str(RIA + 1)


def do_we_have_key_clusters( self, NWKID ):
    # We will just check if we have at least One cluster for whcih a Widget would be created
    if "Ep" not in self.ListOfDevices[NWKID]:
        return False
    for ep in list(self.ListOfDevices[NWKID]['Ep']):
        for cluster in list(self.ListOfDevices[NWKID]['Ep'][ ep ]):
            self.log.logging("Pairing", "Debug", " . Checking %s on ep %s" %( cluster, ep), NWKID)
            if cluster in CLUSTER_TO_TYPE:
                return True
    return False
    
    
def is_model_name_missing(self, NWKID):
    """
    Is it a sleeping device which has not answered yet when asked for its Model Name?

    A device which answered without giving a name (attribute not supported, empty) has none to give.
    """
    device = self.ListOfDevices[NWKID]
    if device.get("Model") not in ({}, "", None):
        return False

    if device.get("Manufacturer") == "1110":
        # Profalux: the Model Name is made up by the plugin when the widgets are created
        return False

    try:
        mac_capability = int(device.get("MacCapa"), 16)
    except (TypeError, ValueError):
        return False
    if mac_capability & 0x0C:
        # Main powered, or receiver on when idle
        return False

    return all(
        get_status_datastruct(self, "ReadAttributes", NWKID, ep, "0000", "0005") in (None, "", {})
        for ep in list(device.get("Ep", {}))
    )


def wait_for_model_name(self, Devices, NWKID):
    """
    Hold the creation of the widgets while a sleeping device has not given its Model Name.

    Without it the device gets one generic widget per cluster and endpoint instead of its certified configuration.
    Return True while waiting, False when the pairing can go on (nothing to wait for, or MODEL_NAME_WAIT elapsed).
    """
    if not is_model_name_missing(self, NWKID):
        return False

    device = self.ListOfDevices[NWKID]
    now = time.time()
    waiting = device.get("ModelNameWait")
    if waiting is None:
        # The requests of the previous steps are still in the queue
        device["ModelNameWait"] = {"Since": now, "LastRequest": now}
        message = "%s (%s) has not given its Model Name, it is probably asleep. Wake it up (press a button, trigger it)" % (
            NWKID, device.get("IEEE"))
        self.log.logging("Pairing", "Status", message, NWKID)
        self.adminWidgets.updateNotificationWidget(Devices, message)
        return True

    if now - waiting["Since"] >= MODEL_NAME_WAIT:
        if not waiting.get("Expired"):
            waiting["Expired"] = True
            self.log.logging("Pairing", "Status", "%s (%s) did not give its Model Name, widgets are created from its clusters" % (
                NWKID, device.get("IEEE")), NWKID)
        return False

    if now - waiting["LastRequest"] >= MODEL_NAME_RETRY:
        waiting["LastRequest"] = now
        ReadAttributeRequest_0000(self, NWKID, fullScope=False)
    return True


def interview_state_004d(self, NWKID, RIA=None, status=None):
    self.log.logging( "Pairing", "Debug", "interview_state_004d - NWKID: %s, Status: %s, RIA: %s," % ( 
        NWKID, status, RIA, ), NWKID, )
    MsgIEEE = self.ListOfDevices[NWKID].get("IEEE", None)
    self.log.logging("Pairing", "Status", "[%s] NEW OBJECT: Nwkid: 0x%s IEEE: 0x%s Status: %s" % (RIA, NWKID, MsgIEEE, status), NWKID)

    if RIA:
        self.ListOfDevices[NWKID]["RIA"] = str(RIA + 1)
    self.ListOfDevices[NWKID]["Heartbeat"] = "0"
    self.ListOfDevices[NWKID]["Status"] = "0045"

    if ( MsgIEEE and ( MsgIEEE[: PREFIX_MAC_LEN] in PREFIX_MACADDR_XIAOMI or MsgIEEE[: PREFIX_MAC_LEN] in PREFIX_MACADDR_OPPLE ) ):
        ReadAttributeRequest_0000(self, NWKID, fullScope=False)  # In order to request Model Name

    elif ( self.pluginconf.pluginConf["enableSchneiderWiser"] and MsgIEEE[: PREFIX_MAC_LEN] in PREFIX_MACADDR_WIZER_LEGACY ):
        ReadAttributeRequest_0000(self, NWKID, fullScope=False)  # In order to request Model Name


    # Check if Cluster 0500 is on this device. If so this will trigger IAS asap
    zdp_raw_match_desc_req_0500( self,NWKID )

    zdp_active_endpoint_request(self, NWKID )
    return "0045"


def interview_state_8043(self, NWKID, RIA, knownModel, status):
    # At that stage, we have at least One Ep Description
    self.log.logging( "Pairing", "Debug", "interview_state_8043 - NWKID: %s, Status: %s, RIA: %s," % ( NWKID, status, RIA, ), NWKID,)

    self.ListOfDevices[NWKID]["RIA"] = str(RIA + 1)

    # IAS Enrollment if required
    self.iaszonemgt.IAS_device_enrollment(NWKID)

    if knownModel:
        self.log.logging("Pairing", "Status", "[%s] NEW OBJECT: %s Model Name: %s" % (RIA, NWKID, self.ListOfDevices[NWKID]["Model"]), NWKID)
        return "CreateDB"  # Fast track

    if "Model" not in self.ListOfDevices[NWKID] or self.ListOfDevices[NWKID]["Model"] in ( "", {}):
        self.log.logging("Pairing", "Debug", "[%s] NEW OBJECT: %s Request Model Name" % (RIA, NWKID), NWKID)
        ReadAttributeRequest_0000(self, NWKID, fullScope=False)  # Reuest Model Name

    request_node_descriptor(self, NWKID, RIA=None, status=None)

    for iterEp in self.ListOfDevices[NWKID]["Ep"]:
        # ColorMode
        if "0300" not in self.ListOfDevices[NWKID]["Ep"][iterEp]:
            continue

        if "ColorInfos" not in self.ListOfDevices[NWKID] or "ColorMode" not in self.ListOfDevices[NWKID]["ColorInfos"]:
            self.ListOfDevices[NWKID]["RIA"] = str(RIA + 1)
            self.log.logging(
                "Pairing",
                "Status",
                "[%s] NEW OBJECT: %s Request Attribute for Cluster 0x0300 to get ColorMode" % (RIA, NWKID), NWKID,
            )
            ReadAttributeRequest_0300(self, NWKID)
            break

    return status


def request_node_descriptor(self, NWKID, RIA=None, status=None):
    """ Trigger a Req Node Descriptor if Manufacturer not found"""

    manufacturer = self.ListOfDevices[NWKID].get("Manufacturer", "")
    model = self.ListOfDevices[NWKID].get("Model", "")
    
    if model in ( "lumi.sensor_switch",) or manufacturer not in ( "", {} ):
        self.log.logging( "Pairing", "Debug", "[%s] NEW OBJECT: %s Manufacturer: %s Model: %s" % (RIA, NWKID, manufacturer, model), NWKID, )
        return False

    self.log.logging("Pairing", "Status", "[%s] NEW OBJECT: %s Request Node Descriptor" % (RIA, NWKID), NWKID)
    zdp_node_descriptor_request(self, NWKID)
    return True


def interview_state_8045(self, NWKID, RIA=None, status=None):
    self.log.logging( "Pairing", "Debug", "interview_state_8045 - NWKID: %s, Status: %s, RIA: %s," % ( NWKID, status, RIA, ), NWKID, )
    if RIA:
        self.ListOfDevices[NWKID]["RIA"] = str(RIA + 1)
    self.ListOfDevices[NWKID]["Heartbeat"] = "0"
    self.ListOfDevices[NWKID]["Status"] = "0043"

    if "Model" not in self.ListOfDevices[NWKID] or self.ListOfDevices[NWKID]["Model"] in ( {}, ""):
        self.log.logging("Pairing", "Debug", "[%s] NEW OBJECT: %s Request Model Name" % (RIA, NWKID), NWKID)
        ReadAttributeRequest_0000(self, NWKID, fullScope=False)  # Reuest Model Name

    return "0043" if request_next_Ep(self, NWKID) else "0045"


def request_next_Ep(self, Nwkid):
    if Nwkid not in self.ListOfDevices:
        return True

    device = self.ListOfDevices[Nwkid]
    device.setdefault("ReqEpv2", {})

    device_model = device.get("Model", "")
    ep_dict = device.get("Ep", {})
    epv2_dict = device.get("Epv2", {})
    req_epv2 = device["ReqEpv2"]
    now = time.time()

    # if Config file exist, check the official list of EPs for this model, 
    # and if we have some EPs which are not in the official list, let's skip them
    official_eps = None
    if device_model not in ( {}, "") and device_model in self.DeviceConf and "Ep" in self.DeviceConf[device_model]:
        official_eps = self.DeviceConf[device_model]["Ep"].keys()

    # Blacklisted endpoints from device config (e.g. DeviceConf entry)
    # 
    blacklisted_eps = get_deviceconf_parameter_value(self, device_model, "BlackListEP")

    SKIP_EPS = {"f2"}  # Green Power endpoint, always skipped

    for ep in list(ep_dict):

        if is_fake_ep(self, Nwkid, ep):
            continue

        if official_eps and ep not in official_eps:
            self.log.logging("Pairing", "Debug", "[-] NEW OBJECT: %s Ep %s skipped (Not in official list of EP for this model)" % (Nwkid, ep), Nwkid)
            continue

        if SKIP_EPS and ep in SKIP_EPS:
            self.log.logging("Pairing", "Debug", "[-] NEW OBJECT: %s Ep %s skipped (SKIP_EP)" % (Nwkid, ep), Nwkid)
            continue

        if blacklisted_eps and ep in blacklisted_eps:
            self.log.logging("Pairing", "Debug", "[-] NEW OBJECT: %s Ep %s skipped (BlackListEP)" % (Nwkid, ep), Nwkid)
            continue

        # Already have a valid descriptor
        if ep in epv2_dict and ep_dict[ep] not in ("", {}):
            continue

        # Requested recently — wait before retrying
        if req_epv2.get(ep, 0) > now - 120:
            continue

        # Issue the request for this one endpoint and wait for the response
        self.log.logging("Pairing", "Status", "[-] NEW OBJECT: %s Request Simple Descriptor for Ep: %s" % (Nwkid, ep), Nwkid)
        req_epv2[ep] = now
        zdp_simple_descriptor_request(self, Nwkid, ep)
        return False

    return True  # All endpoints processed
   
def interview_timeout(self, Devices, NWKID, RIA, status):
    self.log.logging( "Pairing", "Debug", "interview_timeout - NWKID: %s, Status: %s, RIA: %s," % ( NWKID, status, RIA, ), NWKID, )

    self.log.logging("Pairing", "Error", "[%s] NEW OBJECT: %s Not able to get all needed attributes on time" % (RIA, NWKID), NWKID,
                     {"Error code": "PAIR0002", "RIA": RIA, "Status": status})
    self.ListOfDevices[NWKID]["Status"] = "UNKNOW"
    self.ListOfDevices[NWKID]["ConsistencyCheck"] = "Bad Pairing"
    self.log.logging("Pairing", "Error", "processNotinDB - not able to find response from " + str(NWKID) + " stop process at " + str(status), NWKID,
                     {"Error code": "PAIR0003", "RIA": RIA, "Status": status})
    self.log.logging("Pairing", "Log", "processNotinDB - Collected Infos are : %s" % device_for_log(self.ListOfDevices[NWKID]), NWKID)
    self.adminWidgets.updateNotificationWidget(Devices, "Unable to collect all informations for enrollment of this devices. See Logs")
    self.pairing_in_progress = False
    if "ReqEpv2" in self.ListOfDevices[NWKID]:
        del self.ListOfDevices[NWKID]["ReqEpv2"]
    self.ListOfDevices[NWKID].pop("ModelNameWait", None)

    return "UNKNOW"


def interview_state_createDB(self, Devices, NWKID, RIA, status):
    self.log.logging( "Pairing", "Debug", "interview_state_createDB - NWKID: %s, Status: %s, RIA: %s," % ( NWKID, status, RIA, ), NWKID, )
    # We will try to create the device(s) based on the Model , if we find it in DeviceConf or against the Cluster
    if (
        (
            "Model" in self.ListOfDevices[NWKID]
            and self.ListOfDevices[NWKID]["Model"] in ( {}, "" )
        )
        and status == "8043"
        and int(self.ListOfDevices[NWKID]["RIA"], 10) < 3
    ):  # Let's take one more chance to get Model
        self.log.logging("Pairing", "Debug", "Too early, let's try to get the Model", NWKID)
        return

    # Let's check if we have to disable the widget creation
    create_widget = get_deviceconf_parameter_value(self, self.ListOfDevices[NWKID]["Model"], "CreateWidgetDomoticz")
    if create_widget is not None and create_widget is False:
        create_device_without_Domoticz_Widgets( self, NWKID)
        return

    # Let's check if we have a profalux device, and if that is a remote. In such case, just drop this
    # unless the remote reported a model with its own configuration (MAI-ZTM22C has a temperature sensor)
    if (
        "Manufacturer" in self.ListOfDevices[NWKID]
        and self.ListOfDevices[NWKID]["Manufacturer"] == "1110"
        and self.ListOfDevices[NWKID]["ZDeviceID"] == "0201"
        and not profalux_model_has_own_config(self, NWKID)
    ):  # Remote
        create_device_without_Domoticz_Widgets( self, NWKID)
        return

    # Check once more if we have received the Model Name
    if "ConfigSource" in self.ListOfDevices[NWKID]:
        if (
            self.ListOfDevices[NWKID]["ConfigSource"] != "DeviceConf"
            and "Model" in self.ListOfDevices[NWKID]
            and self.ListOfDevices[NWKID]["Model"] in self.DeviceConf
        ):
            self.ListOfDevices[NWKID]["ConfigSource"] = "DeviceConf"
    elif (
        "Model" in self.ListOfDevices[NWKID]
        and self.ListOfDevices[NWKID]["Model"] in self.DeviceConf
    ):
        self.ListOfDevices[NWKID]["ConfigSource"] = "DeviceConf"

    self.log.logging("Pairing", "Debug", "[%s] NEW OBJECT: %s Trying to create Domoticz device(s)" % (RIA, NWKID), NWKID)
    # Let's check if the IEEE is not known in Domoticz

    ieee = self.ListOfDevices[NWKID].get("IEEE")
    if ieee and is_device_ieee_in_domoticz_db(self, Devices, ieee):
        self.log.logging("Pairing", "Warning", f"There are already Widget(s) associated for this objet IEEE: {ieee} NwkId: {NWKID} in Domoticz; matching widgets will be reused (linked) instead of being duplicated", NWKID )

    full_provision_device(self, Devices, NWKID, RIA, status)


def create_device_without_Domoticz_Widgets( self, Nwkid):
        self.ListOfDevices[Nwkid]["Status"] = "notDB"
        self.ListOfDevices[Nwkid]["PairingInProgress"] = False
        self.pairing_in_progress = False
        self.ListOfDevices[ Nwkid ]["CertifiedDevice"] = self.ListOfDevices[Nwkid]["Model"] in self.DeviceConf


def full_provision_device(self, Devices, NWKID, RIA, status):

    self.log.logging(
        "Pairing",
        "Debug",
        "processNotinDBDevices - ready for creation: %s , Model: %s " % (device_for_log(self.ListOfDevices[NWKID]), self.ListOfDevices[NWKID]["Model"]), NWKID,
    )

    # Purpose of this call is to patch Model and Manufacturer Name in case of Profalux
    # We do it just before calling CreateDomoDevice
    if ( "Manufacturer" in self.ListOfDevices[NWKID] and self.ListOfDevices[NWKID]["Manufacturer"] == "1110"):
        profalux_fake_deviceModel(self, NWKID)

    CreateDomoDevice(self, Devices, NWKID)
    if self.ListOfDevices[NWKID]["Status"] != "inDB" and not self.ListOfDevices[NWKID]["Status"].startswith("failDB"):
        # Something went wrong in the Widget creation
        self.log.logging("Pairing", "Error","processNotinDBDevices - Creat Domo Device Failed !!! for %s status: %s" % (NWKID, self.ListOfDevices[NWKID]["Status"]), NWKID)
        self.ListOfDevices[NWKID]["Status"] = "UNKNOW"
        self.pairing_in_progress = False
        return

    self.ListOfDevices[ NWKID ]["PairingTime"] = time.time()
    # Don't know why we need as this seems very weird
    if NWKID not in self.ListOfDevices:
        self.log.logging("Pairing", "Error","processNotinDBDevices - %s doesn't exist in Post creation widget" % NWKID, NWKID)
        self.pairing_in_progress = False
        return
    if "Ep" not in self.ListOfDevices[NWKID]:
        self.log.logging("Pairing", "Error","processNotinDBDevices - %s doesn't have Ep in Post creation widget" % NWKID, NWKID)
        self.pairing_in_progress = False
        return

    if "ConfigSource" in self.ListOfDevices[NWKID]:
        self.log.logging( "Pairing", "Debug", "Device: %s - Config Source: %s Ep Details: %s" % (NWKID, self.ListOfDevices[NWKID]["ConfigSource"], str(self.ListOfDevices[NWKID]["Ep"])), NWKID, )

    # IAS Enrollment if required
    self.iaszonemgt.IAS_device_enrollment(NWKID)

    zigbee_provision_device(self, Devices, NWKID, RIA, status)

    # Reset HB in order to force Read Attribute Status
    self.ListOfDevices[NWKID]["Heartbeat"] = 0
    self.adminWidgets.updateNotificationWidget(Devices, "Successful creation of Widget for :%s DeviceID: %s" % (self.ListOfDevices[NWKID]["Model"], NWKID))
    self.pairing_in_progress = False

    self.ListOfDevices[NWKID]["PairingInProgress"] = False


def zigbee_provision_device(self, Devices, NWKID, RIA, status):

    modelName = self.ListOfDevices[NWKID]["Model"] if "Model" in self.ListOfDevices[NWKID] else ""
    if modelName in ("TS004F",):
        self.log.logging("Pairing", "Debug", "Tuya TS004F registration needed", NWKID)
        if "Param" in self.ListOfDevices[NWKID] and "TS004FMode" in self.ListOfDevices[NWKID]["Param"]:
            tuya_cmd_ts004F(self, NWKID, self.ListOfDevices[NWKID]["Param"]["TS004FMode" ])

    # Bindings ....
    if not delay_binding_and_reporting(self, NWKID):
        binding_needed_clusters_with_coordinator(self, NWKID)
        reWebBind_Clusters(self, NWKID)
        mgmt_rtg(self, NWKID, "BindingTable")

    # Just after Binding Enable Opple with Magic Word
    if modelName in (
        "lumi.remote.b686opcn01",
        "lumi.remote.b486opcn01",
        "lumi.remote.b286opcn01",
        "lumi.remote.b686opcn01-bulb",
        "lumi.remote.b486opcn01-bulb",
        "lumi.remote.b286opcn01-bulb",
    ):
        self.log.logging("Pairing", "Debug", "---> Calling enableOppleSwitch %s" % NWKID, NWKID)
        enableOppleSwitch(self, NWKID)

    # 2 Enable Configure Reporting for any applicable cluster/attributes
    if not delay_binding_and_reporting(self, NWKID) and self.configureReporting:
        self.log.logging("Pairing", "Debug", "Request Configure Reporting for %s" % NWKID, NWKID)
        self.configureReporting.processConfigureReporting(NwkId=NWKID)

    # 3 Read attributes
    device_interview(self, NWKID)

    # 4. IAS Enrollment
    #handle_IAS_enrollmment_if_needed(self, NWKID, RIA, status)

    # Other stuff
    scan_device_for_group_memebership(self, NWKID)
    send_identify_effect(self, NWKID)
    request_list_of_attributes(self, NWKID)

    # Custom device parameters set
    if "Param" in self.ListOfDevices[NWKID]:
        self.log.logging("Pairing", "Debug", "Custom device parameters setting", NWKID)
        self.ListOfDevices[NWKID]["CheckParam"] = True

    # 4- Create groups if required
    create_group_if_required(self, NWKID)

    # 5- Device Specifics
    handle_device_specific_needs(self, Devices, NWKID)
    
    # 6- Updating the Certified devices list
    self.ListOfDevices[ NWKID ]["CertifiedDevice"] = modelName in self.DeviceConf

    # Cleanup if needed
    if "ReqEpv2" in self.ListOfDevices[NWKID]:
        del self.ListOfDevices[NWKID]["ReqEpv2"]
    self.ListOfDevices[NWKID].pop("ModelNameWait", None)


def binding_needed_clusters_with_coordinator(self, NWKID):
    cluster_to_bind = CLUSTERS_LIST

    # Do we have to follow Certified Conf file, or look for standard mecanishm ?
    model_name = self.ListOfDevices[NWKID].get("Model", "")
    if model_name not in ( {}, "") and model_name in self.DeviceConf:
        self.log.logging("Pairing", "Debug", "binding_needed_clusters_with_coordinator %s based on Device Configuration" % (NWKID), NWKID)
        _model = self.ListOfDevices[NWKID]["Model"]

        # Check if we have to unbind clusters
        if "ClusterToUnbind" in self.DeviceConf[_model]:
            for iterEp, iterUnBindCluster in self.DeviceConf[_model]["ClusterToUnbind"]:
                unbindDevice(self, self.ListOfDevices[NWKID]["IEEE"], iterEp, iterUnBindCluster)

        # Check if we have specific clusters to Bind
        if "ClusterToBind" in self.DeviceConf[_model]:
            cluster_to_bind = self.DeviceConf[_model]["ClusterToBind"]
            self.log.logging("Pairing", "Debug", "%s Binding cluster based on Conf: %s" % (NWKID, str(cluster_to_bind)), NWKID)
            for x in self.DeviceConf[_model]["Ep"]:
                for y in cluster_to_bind:
                    if y not in self.DeviceConf[_model]["Ep"][x]:
                        continue
                    if y == "0500":
                        # Binding will be done in IAS
                        continue

                    self.log.logging("Pairing", "Debug", "Request a Bind for %s/%s on Cluster %s" % (NWKID, x, y), NWKID)
                    # If option enabled, unbind
                    if self.pluginconf.pluginConf["doUnbindBind"]:
                        unbindDevice(self, self.ListOfDevices[NWKID]["IEEE"], x, y)
                    # Finaly binding
                    bindDevice(self, self.ListOfDevices[NWKID]["IEEE"], x, y)
        return

    # Let try to bind what we beleive needs to be bind (all ClusterIn)
    if "Epv2" in self.ListOfDevices[NWKID]:
        for ep in self.ListOfDevices[NWKID]["Epv2"]:
            if "ClusterIn" in self.ListOfDevices[NWKID]["Epv2"][ep]:
                for iterBindCluster in self.ListOfDevices[NWKID]["Epv2"][ep]["ClusterIn"]:
                    if iterBindCluster == "0500":
                        # Binding will be done in IAS
                        continue

                    self.log.logging("Pairing", "Debug", "Request a Bind for %s/%s on ClusterIn %s" % (NWKID, ep, iterBindCluster), NWKID)
                    if self.pluginconf.pluginConf["doUnbindBind"]:
                        unbindDevice(self, self.ListOfDevices[NWKID]["IEEE"], ep, iterBindCluster)
                    # Finaly binding
                    bindDevice(self, self.ListOfDevices[NWKID]["IEEE"], ep, iterBindCluster)


def delay_binding_and_reporting(self, Nwkid):
    
    if "Model" not in self.ListOfDevices[Nwkid] or self.ListOfDevices[Nwkid]["Model"] in ( "", {}):
        return False
    _model = self.ListOfDevices[Nwkid]["Model"]
    if _model in self.DeviceConf and "DelayBindingAtPairing" in self.DeviceConf[_model] and self.DeviceConf[_model]["DelayBindingAtPairing"]:
        self.ListOfDevices[ Nwkid ]["DelayBindingAtPairing"] = int(( time.time() + int(self.DeviceConf[_model]["DelayBindingAtPairing"])))
        
        self.log.logging("Pairing", "Debug", "binding_needed_clusters_with_coordinator %s Skip Binding due to >DelayBindingAtPairing<" % (Nwkid), Nwkid)
        return True
    return False


def handle_IAS_enrollmment_if_needed(self, NWKID, RIA, status):
    if "Model" in self.ListOfDevices[NWKID] and self.ListOfDevices[NWKID]["Model"] == "MOSZB-140":
        # Frient trigger itself the Device Enrollment
        return

    # Search for an IAS Cluster
    for iterEp in self.ListOfDevices[NWKID]["Ep"]:

        # If not IAS cluster skip
        if "0500" not in self.ListOfDevices[NWKID]["Ep"][iterEp] and "0502" not in self.ListOfDevices[NWKID]["Ep"][iterEp]:
            continue

        self.log.logging("Pairing", "Debug", "We have found 0500 or 0502 on Ep: %s of %s" % (iterEp, NWKID), NWKID)

        # IAS Zone
        # We found a Cluster 0x0500 IAS. May be time to start the IAS Zone process
        self.log.logging("Pairing", "Status", "[%s] NEW OBJECT: %s 0x%04s - IAS Zone controler setting" % (RIA, NWKID, status), NWKID)
        self.iaszonemgt.IAS_device_enrollment(NWKID, iterEp)

        if "0502" in self.ListOfDevices[NWKID]["Ep"][iterEp]:
            self.log.logging("Pairing", "Status", "[%s] NEW OBJECT: %s 0x%04s - IAS WD enrolment" % (RIA, NWKID, status), NWKID)
            self.iaszonemgt.IASWD_enroll(NWKID, iterEp)


def device_interview(self, Nwkid):
    self.log.logging("Pairing", "Debug", "device_interview %s" %Nwkid, Nwkid)
                
    for iterReadAttrCluster in get_list_of_clusters_for_device( self, Nwkid):
        # if iterReadAttrCluster == '0000':
        #    reset_cluster_datastruct( self, 'ReadAttributes', NWKID, iterEp, iterReadAttrCluster  )
        self.log.logging("Pairing", "Debug", "device_interview %s Read Attribute for cluster: %s" %(Nwkid, iterReadAttrCluster ), Nwkid)
        func = READ_ATTRIBUTES_REQUEST[iterReadAttrCluster][0]
        func(self, Nwkid)


def get_list_of_clusters_for_device( self, Nwkid):
    # We want to collect all clusters for this devices despite the EndPoint
    target_list_of_cluster = []
    for iterEp in self.ListOfDevices[Nwkid]["Ep"]:
        # Let's scan each Endpoint cluster and check if there is anything to read
        for iterReadAttrCluster in CLUSTERS_LIST:
            if iterReadAttrCluster not in self.ListOfDevices[Nwkid]["Ep"][iterEp]:
                continue
            if iterReadAttrCluster not in READ_ATTRIBUTES_REQUEST:
                continue
            if iterReadAttrCluster == "0500":
                # Skip IAS as it is address by IAS Enrollment
                continue
            if iterReadAttrCluster not in target_list_of_cluster:
                target_list_of_cluster.append( iterReadAttrCluster )
    return target_list_of_cluster   


def send_identify_effect(self, NWKID):
    # Identify for ZLL compatible devices
    # Search for EP to be used
    for ep in getListOfEpForCluster(self, NWKID, "0003"):
        identifyEffect(self, NWKID, ep, effect="Blink")
        # We just do once
        break


def create_group_if_required(self, NWKID):
    if self.groupmgt and self.pluginconf.pluginConf["allowGroupMembership"] and "Model" in self.ListOfDevices[NWKID]:
        self.log.logging("Pairing", "Debug", "Creation Group", NWKID)
        if (
            self.ListOfDevices[NWKID]["Model"] in self.DeviceConf
            and "GroupMembership"
            in self.DeviceConf[self.ListOfDevices[NWKID]["Model"]]
        ):
            for groupToAdd in self.DeviceConf[self.ListOfDevices[NWKID]["Model"]]["GroupMembership"]:
                if len(groupToAdd) == 2:
                    self.groupmgt.addGroupMemberShip(NWKID, groupToAdd[0], groupToAdd[1])
                else:
                    self.log.logging("Pairing", "Error","Uncorrect GroupMembership definition %s" % str(self.DeviceConf[self.ListOfDevices[NWKID]["Model"]]["GroupMembership"]), NWKID)

    if self.groupmgt and "Model" in self.ListOfDevices[NWKID] and self.ListOfDevices[NWKID]["Model"] == "tint-Remote-white":
        # Tint Remote manage 4 groups and we will create with ZiGate attached.
        self.groupmgt.addGroupMemberShip("0000", "01", "4003")
        self.groupmgt.addGroupMemberShip("0000", "01", "4004")
        self.groupmgt.addGroupMemberShip("0000", "01", "4005")
        self.groupmgt.addGroupMemberShip("0000", "01", "4006")


def handle_device_specific_needs(self, Devices, NWKID):
    self.log.logging("Pairing", "Debug", "handle_device_specific_needs for %s" %NWKID, NWKID)
    # In case of Orvibo Scene controller let's Registration
    if "Manufacturer Name" in self.ListOfDevices[NWKID] and self.ListOfDevices[NWKID]["Manufacturer Name"] == "欧瑞博":
        OrviboRegistration(self, NWKID)

    if "Model" not in self.ListOfDevices[NWKID]:
        return
    device_model = self.ListOfDevices[NWKID]["Model"]

    # Tuya_regitration ?
    tuya_registration_parameter = get_deviceconf_parameter_value(self, device_model, "TUYA_REGISTRATION", return_default=None)
    tuya_data_request = get_deviceconf_parameter_value(self, device_model, "TUYA_RESET_CMD", return_default=False) 
    tuya_data_request_polling = get_deviceconf_parameter_value(self, device_model, "TUYA_DATA_REQUEST_POLLING", return_default=False)

    request_tuya_magic_read = self.pluginconf.pluginConf["TuyaMagicRead"]

    self.log.logging("Pairing", "Debug", f"handle_device_specific_needs for {NWKID} tuya_registration_parameter: {tuya_registration_parameter} tuya_data_request: {tuya_data_request} tuya_data_request_polling: {tuya_data_request_polling}", NWKID)

    MsgIEEE = self.ListOfDevices[NWKID]["IEEE"]

    # Do the Magic Read Attributes
    if is_tuya_magic_packet_required(self, device_model, MsgIEEE):
        ReadAttributeRequest_0000_for_tuya( self, NWKID)

    if device_model in ("Wiser2-Thermostat", "CCTFR6700"):
        wiser_home_lockout_thermostat(self, NWKID, 0)

        if device_model in ("CCTFR6700",):
            thermostat_Setpoint(self, NWKID, 400)

    if get_device_config_param( self, NWKID, "AqaraMultiClick"):
        enable_click_mode_aqara( self, NWKID)

    if ( MsgIEEE[: PREFIX_MAC_LEN] in PREFIX_MACADDR_WIZER_LEGACY and WISER_LEGACY_MODEL_NAME_PREFIX in device_model ):
        self.log.logging("Pairing", "Debug", "Wiser Legacy registration needed for %s" %NWKID, NWKID)
        schneider_wiser_registration(self, Devices, NWKID)

    if device_model in ( "AC201A", "AC211", "AC221", "CAC221" ):
        self.log.logging("Pairing", "Debug", "CasaIA registration needed", NWKID)
        casaia_pairing(self, NWKID)

    if device_model in ("TS0601-sirene",):
        self.log.logging("Pairing", "Debug", "Tuya Sirene registration needed", NWKID)
        tuya_sirene_registration(self, NWKID)

    if device_model in (TUYA_eTRV_MODEL):
        self.log.logging("Pairing", "Debug", "Tuya eTRV registration needed", NWKID)
        tuya_eTRV_registration(self, NWKID, tuya_data_request=True)
        
    if tuya_registration_parameter:
        tuya_registration(self, NWKID, ty_data_request=tuya_data_request, parkside=False, tuya_registration_value=tuya_registration_parameter)

    if device_model in ("TS0121", "TS0002_relay_switch", "TS0002_relay_switch"):
        self.log.logging("Pairing", "Debug", "Tuya TS0121 registration needed", NWKID)
        tuya_TS0121_registration(self, NWKID)

    if device_model in ("TS004F", "TS004F-_TZ3000_xabckq1v"):
        self.log.logging("Pairing", "Debug", "Tuya TS004F registration needed", NWKID)
        if "Param" in self.ListOfDevices[NWKID] and "TS004FMode" in self.ListOfDevices[NWKID]["Param"]:
            tuya_cmd_ts004F(self, NWKID, self.ListOfDevices[NWKID]["Param"]["TS004FMode" ])
            ReadAttributeReq( self, NWKID, ZIGATE_EP, "01", "0006", [ 0x8004 ], ackIsDisabled=False, checkTime=False, )

    if device_model in ( "TS0222", "TS0002_relay_switch", "TS0003_relay_switch", 'TS0601-motion'):
        tuya_command_f0( self, NWKID )

    if tuya_data_request_polling:
        self.log.logging("Pairing", "Debug", "Tuya Tuya Polling requested", NWKID)
        tuya_polling(self, NWKID)

    if device_model in (
        "TS0601-Energy",
        "TS0601-switch",
        "TS0601-2Gangs-switch",
        "TS0601-SmartAir",
        "TS130F-_TZ3000_femsaaua",
        "TS130F-_TZ3000_8kzqqzu4",
        "TS130F-_TZ3000_1dd0d5yi",
        "TS130F-_TZ3000_zirycpws",
        "TS130F-_TZ3000_fvhunhxb",
        "TS0601-temphumi",
    ):
        self.log.logging("Pairing", "Debug", "Tuya general registration needed", NWKID)
        tuya_registration(self, NWKID, ty_data_request=True)

    if device_model in ("TS0601-Parkside-Watering-Timer", "TS0601-_TZE200_nklqjk62", ):
        self.log.logging("Pairing", "Debug", "Tuya Water Sensor Parkside registration needed", NWKID)
        tuya_registration(self, NWKID, ty_data_request=True, parkside=True)

    if device_model in ( "TS0216", "TY0A01", ):
        # Do just the registration
        tuya_registration(self, NWKID )

    if device_model == "SPZB0001":
        thermostat_Calibration(self, NWKID, 0x00)

    if device_model == "lumi.remote.b28ac1":
        enable_click_mode_aqara( self, NWKID )
        enableOppleSwitch( self, NWKID )
    
    if get_deviceconf_parameter_value( self, self.ListOfDevices[NWKID]["Model"], "TuyaCommandF0"):
        tuya_command_f0( self, NWKID )

    if get_deviceconf_parameter_value(self, self.ListOfDevices[NWKID]["Model"], "LightingColorControl", return_default=None):
        tuya_lighting_color_control(self, NWKID)

    if device_model == "TICMeter":
        # Retreive as much attribuutes
        self.log.logging("Pairing", "Status", "Z4D reads TICMeter and collects all data", NWKID)
        read_attributes_gammatroniques_tic_meter(self, NWKID)
        read_attributes_ticmeter_tarif(self, NWKID)
        read_attributes_ticmeter_details(self, NWKID)

def scan_device_for_group_memebership(self, NWKID):
    for ep in self.ListOfDevices[NWKID]["Ep"]:
        if "0004" in self.ListOfDevices[NWKID]["Ep"][ep] and self.groupmgt:
            self.groupmgt.ScanDevicesForGroupMemberShip( [ NWKID, ] )
            break


def request_list_of_attributes(self, NWKID):
    for iterEp in self.ListOfDevices[NWKID]["Ep"]:
        self.log.logging("Pairing", "Debug", "looking for List of Attributes ep: %s" % iterEp, NWKID)
        for iterCluster in self.ListOfDevices[NWKID]["Ep"][iterEp]:
            if iterCluster in ("Type", "ClusterType", "ColorMode"):
                continue
            if "ConfigSource" in self.ListOfDevices[NWKID] and self.ListOfDevices[NWKID]["ConfigSource"] != "DeviceConf":
                getListofAttribute(self, NWKID, iterEp, iterCluster)

#!/usr/bin/env python3
# coding: utf-8 -*-
#
# Author: zaraki673 & pipiche38
#
"""
    Module: low level commands ZCL

    Description: 

"""


from Modules.sendZigateCommand import (send_zigatecmd_raw,
                                       send_zigatecmd_zcl_ack,
                                       send_zigatecmd_zcl_noack)
from Modules.zigateConsts import ADDRESS_MODE, ZIGATE_EP
from Zigbee.zclRawCommands import (raw_zcl_zcl_onoff,
                                   rawaps_read_attribute_req,
                                   rawaps_write_attribute_req,
                                   zcl_command_formated_logging,
                                   zcl_raw_add_group_membership,
                                   zcl_raw_attribute_discovery_request,
                                   zcl_raw_check_group_member_ship,
                                   zcl_raw_configure_reporting_requestv2,
                                   zcl_raw_default_response,
                                   zcl_raw_ias_initiate_normal_operation_mode,
                                   zcl_raw_ias_initiate_test_mode,
                                   zcl_raw_ias_wd_command_squawk,
                                   zcl_raw_ias_wd_command_start_warning,
                                   zcl_raw_ias_zone_enroll_response,
                                   zcl_raw_identify,
                                   zcl_raw_level_move_to_level,
                                   zcl_raw_look_for_group_member_ship,
                                   zcl_raw_move_color,
                                   zcl_raw_read_report_config_request,
                                   zcl_raw_remove_all_groups,
                                   zcl_raw_remove_group_member_ship,
                                   zcl_raw_reset_device,
                                   zcl_raw_send_group_member_ship_identify,
                                   zcl_raw_window_covering,
                                   zcl_raw_write_attributeNoResponse)

DEFAULT_ACK_MODE = False

# Standard commands

def zcl_reset_device(self, nwkid, epin, epout):
    self.log.logging("zdpCommand", "Debug", "zcl_reset_device %s %s %s" % (nwkid, epin, epout), nwkid)
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_reset_device(self, nwkid, epin, epout)
    return send_zigatecmd_raw(self, "0050", "02" + nwkid + epin + epout)

def zcl_read_attribute(self, nwkid, EpIn, EpOut, Cluster, direction, manufacturer_spec, manufacturer, lenAttr, Attr, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "read_attribute %s %s %s %s %s %s %s %s %s" % (nwkid, EpIn, EpOut, Cluster, direction, manufacturer_spec, manufacturer, lenAttr, Attr), nwkid)
    zcl_command_formated_logging( self, "Read_Attribute_Req", nwkid, EpOut, Cluster, direction, manufacturer_spec, manufacturer, lenAttr, Attr, ackIsDisabled)
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return rawaps_read_attribute_req(self, nwkid, EpIn, EpOut, Cluster, direction, manufacturer_spec, manufacturer, Attr, ackIsDisabled)

    if isinstance( lenAttr, int):
        lenAttr = "%02x" % lenAttr
    data = EpIn + EpOut + Cluster + direction + manufacturer_spec + manufacturer + lenAttr + Attr
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0100", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0100", data)


def zcl_write_attribute(self, nwkid, EPin, EPout, cluster, manuf_id, manuf_spec, attribute, data_type, data, ackIsDisabled=DEFAULT_ACK_MODE, disableDefaultRSP=True):
    self.log.logging("zclCommand", "Debug", "zcl_write_attribute %s %s %s %s %s %s %s %s %s" % (nwkid, EPin, EPout, cluster, manuf_id, manuf_spec, attribute, data_type, data),nwkid)
    zcl_command_formated_logging( self, "Write_Attribute_Req", nwkid, EPout, cluster, manuf_id, manuf_spec, attribute, data_type, data, ackIsDisabled)

    #  write_attribute unicast , all with ack in < 31d firmware, ack/noack works since 31d
    #
    direction = "00"
    if data_type == "42":  # String
        # In case of Data Type 0x42 ( String ), we have to add the length of string before the string.
        data = "%02x" % (len(data) // 2) + data

    lenght = "01"  # Only 1 attribute
    datas = EPin + EPout + cluster
    datas += direction + manuf_spec + manuf_id
    datas += lenght + attribute + data_type + data

    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return rawaps_write_attribute_req(self, nwkid, EPin, EPout, cluster, manuf_id, manuf_spec, attribute, data_type, data, ackIsDisabled, disableDefaultRSP)

    # ATTENTION "0110" with firmware 31c are always call with Ack (overwriten by firmware)
    # if ackIsDisabled:
    #    i_sqn = send_zigatecmd_zcl_noack(self, key, "0110", str(datas))
    # else:
    #    i_sqn = send_zigatecmd_zcl_ack(self, key, "0110", str(datas))
    # For now send Write Attribute ALWAYS with Ack.
    return send_zigatecmd_zcl_ack(self, nwkid, "0110", str(datas))


def zcl_write_attributeNoResponse(self, nwkid, EPin, EPout, cluster, manuf_id, manuf_spec, attribute, data_type, data, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_write_attributeNoResponse %s %s %s %s %s %s %s %s %s" % (nwkid, EPin, EPout, cluster, manuf_id, manuf_spec, attribute, data_type, data), nwkid)
    zcl_command_formated_logging( self, "Write_Attribute_No_Response", nwkid, EPout, cluster, manuf_id, manuf_spec, attribute, data_type, data, ackIsDisabled)
 
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_write_attributeNoResponse(self, nwkid, EPin, EPout, cluster, manuf_id, manuf_spec, attribute, data_type, data, ackIsDisabled=ackIsDisabled)

    direction = "00"
    if data_type == "42":  # String
        # In case of Data Type 0x42 ( String ), we have to add the length of string before the string.
        data = "%02x" % (len(data) // 2) + data
    lenght = "01"  # Only 1 attribute
    datas = ZIGATE_EP + EPout + cluster
    datas += direction + manuf_spec + manuf_id
    datas += lenght + attribute + data_type + data
    return send_zigatecmd_zcl_noack(self, nwkid, "0113", str(datas))


def zcl_configure_reporting_requestv2(self, nwkid, epin, epout, cluster, direction, manufacturer_spec, manufacturer, attribute_reporting_configuration, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging( "zclCommand", "Debug", "zcl_configure_reporting_requestv2 %s %s %s %s %s %s %s %s" % (
        nwkid, epin, epout, cluster, direction, manufacturer_spec, manufacturer, attribute_reporting_configuration, ), nwkid )
    zcl_command_formated_logging( self, "Configure_Reporting_Req", nwkid, epout, cluster, direction, manufacturer_spec, manufacturer, attribute_reporting_configuration, ackIsDisabled)

    plugin_conf = self.pluginconf.pluginConf  # Store reference for efficiency

    controller_not_raw = not plugin_conf.get("ControllerInRawMode", False)
    zigate_config_enabled = plugin_conf.get("ZiGateConfigureReporting", False)

    if controller_not_raw and zigate_config_enabled:
        data = epin + epout + cluster + direction + manufacturer_spec + manufacturer + "%02x" % len(attribute_reporting_configuration)
        for x in attribute_reporting_configuration:
            self.log.logging("zclCommand", "Debug", "zcl_configure_reporting_requestv2 record: %s" % str(x), nwkid)
            data += direction + x["DataType"] + x["Attribute"] + x["minInter"] + x["maxInter"] + x["timeOut"]
            if "rptChg" in x:
                data += x["rptChg"]
        if ackIsDisabled:
            return send_zigatecmd_zcl_noack(self, nwkid, "0120", data)
        return send_zigatecmd_zcl_ack(self, nwkid, "0120", data)
        
    return zcl_raw_configure_reporting_requestv2(self, nwkid, epin, epout, cluster, direction, manufacturer_spec, manufacturer, attribute_reporting_configuration, ackIsDisabled=ackIsDisabled)


def zcl_read_report_config_request(self, nwkid, epin, epout, cluster, manuf_specific, manuf_code, attribute_list, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging( "zclCommand", "Debug", "zcl_read_report_config_request %s %s %s %s %s %s %s" % (
        nwkid, epin, epout, cluster, manuf_specific, manuf_code, attribute_list), nwkid)
    zcl_command_formated_logging( self, "Read_Report_Configure_Req", nwkid, epout, cluster, manuf_specific, manuf_code, attribute_list, ackIsDisabled)

    # Due to #1227 force to use the RAW mode
    # if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
    #     return zcl_raw_read_report_config_request(self,nwkid, epin, epout, cluster, manuf_specific, manuf_code, attribute_list, ackIsDisabled)
    # 
    # nb_attribute = "%02x" % len(attribute_list)
    # str_attribute_list = "".join("%04x" % x for x in attribute_list)
    # direction = "00"
    # data = epin + epout + cluster + direction + nb_attribute + manuf_specific + manuf_code + str_attribute_list
    # if ackIsDisabled:
    #     return send_zigatecmd_zcl_noack(self, nwkid, "0122", data)
    # return send_zigatecmd_zcl_ack(self, nwkid, "0122", data)
    return zcl_raw_read_report_config_request(self,nwkid, epin, epout, cluster, manuf_specific, manuf_code, attribute_list, ackIsDisabled)


def zcl_attribute_discovery_request(self, nwkid, EpIn, EpOut, cluster, start_attribute="0000", manuf_specific="00", manuf_code="0000", ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zdpCommand", "Debug", "zcl_attribute_discovery_request %s %s %s %s %s %s %s" % (nwkid, EpIn, EpOut, cluster, start_attribute, manuf_specific, manuf_code), nwkid)
    zcl_command_formated_logging( self, "Attribute_Discovery_Req", nwkid, EpOut, cluster, start_attribute, manuf_specific, manuf_code, ackIsDisabled)

    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_attribute_discovery_request(self, nwkid, EpIn, EpOut, cluster, start_attribute, manuf_specific, manuf_code, ackIsDisabled )

    return send_zigatecmd_raw(self, nwkid, "0140", EpIn + EpOut + cluster + start_attribute + "00" + manuf_specific + manuf_code + "01")


def zcl_get_list_attribute_extended_infos(self, nwkid, EpIn, EpOut, cluster, start_attribute="0000", manuf_specific="00", manuf_code="0000", ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zdpCommand", "Debug", "zcl_get_list_attribute_extended_infos %s %s %s %s %s %s %s" % (nwkid, EpIn, EpOut, cluster, start_attribute, manuf_specific, manuf_code), nwkid)
    zcl_command_formated_logging( self, "List_Attribute_Extended_Req", nwkid, EpOut, cluster, start_attribute, manuf_specific, manuf_code, ackIsDisabled)

    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        self.log.logging("zclCommand", "Error", "zcl_get_list_attribute_extended_infos not implemented for RAW mode", nwkid)
        return

    return send_zigatecmd_raw(self, nwkid, "0141", EpIn + EpOut + cluster + start_attribute + "00" + manuf_specific + manuf_code + "01")


# Cluster 0003
##############
def zcl_identify_send(self, nwkid, EPout, duration, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_identify_send %s %s %s" % (nwkid, EPout, duration), nwkid)
    zcl_command_formated_logging( self, "Identify_Send", nwkid, EPout, "0003", duration, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        zcl_raw_identify(self, nwkid, ZIGATE_EP, EPout, 'Identify', identify_time=duration, ackIsDisabled=ackIsDisabled)
        return

    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0070", ZIGATE_EP + EPout + duration)
    return send_zigatecmd_zcl_ack(self, nwkid, "0070", ZIGATE_EP + EPout + duration)


def zcl_identify_trigger_effect(self, nwkid, EPout, effectId, effectGradient, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_identify_trigger_effect %s %s %s %s" % (nwkid, EPout, effectId, effectGradient), nwkid)
    zcl_command_formated_logging( self, "Identify_Trigger_Effect", nwkid, EPout, "0003", effectId, effectGradient, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        zcl_raw_identify(self, nwkid, ZIGATE_EP, EPout, 'TriggerEffect', identify_effect=effectId, identify_variant=effectGradient, ackIsDisabled=ackIsDisabled)
        return

    if ackIsDisabled:
        return send_zigatecmd_zcl_ack(self, nwkid, "00E0", nwkid + ZIGATE_EP + EPout + effectId + effectGradient)
    return send_zigatecmd_zcl_noack(self, nwkid, "00E0", nwkid + ZIGATE_EP + EPout + effectId + effectGradient)


def zcl_group_identify_trigger_effect(self, nwkid, epin, epout, effectId, effectGradient, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_group_identify_trigger_effect %s %s %s %s" % (nwkid, epout, effectId, effectGradient), nwkid)
    zcl_command_formated_logging( self, "Group_Identify_Trigger_Effect", nwkid, epout, "0003", effectId, effectGradient, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        zcl_raw_identify(self, nwkid, epin, epout, 'TriggerEffect', identify_effect=effectId, identify_variant=effectGradient, groupaddrmode=True, ackIsDisabled=ackIsDisabled)
        return

    data = "%02d" % ADDRESS_MODE["group"] + nwkid + epin + epout + effectId + effectGradient
    return send_zigatecmd_raw(self, "00E0", data)


# Cluster 0004 - Groups
##############
def zcl_add_group_membership(self, nwkid, epin, epout, GrpId, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_add_group_membership %s %s %s" % (nwkid, epout, GrpId), nwkid)
    zcl_command_formated_logging( self, "Add_Group_Membership", nwkid, epout, "0004", GrpId, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_add_group_membership(self, nwkid, epin, epout, GrpId, ackIsDisabled=ackIsDisabled)

    data = epin + epout + GrpId
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0060", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0060", data)


def zcl_check_group_member_ship(self, nwkid, epin, epout, GrpId, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_check_group_member_ship %s %s %s" % (nwkid, epout, GrpId), nwkid)
    zcl_command_formated_logging( self, "Check_Group_Membership", nwkid, epout, "0004", GrpId, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_check_group_member_ship(self, nwkid, epin, epout, GrpId, ackIsDisabled=ackIsDisabled)

    data = epin + epout + GrpId
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0061", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0061", data)


def zcl_look_for_group_member_ship(self, nwkid, epin, epout, nbgroup, group_list, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_look_for_group_member_ship %s %s %s %s" % (nwkid, epout, nbgroup, group_list), nwkid)
    zcl_command_formated_logging( self, "Look_Group_Membership", nwkid, epout, "0004", nbgroup, group_list, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_look_for_group_member_ship(self, nwkid, epin, epout, nbgroup, group_list, ackIsDisabled=ackIsDisabled)

    data = epin + epout + nbgroup + group_list
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0062", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0062", data)


def zcl_remove_group_member_ship(self, nwkid, epin, epout, GrpId, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_remove_group_member_ship %s %s %s" % (nwkid, epout, GrpId), nwkid)
    zcl_command_formated_logging( self, "Remove_Group_Membership", nwkid, epout, "0004", GrpId, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_remove_group_member_ship(self, nwkid, epin, epout, GrpId, ackIsDisabled=ackIsDisabled)

    data = epin + epout + GrpId
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0063", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0063", data)


def zcl_remove_all_groups(self, nwkid, epin, epout, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_remove_all_groups %s %s" % (nwkid, epout), nwkid)
    zcl_command_formated_logging( self, "Remove_All_Group_Membership", nwkid, epout, "0004", ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_remove_all_groups(self, nwkid, epin, epout, ackIsDisabled=ackIsDisabled)

    data = epin + epout
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0062", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0064", data)


def zcl_send_group_member_ship_identify(self, nwkid, epin, epout, goup_addr, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_send_group_member_ship_identify %s %s %s" % (nwkid, epout, goup_addr), nwkid)
    zcl_command_formated_logging( self, "Send_Group_Membership_Identify", nwkid, epout, "0004", goup_addr, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_send_group_member_ship_identify(self, nwkid, epin, epout, goup_addr, ackIsDisabled=ackIsDisabled)

    data = epin + epout + goup_addr
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0065", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0065", data)


# Cluster 0006
##############
def zcl_toggle(self, nwkid, EPout, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_toggle %s %s" % (nwkid, EPout), nwkid)
    zcl_command_formated_logging( self, "Toggle", nwkid, EPout, "0006", ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return raw_zcl_zcl_onoff(self, nwkid, ZIGATE_EP, EPout, "Toggle", groupaddrmode=False, ackIsDisabled=ackIsDisabled)
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0092", ZIGATE_EP + EPout + "02")
    return send_zigatecmd_zcl_ack(self, nwkid, "0092", ZIGATE_EP + EPout + "02")


def zcl_onoff_stop(self, nwkid, EPout, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_onoff_stop %s %s" % (nwkid, EPout), nwkid)
    zcl_command_formated_logging( self, "Stop", nwkid, EPout, "0006", ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return raw_zcl_zcl_onoff(self, nwkid, ZIGATE_EP, EPout, "Stop", groupaddrmode=False, ackIsDisabled=ackIsDisabled)
    data = ZIGATE_EP + EPout
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0083", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0083", data)


def zcl_onoff_on(self, nwkid, EPout, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_onoff_on %s %s" % (nwkid, EPout), nwkid)
    zcl_command_formated_logging( self, "On", nwkid, EPout, "0006", ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return raw_zcl_zcl_onoff(self, nwkid, ZIGATE_EP, EPout, "On", groupaddrmode=False, ackIsDisabled=ackIsDisabled)
    data = ZIGATE_EP + EPout + "01"
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0092", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0092", data)


def zcl_onoff_on_with_timed_off(self, nwkid, EPout, on_time, off_wait_time=0, ackIsDisabled=DEFAULT_ACK_MODE):
    """Send On With Timed Off (0x0006 / 0x42). on_time and off_wait_time are sent as given:
    1/10 s for ZCL compliant devices, seconds for a Tuya countdown. Raw (zigpy) mode only:
    returns None without sending anything otherwise."""
    self.log.logging("zclCommand", "Debug", "zcl_onoff_on_with_timed_off %s %s on_time: %s off_wait_time: %s" % (nwkid, EPout, on_time, off_wait_time), nwkid)
    zcl_command_formated_logging( self, "OnWithTimedOff", nwkid, EPout, "0006", on_time, off_wait_time, ackIsDisabled)

    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return raw_zcl_zcl_onoff(self, nwkid, ZIGATE_EP, EPout, "OnWithTimedOff", groupaddrmode=False, ackIsDisabled=ackIsDisabled, on_time=on_time, off_wait_time=off_wait_time)
    return None


def zcl_onoff_off_noeffect(self, nwkid, EPout, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "off_noeffect %s %s" % (nwkid, EPout), nwkid)
    zcl_command_formated_logging( self, "Off_noEffect", nwkid, EPout, "0006", ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return raw_zcl_zcl_onoff(self, nwkid, ZIGATE_EP, EPout, "Off", groupaddrmode=False, ackIsDisabled=ackIsDisabled)
    data = ZIGATE_EP + EPout + "00"
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0092", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0092", data)


def zcl_onoff_off_witheffect(self, nwkid, EPout, effect, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_onoff_off_witheffect %s %s %s" % (nwkid, EPout, effect), nwkid)
    zcl_command_formated_logging( self, "Off_With_Effect", nwkid, EPout, "0006", effect, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return raw_zcl_zcl_onoff(self, nwkid, ZIGATE_EP, EPout, "OffWithEffect", effect=effect, groupaddrmode=False, ackIsDisabled=ackIsDisabled)
    data = ZIGATE_EP + EPout + effect
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0094", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0094", data)


def zcl_group_toggle(self, nwkid, epin, EPout):
    self.log.logging("zclCommand", "Debug", "zcl_group_toggle %s %s" % (nwkid, EPout), nwkid)
    zcl_command_formated_logging( self, "Group_Toggle", nwkid, EPout, "0006")
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return raw_zcl_zcl_onoff(self, nwkid, epin, EPout, "Toggle", groupaddrmode=True)
    data = "%02d" % ADDRESS_MODE["group"] + nwkid + epin + EPout + "02"
    return send_zigatecmd_raw(self, "0092", data)


def zcl_group_onoff_stop(self, nwkid, epin, EPout):
    self.log.logging("zclCommand", "Debug", "zcl_group_onoff_stop %s %s" % (nwkid, EPout), nwkid)
    zcl_command_formated_logging( self, "Group_Stop", nwkid, EPout, "0006")
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return raw_zcl_zcl_onoff(self, nwkid, epin, EPout, "Stop", groupaddrmode=True)
    data = "%02d" % ADDRESS_MODE["group"] + nwkid + epin + EPout
    return send_zigatecmd_raw(self, "0083", data)


def zcl_group_onoff_on(self, nwkid, epin, EPout):
    self.log.logging("zclCommand", "Debug", "zcl_group_onoff_on %s %s" % (nwkid, EPout), nwkid)
    zcl_command_formated_logging( self, "Group_On", nwkid, EPout, "0006")
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return raw_zcl_zcl_onoff(self, nwkid, epin, EPout, "On", groupaddrmode=True)
    data = "%02d" % ADDRESS_MODE["group"] + nwkid + epin + EPout + "01"
    return send_zigatecmd_raw(self, "0092", data)


def zcl_group_onoff_off_noeffect(self, nwkid, epin, EPout):
    self.log.logging("zclCommand", "Debug", "zcl_group_onoff_off_noeffect %s %s %s" % (nwkid, epin, EPout), nwkid)
    zcl_command_formated_logging( self, "Group_Off_No_Effect", nwkid, EPout, "0006")
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return raw_zcl_zcl_onoff(self, nwkid, epin, EPout, "Off", groupaddrmode=True)
    data = "%02d" % ADDRESS_MODE["group"] + nwkid + epin + EPout + "00"
    return send_zigatecmd_raw(self, "0092", data)


def zcl_group_onoff_off_witheffect(self, nwkid, epin, EPout, effect):
    self.log.logging("zclCommand", "Debug", "zcl_group_onoff_off_witheffect %s %s %s" % (nwkid, EPout, effect), nwkid)
    zcl_command_formated_logging( self, "Group_Off_With_Effect", nwkid, EPout, "0006", effect)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return raw_zcl_zcl_onoff(self, nwkid, epin, EPout, "Off", effect=effect, groupaddrmode=True)
    data = "%02d" % ADDRESS_MODE["group"] + nwkid + epin + EPout + effect
    return send_zigatecmd_raw(self, "0094", data)


# Cluster 0008
##############
def zcl_level_move_to_level(self, nwkid, EPout, OnOff, level, transition="0000", ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_level_move_to_level %s %s %s %s %s" % (nwkid, EPout, OnOff, level, transition), nwkid)
    zcl_command_formated_logging( self, "Move_to_level", nwkid, EPout, "0008", OnOff, level, transition, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_level_move_to_level(self, nwkid, ZIGATE_EP, EPout, "MovetoLevel", level=level, transition=transition, ackIsDisabled=ackIsDisabled)
    data = ZIGATE_EP + EPout + OnOff + level + transition
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0081", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0081", data)


def zcl_group_level_move_to_level(self, nwkid, epin, EPout, OnOff, level, transition="0000"):
    zcl_command_formated_logging( self, "Group_Move_to_level", nwkid, EPout, "0008", OnOff, level, transition)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_level_move_to_level(self, nwkid, ZIGATE_EP, EPout, "MovetoLevel", level=level, transition=transition, groupaddrmode=True)
    data = "%02d" % ADDRESS_MODE["group"] + nwkid + epin + EPout + OnOff + level + transition
    return send_zigatecmd_raw(self, "0081", data)


def zcl_move_to_level_without_onoff(self, nwkid, EPout, level, transition="0000", ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_move_to_level_without_onoff %s %s %s %s %s" % (nwkid, EPout, "00", level, transition), nwkid)
    zcl_command_formated_logging( self, "Group_Move_to_level_no_effect", nwkid, EPout, "0008", level, transition, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_level_move_to_level(self, nwkid, ZIGATE_EP, EPout, "MovetoLevel", level=level, transition=transition, ackIsDisabled=ackIsDisabled )
    data = ZIGATE_EP + EPout + "00" + level + transition
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0081", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0081", data)


def zcl_move_to_level_with_onoff(self, nwkid, EPout, OnOff, level, transition="0000", ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_move_to_level_with_onoff %s %s %s %s %s" % (nwkid, EPout, OnOff, level, transition), nwkid)
    zcl_command_formated_logging( self, "Move_to_level_with_onoff", nwkid, EPout, "0008", OnOff, level, transition, ackIsDisabled)
    
    if not OnOff:
        return zcl_move_to_level_without_onoff(self, nwkid, EPout, level, transition="0000", ackIsDisabled=DEFAULT_ACK_MODE)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_level_move_to_level(self, nwkid, ZIGATE_EP, EPout, "MovetoLevelWithOnOff", level=level, transition=transition, ackIsDisabled=ackIsDisabled )
    data = ZIGATE_EP + EPout + "01" + level + transition
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "0081", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "0081", data)

def zcl_move_to_level_stop(self, nwkid, EPout, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_move_to_level_stop %s %s" % (nwkid, EPout, ), nwkid)
    zcl_command_formated_logging( self, "zcl_move_to_level_stop", nwkid, EPout, "0008", "Stop", ackIsDisabled)
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_level_move_to_level(self, nwkid, ZIGATE_EP, EPout, "Stop")

def zcl_group_move_to_level_with_onoff(self, nwkid, EPout, OnOff, level, transition="0000", ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_move_to_level_with_onoff %s %s %s %s %s" % (nwkid, EPout, OnOff, level, transition), nwkid)
    zcl_command_formated_logging( self, "Group_Move_to_level_with_onoff", nwkid, EPout, "0008", OnOff, level, transition, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_level_move_to_level(self, nwkid, ZIGATE_EP, EPout, "MovetoLevelWithOnOff", level=level, transition=transition, groupaddrmode=True )
    data = "%02d" % ADDRESS_MODE["group"] + nwkid + ZIGATE_EP + EPout + OnOff + level + transition
    return send_zigatecmd_raw(self, "0081", data)

def zcl_group_move_to_level_stop(self, nwkid, EPout, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_move_to_level_stop %s %s" % (nwkid, EPout, ), nwkid)
    zcl_command_formated_logging( self, "zcl_move_to_level_stop", nwkid, EPout, "0008", "Stop", ackIsDisabled)
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_level_move_to_level(self, nwkid, ZIGATE_EP, EPout, "Stop", groupaddrmode=True)

# Cluster 0102 ( Window Covering )
##################################
def zcl_window_covering_stop(self, nwkid, EPout, ackIsDisabled=DEFAULT_ACK_MODE):
    # https://github.com/fairecasoimeme/ZiGate/issues/125#issuecomment-456085847
    self.log.logging("zclCommand", "Debug", "zcl_window_covering_stop %s %s" % (nwkid, EPout), nwkid)
    zcl_command_formated_logging( self, "Stop", nwkid, EPout, "0102", ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_window_covering(self, nwkid, ZIGATE_EP, EPout, "Stop", groupaddrmode=False, ackIsDisabled=DEFAULT_ACK_MODE)

    data = ZIGATE_EP + EPout + "02"
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "00FA", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "00FA", data)


def zcl_group_window_covering_stop(self, nwkid, epin, EPout):
    zcl_command_formated_logging( self, "Group_Stop", nwkid, EPout, "0102")
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_window_covering(self, nwkid, ZIGATE_EP, EPout, "Stop", groupaddrmode=True, ackIsDisabled=DEFAULT_ACK_MODE)
    data = "%02d" % ADDRESS_MODE["group"] + nwkid + epin + EPout + "02"
    return send_zigatecmd_raw(self, "00FA", data)


def zcl_window_covering_on(self, nwkid, EPout, ackIsDisabled=DEFAULT_ACK_MODE):
    # https://github.com/fairecasoimeme/ZiGate/issues/125#issuecomment-456085847
    self.log.logging("zclCommand", "Debug", "zcl_window_covering_on %s %s" % (nwkid, EPout), nwkid)
    zcl_command_formated_logging( self, "On", nwkid, EPout, "0102", ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_window_covering(self, nwkid, ZIGATE_EP, EPout, "Up", groupaddrmode=False, ackIsDisabled=DEFAULT_ACK_MODE)
    data = ZIGATE_EP + EPout + "00"
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "00FA", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "00FA", data)


def zcl_group_window_covering_on(self, nwkid, epin, EPout):
    zcl_command_formated_logging( self, "Group_On", nwkid, EPout, "0102")
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_window_covering(self, nwkid, ZIGATE_EP, EPout, "Up", groupaddrmode=True, ackIsDisabled=DEFAULT_ACK_MODE)
    data = "%02d" % ADDRESS_MODE["group"] + nwkid + epin + EPout + "00"
    return send_zigatecmd_raw(self, "00FA", data)


def zcl_window_covering_off(self, nwkid, EPout, ackIsDisabled=DEFAULT_ACK_MODE):
    # https://github.com/fairecasoimeme/ZiGate/issues/125#issuecomment-456085847
    self.log.logging("zclCommand", "Debug", "zcl_window_covering_off %s %s" % (nwkid, EPout), nwkid)
    zcl_command_formated_logging( self, "Off", nwkid, EPout, "0102", ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_window_covering(self, nwkid, ZIGATE_EP, EPout, "Down", groupaddrmode=False, ackIsDisabled=DEFAULT_ACK_MODE)
    data = ZIGATE_EP + EPout + "01"
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "00FA", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "00FA", data)


def zcl_group_window_covering_off(self, nwkid, epin, EPout):
    zcl_command_formated_logging( self, "Group_Off", nwkid, EPout, "0102")
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_window_covering(self, nwkid, ZIGATE_EP, EPout, "Down", groupaddrmode=True, ackIsDisabled=DEFAULT_ACK_MODE)
    data = "%02d" % ADDRESS_MODE["group"] + nwkid + epin + EPout + "01"
    return send_zigatecmd_raw(self, "00FA", data)


def zcl_window_covering_level(self, nwkid, EPout, level, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_window_covering_level %s %s %s" % (nwkid, EPout, level), nwkid)
    zcl_command_formated_logging( self, "Level", nwkid, EPout, "0102", level, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_window_covering(self, nwkid, ZIGATE_EP, EPout, "GoToLiftValue", level=level, groupaddrmode=False, ackIsDisabled=DEFAULT_ACK_MODE)
    data = ZIGATE_EP + EPout + "04" + level
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "00FA", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "00FA", data)

def zcl_window_covering_percentage(self, nwkid, EPout, percentage, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_window_covering_percentage %s %s %s" % (nwkid, EPout, percentage), nwkid)
    zcl_command_formated_logging( self, "Percentage", nwkid, EPout, "0102", percentage, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_window_covering(self, nwkid, ZIGATE_EP, EPout, "GoToLiftPercentage", percentage=percentage, groupaddrmode=False, ackIsDisabled=DEFAULT_ACK_MODE)
    data = ZIGATE_EP + EPout + "05" + percentage
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "00FA", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "00FA", data)

def zcl_group_window_covering_level(self, nwkid, epin, EPout, level):
    zcl_command_formated_logging( self, "Group_level", nwkid, EPout, "0102", level)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_window_covering(self, nwkid, ZIGATE_EP, EPout, "GoToLiftPercentage", percentage=level, groupaddrmode=True, ackIsDisabled=DEFAULT_ACK_MODE)
    data = "%02d" % ADDRESS_MODE["group"] + nwkid + epin + EPout + "04" + level
    return send_zigatecmd_raw(self, "00FA", data)


def zcl_group_window_covering_percentage(self, nwkid, epin, EPout, percentage):
    zcl_command_formated_logging( self, "Group_percentage", nwkid, EPout, "0102", percentage)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_window_covering(self, nwkid, ZIGATE_EP, EPout, "GoToLiftPercentage", percentage=percentage, groupaddrmode=True, ackIsDisabled=DEFAULT_ACK_MODE)
    data = "%02d" % ADDRESS_MODE["group"] + nwkid + epin + EPout + "05" + percentage
    return send_zigatecmd_raw(self, "00FA", data)




# Cluster 0300
##############
def zcl_move_to_colour_temperature(self, nwkid, EPout, temperature, transition="0010", ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_move_to_colour_temperature %s %s %s %s" % (nwkid, EPout, temperature, transition), nwkid)
    zcl_command_formated_logging( self, "Move_to_Colour_Temperature", nwkid, EPout, "0300", temperature, transition, ackIsDisabled)

    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_move_color(self, nwkid, ZIGATE_EP, EPout, "MovetoColorTemperature", temperature=temperature, transition=transition, ackIsDisabled=ackIsDisabled)

    data = ZIGATE_EP + EPout + temperature + transition
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "00C0", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "00C0", data)


def zcl_group_move_to_colour_temperature(self, nwkid, epin, EPout, temperature, transition="0010"):
    zcl_command_formated_logging( self, "Group_Move_to_Colour_Temperature", nwkid, EPout, "0300", temperature, transition)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_move_color(self, nwkid, ZIGATE_EP, EPout, "MovetoColorTemperature", temperature=temperature, transition=transition, groupaddrmode=True)

    data = "%02d" % ADDRESS_MODE["group"] + nwkid + epin + EPout + temperature + transition
    return send_zigatecmd_raw(self, "00C0", data)


def zcl_move_hue_and_saturation(self, nwkid, EPout, hue, saturation, transition="0010", ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_move_hue_and_saturation %s %s %s %s %s" % (nwkid, EPout, hue, saturation, transition), nwkid)
    zcl_command_formated_logging( self, "Move_Hue_and_Saturation", nwkid, EPout, "0300", hue, saturation, transition, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_move_color(self, nwkid, ZIGATE_EP, EPout, "MovetoHueandSaturation", hue=hue, saturation=saturation, transition=transition, ackIsDisabled=ackIsDisabled)

    data = ZIGATE_EP + EPout + hue + saturation + transition
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "00B6", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "00B6", data)


def zcl_group_move_hue_and_saturation(self, nwkid, EPin, EPout, hue, saturation, transition="0010"):
    zcl_command_formated_logging( self, "Group_Move_Hue_and_Saturation", nwkid, EPout, "0300", hue, saturation, transition)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_move_color(self, nwkid, ZIGATE_EP, EPout, "MovetoHueandSaturation", hue=hue, saturation=saturation, transition=transition, groupaddrmode=True)

    data = "%02d" % ADDRESS_MODE["group"] + nwkid + EPin + EPout + hue + saturation + transition
    return send_zigatecmd_raw(self, "00B6", data)


def zcl_move_to_colour(self, nwkid, EPout, colorX, colorY, transition="0010", ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_move_to_colour %s %s %s %s %s" % (nwkid, EPout, colorX, colorY, transition), nwkid)
    zcl_command_formated_logging( self, "Move_to_Colour", nwkid, EPout, "0300", colorX, colorY, transition, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_move_color(self, nwkid, ZIGATE_EP, EPout, "MovetoColor", colorX=colorX, colorY=colorY, transition=transition, ackIsDisabled=ackIsDisabled)
    data = ZIGATE_EP + EPout + colorX + colorY + transition
    if ackIsDisabled:
        return send_zigatecmd_zcl_noack(self, nwkid, "00B7", data)
    return send_zigatecmd_zcl_ack(self, nwkid, "00B7", data)


def zcl_group_move_to_colour(self, nwkid, EPin, EPout, colorX, colorY, transition="0010"):
    zcl_command_formated_logging( self, "Group_Move_to_Colour", nwkid, EPout, "0300", colorX, colorY, transition)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_move_color(self, nwkid, ZIGATE_EP, EPout, "MovetoColor", colorX=colorX, colorY=colorY, transition=transition, groupaddrmode=True)
    data = "%02d" % ADDRESS_MODE["group"] + nwkid + EPin + EPout + colorX + colorY + transition
    return send_zigatecmd_raw(self, "00B7", data)


# Cluster 0500 ( 0x0400 )

def zcl_IAS_default_response( self, nwkid, EPin, EPout, response_to_command, sqn):
    zcl_command_formated_logging( self, "default_response", nwkid, EPout, "0500", response_to_command, sqn)
    zcl_raw_default_response( self, nwkid, EPin, EPout, "0500", response_to_command, sqn)

def zcl_ias_zone_enroll_response(self, nwkid, EPin, EPout, response_code, zone_id, sqn=None, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "Zone_Enroll_Response %s %s %s %s %s %s" % (nwkid, EPin, EPout, response_code, zone_id, sqn), nwkid)
    zcl_command_formated_logging( self, "ias_zone_enroll_response", nwkid, EPout, "0500", response_code, zone_id, sqn, ackIsDisabled)
    
    if "ControllerInRawMode" in self.pluginconf.pluginConf and self.pluginconf.pluginConf["ControllerInRawMode"]:
        return zcl_raw_ias_zone_enroll_response(self, nwkid, EPin, EPout, response_code, zone_id, sqn, groupaddrmode=False, ackIsDisabled=DEFAULT_ACK_MODE)
    datas = "02" + nwkid + ZIGATE_EP + EPout + response_code + zone_id
    self.ControllerLink.sendData("0400", datas)


def zcl_ias_initiate_normal_operation_mode(self, nwkid, EPin, EPout, ackIsDisabled=DEFAULT_ACK_MODE):
    zcl_command_formated_logging( self, "Initiate_Normal_Operation_Mode", nwkid, EPout, "0500", ackIsDisabled)
    
    return zcl_raw_ias_initiate_normal_operation_mode(self, nwkid, EPin, EPout, groupaddrmode=False, ackIsDisabled=DEFAULT_ACK_MODE)


def zcl_ias_initiate_test_mode(self, nwkid, EPin, EPout, duration="01", current_zone_sensitivy_level="01", ackIsDisabled=DEFAULT_ACK_MODE):
    zcl_command_formated_logging( self, "Initiate_Test_Mode", nwkid, EPout, "0500", current_zone_sensitivy_level, ackIsDisabled)
    
    return zcl_raw_ias_initiate_test_mode(self, nwkid, EPin, EPout, duration, current_zone_sensitivy_level, groupaddrmode=False, ackIsDisabled=DEFAULT_ACK_MODE)


# Cluster 0502 ( 0x0111, 0x0112)


def zcl_ias_wd_command_start_warning(self, EPin, EPout, nwkid, warning_mode, strobe_mode, siren_level, warning_duration, strobe_duty, strobe_level, groupaddrmode=False, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_ias_wd_command_start_warning %s %s %s %s %s %s %s" % (nwkid, warning_mode, strobe_mode, siren_level, warning_duration, strobe_duty, strobe_level), nwkid)
    zcl_command_formated_logging( self, "Start_Warning_Command", nwkid, EPout, "0502", warning_mode, strobe_mode, siren_level, warning_duration, strobe_duty, strobe_level, groupaddrmode, ackIsDisabled)

    return zcl_raw_ias_wd_command_start_warning(self, EPin, EPout, nwkid, warning_mode, strobe_mode, siren_level, warning_duration, strobe_duty, strobe_level, ackIsDisabled=ackIsDisabled)


def zcl_ias_wd_command_squawk(self, EPin, EPout, nwkid, squawk_mode, strobe, squawk_level, groupaddrmode=False, ackIsDisabled=DEFAULT_ACK_MODE):
    self.log.logging("zclCommand", "Debug", "zcl_ias_wd_command_squawk %s %s %s %s" % (nwkid, squawk_mode, strobe, squawk_level), nwkid)
    zcl_command_formated_logging( self, "Command_SQAWK", nwkid, EPout, "0502", squawk_mode, strobe, squawk_level, groupaddrmode, ackIsDisabled)

    return zcl_raw_ias_wd_command_squawk(self, EPin, EPout, nwkid, squawk_mode, strobe, squawk_level, ackIsDisabled=ackIsDisabled)

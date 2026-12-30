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
#

"""
    Module: domoMaj.py
    Description: Update of Domoticz Widget
"""

from Modules.basicOutputs import read_attribute
from Modules.domoticzAbstractLayer import (domo_check_unit,
                                           domo_read_Device_Idx,
                                           domo_read_nValue_sValue,
                                           domo_read_Options,
                                           domo_read_SwitchType_SubType_Type,
                                           domo_update_api,
                                           find_widget_unit_from_WidgetID,
                                           is_dimmable_blind)
from Modules.domoTools import (RetreiveSignalLvlBattery,
                               retrieve_widget_type_list, TypeFromCluster,
                               remove_bad_cluster_type_entry,
                               update_domoticz_widget)
from Modules.linky import linky_tarif_color, linky_tarif_color_ntarf
from Modules.switchSelectorWidgets import SWITCH_SELECTORS
from Modules.tools import (get_device_config_param,
                           get_deviceconf_parameter_value, is_fake_ep,
                           str_round, zigpy_plugin_sanity_check)
from Modules.tools_log import keypad_text_for_log
from Modules.zigateConsts import THERMOSTAT_MODE_2_LEVEL, ZIGATE_EP
from Modules.zlinky import (ZLINK_CONF_MODEL, get_instant_power,
                            get_notification_day_color, get_tarif_color,
                            zlinky_sum_all_indexes)
from Zigbee.zdpCommands import zdp_IEEE_address_request

WIDGET_TO_BYPASS_EP_MATCH = ("XCube", "Aqara", "DSwitch", "DButton", "DButton_3")




def MajDomoDevice(self, Devices, NwkId, Ep, ClusterId, value, Attribute_="", Color_=""):
    """
    MajDomoDevice
    Update domoticz device accordingly to Type found in EP and value/Color provided
    """

    if not is_time_to_domo_update(self, NwkId, Ep):
        return

    model_name = self.ListOfDevices.get(NwkId, {}).get("Model", "")
    device_id_ieee = self.ListOfDevices.get(NwkId, {}).get("IEEE")
    
    self.log.logging( "Widget", "Debug", "MajDomoDevice NwkId: %s Ep: %s ClusterId: %s Value: %s ValueType: %s Attribute: %s Color: %s ModelName: %s" % (
        NwkId, Ep, ClusterId, value, type(value), Attribute_, Color_, model_name), NwkId, )

    ClusterTypeList = retrieve_widget_type_list(self, Devices, device_id_ieee, NwkId)
    self.log.logging("Widget", "Debug", "------> ClusterTypeList = " + str(ClusterTypeList), NwkId)
    
    if len(ClusterTypeList) == 0:
        # We don't have any widgets associated to the NwkId
        return

    maj_domo_widgets(self, Devices, NwkId, device_id_ieee, model_name, ClusterTypeList, Ep, ClusterId, value, Attribute_, Color_)


def maj_domo_widgets(self, Devices, NwkId, device_id_ieee, model_name, ClusterTypeList, Ep, ClusterId, value, Attribute_="", Color_=""):
    """
    Update the widgets of ClusterTypeList, [(WidgetEp, Widget_Idx, WidgetType), ...], with a
    value received on Ep/ClusterId.

    Called by MajDomoDevice() for a Zigbee device, and for a Green Power device
    (Modules/greenPowerWidgets.py) with NwkId None: a GPD is not in ListOfDevices, and its NWK
    alias may be the NwkId of a real device, which the NwkId-keyed helpers would then act on.
    The branches a GPD reaches do not use NwkId other than for logging.
    """
    # Get the CluserType ( Action type) from Cluster Id
    ClusterType = TypeFromCluster(self, ClusterId)
    self.log.logging("Widget", "Debug", "------> ClusterType = " + str(ClusterType), NwkId)

    # Look for each entry in ClusterTypeList
    for WidgetEp, Widget_Idx, WidgetType in ClusterTypeList:
        _domo_maj_one_cluster_type_entry( self, Devices, NwkId, Ep, device_id_ieee, model_name, ClusterType, ClusterTypeList, ClusterId, value, Attribute_, Color_, WidgetEp, Widget_Idx, WidgetType )

    
def _domo_maj_one_cluster_type_entry( self, Devices, NwkId, Ep, device_id_ieee, model_name, ClusterType, ClusterTypeList, ClusterId, value, Attribute_, Color_, WidgetEp, Widget_Idx, WidgetType ):

    # device_unit is the Device unit
    # WidgetEp is the Endpoint to which the widget is linked to
    # Widget_Idx is the Device ID
    # WidgetType is the Widget Type at creation
    # ClusterType is the Type based on clusters
    # ClusterType: This the Cluster action extracted for the particular Endpoint based on Clusters.
    # WidgetType : This is the Type of Widget defined at Widget Creation
    # value      : this is value comming mostelikely from readCluster. Be carreful depending on the cluster, the value is String or Int
    # Attribute_ : If used This is the Attribute from readCluster. Will help to route to the right action
    # Color_     : If used This is the color value to be set

    # A type may hold several tokens, e.g. "Power/Meter/Ampere" for 0b04 (issue #2389).
    # Test tokens, not substrings: "Meter" in "phMeter" is True on the string.
    # Equality tests (ClusterType == "Temp") are kept on purpose: they exclude the
    # multi-token types, e.g. "Temp" matches 0402 only, never 0201.
    cluster_types = ClusterType.split("/") if ClusterType else []

    self.log.logging( "Widget", "Debug", f"_domo_maj_one_cluster_type_entry NwkId: {NwkId}, Ep: {Ep}, device_id_ieee: {device_id_ieee}, model_name: {model_name}, ClusterType: {ClusterType}, ClusterTypeList: {ClusterTypeList}, ClusterId: {ClusterId}, value: {value}, Attribute_: {Attribute_}, Color_: {Color_}, WidgetEp: {WidgetEp}, Widget_Idx: {Widget_Idx}, WidgetType: {WidgetType}", NwkId, )
    
    if WidgetEp == "00":
        # Old fashion / keep it for backward compatibility
        WidgetEp = "01"  # Force to 01

    if WidgetType not in WIDGET_TO_BYPASS_EP_MATCH and WidgetEp != Ep:
        # We need to make sure that we are on the right Endpoint
        self.log.logging( "Widget", "Debug", "------> skiping this WidgetEp as do not match Ep : %s %s" % (WidgetEp, Ep), NwkId,)
        return

    device_unit = retreive_device_unit( self, Devices, NwkId, Ep, device_id_ieee, ClusterId, Widget_Idx )
    if device_unit is None:
        return
    
    prev_nValue, prev_sValue = domo_read_nValue_sValue(self, Devices, device_id_ieee, device_unit)
    switchType, Subtype, _ = domo_read_SwitchType_SubType_Type(self, Devices, device_id_ieee, device_unit)

    self.log.logging( "Widget", "Debug", f"------> device_unit: {device_unit}, prev_nValue: {prev_nValue}, prev_sValue: {prev_sValue} switchType: {switchType}, Subtype: {Subtype}", NwkId,)
    
    SignalLevel, BatteryLevel = RetreiveSignalLvlBattery(self, NwkId)
    self.log.logging("Widget", "Debug", "------> SignalLevel: %s , BatteryLevel: %s" % (SignalLevel, BatteryLevel), NwkId)

    if WidgetType == "IRCodeText" and ClusterType == "IRCode" :
        # This is a special case for IRCodeText widget. The value is directly the text to be displayed
        sValue = value
        self.log.logging("Widget", "Debug", "------> IRCodeText : %s" % sValue, NwkId)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)

    if ClusterType == "TextStatus" and WidgetType == "TextStatus":
        # Generic free-text status widget: value is the text itself, or a dict carrying it under "text"
        # (a dict without "text" means the producer has nothing new to display).
        sValue = value.get("text") if isinstance(value, dict) else value
        if sValue in (None, ""):
            self.log.logging("Widget", "Debug", "------> TextStatus: nothing to display", NwkId)
            return
        self.log.logging("Widget", "Debug", "------> TextStatus : %s" % sValue, NwkId)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, str(sValue), BatteryLevel, SignalLevel)
        return

    if WidgetType == "LiquidLevel" and ClusterType == "LiquidLevel" and Attribute_ == "":
        # LiquidLevel
        self.log.logging("Widget", "Debug", "------> LiquidLevel : %s" % value, NwkId)
        sValue = "%s" % value
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)    

    if "LiquidDepth" in cluster_types and WidgetType == "LiquidDepth" and Attribute_ == "":
        # value is a str containing all Distance information in cm
        nValue, sValue = _domo_convert_distance( value )
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)

    if ClusterType == "Alarm" and WidgetType == "Alarm_ZL" and Attribute_ == "0005":
        # This is Alarm3 for ZLinky Intensity alert
        value, text = value.split("|")
        nValue = int(value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, text, BatteryLevel, SignalLevel)

    if ClusterType == "Alarm" and WidgetType == "Alarm_ZL2" and Attribute_ == "0001":
        # Notification Next Day Color and Peak
        
        tuple_value = value.split("|")
        if len(tuple_value) != 2:
            self.log.logging(
                "Widget",
                "Error",
                "------> Expecting 2 values got %s in Value = %s for NwkId: %s Attribute: %s" % (
                    len(tuple_value), value, NwkId, Attribute_),
                NwkId,
            )
            return

        nValue, text = int(tuple_value[0]), tuple_value[1]
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, text, BatteryLevel, SignalLevel)

    if WidgetType == "BatteryPercentage" and ClusterType == "Voltage" and Attribute_ == "0021":
        sValue = str(value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)

    if ClusterType == "Alarm" and WidgetType == "Alarm_ZL3" and Attribute_ == "0020":
        if value is None or len(value) == 0:
            return
        nValue, sValue = get_notification_day_color( value )
        self.log.logging( "Widget", "Log", f"ZLinky Color of the Day {value} => {nValue},{sValue}", NwkId, )
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

    if ClusterType == "Alarm" and WidgetType == "LinkyCurrentTarif" and Attribute_ == "0039":
        # Notification via LTARF
        nValue, sValue = linky_tarif_color( self, value )
        self.log.logging( "Widget", "Log", f"LinkyTarif Tarif Color {value} => {nValue}:{sValue}", NwkId, )
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

    if ClusterType == "Alarm" and WidgetType == "LinkyCurrentTarif" and Attribute_ == "0020":
        # Notification via NTARF
        nValue, sValue = linky_tarif_color_ntarf( self, NwkId, value )
        self.log.logging( "Widget", "Log", f"LinkyTarif Tarif Color {value} => {nValue}:{sValue}", NwkId, )
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)
        
    if ClusterType == "Alarm" and WidgetType == "LinkyNextDayColor" and Attribute_ == "0003":
        nValue, sValue = linky_tarif_color( self, value )
        self.log.logging( "Widget", "Log", f"LinkyTarif Tarif Color {value} => {nValue}:{sValue}", NwkId, )
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

    if ClusterType == "Alarm" and WidgetType == "LinkyCurrentDayColor" and Attribute_ == "003a":
        nValue, sValue = linky_tarif_color( self, value )
        self.log.logging( "Widget", "Log", f"LinkyTarif Tarif Color {value} => {nValue}:{sValue}", NwkId, )
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

    if "Ampere" in cluster_types and WidgetType == "Ampere" and Attribute_ == "0508":
        sValue = "%s" % (round(float(value), 2))
        self.log.logging(["Widget", "Electric"], "Debug", "------>  Ampere : %s" % sValue, NwkId)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, str(sValue), BatteryLevel, SignalLevel)

    if "Ampere" in cluster_types and WidgetType == "Ampere3" and Attribute_ in ("0508", "0908", "0a08"):
        # Retreive the previous values

        ampere1, ampere2, ampere3 = retrieve_data_from_current(self, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, "0;0;0")
        if ampere2 == ampere3 == '65535.0':
            self.log.logging(["Widget", "Electric"], "Debug", "------>  Something going wrong ..... ampere %s %s %s" %(ampere1, ampere2, ampere3), NwkId)
            ampere2 = '0.0'
            ampere3 = '0.0'
        ampere = round(float(value), 2)
        if Attribute_ == "0508":
            # Line 1
            sValue = "%s;%s;%s" % (ampere, ampere2, ampere3)
        elif Attribute_ == "0908":
            # Line 2
            sValue = "%s;%s;%s" % (ampere1, ampere, ampere3)
        elif Attribute_ == "0a08":
            # Line 3
            sValue = "%s;%s;%s" % (ampere1, ampere2, ampere)
        else:
            sValue = "%s;%s;%s" % (ampere, 0, 0)
            self.log.logging(["Widget", "Electric"], "Error", f"Unexpected case for ClusterType: {ClusterType} WidgetType: {WidgetType} Attribute_: {Attribute_} ampere: {ampere} ampere1: {ampere1}, ampere2: {ampere2}, ampere3: {ampere3} ", NwkId)

        self.log.logging(["Widget", "Electric"], "Debug", "------>  Ampere3 : %s from Attribute: %s" % (sValue, Attribute_), NwkId)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, str(sValue), BatteryLevel, SignalLevel)

    if ClusterType == "PWFactor" and WidgetType == "PowerFactor":
        self.log.logging(["Widget", "Electric"], "Debug", "PowerFactor %s WidgetType: %s Value: %s (%s)" % (
            NwkId, WidgetType, value, type(value)), NwkId)

        sValue = str(round(value, 1))
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)

    if "Power" in cluster_types:  # Instant Power/Watts
        # Power and Meter usage are triggered only with the Instant Power usage.
        # it is assumed that if there is also summation provided by the device, that
        # such information is stored on the data structuture and here we will retreive it.
        # value is expected as String

        if (Attribute_ in ("", "050f") or ClusterId == "000c") and WidgetType in ( "Power", "Meter", "P1Meter", "P1Meter_HPHC"):  # kWh
            self.log.logging(["Widget","Electric"], "Debug", "------> %s Processing Instant Power  : %s for %s" % (NwkId, value, WidgetType), NwkId)

            if (
                (( isinstance( value, (int, float)) and value < 0) or (float(value) < 0) )
                and is_PowerNegative_widget( ClusterTypeList)
                and not (WidgetType == "P1Meter" and is_p1meter_import_export(self, NwkId))
            ):
                self.log.logging(["Widget","Electric"], "Debug", "------>There is a PowerNegative widget and the value is negative. Skiping here", NwkId)
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, "0", BatteryLevel, SignalLevel)
                return

            if WidgetType == "Power":
                self.log.logging(["Widget","Electric"], "Debug", "------> Power  : %s" % value, NwkId)
                sValue = value
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, str(sValue), BatteryLevel, SignalLevel)

            if WidgetType in ( "Meter", "P1Meter", "P1Meter_HPHC"):
                if WidgetType == "Meter" and model_name not in ZLINK_CONF_MODEL:
                    # Will be updated when looking after Meter
                    pass
                else:
                    self.log.logging(["Widget","Electric"], "Debug", "------> %s  : %s" % (WidgetType, value), NwkId)
                    process_p1meters_meter_with_instant_power(self, WidgetType, Attribute_, value, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, NwkId, Ep, BatteryLevel, SignalLevel)

        if WidgetType == "ProdPower" and Attribute_ == "":
            if value > 0:
                self.log.logging(["Widget","Electric"], "Debug", "------>the value is Positive. Skiping here", NwkId)
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, "0", BatteryLevel, SignalLevel)
                return

            sValue = abs(value)
            self.log.logging(["Widget","Electric"], "Debug", "------>PowerNegative  : %s" % sValue, NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, str(sValue), BatteryLevel, SignalLevel)

        if WidgetType == "ProdPower" and Attribute_ == "0016":
            sValue = value
            self.log.logging(["Widget","Electric"], "Debug", "------> Puissance injectée  : %s" % sValue, NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, str(sValue), BatteryLevel, SignalLevel)

        if (WidgetType == "P1Meter_ZL" and model_name in ZLINK_CONF_MODEL and Attribute_ in ( "0100", "0102", "0104", "0106", "0108", "010a")):

            # Ep 01 stores Base, or HC/HP, or BBRHCJB/BBRHPJB, Ep f2 BBRHCJW/BBRHPJW, Ep f3 BBRHCJR/BBRHPJR
            zlinky_indexes = get_zlinky_p1meter_indexes(self, NwkId, Ep)
            if zlinky_indexes is None or Attribute_ not in zlinky_indexes:
                return
            usage1_attribute, usage2_attribute = zlinky_indexes

            tarif_color = get_tarif_color( self, NwkId )

            self.log.logging(["ZLinky","Electric"], "Debug", "------>  P1Meter_ZL : %s Attribute: %s  Color: %s (%s)" % (
                value, Attribute_, tarif_color, type(value)), NwkId)
            
            # P1Meter report Instant and Cummulative Power.
            # We need to retreive the Cummulative Power.
            cur_usage1, cur_usage2, cur_return1, cur_return2, cur_cons, cur_prod = retrieve_data_from_current(self, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, "0;0;0;0;0;0")
            usage1 = usage2 = return1 = return2 = cons = prod = 0
            self.log.logging("ZLinky", "Debug", "------>  P1Meter_ZL (%s): retreive value: %s;%s;%s;%s;%s;%s" % (Ep, cur_usage1, cur_usage2, cur_return1, cur_return2, cur_cons, cur_prod), NwkId)

            # We are so receiving a usage update
            self.log.logging( ["ZLinky","Electric"], "Debug", "------>  P1Meter_ZL : Trigger by Index Update %s Ep: %s" % (Attribute_, Ep), NwkId, )
            cons = get_instant_power(self, NwkId)
            if Attribute_ == usage1_attribute:
                # Usage 1 / HC (HP with LINKY_HPHC_ORDER = HP_HC)
                usage1 = int(round(float(value), 0))
                usage2 = cur_usage2
                return1 = cur_return1
                return2 = cur_return2
                if usage1 == cur_usage1:
                    # Skip update as there is no consumption
                    return

            elif Attribute_ == usage2_attribute:
                # Usage 2 / HP (HC with LINKY_HPHC_ORDER = HP_HC)
                usage1 = cur_usage1
                usage2 = int(round(float(value), 0))
                return1 = cur_return1
                return2 = cur_return2
                if usage2 == cur_usage2:
                    # Skip update as there is no consumption
                    return

            if tarif_color == "Blue" and Ep != "01" or tarif_color == "White" and Ep != "f2" or tarif_color == "Red" and Ep != "f3":
                cons = 0.0

            sValue = "%s;%s;%s;%s;%s;%s" % (usage1, usage2, return1, return2, cons, cur_prod)
            self.log.logging(["ZLinky","Electric"], "Debug", "------>  P1Meter_ZL (%s): %s" % (Ep, sValue), NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, str(sValue), BatteryLevel, SignalLevel)

    if "Meter" in cluster_types:  # Meter Usage.
        
        if WidgetType == "GazMeter" and Attribute_ == "0000":
            # Gaz Meter 
            sValue = "%s" %value
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)
            
        elif WidgetType == "Counter" and Attribute_ == "0000":
            sValue = "%s" %int(value)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)

        elif WidgetType == "ConsoMeter" and Attribute_ == "0000":
            # Consummed Energy
            sValue = "%s" %int(value)
            self.log.logging(["Widget", "Electric"], "Debug", "------>ConsoMeter  : %s" % sValue, NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)

        elif WidgetType == "ProdMeter" and Attribute_ == "0001":
            # Produced Energy injected
            sValue = "%s" %int(value)
            self.log.logging(["Widget", "Electric"], "Debug", "------>Energie injectée totale  : %s" % sValue, NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)

        elif WidgetType == "P1Meter" and Attribute_ in ("0000", "0001") and is_p1meter_import_export(self, NwkId):
            # Import/export meter: delivered (0x0000) feeds Usage1, received (0x0001) feeds Return1
            self.log.logging(["Widget","Electric"], "Debug", "------>  P1Meter import/export - %s : %s (%s)" % (Attribute_, value, type(value)), NwkId)
            process_p1meters_meter_with_summation(self, WidgetType, Attribute_, value, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, NwkId, Ep, BatteryLevel, SignalLevel)

        elif WidgetType in ( "Meter", "P1Meter") and Attribute_ == "0000" and model_name not in ZLINK_CONF_MODEL:
            # Only Usage 1 ( Total Index)
            self.log.logging(["Widget","Electric"], "Debug", "------>  %s : %s (%s)" % (WidgetType, value, type(value)), NwkId)
            process_p1meters_meter_with_summation(self, WidgetType, Attribute_, value, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, NwkId, Ep, BatteryLevel, SignalLevel)

        elif WidgetType == "P1Meter_HPHC" and Attribute_ == "0100":  # HC
            # Value represent Index (Summation) for Usage1
            self.log.logging(["Widget","Electric"], "Debug", "------>  P1Meter_HPHC - HC : %s (%s)" % (value, type(value)), NwkId)
            process_p1meters_meter_with_summation(self, "P1Meter", Attribute_, value, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, NwkId, Ep, BatteryLevel, SignalLevel)

        elif WidgetType == "P1Meter_HPHC" and Attribute_ == "0102":  # HP
            # Value represent Index (Summation) for Usage2
            self.log.logging(["Widget","Electric"], "Debug", "------>  P1Meter_HPHC - HP : %s (%s)" % (value, type(value)), NwkId)
            process_p1meters_meter_with_summation(self, "P1Meter", Attribute_, value, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, NwkId, Ep, BatteryLevel, SignalLevel)

        # value is string an represent the Instant Usage
        elif (
            model_name in ZLINK_CONF_MODEL
            and WidgetType == "Meter" 
            and ( 
                Attribute_ == "0000" 
                or ( Attribute_ in ("0100", "0102") and Ep == "01") 
                or ( Attribute_ in ("0104", "0106") and Ep == "f2")
                or ( Attribute_ in ("0108", "010a") and Ep == "f3")
                )
            ):
            
            # This is the case where we have to update Meter for ZLinky. We must use the Total Index for summation
            check_set_meter_widget( self, Devices, NwkId, device_id_ieee, device_unit, prev_nValue, prev_sValue, 0)    
            instant, _summation = retrieve_data_from_current(self, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, "0;0")
            instant = round(float(instant), 2)
            summation = int(round(float(zlinky_sum_all_indexes( self, NwkId )), 2))
            self.log.logging(["ZLinky","Electric"], "Debug", "------> Summation for Meter : %s" %summation, NwkId)
            
            sValue = "%s;%s" % (instant, summation)
            self.log.logging(["ZLinky","Electric"], "Debug", "------>  : " + sValue, NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)
            
        elif WidgetType == "Meter" and Attribute_ == "050f":
            # We receive Instant Power
            process_instant_power(self, model_name, WidgetType, Attribute_, value, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, NwkId, Ep, BatteryLevel, SignalLevel)

        elif (WidgetType == "Meter" and Attribute_ == "") or (WidgetType == "Power" and ClusterId == "000c"):  # kWh
            # We receive Instant
            self.log.logging(["Widget","Electric"], "Debug", f"- {device_id_ieee} {device_unit} Instant Power via Attribute: '{Attribute_}' received {value}", NwkId)
            process_instant_power(self, model_name, WidgetType, Attribute_, value, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, NwkId, Ep, BatteryLevel, SignalLevel)

    if ClusterType == "WaterCounter" and WidgetType == "WaterCounter":
        # /json.htm?type=command&param=udevice&idx=IDX&nvalue=0&svalue=INCREMENT
        # INCREMENT = Integer of the increment of the counter. 
        # For Counters the standard counter dividers apply (menu setup - settings - tab counters)
        # will increment the counter value by 1. 
        # To reset an incremental counter, set the svalue to a negative integer equal to the current total of the counter. 
        # value is the increment itself, or a dict carrying it under "water_counter_l" (a dict without it means
        # the producer has nothing to add).
        increment = value.get("water_counter_l") if isinstance(value, dict) else value
        if increment is None:
            self.log.logging("Widget", "Debug", "WaterCounter ------> nothing to add", NwkId)
            return
        sValue = "%s" %increment
        self.log.logging("Widget", "Debug", "WaterCounter ------>  : %s" %sValue, NwkId)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)
        return

    if ClusterType == "Flow" and WidgetType == "Flow":
        # Domoticz Waterflow (L/min): value is the flow itself, or a dict carrying it under "flow_l_min"
        # (a dict without it means the producer has nothing new to display).
        flow = value.get("flow_l_min") if isinstance(value, dict) else value
        if flow is None:
            self.log.logging("Widget", "Debug", "Waterflow measurement ------> nothing to display", NwkId)
            return
        sValue = "%s" %flow
        self.log.logging("Widget", "Debug", "Waterflow measurement ------>  : %s" %sValue, NwkId)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)
        return

    if "Voltage" in cluster_types and (WidgetType == "Voltage" and Attribute_ == ""):
        nValue = round(float(value), 2)
        sValue = "%s" % nValue
        self.log.logging(["Widget", "Electric"], "Debug", "------>  : " + sValue, NwkId)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)

    if "ThermoSetpoint" in cluster_types and (WidgetType == "ThermoSetpoint" and Attribute_ in ("4003", "0012")):
        setpoint = round(float(value), 2)
        # Normalize SetPoint value with 2 digits
        sValue = str_round(float(setpoint), 2)  # 2 decimals
        self.log.logging("Widget", "Debug", "------>  Thermostat Setpoint: %s %s" % (0, setpoint), NwkId)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)

    if "Analog" in cluster_types:
        if WidgetType == "Voc" and Attribute_ == "":
            sValue = str( value )
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)

        elif WidgetType == "Motionac01" and Ep == "01":  # Motionac01
            if value <= 7:
                nValue= value + 1
                sValue = str(nValue * 10)
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)
        
        elif WidgetType == "Analog":
            # Analog Value from Analog Input cluster
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, value, BatteryLevel, SignalLevel)

    if ("XCube" in cluster_types) or ("Analog" in cluster_types and model_name in ("lumi.sensor_cube.aqgl01", "lumi.sensor_cube")):  # XCube Aqara or Xcube
        if WidgetType == "Aqara" :
            self.log.logging(
                "Widget",
                "Debug",
                "-------->  XCube Aqara Ep: %s Attribute_: %s Value: %s = " % (Ep, Attribute_, value),
                NwkId,
            )
            if Ep == "02" and Attribute_ == "":  # Magic Cube Aqara
                self.log.logging("Widget", "Debug", "---------->  XCube update device with data = " + str(value), NwkId)
                nValue = int(value)
                sValue = value
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)

            elif Ep == "03":  # Magic Cube Aqara Rotation
                if Attribute_ == "0055":  # Rotation Angle
                    self.log.logging(
                        "Widget",
                        "Debug",
                        "---------->  XCube update Rotaion Angle with data = " + str(value),
                        NwkId,
                    )
                    # Update Text widget ( unit + 1 )
                    nValue = 0
                    sValue = value
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit + 1, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)

                else:
                    self.log.logging("Widget", "Debug", "---------->  XCube update  with data = " + str(value), NwkId)
                    nValue = int(value)
                    sValue = value
                    if nValue == 80:
                        nValue = 8

                    elif nValue == 90:
                        nValue = 9

                    self.log.logging(
                        "Widget",
                        "Debug",
                        "-------->  XCube update device with data = %s , nValue: %s sValue: %s" % (value, nValue, sValue),
                        NwkId,
                    )
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)

        elif WidgetType == "XCube" and Ep == "02":  # cube xiaomi
            if value == "0000":  # shake
                state = "10"
                data = "01"
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, int(data), str(state), BatteryLevel, SignalLevel, ForceUpdate_=True)

            elif value in ("0204", "0200", "0203", "0201", "0202", "0205"):
                state = "50"
                data = "05"
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, int(data), str(state), BatteryLevel, SignalLevel, ForceUpdate_=True)

            elif value in ("0103", "0100", "0104", "0101", "0102", "0105"):  # Slide/M%ove
                state = "20"
                data = "02"
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, int(data), str(state), BatteryLevel, SignalLevel, ForceUpdate_=True)

            elif value == "0003":  # Free Fall
                state = "70"
                data = "07"
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, int(data), str(state), BatteryLevel, SignalLevel, ForceUpdate_=True)

            elif "0004" <= value <= "0059":  # 90°
                state = "30"
                data = "03"
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, int(data), str(state), BatteryLevel, SignalLevel, ForceUpdate_=True)

            elif value >= "0060":  # 180°
                state = "90"
                data = "09"
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, int(data), str(state), BatteryLevel, SignalLevel, ForceUpdate_=True)

    if "Valve" in cluster_types and (WidgetType == "Valve" and Attribute_ in ("026d", "4001", "0008")):
        self.log.logging("Widget", "Debug", "Valve (Pi Demand) %s WidgetType: %s Value: %s (%s) Attribute_: %s" % (
            NwkId, WidgetType, value, type(value), Attribute_), NwkId)
        sValue = str(value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)

    if ClusterType == "FanControl" and WidgetType == "FanControl" and model_name in ( "Aidoo Zigbee", ):
        self.log.logging([ "Widget" "Thermostats"], "Debug", f"FanControl Value: {value} ({type(value)})", NwkId)
        FAN_MODE = {
            0: (0, "00"),  # Off
            1: (2, "20"),  # Low
            2: (3, "30"),  # Medium
            3: (4, "40"),  # High
            5: (1, "10"),  # Auto
        }
        if value in FAN_MODE:
            nValue, sValue = FAN_MODE[value]
            self.log.logging([ "Widget" "Thermostats"], "Debug", f"FanControl Value: {value} -> {nValue}:{sValue}", NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)
        return

    if "ThermoMode" in cluster_types:  # Thermostat Mode
        self.log.logging("Widget", "Debug", "ThermoMode %s WidgetType: %s Value: %s (%s) Attribute_: %s" % ( 
            NwkId, WidgetType, value, type(value), Attribute_), NwkId)

        if WidgetType == "ThermoModeEHZBRTS" and Attribute_ == "e010":  # Thermostat Wiser
            # value is str
            self.log.logging("Widget", "Debug", "------>  EHZBRTS Schneider Thermostat Mode %s" % value, NwkId)
            THERMOSTAT_MODE = {
                0: "00",  # Mode Off
                1: "10",  # Manual
                2: "20",  # Schedule
                3: "30",  # Energy Saver
                4: "40",  # Schedule Energy Saver
                5: "50",  # Holiday Off
                6: "60",  # Holiday Frost Protection
            }
            _mode = int(value, 16)
            if _mode in THERMOSTAT_MODE:
                nValue = _mode
                sValue = THERMOSTAT_MODE[_mode]
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

        elif WidgetType == "HeatingSwitch" and Attribute_ == "001c":
            self.log.logging("Widget", "Debug", "------>  HeatingSwitch %s" % value, NwkId)
            if value == 0:
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, "Off", BatteryLevel, SignalLevel)
            elif value == 4:
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 1, "On", BatteryLevel, SignalLevel)

        elif WidgetType == "HeatingStatus" and Attribute_ == "0124":
            self.log.logging("Widget", "Debug", "------>  HeatingStatus %s" % value, NwkId)
            if value == 0:
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, "Not Heating", BatteryLevel, SignalLevel)
            elif value == 1:
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 1, "Heating", BatteryLevel, SignalLevel)

        elif WidgetType == "ThermoOnOff" and Attribute_ == "6501":
            self.log.logging("Widget", "Debug", "------>  Thermo On/Off %s" % value, NwkId)
            if value == 0:
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, "Off", BatteryLevel, SignalLevel)
            elif value == 1:
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 1, "On", BatteryLevel, SignalLevel)

        elif WidgetType == "HACTMODE" and Attribute_ == "e011":   # Wiser specific Fil Pilote
            # value is str
            self.log.logging("Widget", "Debug", "------>  ThermoMode HACTMODE: %s" % (value), NwkId)
            THERMOSTAT_MODE = {0: "10", 1: "20"}  # Conventional heater  # fip enabled heater
            _mode = ((int(value, 16) - 0x80) >> 1) & 1

            if _mode in THERMOSTAT_MODE:
                sValue = THERMOSTAT_MODE[_mode]
                nValue = _mode + 1
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

        elif WidgetType == "LegranCableMode" and ClusterId == "fc01":    # Legrand
            # value is str
            self.log.logging("Widget", "Debug", "------>  Legrand Mode: %s" % (value), NwkId)
            THERMOSTAT_MODE = {0x0100: "10", 0x0200: "20"}    # Conventional heater  # fip enabled heater
            _mode = int(value, 16)

            if _mode not in THERMOSTAT_MODE:
                return

            sValue = THERMOSTAT_MODE[_mode]
            nValue = int(sValue) // 10
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

        elif WidgetType == "FIP" and Attribute_ in ("0000", "e020"):     # Wiser specific Fil Pilote
            # value is str
            self.log.logging("Widget", "Debug", "------>  ThermoMode FIP: %s" % (value), NwkId)
            FIL_PILOT_MODE = {
                0: "10",
                1: "20",  # confort -1
                2: "30",  # confort -2
                3: "40",  # eco
                4: "50",  # frost protection
                5: "60",
            }
            _mode = int(value, 16)
            if _mode not in FIL_PILOT_MODE:
                return
            nValue = _mode + 1
            sValue = FIL_PILOT_MODE[_mode]

            if Attribute_ == "e020":      # Wiser specific Fil Pilote
                if "0201" in self.ListOfDevices[NwkId]["Ep"][Ep]:
                    if "e011" in self.ListOfDevices[NwkId]["Ep"][Ep]["0201"]:
                        if self.ListOfDevices[NwkId]["Ep"][Ep]["0201"]["e011"] != {} and self.ListOfDevices[NwkId]["Ep"][Ep]["0201"]["e011"] != "":
                            _value_mode_hact = self.ListOfDevices[NwkId]["Ep"][Ep]["0201"]["e011"]
                            _mode_hact = ((int(_value_mode_hact, 16) - 0x80)) & 1
                            if _mode_hact == 0:
                                self.log.logging("Widget", "Debug", "------>  Disable FIP widget: %s" % (value), NwkId)
                                nValue = 0
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

            elif ClusterId == "fc40":  # Legrand FIP
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

        elif WidgetType == "ThermoMode_3" and Attribute_ == "001c":
            #   0x00: Off
            #   0x01: Confort
            #   0x03: No-Freeze
            if "ThermoMode_3" not in SWITCH_SELECTORS:
                return
            if int(value) == 0x00:
                # Off # 00
                nValue = 0
                sValue = "Off"
            elif int(value) == 0x01:
                # Confort # 10
                nValue = 1
                sValue = "10"
            elif int(value) == 0x03:
                # No-Freeze # 20
                nValue = 2
                sValue = "20"
            else:
                # Unknow
                self.log.logging("Widget", "Error", "MajDomoDevice - Unknown value for %s/%s, ClusterId: %s, value: %s, Attribute_=%s," % (NwkId, Ep, ClusterId, value, Attribute_), NwkId)
                return
            self.log.logging("Widget", "Debug", "------>  Thermostat Mode 3 %s %s:%s" % (value, nValue, sValue), NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

        elif WidgetType == "ThermoMode_2" and Attribute_ == "001c":
            # Use by Tuya TRV
            if "ThermoMode_2" not in SWITCH_SELECTORS:
                return
            if value not in SWITCH_SELECTORS["ThermoMode_2"]:
                self.log.logging("Widget", "Error", "Unknown TermoMode2 value: %s" % value, NwkId)
                return
            nValue = SWITCH_SELECTORS["ThermoMode_2"][value][0]
            sValue = SWITCH_SELECTORS["ThermoMode_2"][value][1]
            self.log.logging("Widget", "Debug", "------>  Thermostat Mode 2 %s %s:%s" % (value, nValue, sValue), NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

        elif WidgetType == "ThermoMode_4" and Attribute_ == "001c":
            # Use by Tuya TRV
            nValue = value
            sValue = '%02d' %( nValue * 10)
            self.log.logging("Widget", "Debug", "------>  Thermostat Mode 4 %s %s:%s" % (value, nValue, sValue), NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

        elif WidgetType in ("ThermoMode_5", "ThermoMode_6") and Attribute_ == "001c":
            # Use by Tuya TRV
            nValue = value
            sValue = '%02d' %( nValue * 10)
            self.log.logging("Widget", "Debug", "------>  Thermostat Mode 5 %s %s:%s" % (value, nValue, sValue), NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)
            
        elif model_name == "TS0601-eTRV5" and WidgetType in ("ThermoMode_5",) and Attribute_ == "6501":   
            if value == 0:
                self.log.logging("Widget", "Debug", "------>  Thermostat Mode 5 %s %s:%s" % (value, 0, '00'), NwkId)
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, '00', BatteryLevel, SignalLevel)
                        
        elif WidgetType in ("ThermoMode", "ACMode", ) and Attribute_ == "001c":
            # value seems to come as int or str. To be fixed
            if model_name in ("Aidoo Zigbee",):
                VALUE_MAPPING = {
                    "00": (0, "00"),  # Off
                    "10": (1, "10"),  # Auto
                    "20": (2, "20"),  # Cool
                    "30": (3, "30"),  # Heat
                    "50": (5, "50"),  # Fan
                    "40": (4, "40"),  # Dry
                }

                self.log.logging("Widget", "Debug", "------> Aidoo Zigbee Thermostat Mode %s type: %s" % (value, type(value)), NwkId)
                if value in VALUE_MAPPING:
                    nValue, sValue = VALUE_MAPPING[value]
                    self.log.logging("Widget", "Debug", "------>  Thermostat Mode %s %s:%s" % (value, nValue, sValue), NwkId)
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)
                return
            
            if WidgetType == "ThermoMode":
                # THERMOSTAT_MODE_2_LEVEL gives the ThermoMode level directly:
                # Off 00, Auto 10, Cool 20, Heat 30, Dry 40, Fan 50 (LevelNames of the selector,
                # and THERMOSTAT_LEVEL_2_MODE on the command side)
                level = THERMOSTAT_MODE_2_LEVEL.get(value)
                if level is None:
                    self.log.logging("Widget", "Debug", "------>  ThermoMode unknown System Mode %s (%s)" % (value, type(value)), NwkId)
                    return
                self.log.logging("Widget", "Debug", "------>  ThermoMode System Mode %s -> %s:%s" % (value, int(level) // 10, level), NwkId)
                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, int(level) // 10, level, BatteryLevel, SignalLevel)
                return

            # ACMode: Off 00, Cool 10, Heat 20, Dry 30, Fan 40 (no Auto level)
            if value in THERMOSTAT_MODE_2_LEVEL:
                if THERMOSTAT_MODE_2_LEVEL[value] == "00":  # Off
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, "00", BatteryLevel, SignalLevel)
                elif THERMOSTAT_MODE_2_LEVEL[value] == "20":  # Cool
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 1, "10", BatteryLevel, SignalLevel)
                elif THERMOSTAT_MODE_2_LEVEL[value] == "30":  # Heat
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 2, "20", BatteryLevel, SignalLevel)
                elif THERMOSTAT_MODE_2_LEVEL[value] == "40":  # Dry
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 3, "30", BatteryLevel, SignalLevel)
                elif THERMOSTAT_MODE_2_LEVEL[value] == "50":  # Fan
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 4, "40", BatteryLevel, SignalLevel)
                    
        elif WidgetType in ("CAC221ACMode", ) and Attribute_ == "001c":
            self.log.logging("Widget", "Debug", "------>  Thermostat CAC221ACMode %s type: %s" % (value, type(value)), NwkId)
            if value in THERMOSTAT_MODE_2_LEVEL:
                if THERMOSTAT_MODE_2_LEVEL[value] == "00":  # Off
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, "00", BatteryLevel, SignalLevel)
                elif THERMOSTAT_MODE_2_LEVEL[value] == "10":  # Auto
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 1, "10", BatteryLevel, SignalLevel)
                elif THERMOSTAT_MODE_2_LEVEL[value] == "20":  # Cool
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 2, "20", BatteryLevel, SignalLevel)
                elif THERMOSTAT_MODE_2_LEVEL[value] == "30":  # Heat
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 3, "30", BatteryLevel, SignalLevel)
                elif THERMOSTAT_MODE_2_LEVEL[value] == "40":  # Dry
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 4, "40", BatteryLevel, SignalLevel)
                elif THERMOSTAT_MODE_2_LEVEL[value] == "50":  # Fan
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 5, "50", BatteryLevel, SignalLevel)

    if ClusterType == "PM25" and WidgetType == "PM25":
        svalue = str(value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, svalue, BatteryLevel, SignalLevel)

    if ClusterType == "PM25" and WidgetType == "SmokePPM":
        svalue = str(value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, svalue, BatteryLevel, SignalLevel)
        
    if ClusterType == "WaterVolume" and WidgetType == "WaterVolume":
        # Domoticz Custom sensor (L): value is the volume itself, or a dict carrying it under "water_volume_l"
        # (a dict without it means the producer has nothing new to display).
        volume = value.get("water_volume_l") if isinstance(value, dict) else value
        if volume is None:
            self.log.logging("Widget", "Debug", "------>  WaterVolume: nothing to display", NwkId)
            return
        self.log.logging("Widget", "Debug", "------>  WaterVolume: %s L" % (volume,), NwkId)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, str(volume), BatteryLevel, SignalLevel)
        return

    if ClusterType == "phMeter" and WidgetType == "phMeter":
        self.log.logging("Widget", "Debug", "------>  pH: %s" % (value,), NwkId)
        svalue = str(value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, svalue, BatteryLevel, SignalLevel)

    if ClusterType == "ec" and WidgetType == "ec":
        self.log.logging("Widget", "Debug", "------>  EC: %s" % (value,), NwkId)
        svalue = str(value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, svalue, BatteryLevel, SignalLevel)

    if ClusterType == "orp" and WidgetType == "orp":
        self.log.logging("Widget", "Debug", "------>  ORP: %s" % (value,), NwkId)
        svalue = str(value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, svalue, BatteryLevel, SignalLevel)

    if ClusterType == "freeChlorine" and WidgetType == "freeChlorine":
        self.log.logging("Widget", "Debug", "------>  FreeChlorine: %s" % (value,), NwkId)
        svalue = str(value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, svalue, BatteryLevel, SignalLevel)

    if ClusterType == "salinity" and WidgetType == "salinity":
        self.log.logging("Widget", "Debug", "------>  Salinity: %s" % (value,), NwkId)
        svalue = str(value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, svalue, BatteryLevel, SignalLevel)

    if ClusterType == "tds" and WidgetType == "tds":
        self.log.logging("Widget", "Debug", "------>  TDS: %s" % (value,), NwkId)
        svalue = str(value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, svalue, BatteryLevel, SignalLevel)

    if ClusterType == "RainIntensity" and WidgetType == "RainIntensity":
        self.log.logging("Widget", "Debug", "------>  RainIntensity: %s" % (value,), NwkId)
        svalue = str(value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, svalue, BatteryLevel, SignalLevel)

    if ClusterType == "Alarm" and WidgetType == "AirPurifierAlarm":
        nValue = 0
        sValue = "%s %% used" %( value, )
        # This is Alarm for Air Purifier
        if value >= 100:
            # Red
            nValue = 4
        elif value >= 90:
            # Orange
            nValue = 3
        elif value >= 70:
            # Yellow
            nValue = 2
        else:
            # Green
            nValue = 1
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

    if Attribute_ == "0006" and ClusterType == "FanControl" and WidgetType == "AirPurifierMode":
        nValue = value
        sValue = "%s" %(10 * value,)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

    if Attribute_ == "0007" and ClusterType == "FanControl" and WidgetType == "FanSpeed":
        sValue = str(round(value, 1))
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)

    if Attribute_ == "0001" and WidgetType == "OutDoorTemperature" and "OutDoorTemperature" in cluster_types:
        nValue = value
        sValue = "%s" %(value,)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

    if Attribute_ == "0014" and WidgetType == "UnoccupiedHeatingSetpoint" and "UnoccupiedHeatingSetpoint" in cluster_types:
        sValue = str_round(float(value), 2)
        self.log.logging("Widget", "Debug", "------>  Thermostat UnOccupiedSetpoint: %s %s" % (0, sValue), NwkId)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)

    if Attribute_ == "0011" and WidgetType == "OccupiedCollingSetpoint" and "OccupiedCollingSetpoint" in cluster_types:
        nValue = value
        sValue = "%s" %(10 * value,)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

    if ClusterType == "Temp" and WidgetType == "AirQuality" and Attribute_ == "0002":
        # eco2 for VOC_Sensor from Nexturn is provided via Temp cluster
        nvalue = round(value, 0)
        svalue = "%s" % (nvalue)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nvalue, svalue, BatteryLevel, SignalLevel)

    if ClusterType == "Temp" and WidgetType == "Voc" and Attribute_ == "0003":
        # voc for VOC_Sensor from Nexturn is provided via Temp cluster
        svalue = "%s" % (round(value, 1))
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, svalue, BatteryLevel, SignalLevel)

    if ClusterType == "Temp" and WidgetType == "CH2O" and Attribute_ == "0004":
        # ch2o for Tuya Smart Air fis provided via Temp cluster
        svalue = "%s" % (round(value, 2))
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, svalue, BatteryLevel, SignalLevel)

    if ClusterType == "Temp" and WidgetType == "CarbonDioxyde" and Attribute_ == "0005":
        # CarbonDioxyde for Tuya Smart Air provided via Temp cluster
        svalue = "%s" % (round(value, 1))
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, svalue, BatteryLevel, SignalLevel)

    if ClusterType == "Temp" and WidgetType in ("Temp", "Temp+Hum", "Temp+Hum+Baro") and Attribute_ == "":  # temperature
        
        if check_erratic_value(self, NwkId, "Temp", value, -50, 100):
            # We got an erratic value, no update to Domoticz
            self.log.logging(["Widget", "Temperature"], "Debug", "%s Receive an erratic Temp: %s, WidgetType: >%s<" % (
                NwkId, value, WidgetType), NwkId)
            return

        self.log.logging(["Widget", "Temperature"], "Debug", "------>  Temp: %s, WidgetType: >%s<" % (value, WidgetType), NwkId)
        adjvalue = temp_adjustement_value(self, Devices, NwkId, device_id_ieee, device_unit)

        current_temp, current_humi, current_hum_stat, current_baro, current_baro_forecast = retrieve_data_from_current(self, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, "0;0;0;0;0")

        if WidgetType == "Temp":
            NewSvalue = str(round(value + adjvalue, 1))
            self.log.logging(["Widget", "Temperature"], "Debug", "------>  Temp update: %s" % (NewSvalue), NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, NewSvalue, BatteryLevel, SignalLevel)

        elif WidgetType == "Temp+Hum":
            NewSvalue = f"{round(value + adjvalue, 1)};{current_humi};{current_hum_stat}"
            self.log.logging(["Widget", "Temperature", "Humidity"], "Debug", "------>  Temp+Hum update:  %s" % (NewSvalue), NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, NewSvalue, BatteryLevel, SignalLevel)

        elif WidgetType == "Temp+Hum+Baro":
            NewSvalue = f"{round(value + adjvalue, 1)};{current_humi};{current_hum_stat};{current_baro};{current_baro_forecast}"
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, NewSvalue, BatteryLevel, SignalLevel)

    if ClusterType == "Humi" and WidgetType in ("Humi", "Temp+Hum", "Temp+Hum+Baro"):  # humidite
        self.log.logging(["Widget", "Humidity"], "Debug", "------>  Humi: %s, WidgetType: >%s<" % (value, WidgetType), NwkId)

        # Plugin will adjust value
        humidity_adjustement = get_device_config_param(self, NwkId, "humi_calibration")
        if humidity_adjustement and isinstance( humidity_adjustement, (int, float)):
            value = value + humidity_adjustement
            self.log.logging(["Widget", "Humidity"], "Debug", "------>  Humi adjusted with calibration %s to %s" % (humidity_adjustement, value), NwkId)

        # Humidity Status
        humi_status = calculate_humidity_status(value)
        current_temp, current_humi, current_hum_stat, current_baro, current_baro_forecast = retrieve_data_from_current(self, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, "0;0;0;0;0")

        if WidgetType == "Humi":
            NewSvalue = "%s" % humi_status
            self.log.logging(["Widget", "Humidity"], "Debug", "------>  Humi update: %s - %s" % (value, NewSvalue), NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, int(value), NewSvalue, BatteryLevel, SignalLevel)

        elif WidgetType == "Temp+Hum":
            NewSvalue = f"{current_temp};{value};{humi_status}"
            self.log.logging(["Widget", "Temperature", "Humidity"], "Debug", "------>  Temp+Hum update: %s" % (NewSvalue), NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, NewSvalue, BatteryLevel, SignalLevel)

        elif WidgetType == "Temp+Hum+Baro":
            NewSvalue = f"{current_temp};{value};{humi_status};{current_baro};{current_baro_forecast}"
            self.log.logging(["Widget", "Temperature", "Humidity", "Barometer"], "Debug", "------>  Temp+Hum+Baro update: %s" % (NewSvalue), NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, NewSvalue, BatteryLevel, SignalLevel)

    if ClusterType == "Baro" and WidgetType in ("Baro", "Temp+Hum+Baro"):
        self.log.logging(["Widget","Barometer"], "Debug", "------>  Baro: %s, WidgetType: %s" % (value, WidgetType), NwkId)
        
        adjvalue = baro_adjustement_value(self, Devices, NwkId, device_id_ieee, device_unit)

        baroValue = round((value + adjvalue), 1)
        self.log.logging(["Widget","Barometer"], "Debug", "------> Adj Value : %s from: %s to %s " % (adjvalue, value, baroValue), NwkId)
        
        Bar_forecast = calculate_baro_forecast(baroValue)
        current_temp, current_humi, current_hum_stat, current_baro, current_baro_forecast = retrieve_data_from_current(self, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, "0;0;0;0;0")

        if WidgetType == "Baro":
            NewSvalue = f"{baroValue};{Bar_forecast}"
            self.log.logging(["Widget","Barometer"], "Debug", "------>  Baro: %s, WidgetType: %s" % (NewSvalue, WidgetType), NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, NewSvalue, BatteryLevel, SignalLevel)

        elif WidgetType == "Temp+Hum+Baro":
            NewSvalue = f"{current_temp};{current_humi};{current_hum_stat};{baroValue};{Bar_forecast}"
            self.log.logging(["Widget", "Temperature", "Humidity", "Barometer"], "Debug", "------>  Temp+Hum+Baro update: %s" % (NewSvalue), NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, NewSvalue, BatteryLevel, SignalLevel)

    if "BSO-Orientation" in cluster_types and WidgetType == "BSO-Orientation":
        nValue = 1 + (round(int(value, 16) / 10))
        nValue = min(nValue, 10)
        sValue = str(nValue * 10)
        self.log.logging("Widget", "Debug", " BSO-Orientation Angle: 0x%s/%s Converted into nValue: %s sValue: %s" % (value, int(value, 16), nValue, sValue), NwkId)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)
        return

    if ClusterType == "Switch" and WidgetType == "SwitchAlarm":
        if isinstance(value, str):
            nValue = int(value, 16)
        else:
            _log_value_not_str(self, "DMAJ0001", NwkId, Ep, model_name, ClusterId, Attribute_, ClusterType, WidgetType, value)
            nValue = value
        sValue = "%02x" %nValue
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

    if ClusterType == "ThermostatUI" and WidgetType =="KeypadLockout" and Attribute_ == "0001":
        # Switch ChildLock
        self.log.logging("Command", "Status", "mgtCommand : Switch %s ChildLock %s" % (bool(value), NwkId), NwkId)
        nValue = value
        sValue = "Off" if value == 0 else "On"
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)
        return

    if ClusterType == "TamperSwitch" and WidgetType == "SwitchAlarm":
        nValue = value
        sValue = "%02x" %nValue
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

    if "Notification" in cluster_types and WidgetType == "Notification":
        # Notification
        # value is a str containing all Orientation information to be updated on Text Widget
        nValue = 0
        sValue = value
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)
                    
    if ClusterType in ( "Motion", "Door",) and WidgetType == "Motion":
        self.log.logging("Widget", "Debug", "------> Motion %s" % (value), NwkId)
        if isinstance(value, str):
            nValue = int(value, 16)
        else:
            _log_value_not_str(self, "DMAJ0002", NwkId, Ep, model_name, ClusterId, Attribute_, ClusterType, WidgetType, value)
            nValue = value
            
        if nValue == 1:
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 1, "On", BatteryLevel, SignalLevel, ForceUpdate_=True)
        else:
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, "Off", BatteryLevel, SignalLevel, ForceUpdate_=False)
        return

    if ClusterType == "Switch" and WidgetType == "Tilt" and Attribute_ == "Tilt":
        nValue = value
        sValue = "%02x" %nValue
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)
        return

    if ClusterType == "Switch" and WidgetType == "Vibration" and Attribute_ == "Vibration":
        nValue = value
        sValue = "%02x" %nValue
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)
        return
    
    if ClusterType == "IAS_ACE" and WidgetType == "KeypadText":
        # IAS ACE KeypadText
        nValue = 0
        sValue = value
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True, LogValue_=keypad_text_for_log(sValue))
        return

    if WidgetType == "KeypadFeedback":
        # do nothing, as this is only feedback frm Domoticz command
        self.log.logging("Widget", "Debug", "do nothing, as this is only feedback frm Domoticz command for %s/%s %s %s %s %s %s" %(
            NwkId, Ep, model_name, ClusterId, ClusterType, WidgetType, value), NwkId)
        return

    if (
        WidgetType not in ("ThermoModeEHZBRTS", "HeatingSwitch", "HeatingStatus", "ThermoMode_2", "ThermoMode_3", "ThermoSetpoint", "ThermoOnOff", "Motionac01") 
        and ( 
            ClusterType in ( "IAS_ACE", "Door", "Switch", "SwitchButton", "AqaraOppleMiddle", "Ikea_Round_5b", "Ikea_Round_OnOff", "Vibration", "OrviboRemoteSquare", "Button_3", "LumiLock", )
            or (ClusterType == WidgetType == "DoorLock")
            or (ClusterType == WidgetType == "Alarm")
            or (ClusterType == "Alarm" and WidgetType == "Tamper")
            or (ClusterType == "DoorLock" and WidgetType == "Vibration")
            or (ClusterType == "FanControl" and WidgetType == "FanControl" and model_name not in ( "Aidoo Zigbee", ))
            or ("ThermoMode" in cluster_types and WidgetType == "ACMode_2")
            or ("ThermoMode" in cluster_types and WidgetType == "ACSwing" and Attribute_ == "fd00")
            or ("ThermoMode" in cluster_types and WidgetType == "ThermoMode_7" and Attribute_ == "001c")
            or ("ThermoMode" in cluster_types and WidgetType == "ThermoMode_8" and Attribute_ == "001c")
            or (WidgetType == "KF204Switch" and ClusterType in ("Switch", "Door"))
            or (WidgetType == "Valve" and Attribute_ == "0014")
            or ("ThermoMode" in cluster_types and WidgetType == "ThermoOnOff")
            or ("Heiman" in cluster_types and WidgetType == "HeimanSceneSwitch")
        )
    ):

        # Plug, Door, Switch, Button ...
        # We reach this point because ClusterType is Door or Switch. It means that Cluster 0x0006 or 0x0500
        # So we might also have to manage case where we receive a On or Off for a LvlControl WidgetType like a dimming Bulb.
        self.log.logging( "Widget", "Debug", "------> Generic Widget for %s ClusterType: %s WidgetType: %s Value: %s" % (
            NwkId, ClusterType, WidgetType, value), NwkId, )

        if WidgetType == "Tamper" and ClusterType != "Alarm":
            self.log.logging( "Widget", "Debug", "------> Generic Widget - %s rejecting WidgetType: %s and ClusterType: %s" %(
                NwkId, ClusterType, WidgetType), NwkId)
            return

        elif WidgetType == "LvlControl" and ClusterType == "Switch":
            self.log.logging("Widget", "Debug", f"------> ClusterId: 0x0006 but we have to update a Dimmer value: {value}", NwkId)

            nValue = int(value, 16)
            sValue = prev_sValue

            if is_dimmable_blind(self, Devices, device_id_ieee, device_unit):
                if value in ("00", "01") and is_profalux_shutter(self, NwkId):
                    # Moved with a plain Move to Level, its OnOff stays Off even fully open: only the level gives the position
                    self.log.logging("Widget", "Debug", f"------> Profalux shutter, OnOff {value} is not its position: ignored", NwkId)
                    return

                # Handle dimmable blinds with percentage display
                if value == "00":
                    nValue, sValue = 0, "0"
                elif value == "01" and prev_sValue == "100":
                    nValue, sValue = 1, "100"
                else:
                    nValue = 2

            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

        elif ClusterType == "Switch" and WidgetType in ("Alarm", "FanControl", "ThermoMode"):
            # do nothing
            return
        
        elif ClusterType == "Door" and WidgetType in ( "Smoke", "DoorSensor"):
            nValue = int(value)
            if nValue == 0:
                sValue = "Off"
            else:
                sValue = "On"
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

        elif WidgetType == "DSwitch":
            # double switch avec EP different
            _value = int(value)
            if _value in ( 1 , 0):
                if Ep == "01":
                    nValue = 1
                    sValue = "10"
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

                elif Ep == "02":
                    nValue = 2
                    sValue = "20"
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

                elif Ep == "03":
                    nValue = 3
                    sValue = "30"
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

        elif (WidgetType == "TuyaSirenHumi" and Attribute_ != "0172") or (WidgetType == "TuyaSirenTemp" and Attribute_ != "0171") or (WidgetType == "TuyaSiren" and Attribute_ != "0168"):
            return

        elif WidgetType == "ThermoOnOff" and Attribute_ != "6501":
            nValue = value
            if nValue == 0:
                sValue = "Off"
            else:
                sValue = "On"
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=False)

        elif WidgetType == "DButton":
            # double bouttons avec EP different lumi.sensor_86sw2
            _value = int(value)
            if _value == 1:
                if Ep == "01":
                    nValue = 1
                    sValue = "10"
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)

                elif Ep == "02":
                    nValue = 2
                    sValue = "20"
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)

                elif Ep == "03":
                    nValue = 3
                    sValue = "30"
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)

        elif WidgetType == "DButton_3":
            # double bouttons avec EP different lumi.sensor_86sw2
            _value = int(value)
            data = "00"
            state = "00"
            if Ep == "01":
                if _value == 1:
                    state = "10"
                    data = "01"

                elif _value == 2:
                    state = "20"
                    data = "02"

                elif _value == 3:
                    state = "30"
                    data = "03"

                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, int(data), str(state), BatteryLevel, SignalLevel, ForceUpdate_=True)

            elif Ep == "02":
                if _value == 1:
                    state = "40"
                    data = "04"

                elif _value == 2:
                    state = "50"
                    data = "05"

                elif _value == 3:
                    state = "60"
                    data = "06"

                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, int(data), str(state), BatteryLevel, SignalLevel, ForceUpdate_=True)

            elif Ep == "03":
                if _value == 1:
                    state = "70"
                    data = "07"

                elif _value == 2:
                    state = "80"
                    data = "08"

                elif _value == 3:
                    state = "90"
                    data = "09"

                update_domoticz_widget(self, Devices, device_id_ieee, device_unit, int(data), str(state), BatteryLevel, SignalLevel, ForceUpdate_=True)

        elif WidgetType == "LvlControl" or WidgetType in ( "ColorControlRGB", "ColorControlWW", "ColorControlRGBWW", "ColorControlFull", "ColorControl", ):
            if switchType in (13, 14, 15, 16):
                # Required Numeric value
                if value == "00":
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, "0", BatteryLevel, SignalLevel)

                else:
                    # We are in the case of a Shutter/Blind inverse. If we receieve a Read Attribute telling it is On, great
                    # We only update if the shutter was off before, otherwise we will keep its Level.
                    if prev_nValue == 0 and prev_sValue == "Off":
                        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 1, "100", BatteryLevel, SignalLevel)
            else:
                # Required Off and On
                if value == "00":
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, "Off", BatteryLevel, SignalLevel)

                else:
                    if prev_sValue == "Off":
                        # We do update only if this is a On/off
                        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 1, "On", BatteryLevel, SignalLevel)

        elif WidgetType == "VenetianInverted" and model_name in ( "PR412", "CPR412", "CPR412-E") and ClusterId == "0006":
            self.log.logging( "Widget", "Debug", "--++->  %s/%s ClusterType: %s Updating %s Value: %s" % (NwkId, Ep, ClusterType, WidgetType, value), NwkId, )
            # nValue will depends if we are on % or not
            if value == '01':
                nValue = 0
                sValue = "0"

            elif value == '00':
                nValue = 1
                sValue = "100"

            elif value == 'f0':
                nValue = 17
                sValue = "0"

            self.log.logging("Widget", "Debug", "------>  %s %s/%s Value: %s:%s" % (WidgetType, NwkId, Ep, nValue, sValue), NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

        elif WidgetType in ("VenetianInverted", "Venetian", "WindowCovering", "VanneInverted", "Vanne", "Curtain", "CurtainInverted"):
            _value = int(value, 16) if isinstance(value, str) else value
            self.log.logging( "Widget", "Debug", "------>  Generic Widget for %s/%s ClusterType: %s Updating %s Value: %s" % (NwkId, Ep, ClusterType, WidgetType, _value), NwkId, )
            if WidgetType in ("VenetianInverted", "VanneInverted"):
                _value = 100 - _value
                self.log.logging("Widget", "Debug", "------>  Patching %s/%s Value: %s" % (NwkId, Ep, _value), NwkId)
            # nValue will depends if we are on % or not
            if _value == 0:
                nValue = 0
            elif _value == 100:
                nValue = 1
            else:
                if switchType in (4, 15):
                    nValue = 17
                else:
                    nValue = 2
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, str(_value), BatteryLevel, SignalLevel)

        elif (
            ((ClusterType == "FanControl" and WidgetType == "FanControl") or ("ThermoMode" in cluster_types and WidgetType == "ACSwing" and Attribute_ == "fd00"))
            and model_name in ("AC211", "AC221", "CAC221")
            and "Ep" in self.ListOfDevices[NwkId]
            and WidgetEp in self.ListOfDevices[NwkId]["Ep"]
            and "0201" in self.ListOfDevices[NwkId]["Ep"][WidgetEp]
            and "001c" in self.ListOfDevices[NwkId]["Ep"][WidgetEp]["0201"]
            and self.ListOfDevices[NwkId]["Ep"][WidgetEp]["0201"]["001c"] == 0x00
        ):
            # Thermo mode is Off, let's switch off Wing and Fan
            self.log.logging("Widget", "Debug", "------> Switch off as System Mode is Off", NwkId)
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, "00", BatteryLevel, SignalLevel)

        else:
            if WidgetType in SWITCH_SELECTORS and value in SWITCH_SELECTORS[WidgetType]:
                self.log.logging("Widget", "Debug", "------> Auto Update %s" % str(SWITCH_SELECTORS[WidgetType][value]), NwkId)

                selector_values = SWITCH_SELECTORS[WidgetType][value]

                if len(selector_values) == 2:
                    nValue, sValue = selector_values
                    _ForceUpdate = SWITCH_SELECTORS[WidgetType]["ForceUpdate"]

                    self.log.logging("Widget", "Debug", f"------> Switch update WidgetType: {WidgetType} with {str(SWITCH_SELECTORS[WidgetType])}", NwkId)
                    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=_ForceUpdate)
                else:
                    self.log.logging("Widget", "Error", f"------> len(SWITCH_SELECTORS[{WidgetType}][{value}]) == {len(selector_values)}", NwkId)
            else:
                self.log.logging("Widget", "Debug", f"------> Auto Update requested for NwkId: {NwkId} {ClusterType} {WidgetType} {value} not found in SWITCH_SELECTORS", NwkId)

    if "WindowCovering" in cluster_types and WidgetType == "ShutterCalibration" and Attribute_ == "f001":
        # Shutter Calibration
        self.log.logging("Widget", "Debug", "------>  %s/%s ShutterCalibration : %s" % (NwkId, Ep, value), NwkId)
        nValue = int( value, 16) if isinstance(value, str) else value
        if nValue == 0:
            sValue = "Off"
        elif nValue == 1:
            sValue = "On"
        else:
            sValue = "%s" % value
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

    if "WindowCovering" in cluster_types and WidgetType in ("VenetianInverted", "Venetian", "Vanne", "VanneInverted", "WindowCovering", "Curtain", "CurtainInverted", "Blind") and Attribute_ != "f001":
        self.log.logging(["Widget", "Electric"], "Debug", "------>  WindowCovering : %s" % value, NwkId)
        nValue, sValue = _domo_convert_windows_covering( self, value, Devices, device_id_ieee, device_unit, NwkId, WidgetType )
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel)

    if "LvlControl" in cluster_types:  # LvlControl ( 0x0008)
        self.log.logging("Widget", "Debug", "------>  LvlControl : %s" % value, NwkId)
        tuple_value = _domo_convert_level_control( self, Devices, device_id_ieee, device_unit, value, NwkId, switchType, WidgetType, prev_nValue, prev_sValue)
        if tuple_value :
            update_domoticz_widget(self, Devices, device_id_ieee, device_unit, tuple_value[0], tuple_value[1], BatteryLevel, SignalLevel, ForceUpdate_=tuple_value[2])

    if ClusterType in ( "ColorControlRGB", "ColorControlWW", "ColorControlRGBWW", "ColorControlFull", "ColorControl", ) and ClusterType == WidgetType:
        self.log.logging(["Widget", "Electric"], "Debug", "------>  ColorControl %s : %s" % (ClusterType, value), NwkId)
        
        # We just manage the update of the Dimmer (Control Level)
        nValue, sValue = _domo_convert_colorcontrol( self, value )
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, str(sValue), BatteryLevel, SignalLevel, Color_)

    if "Orientation" in cluster_types and WidgetType == "Orientation":
        # Xiaomi Vibration
        # value is a str containing all Orientation information to be updated on Text Widget
        nValue, sValue = _domo_convert_orientation( value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)

    if "Strenght" in cluster_types and WidgetType == "Strenght":
        # value is a str containing all Orientation information to be updated on Text Widget
        nValue, sValue = _domo_convert_strenght( value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)

    if "Distance" in cluster_types and WidgetType == "Distance":
        # value is a str containing all Distance information in cm
        nValue, sValue = _domo_convert_distance( value )
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=True)

    if "Lux" in cluster_types and WidgetType == "Lux":
        nValue, sValue = _domo_convert_lux( value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=False)

    if "Lux" in cluster_types and WidgetType == "Lux20MinAverage" and Attribute_ == "ff00":
        nValue, sValue = _domo_convert_lux( value)
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, BatteryLevel, SignalLevel, ForceUpdate_=False)

    # Check if this Device belongs to a Group. In that case update group
    CheckUpdateGroup(self, NwkId, Ep, ClusterId)

# Helpers
def _log_value_not_str(self, error_code, NwkId, Ep, model_name, ClusterId, Attribute_, ClusterType, WidgetType, value):
    """ A widget branch expecting a hex str received another type: name the cluster and the attribute it came from. """
    self.log.logging("Widget", "Error", "Looks like this value is not provided in str for %s/%s %s cluster: %s attribute: %s ClusterType: %s WidgetType: %s value: %s (%s)" % (
        NwkId, Ep, model_name, ClusterId, Attribute_, ClusterType, WidgetType, value, type(value).__name__), NwkId, context={
        "Error code": error_code, "Ep": Ep, "Model": model_name, "Cluster": ClusterId, "Attribute": Attribute_,
        "ClusterType": ClusterType, "WidgetType": WidgetType, "Value": str(value), "Value type": type(value).__name__})


def get_meter_mode_from_widget(self, Devices, NwkId, DeviceId, Unit ):
    # Mode = 0 - From device (default)
    # Mode = 1 - Computed

    _device_options = domo_read_Options( self, Devices, DeviceId, Unit,)
    self.log.logging( "Widget", "Debug", "get_meter_mode_from_widget Options: %s" %_device_options, NwkId)
    
    if _device_options is None:
        return None
    return _device_options.get('EnergyMeterMode')
 

def check_set_meter_widget( self, Devices, NwkId, DeviceId, Unit, oldnValue, oldsValue, mode):
    # Mode = 0 - From device (default)
    # Mode = 1 - Computed

    do_not_over_write_option = get_deviceconf_parameter_value(self, self.ListOfDevices[NwkId]["Model"], "DoNotOverWriteOptions")
    if do_not_over_write_option:
        return

    Options = {'EnergyMeterMode': '0'}
    
    _device_options = domo_read_Options( self, Devices, DeviceId, Unit,)
    self.log.logging( "Widget", "Debug", "check_set_meter_widget Options: %s" %_device_options, NwkId)
    
    # Do we have the Energy Mode calculation already set ?
    if "EnergyMeterMode" in _device_options:
        # Yes, let's retreive it
        Options = _device_options

    sMode = "%s" %mode
    if Options["EnergyMeterMode"] != sMode:

        Options = { "EnergyMeterMode": sMode }
        domo_update_api(self, Devices, DeviceId, Unit, oldnValue, oldsValue, Options=Options ,)


def process_instant_power(self, model_name, WidgetType, Attribute_, value, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, NwkId, Ep, BatteryLevel, SignalLevel):
    self.log.logging(["Widget", "Electric"], "Debug", f"------> process_instant_power : {WidgetType} {Attribute_} {value} ({type(value)})", NwkId)

    check_set_meter_widget(self, Devices, NwkId, device_id_ieee, device_unit, prev_nValue, prev_sValue, 0)

    instant = round(float(value), 2)

    if model_name in ZLINK_CONF_MODEL:
        summation = int(round(float(zlinky_sum_all_indexes( self, NwkId )), 2))
    else:
        summation = _retreive_summation_power(self, NwkId, Ep)  # Retrieve summation power from 0x0702/0x0000
        
    # Did we get Summation from Data Structure
    if summation is not None and summation != 0:
        summation = int(float(summation))
        sValue = "%s;%s" % (instant, summation)
        # We got summation from Device, let's check that EnergyMeterMode is
        # correctly set to 0, if not adjust
        check_set_meter_widget( self, Devices, NwkId, device_id_ieee, device_unit, prev_nValue, prev_sValue, 0)
    else:
        sValue = "%s;" % (instant)
        check_set_meter_widget( self, Devices, NwkId, device_id_ieee, device_unit, prev_nValue, prev_sValue, 1)
        # No summation retreive, so we make sure that EnergyMeterMode is
        # correctly set to 1 (compute), if not adjust
        # Could be in a Compute mode, let's retreive from Device
        _, summation = retrieve_data_from_current(self, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, "0;0")

    instant = round(float(value), 2)
    sValue = "%s;%s" % (instant, summation)
    self.log.logging(["Widget","Electric"], "Debug", f"- {device_id_ieee} {device_unit} Instant Power received {value} converted to {instant} and {summation} resulting in {sValue}", NwkId)

    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)


# P1Meter_HPHC default mapping: Usage1 (T1) <- 0x0702/0x0100 (HCHC / EASF01), Usage2 (T2) <- 0x0702/0x0102 (HCHP / EASF02)
P1METER_HPHC_DEFAULT_INDEXES = ("0100", "0102")


def _normalize_hphc_index(value):
    """Normalize a Param value such as "0102", "0x0102" or 102 into a 4 digits lowercase attribute id."""
    value = str(value).strip().lower()
    if value.startswith("0x"):
        value = value[2:]
    return value.zfill(4)


def resolve_p1meter_hphc_indexes(param_idx_hc, param_idx_hp):
    """Return ( (HC attribute for Usage1, HP attribute for Usage2), error ).

    The device Params LINKY_IDX_HC / LINKY_IDX_HP tell which of 0100/0102 carries HC and HP. They override the default
    only if both are defined and are a permutation of 0100/0102. Otherwise the default mapping is returned with a
    reason (None if no override).
    """
    if param_idx_hc is None and param_idx_hp is None:
        return P1METER_HPHC_DEFAULT_INDEXES, None

    if param_idx_hc is None or param_idx_hp is None:
        return P1METER_HPHC_DEFAULT_INDEXES, "LINKY_IDX_HC and LINKY_IDX_HP must both be defined"

    indexes = (_normalize_hphc_index(param_idx_hc), _normalize_hphc_index(param_idx_hp))
    if sorted(indexes) != sorted(P1METER_HPHC_DEFAULT_INDEXES):
        return P1METER_HPHC_DEFAULT_INDEXES, f"LINKY_IDX_HC/LINKY_IDX_HP must be 0100 and 0102 in any order, got {param_idx_hc}/{param_idx_hp}"

    return indexes, None


def get_p1meter_hphc_indexes(self, NwkId):
    """Return (HC attribute, HP attribute) of that Linky device, from LINKY_IDX_HC / LINKY_IDX_HP."""
    indexes, error = resolve_p1meter_hphc_indexes(
        get_device_config_param(self, NwkId, "LINKY_IDX_HC"),
        get_device_config_param(self, NwkId, "LINKY_IDX_HP"),
    )
    if error:
        self.log.logging(["Widget", "Electric"], "Debug", f"get_p1meter_hphc_indexes - {error}, fallback to default {indexes}", NwkId)
    return indexes


# LINKY_HPHC_ORDER: which of HC / HP is shown in Usage1 (T1) of the P1Meter widgets. HC_HP is the Domoticz default.
P1METER_HPHC_ORDERS = ("HC_HP", "HP_HC")
P1METER_HPHC_DEFAULT_ORDER = "HC_HP"


def resolve_p1meter_hphc_order(param_order):
    """Return ( "HC_HP" or "HP_HC", error ). The default HC_HP is returned with a reason if the Param is invalid."""
    if param_order is None:
        return P1METER_HPHC_DEFAULT_ORDER, None

    order = str(param_order).strip().upper()
    if order not in P1METER_HPHC_ORDERS:
        return P1METER_HPHC_DEFAULT_ORDER, f"LINKY_HPHC_ORDER must be one of {'/'.join(P1METER_HPHC_ORDERS)}, got {param_order}"

    return order, None


def get_p1meter_usage_indexes(self, NwkId):
    """Return (attribute for Usage1, attribute for Usage2) of the P1Meter widgets: HC/HP attributes put in LINKY_HPHC_ORDER."""
    hc_attribute, hp_attribute = get_p1meter_hphc_indexes(self, NwkId)
    order, error = resolve_p1meter_hphc_order(get_device_config_param(self, NwkId, "LINKY_HPHC_ORDER"))
    if error:
        self.log.logging(["Widget", "Electric"], "Debug", f"get_p1meter_usage_indexes - {error}, fallback to {order}", NwkId)
    return (hp_attribute, hc_attribute) if order == "HP_HC" else (hc_attribute, hp_attribute)


# ZLinky P1Meter_ZL default (attribute for Usage1, attribute for Usage2) per Ep: 01 Blue/Base/HCHP, f2 White, f3 Red
ZLINKY_P1METER_DEFAULT_INDEXES = {"01": ("0100", "0102"), "f2": ("0104", "0106"), "f3": ("0108", "010a")}


def get_zlinky_p1meter_indexes(self, NwkId, Ep):
    """Return (attribute for Usage1, attribute for Usage2) of the ZLinky P1Meter_ZL widget on Ep, None if not an index Ep.

    When LINKY_IDX_HC / LINKY_IDX_HP and LINKY_HPHC_ORDER swap the EASF01/EASF02 slots, the same swap is applied to the
    pair of each Tempo color Ep.
    """
    indexes = ZLINKY_P1METER_DEFAULT_INDEXES.get(Ep)
    if indexes is None or get_p1meter_usage_indexes(self, NwkId) == P1METER_HPHC_DEFAULT_INDEXES:
        return indexes
    return indexes[::-1]


def is_p1meter_import_export(self, NwkId):
    """True when the device Param P1METER_IMPORT_EXPORT is set: the P1Meter widget is a single tariff import/export meter.

    Usage1 <- 0x0702/0x0000 (delivered), Return1 <- 0x0702/0x0001 (received), and a negative instant power is shown as
    production instead of consumption. Usage2/Return2 are left untouched and 0x0702/0x0100-0x0102 (Linky HC/HP indexes)
    are never used to backfill them, as on such meters those attributes mean something else (e.g. per phase energy).
    ZLinky models are excluded, they have their own index handling.
    """
    if self.ListOfDevices.get(NwkId, {}).get("Model") in ZLINK_CONF_MODEL:
        return False
    return str(get_device_config_param(self, NwkId, "P1METER_IMPORT_EXPORT")).strip().lower() in ("1", "true", "yes", "on")


def split_p1meter_instant_power(instant_power):
    """Return (consumption, production) for a P1Meter widget, from a signed instant power (negative when exporting)."""
    return (instant_power, 0) if instant_power >= 0 else (0, -instant_power)


def process_p1meters_meter_with_summation(self, widget_type, Attribute_, value, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, NwkId, Ep, BatteryLevel, SignalLevel):
    """Handles P1Meter_HPHC processing based on the Attribute type."""
    self.log.logging(["Widget", "Electric"], "Debug", f"------> process_p1meters_meter_with_summation : {widget_type} {Attribute_} {value} ({type(value)})", NwkId)

    # Retrieve previous data
    usage1_attribute = usage2_attribute = None
    if widget_type.startswith("P1Meter"):
        cur_usage1, cur_usage2, cur_return1, cur_return2, _, cur_prod = retrieve_data_from_current( self, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, "0;0;0;0;0;0" )
        usage1_attribute, usage2_attribute = get_p1meter_usage_indexes(self, NwkId)

    # Retrieve instant power consumption
    instant_power = _retreive_instant_power(self, NwkId, Ep)
    self.log.logging(["Widget", "Electric"], "Debug", f"------> process_p1meters_meter_with_summation - retreived instant power: {instant_power} ({type(instant_power)})", NwkId)
    if instant_power is None:
        return
    instant_power = int(instant_power)

    # Convert value safely
    try:
        parsed_value = int(float(value))  # Ensures proper conversion

    except ValueError:
        self.log.logging(["Widget", "Electric"], "Error", f"Invalid value received: {value}", NwkId)
        return

    if widget_type == "Meter":
        # It is assumed that we come with Attribute 0x0000
        sValue = f"{instant_power};{parsed_value}"

    elif widget_type == "P1Meter" and Attribute_ in ("0000", "0001") and is_p1meter_import_export(self, NwkId):
        # Restricted to 0x0000 / 0x0001: P1Meter_HPHC also comes here as "P1Meter", with 0x0100 / 0x0102
        consumption, production = split_p1meter_instant_power(instant_power)
        if Attribute_ == "0000":
            # Delivered (imported) energy feeds Usage1
            sValue = f"{parsed_value};{cur_usage2};{cur_return1};{cur_return2};{consumption};{production}"
        else:
            # Received (exported) energy feeds Return1
            sValue = f"{cur_usage1};{cur_usage2};{parsed_value};{cur_return2};{consumption};{production}"

    elif widget_type.startswith("P1Meter"):
        if Attribute_ in ("0000", usage1_attribute):
            # Usage1 / HC (HP with LINKY_HPHC_ORDER = HP_HC)
            sValue = f"{parsed_value};{cur_usage2};{cur_return1};{cur_return2};{instant_power};{cur_prod}"

        elif Attribute_ == usage2_attribute:
            # Usage 2 / HP (HC with LINKY_HPHC_ORDER = HP_HC)
            sValue = f"{cur_usage1};{parsed_value};{cur_return1};{cur_return2};{instant_power};{cur_prod}"

    self.log.logging(["Widget", "Electric"], "Debug", f"------------> process_p1meters_meter_with_summation - {device_id_ieee} {device_unit} {widget_type} {sValue}", NwkId)

    # Update Domoticz widget
    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)

    if widget_type.startswith("P1Meter"):
        # IN case we are updating a Linky sensor, we might have to update the Color if we have move from 0x0102 to 0x0100
        if not get_deviceconf_parameter_value(self, self.ListOfDevices[NwkId]["Model"], "LINKY_COLOR_SENSOR"):
            return

        self.log.logging(["Widget", "Electric"], "Debug", f"process_p1meters_meter_with_summation - Checking Linky color update for {device_id_ieee} {device_unit} {widget_type} {parsed_value} versus {cur_usage1}/{cur_usage2} ({type(cur_usage1)}-{type(cur_usage1)}/{type(cur_usage2)})", NwkId)

        if (Attribute_ == usage1_attribute and parsed_value != cur_usage1) or (Attribute_ == usage2_attribute and parsed_value != cur_usage2):
            self.log.logging(["Widget", "Electric"], "Debug", f"process_p1meters_meter_with_summation - Checking Linky color update for {device_id_ieee} {device_unit} {widget_type} {sValue}", NwkId)
            if self.ListOfDevices.get(NwkId, {}).get("Model") in {"ERL Z3", "Linky Energy Sensor", }:
                check_and_update_chameleon_erz3_linky_color_if_needed(  self, NwkId, Attribute_ )


def process_p1meters_meter_with_instant_power(self, widget_type, Attribute_, value, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, NwkId, Ep, BatteryLevel, SignalLevel):
    """Handles P1Meter_HPHC processing based on the Attribute type."""
    self.log.logging(["Widget", "Electric"], "Debug", f"------> process_p1meters_meter_with_instant_power : {widget_type} {Attribute_} {value} ({type(value)})", NwkId)

    # Retrieve previous data
    import_export = widget_type == "P1Meter" and is_p1meter_import_export(self, NwkId)
    if import_export:
        cur_usage1, cur_usage2, cur_return1, cur_return2, _, cur_prod = retrieve_data_from_current( self, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, "0;0;0;0;0;0" )
        if cur_usage1 == '0':
            cur_usage1 = '%s' %(_retreive_summation_power(self, NwkId, Ep, summation_attribute="0000") or 0)
        if cur_return1 == '0':
            cur_return1 = '%s' %(_retreive_summation_power(self, NwkId, Ep, summation_attribute="0001") or 0)

    elif widget_type.startswith("P1Meter"):
        cur_usage1, cur_usage2, cur_return1, cur_return2, _, cur_prod = retrieve_data_from_current( self, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, "0;0;0;0;0;0" )
        usage1_attribute, usage2_attribute = get_p1meter_usage_indexes(self, NwkId)
        if cur_usage1 == '0':
            cur_usage1 = '%s' %(_retreive_summation_power(self, NwkId, Ep, summation_attribute=usage1_attribute) or 0)
        if cur_usage2 == '0':
            cur_usage2 = '%s' %(_retreive_summation_power(self, NwkId, Ep, summation_attribute=usage2_attribute) or 0)

    elif widget_type == "Meter":
        _, currrent_usage= retrieve_data_from_current( self, Devices, device_id_ieee, device_unit, prev_nValue, prev_sValue, "0;0" )
        if currrent_usage == '0':
            currrent_usage = '%s' %(_retreive_summation_power(self, NwkId, Ep, summation_attribute="0000") or 0)
       
    else:
        self.log.logging(["Widget", "Electric"], "Error", f"Invalid WidgetType : {widget_type} {Attribute_} {value} ({type(value)})", NwkId)
        return

        
    # Convert value safely
    try:
        instant_power = round(float(value),2)

    except ValueError:
        self.log.logging(["Widget", "Electric"], "Error", f"Invalid value received: {value}", NwkId)
        return

    if widget_type == "Meter":
        meter_mode = get_meter_mode_from_widget(self, Devices, NwkId, device_id_ieee, device_unit )
        sValue = f"{instant_power};" if meter_mode == 1 and currrent_usage == 0 else f"{instant_power};{currrent_usage}"

    elif import_export:
        consumption, production = split_p1meter_instant_power(instant_power)
        sValue = f"{cur_usage1};{cur_usage2};{cur_return1};{cur_return2};{consumption};{production}"

    elif widget_type.startswith("P1Meter"):
        sValue = f"{cur_usage1};{cur_usage2};{cur_return1};{cur_return2};{instant_power};{cur_prod}"

    self.log.logging(["Widget", "Electric"], "Debug", f"------------> {device_id_ieee} {device_unit} {widget_type} {sValue}", NwkId)

    # Update Domoticz widget
    update_domoticz_widget(self, Devices, device_id_ieee, device_unit, 0, sValue, BatteryLevel, SignalLevel)


def _domo_convert_windows_covering( self, value, Devices, DeviceId, Unit, NwkId, WidgetType ):

    dimm_blind_nvalue = is_dimmable_blind(self, Devices, DeviceId, Unit)
    value = int(value, 16)
    
    if WidgetType in ("VenetianInverted", "VanneInverted", "CurtainInverted"):
        value = 100 - value
        
    # nValue will depends if we are on % or not
    if value == 0:
        nValue = 0
    elif value == 100:
        nValue = 1
    else:
        nValue = dimm_blind_nvalue or 2
            
    self.log.logging("Widget", "Debug", "------>  %s %s Value: %s:%s" % (WidgetType, NwkId, nValue, value), NwkId)
    return nValue, str(value)


def _domo_convert_colorcontrol( self, value ):
    return get_dimmer_level_of_color(self, value)

  
def _domo_convert_strenght( value ):
    return 0, value


def _domo_convert_orientation( value ):
    return 0, value


def _domo_convert_distance( value ):
    return 0, value


def _domo_convert_lux( value):
    return int(value), value


def _domo_convert_level_control( self, Devices, DeviceId, Unit, value, NwkId, switchType, WidgetType, prev_nValue, prev_sValue):
    if WidgetType == "LvlControl" or ( WidgetType in ( "BSO-Volet", "Blind", "Curtain") ):
        # We need to handle the case, where we get an update from a Read Attribute or a Reporting message
        # We might get a Level, but the device is still Off and we shouldn't make it On .
        self.log.logging("Widget", "Debug", "_domo_convert_level_control input value: -> %s" % value, NwkId)
        
        normalized_value = normalized_lvl_value( switchType, value )
        self.log.logging( "Widget", "Debug", "_domo_convert_level_control normalized switchType: %s Value: -> %s previous nValue/sValue %s:%s" % (
            switchType, normalized_value, prev_nValue, prev_sValue), NwkId, )
        
        dimm_blind_nvalue = is_dimmable_blind(self, Devices, DeviceId, Unit)
        self.log.logging( "Widget", "Debug", "_domo_convert_level_control dimm_blind_value %s" % (dimm_blind_nvalue), NwkId, )
        
        # In case we reach 0% or 100% we shouldn't switch Off or On, except in the case of Shutter/Blind
        if normalized_value == 0:
            return handle_normalized_value_off(self, dimm_blind_nvalue, switchType, prev_nValue, prev_sValue, normalized_value, NwkId)

        if normalized_value == 100:
            return handle_normalized_value_on(self, dimm_blind_nvalue, switchType, prev_nValue, prev_sValue, normalized_value, NwkId)

        # sValue != 0 and sValue != 100
        return handle_normalized_other(self, dimm_blind_nvalue, prev_nValue, prev_sValue, normalized_value, switchType, NwkId)

    elif WidgetType in ( "ColorControlRGB", "ColorControlWW", "ColorControlRGBWW", "ColorControlFull", "ColorControl", ):
        if prev_nValue != 0 or prev_sValue != "Off":
            nValue, sValue = get_dimmer_level_of_color(self, value)
            return nValue, str(sValue), False

    elif WidgetType == "LegrandSelector":
        self.log.logging("Widget", "Debug", "------> LegrandSelector : Value -> %s" % value, NwkId)
        _value_mapping = {
            "00": (0, "00", True),
            "01": (1, "10", True),
            "moveup": (2, "20", True),
            "movedown": (3, "30", True),
            "stop": (4, "40", True),
        }
        return _value_mapping.get(value)

    elif WidgetType == "LegrandSleepWakeupSelector":
        self.log.logging("Widget", "Debug", "------> LegrandSleepWakeupSelector : Value -> %s" % value, NwkId)
        _value_mapping = {
            "00": (1, "10", True),
            "01": (2, "20", True),
        }
        return _value_mapping.get(value)
    
    elif WidgetType == "Generic_5_buttons":
        self.log.logging("Widget", "Debug", "------> Generic 5 buttons : Value -> %s" % value, NwkId)
        _value_mapping = {
            "00": (0, "00", True),
            "01": (1, "10", True),
            "02": (2, "20", True),
            "03": (3, "30", True),
            "04": (4, "40", True),
        }
        return _value_mapping.get(value)
    
    elif WidgetType == "GenericLvlControl":
        self.log.logging("Widget", "Debug", "------> GenericLvlControl : Value -> %s" % value, NwkId)
        _value_mapping = {
            "off": (1, "10", True),        # Off
            "on": (2, "20", True),         # On
            "moveup": (3, "30", True),     # Move Up
            "movedown": (4, "40", True),   # Move Down
            "stop": (5, "50", True),       # Stop
        }
        return _value_mapping.get(value)

    elif WidgetType == "HueSmartButton":
        self.log.logging("Widget", "Debug", "------> HueSmartButton : Value -> %s" % value, NwkId)
        _value_mapping = {
            "toggle": (1, "10", True),       # toggle
            "move": (2, "20", True),         # Move
        }
        return _value_mapping.get(value)

    elif WidgetType == "INNR_RC110_SCENE":
        self.log.logging("Widget", "Debug", "------>  Updating INNR_RC110_SCENE (LvlControl) Value: %s" % value, NwkId)
        _value_mapping = {
            "Off": 0,
            "On": 1,
            "clickup": 2,
            "clickdown": 3,
            "moveup": 4,
            "movedown": 5,
            "stop": 6,
            "scene1": 7,
            "scene2": 8,
            "scene3": 9,
            "scene4": 10,
            "scene5": 11,
            "scene6": 12,
        }
        
        nValue = _value_mapping.get(value)
        if nValue is None:
            return None
        sValue = "%s" % (10 * nValue)
        return nValue, sValue, False

    elif WidgetType == "INNR_RC110_LIGHT":
        self.log.logging("Widget", "Debug", "------>  Updating INNR_RC110_LIGHT (LvlControl) Value: %s" % value, NwkId)
        _value_mapping = {
            "00": 0,
            "01": 1,
            "clickup": 2,
            "clickdown": 3,
            "moveup": 4,
            "movedown": 5,
            "stop": 6,
        }
        nValue = _value_mapping.get(value)
        if nValue is None:
            return None
        sValue = "%s" % (10 * nValue)
        return nValue, sValue, False

    elif WidgetType == "TINT_REMOTE_WHITE":
        nValue = int(value)
        sValue = "%s" % (10 * nValue)
        return nValue, sValue, False

    return None


def is_profalux_shutter(self, NwkId):
    """ Same criteria as in command.py, where such a device gets a Move to Level without OnOff """
    device = self.ListOfDevices.get(NwkId, {})
    return device.get("Manufacturer") == "1110" and device.get("ZDeviceID") in ("0200", "0202")


def handle_normalized_value_off(self, dimm_blind_nvalue, switchType, prev_nValue, prev_sValue, normalized_value, NwkId):

    if dimm_blind_nvalue:
        # Blind, update Switch Closed
        self.log.logging("Widget", "Debug", "handle_normalized_value_off -> %s/%s SwitchType: %s" % (0, 0, switchType), NwkId)
        return 0, "0", False
    
    if prev_nValue == 0 and (prev_sValue == "Off" or prev_sValue == str(normalized_value)):
        # It is not a blind and it is already Off, do nothing
        return None

    # All other cases we Switch Off
    self.log.logging("Widget", "Debug", "handle_normalized_value_off -> %s/%s" % (0, 0), NwkId)
    return 0, "0", False


def handle_normalized_value_on(self, dimm_blind_nvalue, switchType, prev_nValue, prev_sValue, normalized_value, NwkId):
    if dimm_blind_nvalue:
        # Blind, update Switch Open
        self.log.logging("Widget", "Debug", "handle_normalized_value_on -> %s/%s SwitchType: %s" % (1, 100, switchType), NwkId)
        return 1, "100", False
    
    if prev_nValue == 0 and (prev_sValue == "Off" or prev_sValue == str(normalized_value)):
        # It is not a blind and it is already Off, do nothing
        return None

    # All other cases we Switch Off
    self.log.logging("Widget", "Debug", "handle_normalized_value_on -> %s/%s" % (1, 100), NwkId)
    return 1, "100", False


def handle_normalized_other(self, dimm_blind_nvalue, prev_nValue, prev_sValue, normalized_value, switchType, NwkId):
    if dimm_blind_nvalue:
        self.log.logging("Widget", "Debug", "handle_normalized_other -> %s SwitchType: %s dimm_blind_value: %s" % (
            normalized_value, switchType, dimm_blind_nvalue), NwkId)
        return dimm_blind_nvalue, str(normalized_value), False
    
    if prev_nValue == 0 and (prev_sValue == "Off" or prev_sValue == str(normalized_value)):
        # Do nothing. We receive a ReadAttribute giving the position of an Off device.
        return None
    
    # Just update the Level if Needed
    self.log.logging("Widget", "Debug", "handle_normalized_other -> %s SwitchType: %s prev value: %s" % (normalized_value, switchType, prev_nValue ), NwkId)
    return prev_nValue, str(normalized_value), False


def is_time_to_domo_update(self, NwkId, Ep):

    if self.pairing_in_progress and NwkId not in self.ListOfDevices:
        return False

    if NwkId not in self.ListOfDevices:
        self.log.logging("Widget", "Error", "MajDomoDevice - %s not known" % NwkId, NwkId)
        zigpy_plugin_sanity_check(self, NwkId)
        return False

    if ( "Health" in self.ListOfDevices[NwkId] and self.ListOfDevices[NwkId]["Health"] == "Disabled" ):
        # If the device has been disabled, just drop the message
        self.log.logging("Widget", "Debug", "MajDomoDevice - disabled device: %s/%s droping message " % (NwkId, Ep), NwkId)
        return False

    if Ep not in self.ListOfDevices[NwkId]["Ep"]:
        if is_fake_ep(self, NwkId, Ep):
            # Fake/virtual Ep (e.g. domo_ep override) declared in the device config but never
            # discovered over the air: create it on first use so the widget update can proceed.
            self.ListOfDevices[NwkId]["Ep"][Ep] = {}
        else:
            self.log.logging("Widget", "Error", "MajDomoDevice - %s/%s not known Endpoint" % (NwkId, Ep), NwkId)
            return False

    if ( 
        "Status" in self.ListOfDevices[NwkId] 
        and self.ListOfDevices[NwkId]["Status"] == "erasePDM" 
        and "autoRestore" in self.pluginconf.pluginConf 
        and self.pluginconf.pluginConf["autoRestore"]
        ):
        # Most likely we have request a coordinator re-initialisation and the latest backup has been put in place
        # simply put the device back
        self.ListOfDevices[NwkId]["Status"] = "inDB"
        
    elif "Status" in self.ListOfDevices[NwkId] and self.ListOfDevices[NwkId]["Status"] not in ("inDB", "8043", "8045", "004d"):
        self.log.logging(
            "Widget",
            "Log",
            "MajDomoDevice NwkId: %s status: %s not inDB request IEEE for possible reconnection" % (NwkId, self.ListOfDevices[NwkId]["Status"]),
            NwkId,
        )
        if not zigpy_plugin_sanity_check(self, NwkId):
            # Broadcast to 0xfffd: macRxOnWhenIdle = TRUE
            zdp_IEEE_address_request(self, 'fffd', NwkId, u8RequestType="00", u8StartIndex="00")
        return False


    if "IEEE" not in self.ListOfDevices[NwkId]:
        self.log.logging("Widget", "Error", "MajDomoDevice - no IEEE for %s" % NwkId, NwkId)
        return False
    
    return True


def retreive_device_unit( self, Devices, NwkId, Ep, device_id_ieee, ClusterId, Widget_Idx ):
    """ Retreive the Device Unit from the Plugin Database (ClusterType information), then check that unit exists in the Domoticz Devices """

    device_unit = find_widget_unit_from_WidgetID(self, Widget_Idx )
    
    if device_unit is None:
        self.log.logging( "Widget", "Error", "Device %s not found !!!" % Widget_Idx, NwkId)
        # House keeping, we need to remove this bad clusterType
        if remove_bad_cluster_type_entry(self, NwkId, Ep, ClusterId, Widget_Idx ):
            self.log.logging( "Widget", "Log", "Widget_Idx %s not found, successfully remove the entry from device" % Widget_Idx, NwkId)
        else:
            self.log.logging( "Widget", "Error", "Widget_Idx %s not found, unable to remove the entry from device" % Widget_Idx, NwkId)
        return None
    
    elif not domo_check_unit(self, Devices, device_id_ieee, device_unit):
        # device_id_ieee, device_unit not in Devices !!!
        return None
    
    return device_unit


def CheckUpdateGroup(self, NwkId, Ep, ClusterId):

    if ClusterId not in ("0006", "0008", "0102"):
        return

    if NwkId is None:
        # Green Power device: not a group member
        return

    if self.groupmgt:
        self.groupmgt.checkAndTriggerIfMajGroupNeeded(NwkId, Ep, ClusterId)


def get_dimmer_level_of_color(self, value):
    n_value = 15  # https://github.com/zigbeefordomoticz/Domoticz-Zigbee/issues/1680
    analog_value = value if isinstance(value, int) else int(value, 16)

    s_value = 100 if analog_value >= 255 else min(round((analog_value / 255) * 100), 100)
    s_value = max(s_value, 1) if s_value > 0 else 0

    return n_value, s_value


# Consecutive out-of-range readings before a streak is reported
ERRATIC_STREAK_TO_REPORT = 6


def check_erratic_value(self, NwkId, value_type, value, expected_min, expected_max):
    """
    Check if the value is in the range or not. An out-of-range value is dropped.

    Unless the device parameter disableTrackingEraticValue is set, a streak of ERRATIC_STREAK_TO_REPORT
    out-of-range values in a row is reported once: as an Error the first time for this device and value
    type since the plugin started, then as a Warning. A faulty or noisy sensor is not a plugin error, so
    it must not fill the Error log and its history.

    The device parameter "eratic<value_type>Range" (e.g. eraticTempRange: [-30, 120]) replaces the
    expected_min / expected_max range given by the caller. Bounds are included.

    Returns False if the value is in the range, True if the value is out of range.
    """
    attribute_key = "Erratic_" + value_type
    expected_min, expected_max = _get_erratic_value_range(self, NwkId, value_type, expected_min, expected_max)

    if expected_min <= value <= expected_max:
        # Value is in the thresholds, everything is fine
        _clear_erratic_attribute(self, NwkId, attribute_key)
        return False

    if _get_disable_tracking_eratic_value(self, NwkId):
        return True

    # We have an erratic value and we have to track, let's try to handle some erratic values
    consecutive_erratic_value = _increment_consecutive_erratic_value(self, NwkId, attribute_key)

    if consecutive_erratic_value == ERRATIC_STREAK_TO_REPORT:
        _report_erratic_value_streak(self, NwkId, value_type, value, expected_min, expected_max, consecutive_erratic_value)
    else:
        _log_erratic_value_debug(self, NwkId, value_type, value, expected_min, expected_max, consecutive_erratic_value)
    return True


def _get_disable_tracking_eratic_value(self, NwkId):
    param_data = self.ListOfDevices.get(NwkId, {}).get("Param", {})
    return param_data.get("disableTrackingEraticValue", False)


def _erratic_range_param_name(value_type):
    return f"eratic{value_type}Range"


def _get_erratic_value_range(self, NwkId, value_type, default_min, default_max):
    """Return the (min, max) range from the device parameter eratic<value_type>Range, else the defaults."""
    param_name = _erratic_range_param_name(value_type)
    custom_range = self.ListOfDevices.get(NwkId, {}).get("Param", {}).get(param_name)
    if custom_range is None:
        return default_min, default_max

    if (
        isinstance(custom_range, (list, tuple))
        and len(custom_range) == 2
        and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in custom_range)
        and custom_range[0] < custom_range[1]
    ):
        return custom_range[0], custom_range[1]

    if _first_time_this_plugin_run(self, ("range", NwkId, param_name)):
        self.log.logging("Widget", "Warning", (
            f"Device parameter {param_name} = {custom_range!r} is not a [min, max] list of two numbers with min < max, "
            f"for device {_erratic_device_description(self, NwkId)}. Using the default range [{default_min}, {default_max}]"), NwkId)
    return default_min, default_max


def _first_time_this_plugin_run(self, key):
    """True the first time key is seen since the plugin started (kept in memory only)."""
    reported = self.erratic_value_reported
    if key in reported:
        return False
    reported.add(key)
    return True


def _increment_consecutive_erratic_value(self, NwkId, attribute_key):
    device_data = self.ListOfDevices.setdefault(NwkId, {})
    erratic_data = device_data.setdefault(attribute_key, {"ConsecutiveErraticValue": 0})
    erratic_data["ConsecutiveErraticValue"] += 1
    return erratic_data["ConsecutiveErraticValue"]


def _clear_erratic_attribute(self, NwkId, attribute_key):
    device_data = self.ListOfDevices.get(NwkId, {})
    if attribute_key in device_data:
        del device_data[attribute_key]


def _erratic_device_description(self, NwkId):
    device = self.ListOfDevices.get(NwkId, {})
    infos = [NwkId]
    for label, key in (("Name", "ZDeviceName"), ("Model", "Model"), ("Manufacturer", "Manufacturer Name"), ("IEEE", "IEEE")):
        if device.get(key) not in (None, "", {}):
            infos.append(f"{label}: {device[key]}")
    return ", ".join(infos)


def _report_erratic_value_streak(self, NwkId, value_type, value, expected_min, expected_max, consecutive_erratic_value):
    message = (
        f"Aberrant {value_type}: {value} for device {_erratic_device_description(self, NwkId)}. "
        f"{consecutive_erratic_value} values in a row outside [{expected_min}, {expected_max}] were dropped, "
        f"and the next ones are dropped until a value is back in range. "
        f"If the device can report such values, set its parameter {_erratic_range_param_name(value_type)} to [min, max]; "
        f"to drop them without logging, set disableTrackingEraticValue to 1"
    )
    if not _first_time_this_plugin_run(self, ("error", NwkId, value_type)):
        self.log.logging("Widget", "Warning", message, NwkId)
        return

    device = self.ListOfDevices.get(NwkId, {})
    _context = {
        "Error code": "ERRV0001",
        "Value type": value_type,
        "Value": value,
        "Range": [expected_min, expected_max],
        "Consecutive values": consecutive_erratic_value,
        "Model": device.get("Model"),
        "Manufacturer": device.get("Manufacturer Name"),
    }
    self.log.logging("Widget", "Error", message, NwkId, context=_context)


def _log_erratic_value_debug(self, NwkId, value_type, value, expected_min, expected_max, consecutive_erratic_value):
    self.log.logging("Widget", "Debug", f"Aberrant {value_type}: {value} (outside [{expected_min}, {expected_max}]) for device: {NwkId} [{consecutive_erratic_value}]", NwkId)


def retrieve_data_from_current(self, Devices, DeviceID, Unit, current_nValue, current_svalue, _format):
    """
    Retrieve data from current.

    Args:
        Devices: The devices.
        DeviceID: The device ID.
        Unit: The unit.
        _format: The format.

    Returns:
        List[str]: The retrieved data from current.

    Examples:
        retrieve_data_from_current(self, "Device1", 123, 1, "A;B;C")
        ['0', '0', '0']
    """
    if current_svalue == "":
        current_svalue = "0"

    # Calculate number of expected parameters from format_list directly
    # Create a zero_padded_list
    format_list = _format.split(";")
    nb_parameters, zero_padded_list = len(format_list), ["0"] * len(format_list)

    current_list_values = current_svalue.split(";")
    if len(current_list_values) == nb_parameters:
        result_list = current_list_values
        
    elif len(current_list_values) < nb_parameters:
        result_list = current_list_values + zero_padded_list[len(current_list_values):]
        
    else:
        result_list = zero_padded_list

    self.log.logging("Widget", "Debug", f"retrieve_data_from_current - svalue: {current_svalue} Nb Param: {nb_parameters} returning {result_list}")

    return result_list


def normalized_lvl_value( switchType, value ):

    # Normalize sValue vs. analog value coomming from a ReadAttribute
    analog_value = value if isinstance( value, int) else int(value, 16)

    # Ensure analog value is within valid range
    analog_value = min(max(analog_value, 0), 255)

    # Normalize analog value to percentage (0-100)
    normalized_value = round((analog_value / 255) * 100)

    if switchType in (3, 13, 14, 15, 16, 21):
        # In case of Blind/Venetian widgets return the value for 0 to 100%
        return normalized_value

    # In other case ( Dim, Light never return 0)
    return max(normalized_value, 1)  # Ensure normalized value is at least 1


def is_PowerNegative_widget( ClusterTypeList):
    return any( _widget_type == "ProdMeter" for _, _, _widget_type in ClusterTypeList )


def calculate_humidity_status(humidity_value):
    if humidity_value < 40:
        return 2
    elif 40 <= humidity_value < 70:
        return 1
    else:
        return 3
   
    
def calculate_baro_forecast(baroValue):

    if baroValue < 1000:
        return 4  # RAIN
    elif baroValue < 1020:
        return 3  # CLOUDY
    elif baroValue < 1030:
        return 2  # PARTLY CLOUDY
    else:
        return 1  # SUNNY


def baro_adjustement_value(self, Devices, NwkId, DeviceId, Device_Unit):
    if self.domoticzdb_DeviceStatus:
        try:
            return round(self.domoticzdb_DeviceStatus.retrieve_baro_adjustment(domo_read_Device_Idx(self, Devices, DeviceId, Device_Unit,)), 1)
        except Exception as e:
            self.log.logging("Widget", "Error", "Error while trying to get Adjusted Value for Baro %s %s" % (
                NwkId, e), NwkId)   
    return 0

def temp_adjustement_value(self, Devices, NwkId, DeviceId, Device_Unit):
    if self.domoticzdb_DeviceStatus:
        try:
            return round(self.domoticzdb_DeviceStatus.retrieve_temp_adjustment(domo_read_Device_Idx(self, Devices, DeviceId, Device_Unit,)), 1)
        except Exception as e:
            self.log.logging("Widget", "Error", "Error while trying to get Adjusted Value for Temp %s %s" % (
                NwkId, e), NwkId)
    return 0


def _retreive_instant_power(self, NwkId, Ep):
    """ retreive Instant Power in 0x0702/0x0400 or 0x0b04/0x050f or 0x0b04/0x050b"""

    model_name = self.ListOfDevices.get(NwkId, {}).get("Model")
    ep_data = self.ListOfDevices.get(NwkId, {}).get("Ep", {}).get(Ep, {})
    
    instant_power_cluster = get_deviceconf_parameter_value(self, model_name, "InstantPowerCluster")
    instant_power_attribute = get_deviceconf_parameter_value(self, model_name, "InstantPowerAttribute")
    
    self.log.logging("Widget", "Debug", f"_retreive_instant_power {NwkId} {model_name} {instant_power_cluster}/{instant_power_attribute}", NwkId)
    if instant_power_cluster and instant_power_attribute:
        return ep_data.get( instant_power_cluster, {}).get( instant_power_attribute)
    
    # Based on legacy.
    if "0702" in ep_data and "0400" in ep_data["0702"]:
        self.log.logging(["Widget", "Electric"], "Debug", f"_retreive_instant_power {NwkId} returning based on 0702/0400", NwkId)
        return round(float(ep_data["0702"]["0400"]), 2)

    if "0b04" not in ep_data:
        return 0
    
    if "050b" in ep_data["0b04"]:
        self.log.logging(["Widget", "Electric"], "Debug", f"_retreive_instant_power {NwkId} returning based on 0b04/050b", NwkId)
        return round(float(ep_data["0b04"]["050b"]), 2)

    self.log.logging("Widget", "Debug", f"_retreive_instant_power {NwkId} {model_name} not found !!!! returning None", NwkId)
    return None 


def _retreive_summation_power(self, NwkId, Ep, summation_attribute="0000"):
    self.log.logging(["Widget", "Electric"], "Debug", f"_retreive_summation for {NwkId} from {summation_attribute}", NwkId)

    ep_data = self.ListOfDevices.get(NwkId, {}).get("Ep", {}).get(Ep, {})

    if "0702" in ep_data and summation_attribute in ep_data["0702"]:
        value = ep_data["0702"][summation_attribute]
        self.log.logging(["Widget", "Electric"], "Debug", f"_retreive_summation for {NwkId} from {summation_attribute} and get {value}", NwkId)
        
        if value not in ({}, "", "0"):
            return int(float(value))
    return None


def check_and_update_chameleon_erz3_linky_color_if_needed(self, nwkid, attribute):
    """
    Check and update the Chameleon ERL Z3 Linky color if needed.

    This function monitors the active tariff period (HP/HC) for ERL Z3 Linky smart meters.
    When a transition occurs (from HC → HP or HP → HC), it triggers a read of the
    relevant Zigbee attributes to update the device's color status.

    Parameters
    ----------
    self : object
        Reference to the plugin or class instance that manages Zigbee devices.
    nwkid : str
        The Zigbee network identifier of the device.
    attribute : str
        The attribute ID being updated (by default "0100" for HC, "0102" for HP, see LINKY_IDX_HC / LINKY_IDX_HP).

    Logic
    -----
    - Verifies that the device model is "ERL Z3".
    - Retrieves current attributes from the device (contract tariff, current tariff).
    - If:
        * Either tariff is missing, OR
        * A tariff transition is detected (HC ↔ HP),
      then two attributes are re-read from the smart meter:
        * `PTEC/LTARF` (current tariff period)
        * `STGE/DEMAIN` (color for the next day)

    Triggered Reads
    ---------------
    - Cluster: `070d` (Smart Metering)
      * Attribute `0102`: PTEC/LTARF (tariff period)
      * Attribute `0103`: STGE/DEMAIN (color of tomorrow)

    Notes
    -----
    - `HC` and `HP` sets define recognized labels for off-peak (heures creuses) and 
      peak (heures pleines) periods.
    - Avoids unnecessary polling by only reading attributes when a change is detected.

    Returns
    -------
    None
    """
    SMART_METERING_070D_CLUSTER = "070d"
    ERL_Z3_PTEC_LTARF_ATTRIBUTE = "0102"
    ERL_Z3_STGE_DEMAIN_ATTRIBUTE = "0103"

    HC = {"HC..", "HEURES CREUSES", "HEURE CREUSE", "BHC", "HCJB", "WHC", "HCJW", "RHC", "HCJR"}
    HP = {"HP..", "HEURES PLEINES", "HEURE PLEINE", "BHP", "HPJB", "WHP", "HPJW", "RHP", "HPJR"}

    device_infos = self.ListOfDevices.get(nwkid, {})
    if device_infos.get("Model") not in {"ERL Z3", "Linky Energy Sensor", }:
        self.log.logging(["Widget", "Electric"], "Debug", f"check_and_update_chameleon_erz3_linky_color_if_needed for {nwkid} not a targeted model {device_infos.get('Model')}", nwkid)
        return

    # Get the current color context from the device
    chameleon_tic_ep = device_infos.get("Ep", {}).get("01", {})
    chameleon_attributes = device_infos.get("Chameleon", {})
    contract_tarif = chameleon_attributes.get("NGTF/OPTARIF")
    current_tarif = chameleon_attributes.get("PTEC/LTARF")

    # Condition: missing tarif OR tariff transition detected (an HP index moves while in HC, or the opposite)
    hc_attribute, hp_attribute = get_p1meter_hphc_indexes(self, nwkid)
    triger_read_attributes = (
        ( current_tarif is None)
        or (contract_tarif is None)
        or (current_tarif in HC and attribute == hp_attribute)
        or (current_tarif in HP and attribute == hc_attribute) )

    self.log.logging(["Widget", "Electric"], "Debug", f"check_and_update_chameleon_erz3_linky_color_if_needed for {nwkid} current_tarif: {current_tarif} contract_tarif: {contract_tarif} triger_read_attributes {triger_read_attributes}", nwkid)
    
    if triger_read_attributes:
        # Trigger Zigbee attribute reads
        self.log.logging(["Widget", "Electric"], "Log", f"check_and_update_chameleon_erz3_linky_color_if_needed for PTEC/LTARF and DEMAN for {nwkid}", nwkid)
        read_attribute(
            self, nwkid, ZIGATE_EP, "01",
            SMART_METERING_070D_CLUSTER, "00", "00", "0000",
            0x01, ERL_Z3_PTEC_LTARF_ATTRIBUTE,
            ackIsDisabled=False,
        )
        read_attribute(
            self, nwkid, ZIGATE_EP, "01",
            SMART_METERING_070D_CLUSTER, "00", "00", "0000",
            0x01, ERL_Z3_STGE_DEMAIN_ATTRIBUTE,
            ackIsDisabled=False,
        )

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

import binascii
import json

from Modules.domoMaj import MajDomoDevice
from Modules.readAttributes import (ReadAttributeReq_Scheduled_ZLinky,
                                    ReadAttributeRequest_ff66)
from Modules.tools import (checkAndStoreAttributeValue,
                           get_device_config_param, getAttributeValue)
from Modules.zlinky import (ZLINK_CONF_MODEL, ZLinky_TIC_COMMAND,
                            convert_kva_to_ampere, decode_STGE,
                            get_linky_mode_from_ep, get_ltarf, get_OPTARIF,
                            get_ptec, get_tarif_color, linky_mode,
                            store_ZLinky_infos,
                            update_zlinky_device_model_if_needed,
                            zlinky_check_alarm, zlinky_color_tarif,
                            zlinky_totalisateur)


def zlinky_clusters(self, domoticz_devices, nwkid, ep, cluster, attribut, value):
    self.log.logging( "ZLinky", "Debug", "zlinky_clusters %s - %s/%s Attribute: %s Value: >%s<" % (
        cluster, nwkid, ep, attribut, value), nwkid, )

    if value == "":
        self.log.logging( "ZLinky", "Debug", "zlinky_clusters - empty value, do not go further", nwkid)
        return

    if cluster == "0b01":
        zlinky_meter_identification(self, nwkid, ep, cluster, attribut, value)

    elif cluster == "0702":
        zlinky_cluster_metering(self, domoticz_devices, nwkid, ep, cluster, attribut, value)

    elif cluster == "0b04":
        zlinky_cluster_electrical_measurement(self, domoticz_devices, nwkid, ep, cluster, attribut, value)

    elif cluster == "ff66":
        zlinky_cluster_lixee_private(self, domoticz_devices, nwkid, ep, cluster, attribut, value)


def zlinky_meter_identification(self, nwkid, ep, cluster, attribut, value):
    self.log.logging( "ZLinky", "Debug", "zlinky_meter_identification %s - %s/%s Attribute: %s Value: %s" % (
        cluster, nwkid, ep, attribut, value), nwkid, )

    checkAndStoreAttributeValue( self, nwkid, ep, cluster, attribut, value, )
    if attribut == "000d":
        protocol_linky = self.ListOfDevices[nwkid].get( "ZLinky", {}).get( "PROTOCOL Linky")
        
        if protocol_linky in (0, 2):
            # Mode Historique , it is given in A
            store_ZLinky_infos( self, nwkid, 'ISOUSC', value)
        else:
            # Mode standard , needs to convert the KVA into A
            store_ZLinky_infos( self, nwkid, 'PREF', value)
            store_ZLinky_infos( self, nwkid, 'ISOUSC', convert_kva_to_ampere(value) )

    elif attribut == "000a":
        store_ZLinky_infos( self, nwkid, 'VTIC', value)

    elif attribut == "000e":
        store_ZLinky_infos( self, nwkid, 'PCOUP', value)


def zlinky_set_color_based_on_counter(self, domoticz_devices, nwkid, ep, cluster, attribut, value):
    """
    Sets the color based on the counter and tariff information for the given device.
    
    Parameters:
        domoticz_devices: The list of domoticz_devices to process.
        nwkid: The network ID of the device.
        ep: The endpoint identifier.
        cluster: The cluster type (e.g., "0b01").
        attribut: The attribute being processed.
        value: The current value of the attribute.
    """
    self.log.logging("ZLinky", "Debug", f"Cluster: {cluster}, Attribute: {attribut}, Value: {value}", nwkid)

    # Fetch current tariff
    _opt_tarifaire = get_OPTARIF(self, nwkid)
    _ltarf = get_ltarf(self, nwkid)
    self.log.logging("ZLinky", "Debug", f"zlinky_set_color_based_on_counter: _opt_tarifaire: {_opt_tarifaire}", nwkid)
    self.log.logging("ZLinky", "Debug", f"zlinky_set_color_based_on_counter: _ltarf: {_ltarf}", nwkid)
    
    _opt_tarifaire = _opt_tarifaire or _ltarf or "BASE"
    op_tarifaire = _normalize_tarif(self, _opt_tarifaire )
    self.log.logging("ZLinky", "Debug", f"op_tarifaire: {op_tarifaire}", nwkid)

    # Exit early for unsupported tariffs
    if not _known_op_tarifaire(op_tarifaire):
        self.log.logging("ZLinky", "Error", f"get_corresponding_color - unknown op_tarifaire {op_tarifaire}", nwkid)
        return

    # Get previous values
    previous_value = getAttributeValue(self, nwkid, ep, cluster, attribut)

    # Exit if value is zero or hasn't changed
    if value == 0 or previous_value == value:
        return

    # Get previous Color
    previous_color_value = getAttributeValue(self, nwkid, ep, "0702", "0020")
    previous_color = get_tarif_color(self, nwkid)
    self.log.logging("ZLinky", "Debug", f"PrevValue: {previous_value}, PrevValueAttributColor: {previous_color_value} PrevColor: {previous_color}", nwkid)

    # Determine the current color
    new_color = _get_corresponding_color(self, attribut, op_tarifaire)
    if not new_color:
        return

    self.log.logging("ZLinky", "Debug", f"TEMPO: PrevColor: {previous_color}, NewColor: {new_color}", nwkid)
    _zlinky_update_color(self, nwkid, op_tarifaire, previous_color, new_color)


def _known_op_tarifaire(op_tarifaire):
    """ check that is a known and valid tarif"""
    # Set of valid prefixes
    valid_prefixes = {"BASE", "TEMPO", "HC", "BBR", "EJP"}

    # Check if op_tarifaire matches any of the valid prefixes
    return any(op_tarifaire.startswith(prefix) for prefix in valid_prefixes)


def _normalize_tarif(self, op_tarifaire):
    """ Normalize Op Tarif """
    if op_tarifaire.startswith("BBR"):
        base_tarifaire = "TEMPO"  # Treat any BBRx as TEMPO
    elif op_tarifaire.startswith("EJP"):
        base_tarifaire = "EJP"  # Treat any EJPx as EJP
    elif op_tarifaire == "HEURES PLEINES":
        base_tarifaire = "HC"
    elif op_tarifaire in ("H PLEINE/CREUSE", "H PLEINE-CREUSE"):
        # "/": https://easydomoticz.com/forum/viewtopic.php?t=14468
        # "-": EDF Zen Fixe
        base_tarifaire = "HC"
    else:
        base_tarifaire = op_tarifaire
    self.log.logging("ZLinky", "Debug", f"_normalize_tarif {op_tarifaire} -> {base_tarifaire}")
    return base_tarifaire


def _is_tempo_tarif(self, op_tarifaire):
    """ Return true if the current op tarif is Tempo """
    return _normalize_tarif(self, op_tarifaire ) == "TEMPO"


def _is_hchp_standard_tarif(self, op_tarifaire):
    """ Return true if the current op tarif is HC/HP """
    return _normalize_tarif(self, op_tarifaire ) in ("HCHP 22h-6h", "HC")


def _zlinky_update_color(self, nwkid, op_tarifaire, previous_color, new_color):
    """Update the device color, if it has changed request a Read Attribute to get the Color"""

    self.log.logging("ZLinky", "Debug", f"_zlinky_update_color {op_tarifaire} prev_volor: {previous_color} new_color: {new_color}", nwkid)

    if get_linky_mode_from_ep(self, nwkid) in ( 0, 2):
        self.log.logging("ZLinky", "Debug", "_zlinky_update_color - LInky is in Historic mode", nwkid)
        
        # Historique mode, we can rely on PTEC
        ptect_value = get_ptec(self, nwkid)
        if _is_tempo_tarif(self, op_tarifaire):
            ptect_value = _normalize_tempo_color(self, ptect_value)

        self.log.logging("ZLinky", "Debug", f"_zlinky_update_color - PTEC {ptect_value}", nwkid)

        if ptect_value and ptect_value != new_color:
            # Looks like the PTEC info is not aligned with the current color !
            self.log.logging("ZLinky", "Status", f"Z4D requests PTEC as not inline op_tarifaire: {op_tarifaire} ptec: {ptect_value} to prev_color: {previous_color} new_color: {new_color}", nwkid)
            ReadAttributeReq_Scheduled_ZLinky(self, nwkid)
            zlinky_color_tarif(self, nwkid, new_color)
        return

    # Standard mode, we rely on LTARF ( Libellé tarif fournisseur en cours)
    self.log.logging("ZLinky", "Debug", "_zlinky_update_color - Linky is in Standard mode", nwkid)

    ltarf_value = get_ltarf(self, nwkid)
    self.log.logging("ZLinky", "Debug", f"_zlinky_update_color - LTARF >{ltarf_value}<", nwkid)

    if _is_tempo_tarif(self, op_tarifaire):
        ltarf_value = _normalize_tempo_color(self, ltarf_value)
        self.log.logging("ZLinky", "Debug", f"_zlinky_update_color - TEMPO Tarif corrected >{ltarf_value}<", nwkid)

    elif _is_hchp_standard_tarif(self, op_tarifaire):
        ltarf_value = _normalize_hchp_color(self, ltarf_value)
        self.log.logging("ZLinky", "Debug", f"_zlinky_update_color - HC/HP Tarif corrected >{ltarf_value}<", nwkid)

    self.log.logging("ZLinky", "Debug", f"_zlinky_update_color - LTARF >{ltarf_value}<", nwkid)
    if ltarf_value and ltarf_value != new_color:
        self.log.logging("ZLinky", "Status", f"Z4D requests LTARF (0xff66) as not inline {ltarf_value} to {previous_color}/{new_color}", nwkid)
        ReadAttributeRequest_ff66(self, nwkid)
        zlinky_color_tarif(self, nwkid, new_color)


def _get_corresponding_color(self, attribut, op_tarifaire):
    """Determine the new color based on the attribute and tariff type, with support for extended prefixes."""
    # Determine the base tariff type (handle variations like BBRx, EJPx)
    base_tarifaire = _normalize_tarif(self, op_tarifaire)

    # Define the color map for tariff types
    color_map = {
        "HC..": { "0100": "HC..", "0102": "HP.."},
        "HC": { "0100": "HC..", "0102": "HP.."},
        "HCHP 22h-6h": { "0100": "HC..", "0102": "HP.."},
        "HEURES PLEINES": { "0100": "HC..", "0102": "HP.."},
        "HC SEM ET HC WE": { "0100": "HC SEMAINE", "0102": "HP SEMAINE", "0104": "HC WEEK END", "0106": "HP WEEK END"},      
        "TEMPO": { "0100": "BHC", "0102": "BHP", "0104": "WHC", "0106": "WHP", "0108": "RHC", "010a": "RHP"},
        "EJP": { "0100": "EJPHN", "0102": "EJPHPM"}
    }

    # Log the parameters for debugging
    self.log.logging("ZLinky", "Debug", f"get_corresponding_color: >{op_tarifaire}/{base_tarifaire}< >{attribut}<")

    # Return the corresponding color based on the base tariff type and attribute
    return color_map.get(base_tarifaire, {}).get(attribut)


def _normalize_tempo_color(self, color):
    """Normalize the given color to the Tempo format."""
    self.log.logging("ZLinky", "Debug", f"_normalize_tempo_color - {color}")
    if color is None:
        self.log.logging("ZLinky", "Debug", "_normalize_tempo_color - color is None")
        return None

    if color is not None and "HP" in color:
        suffix = "HP"
    elif color is not None and "HC" in color:
        suffix = "HC"
    else:
        return color  # No "HP" or "HC" found, return as is

    color_map = {
        "ROUGE": "R",
        "R": "R",
        "BLANC": "W",
        "W": "W",
        "BLEU": "B",
        "B": "B",
    }

    for key, value in color_map.items():
        if key in color:
            tempo_color = f"{value}{suffix}"
            self.log.logging("ZLinky", "Debug", f"_normalize_tempo_color - {color} => {tempo_color}")
            return f"{tempo_color}"

    self.log.logging("ZLinky", "Debug", f"_normalize_tempo_color - no color found {color} - {suffix}")
    return color  # No matching color found, return original


def _normalize_hchp_color(self, ltarf_value):
    """Normalize the given color to the HC/HP format."""
    self.log.logging("ZLinky", "Debug", f"_normalize_hchp_color {ltarf_value}")

    if not isinstance(ltarf_value, str):
        return ltarf_value

    # Some meters pad the label with a double space ("HEURE  PLEINE")
    ltarf_value = " ".join(ltarf_value.split())

    if ltarf_value == "HEURES PLEINES":
        self.log.logging("ZLinky", "Debug", f"_normalize_hchp_color {ltarf_value} --> HP..")
        return "HP.."
    elif ltarf_value == "HEURE PLEINE":
        self.log.logging("ZLinky", "Debug", f"_normalize_hchp_color {ltarf_value} --> HP..")
        return "HP.."
    elif ltarf_value == "HEURES CREUSES":
        self.log.logging("ZLinky", "Debug", f"_normalize_hchp_color {ltarf_value} --> HC..")
        return "HC.."
    elif ltarf_value == "HEURE CREUSE":
        self.log.logging("ZLinky", "Debug", f"_normalize_hchp_color {ltarf_value} --> HC..")
        return "HC.."

    self.log.logging("ZLinky", "Debug", f"_normalize_hchp_color {ltarf_value} no change !!!")
    return ltarf_value


def zlinky_cluster_metering(self, domoticz_devices, nwkid, ep, cluster, attribut, value):
    """
    Handles Smart Energy Metering cluster attributes and updates domoticz_devices accordingly.

    Parameters:
        domoticz_devices: The list of domoticz_devices to process.
        nwkid: The network ID of the device.
        ep: The endpoint identifier.
        cluster: The cluster type.
        attribut: The attribute being processed.
        value: The current value of the attribute.
    """
    def _handle_attribut_value(attribut, store_keys=None, update_color=False, totalize=False, maj_ep=None):
        """Helper function to handle attribute values."""

        if not value:
            return
        self.log.logging("ZLinky", "Debug", f"zlinky_cluster_metering - {attribut} ZLinky_TIC Value: {value}", nwkid)
        maj_ep = maj_ep or ep

        if attribut == "0020":
            MajDomoDevice(self, domoticz_devices, nwkid, "01", "0009", value, Attribute_="0020")
            zlinky_color_tarif(self, nwkid, str(value))
        else:
            MajDomoDevice(self, domoticz_devices, nwkid, maj_ep, cluster, str(value), Attribute_=attribut)

        if update_color:
            zlinky_set_color_based_on_counter(self, domoticz_devices, nwkid, ep, cluster, attribut, value)

        if store_keys:
            for key in store_keys:
                store_ZLinky_infos(self, nwkid, key, value)
        
        if totalize:
            zlinky_totalisateur(self, nwkid, attribut, value)

        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    self.log.logging(
        "ZLinky", "Debug",
        f"zlinky_cluster_metering - {cluster} - {nwkid}/{ep} attribut: {attribut} value: {value}",
        nwkid,
    )

    # Define attribute handlers
    attribute_handlers = {
        "0000": lambda: _handle_attribut_value("0000", ["BASE", "EAST"]),
        "0001": lambda: _handle_attribut_value("0001", ["EAIT"]),
        "0020": lambda: _handle_attribut_value("0020", ["PTEC"]),
        "0100": lambda: _handle_attribut_value("0100", ["EASF01", "HCHC", "EJPHN", "BBRHCJB"], update_color=True, totalize=True),
        "0102": lambda: _handle_attribut_value("0102", ["EASF02", "HCHP", "EJPHPM", "BBRHCJW"], update_color=True, totalize=True),
        "0104": lambda: _handle_attribut_value("0104", ["EASF03", "BBRHCJW"], update_color=True, totalize=True, maj_ep="f2"),
        "0106": lambda: _handle_attribut_value("0106", ["EASF04", "BBRHPJW"], update_color=True, totalize=True, maj_ep="f2"),
        "0108": lambda: _handle_attribut_value("0108", ["EASF05", "BBRHCJR"], update_color=True, totalize=True, maj_ep="f3"),
        "010a": lambda: _handle_attribut_value("010a", ["EASF06", "BBRHPJR"], update_color=True, totalize=True, maj_ep="f3"),
        "010c": lambda: _handle_attribut_value("010c", ["EASF07"], totalize=True),
        "010e": lambda: _handle_attribut_value("010e", ["EASF08"], totalize=True),
        "0110": lambda: _handle_attribut_value("0110", ["EASF09"], totalize=True),
        "0112": lambda: _handle_attribut_value("0112", ["EASF10"], totalize=True),
        "0307": lambda: store_ZLinky_infos(self, nwkid, "PRM", value),
        "0308": lambda: _handle_attribut_value("0308", ["ADC0", "ADSC"]),
    }

    # Process attribute using handler
    if attribut in attribute_handlers:
        attribute_handlers[attribut]()
    else:
        self.log.logging("ZLinky", "Warning", f"Unhandled attribute: {attribut}", nwkid)


def zlinky_cluster_electrical_measurement(self, domoticz_devices, nwkid, ep, cluster, attribut, value):
    
    self.log.logging( "ZLinky", "Debug", "zlinky_cluster_electrical_measurement - %s - %s/%s attribut: %s value: %s" % (
        cluster, nwkid, ep, attribut, value), nwkid, )

    if attribut == "0305":
            store_ZLinky_infos( self, nwkid, 'ERQ1', value)

    elif attribut == "050e":
            store_ZLinky_infos( self, nwkid, 'ERQ2', value)

    elif attribut == "090e":
            store_ZLinky_infos( self, nwkid, 'ERQ3', value)

    elif attribut == "0a0e":
            store_ZLinky_infos( self, nwkid, 'ERQ4', value)

    elif attribut == "050b":  # Active Power
        self.log.logging([ "ZLinky", "Cluster"], "Debug", "zlinky_cluster_electrical_measurement %s - %s/%s Power %s" % (cluster, nwkid, ep, value), nwkid)
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        MajDomoDevice(self, domoticz_devices, nwkid, ep, cluster, str(value))
        store_ZLinky_infos( self, nwkid, 'CCASN', value)

    elif attribut == "090b":
        store_ZLinky_infos( self, nwkid, 'CCASN-1',value)

    elif attribut in ("0505", "0905", "0a05"):  # RMS Voltage
        self.log.logging([ "ZLinky", "Cluster"], "Debug", "zlinky_cluster_electrical_measurement %s - %s/%s Voltage %s" % (cluster, nwkid, ep, value), nwkid)
        if value == 0xFFFF:
            return
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        if attribut == "0505":
            MajDomoDevice(self, domoticz_devices, nwkid, ep, "0001", str(value))
            if "Model" in self.ListOfDevices[nwkid] and self.ListOfDevices[nwkid]["Model"] in ZLINK_CONF_MODEL:
                store_ZLinky_infos( self, nwkid, 'URMS1', value)
        elif attribut == "0905":
            if "Model" in self.ListOfDevices[nwkid] and self.ListOfDevices[nwkid]["Model"] in ZLINK_CONF_MODEL:
                store_ZLinky_infos( self, nwkid, 'URMS2', value)
        elif attribut == "0a05":
            if "Model" in self.ListOfDevices[nwkid] and self.ListOfDevices[nwkid]["Model"] in ZLINK_CONF_MODEL:
                store_ZLinky_infos( self, nwkid, 'URMS3', value)            

    elif attribut == "0508":  # RMSCurrent
        if value == 0xFFFF:
            return
        self.log.logging( "ZLinky", "Debug", "zlinky_cluster_electrical_measurement %s - %s/%s %s Current L1 %s" % (
            cluster, nwkid, ep, attribut, value), nwkid, )

        if value == 0xFFFF:
            return

        store_ZLinky_infos( self, nwkid, 'IRMS1', value)
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        MajDomoDevice(self, domoticz_devices, nwkid, ep, cluster, str(value), Attribute_=attribut)

        # Check if Intensity is below subscription level
        MajDomoDevice( self, domoticz_devices, nwkid, ep, "0009", zlinky_check_alarm(self, domoticz_devices, nwkid, ep, value), Attribute_="0005", )

    elif attribut in ("050a", "090a", "0a0a"):  # Max Current
        if value == 0xFFFF:
            return
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        if attribut == "050a":
            store_ZLinky_infos( self, nwkid, 'IMAX', value)
            store_ZLinky_infos( self, nwkid, 'IMAX1', value)
        elif attribut == "090a":
            store_ZLinky_infos( self, nwkid, 'IMAX2', value)
        elif attribut == "0a0a":
            store_ZLinky_infos( self, nwkid, 'IMAX3', value)            

    elif attribut in ( "050d", "0304",):
        # Max Tri Power reached
        if value == 0x8000:
            return
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

        _linkyMode = linky_mode( self, nwkid, protocol=True ) 

        if _linkyMode in ( 0, 2,) and attribut == "050d":
            # Historique Tri
            store_ZLinky_infos( self, nwkid, 'PMAX', value) 

        elif _linkyMode in ( 1, 5, ) and attribut == "050d":
            # Historic Mono
            store_ZLinky_infos( self, nwkid, 'SMAXN', value) 

        elif _linkyMode in ( 3, 7, ) and attribut == "050d":
            # Standard Tri
            store_ZLinky_infos( self, nwkid, 'SMAXN1', value) 
            return

        elif _linkyMode in ( 3, 7, ) and attribut == "0304":
            # Standard Tri
            store_ZLinky_infos( self, nwkid, 'SMAXN', value)

        else:                
            self.log.logging( "ZLinky", "Error", "=====> zlinky_cluster_electrical_measurement %s - %s/%s Unexpected %s/%s linkyMode: %s" % (
                cluster, nwkid, ep, attribut, value, _linkyMode ), nwkid, )
            return

        store_ZLinky_infos( self, nwkid, 'PMAX', value) 
        store_ZLinky_infos( self, nwkid, 'SMAXN', value) 
        store_ZLinky_infos( self, nwkid, 'SMAXN1', value) 

    elif attribut == "090d":
        # Max Tri Power reached
        if value == 0x8000:
            return
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, 'SMAXN2', value) 

    elif attribut == "0a0d":
        # Max Tri Power reached
        if value == 0x8000:
            return
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, 'SMAXN3', value) 

    elif attribut in ( "050f", "0306",) :  # Apparent Power - 0x0306 is for tri-phased
        if value >= 0xFFFF:
            self.log.logging( "ZLinky", "Error", "=====> zlinky_cluster_electrical_measurement %s - %s/%s Apparent Power %s out of range !!!" % (cluster, nwkid, ep, value), nwkid, )
            return
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

        self.log.logging( "ZLinky", "Debug", "=====> zlinky_cluster_electrical_measurement %s - %s/%s Apparent Power %s" % (cluster, nwkid, ep, value), nwkid, )
        # ApparentPower (Represents  the  single  phase  or  Phase  A,  current  demand  of  apparent  (Square  root  of  active  and  reactive power) power, in VA.)

        self.log.logging( "ZLinky", "Debug", "=====> zlinky_cluster_electrical_measurement %s - %s/%s Apparent Power %s" % (cluster, nwkid, ep, value), nwkid, )
        _linkyMode = linky_mode( self, nwkid, protocol=True ) 

        if _linkyMode in ( 0, 2,) and attribut == "050f":
            # Historique Tri
            store_ZLinky_infos( self, nwkid, 'PAPP', value) 

        elif _linkyMode in ( 1, 5, ) and attribut == "050f":
            # Historic Mono
            store_ZLinky_infos( self, nwkid, 'SINSTS', value) 

        elif _linkyMode in ( 3, 7, ) and attribut == "050f":
            # Standard Tri
            store_ZLinky_infos( self, nwkid, 'SINSTS1', value) 
            return

        elif _linkyMode in ( 3, 7, ) and attribut == "0306":
            # Standard Tri
            store_ZLinky_infos( self, nwkid, 'SINSTS', value)

        else:                
            self.log.logging( "ZLinky", "Error", "=====> zlinky_cluster_electrical_measurement %s - %s/%s Unexpected %s/%s linkyMode: %s" % (
                cluster, nwkid, ep, attribut, value, _linkyMode ), nwkid, )
            return

        tarif_color = None
        if "ZLinky" in self.ListOfDevices[nwkid] and "Color" in self.ListOfDevices[nwkid]["ZLinky"]:
            tarif_color = self.ListOfDevices[nwkid]["ZLinky"]["Color"]
            if tarif_color == "White":
                MajDomoDevice(self, domoticz_devices, nwkid, "01", cluster, str(0), Attribute_=attribut)
                MajDomoDevice(self, domoticz_devices, nwkid, "f2", cluster, str(value), Attribute_=attribut)
                MajDomoDevice(self, domoticz_devices, nwkid, "f3", cluster, str(0), Attribute_=attribut)

            elif tarif_color == "Red":
                MajDomoDevice(self, domoticz_devices, nwkid, "01", cluster, str(0), Attribute_=attribut)
                MajDomoDevice(self, domoticz_devices, nwkid, "f2", cluster, str(0), Attribute_=attribut)
                MajDomoDevice(self, domoticz_devices, nwkid, "f3", cluster, str(value), Attribute_=attribut)

            else:
                # All others
                MajDomoDevice(self, domoticz_devices, nwkid, "01", cluster, str(value), Attribute_=attribut)
                MajDomoDevice(self, domoticz_devices, nwkid, "f2", cluster, str(0), Attribute_=attribut)
                MajDomoDevice(self, domoticz_devices, nwkid, "f3", cluster, str(0), Attribute_=attribut)
        else:
            MajDomoDevice(self, domoticz_devices, nwkid, "01", cluster, str(value), Attribute_=attribut)

        self.log.logging( "ZLinky", "Debug", "zlinky_cluster_electrical_measurement %s - %s/%s Apparent Power %s" % (cluster, nwkid, ep, value), nwkid, )

    elif attribut in ( "090f", ):
            store_ZLinky_infos( self, nwkid, 'SINSTS2', value)

    elif attribut in ( "0a0f", ):
            store_ZLinky_infos( self, nwkid, 'SINSTS3', value)

    elif attribut in ("0908", "0a08"):  # Current Phase 2 and Current Phase 3
        # from random import randrange
        # value = randrange( 0x0, 0x3c)
        if value == 0xFFFF:
            return

        MajDomoDevice(self, domoticz_devices, nwkid, ep, cluster, str(value), Attribute_=attribut)
        # Check if Intensity is below subscription level
        if attribut == "0908":
            self.log.logging( [ "ZLinky", "Cluster"], "Debug", "zlinky_cluster_electrical_measurement %s - %s/%s %s Current L2 %s" % (cluster, nwkid, ep, attribut, value), nwkid)
            MajDomoDevice( self, domoticz_devices, nwkid, "f2", "0009", zlinky_check_alarm(self, domoticz_devices, nwkid, ep, value), Attribute_="0005", )
            store_ZLinky_infos( self, nwkid, 'IRMS2', value)

        elif attribut == "0a08":
            self.log.logging([ "ZLinky", "Cluster"], "Debug", "zlinky_cluster_electrical_measurement %s - %s/%s %s Current L3 %s" % (cluster, nwkid, ep, attribut, value), nwkid)
            MajDomoDevice( self, domoticz_devices, nwkid, "f3", "0009", zlinky_check_alarm(self, domoticz_devices, nwkid, ep, value), Attribute_="0005", )
            store_ZLinky_infos( self, nwkid, 'IRMS3', value)

        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut == "0511":
        store_ZLinky_infos( self, nwkid, 'UMOY1', value)   

    elif attribut == "0911":
        store_ZLinky_infos( self, nwkid, 'UMOY2', value)     

    elif attribut == "0a11":
        store_ZLinky_infos( self, nwkid, 'UMOY3', value)

        
def zlinky_cluster_lixee_private(self, domoticz_devices, nwkid, ep, cluster, attribut, value):

    self.log.logging([ "ZLinky", "Cluster"], "Debug", f"zlinky_cluster_lixee_private ({attribut}) value: {value}", nwkid)

    if nwkid not in self.ListOfDevices:
        return
    if "Ep" not in self.ListOfDevices[nwkid]:
        return
    if ep not in self.ListOfDevices[nwkid]["Ep"]:
        return

    if 'ZLinky' not in self.ListOfDevices[ nwkid ]:
        self.ListOfDevices[ nwkid ]['ZLinky'] = {}

    if attribut in ZLinky_TIC_COMMAND:
        self.log.logging( "ZLinky", "Debug", "Store Attribute: %s - %s  Value: %s" % (
            ZLinky_TIC_COMMAND[ attribut ] ,attribut, value), nwkid, )
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, ZLinky_TIC_COMMAND[ attribut ], value)

    if attribut == "0000":
        # OHisto : ption tarifaire
        value = ''.join(map(lambda x: x if ord(x) in range(128) else ' ', value))
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut == "0001":
        # Histo : DEMAIN
        value = ''.join(map(lambda x: x if ord(x) in range(128) else ' ', value))

        # Extract tarif if conditions are met
        tarif = self.ListOfDevices[nwkid]["Ep"][ep].get("ff66", {}).get("0000")
        if tarif and "BBR" not in tarif:
            return

        # Couleur du Lendemain DEMAIN Trigger Alarm
        self.log.logging([ "ZLinky", "Cluster"], "Debug", f"zlinky_cluster_lixee_private ({attribut}) DEMAIN {value}", nwkid)

        if value == "BLAN":
            MajDomoDevice(self, domoticz_devices, nwkid, ep, "0009", "2|Tomorrow WHITE day", Attribute_="0001")
        elif value == "BLEU":
            MajDomoDevice(self, domoticz_devices, nwkid, ep, "0009", "1|Tomorrow BLUE day", Attribute_="0001")
        elif value == "ROUG":
            MajDomoDevice(self, domoticz_devices, nwkid, ep, "0009", "4|Tomorrow RED day", Attribute_="0001")
        else:
            MajDomoDevice(self, domoticz_devices, nwkid, ep, "0009", "0|No information", Attribute_="0001")

        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut == "0002":
        # Histo : HHPHC
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut == "0003":
        # Histo : PPOT
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut == "0004":
        # Histo : PEJP
        tarif = None
        if (
            "ff66" in self.ListOfDevices[nwkid]["Ep"][ep]
            and "0000" in self.ListOfDevices[nwkid]["Ep"][ep]["ff66"]
            and self.ListOfDevices[nwkid]["Ep"][ep]["ff66"]["0000"]
            not in ("", {})
        ):
            tarif = self.ListOfDevices[nwkid]["Ep"][ep]["ff66"]["0000"]
        if tarif != "EJP.":
            return

        # PEJP : Preavis début EJP (30 min) Trigger Alarm
        value = int(value)

        if value == 0:
            MajDomoDevice(self, domoticz_devices, nwkid, ep, "0009", "00|No information", Attribute_="0001")
        else:
            MajDomoDevice( self, domoticz_devices, nwkid, ep, "0009", "40|Mobile peak preannoncement: %s" % value, Attribute_="0001", )

        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut in ("0005", "0006", "0007", "0008"):
        # Histo : ADPS
        # Histo : ADIR1 (Triphasé)
        # Histo : ADIR2 (Triphasé)
        # Histo : ADIR3 (Triphasé)
        # It is understood that the Attribute represent also the Instant Current, so we will update accordingly the P1Meter
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        # Alarm
        if attribut in ["0005", "0006"]:
            _tmpep = "01"
            _tmpattr = "0508"
        elif attribut == "0007":
            _tmpep = "f2"
            _tmpattr = "0908"
        elif attribut == "0008":
            _tmpep = "f3"
            _tmpattr = "0a08"

        if value == 0:
            MajDomoDevice(self, domoticz_devices, nwkid, _tmpep, "0009", "00|Normal", Attribute_="0005")
            return

        # value is equal to the Amper over the souscription
        # Issue critical alarm
        MajDomoDevice(self, domoticz_devices, nwkid, _tmpep, "0009", "04|Critical", Attribute_="0005")

        # Isse Current on the corresponding Ampere
        MajDomoDevice(self, domoticz_devices, nwkid, ep, "0b04", str(value), Attribute_=_tmpattr)

    elif attribut == "0201":
        # Standard : NTARF / Numéro de l’index tarifaire en cours
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, 'NTARF', value)
        
    elif attribut in ( "0200", ):
        # Standard : LTARF / Libellé tarif fournisseur en cours
        tarif_mapping = {
            # Tempo
            "BLEU": "B",
            "BLAN": "W",
            "ROUG": "R",
            "HP  BLEU": "B",
            "HC  BLEU": "B",
            "HP  BLANC": "W",
            "HC  BLANC": "W",
            "HP  ROUGE": "R",
            "HC  ROUGE": "R",
        }
        s_tarif = next((tarif_mapping[key] for key in tarif_mapping if key in value), "")

        if "HP" in value:
            s_tarif += "HP"
        elif "HC" in value:
            s_tarif += "HC"

        self.log.logging([ "ZLinky", "Cluster"], "Debug", f"zlinky_cluster_lixee_private ({attribut}) LTARF {value}", nwkid)
        if len(s_tarif) == 3:
            MajDomoDevice(self, domoticz_devices, nwkid, ep, "0009", s_tarif, Attribute_="0020")
        else:
            # If the value is a byte string, decode and clean up
            if isinstance(value, bytes):
                # Decode the byte string to UTF-8, ignoring errors, and remove null bytes
                value = value.decode('utf-8', errors='ignore').strip('\x00')

            # Remove null characters and strip whitespace
            if isinstance(value, str):
                value = value.replace('\u0000', '').replace('\x00', '').strip()

            MajDomoDevice(self, domoticz_devices, nwkid, ep, "0009", value, Attribute_="0020")
            
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, 'LTARF', value)

    elif attribut in ( "0202", ):
        # Standard : DATE / Date et heure courant
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, 'DATE', value)
        
    elif attribut in ( "0203", ):
        # Standard : EASD01
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, 'EASD01', value)
        
    elif attribut in ( "0204", ):
        # Standard : EASD02
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, 'EASD02', value)
        
    elif attribut in ( "0205", ):
        # Standard : EASD03
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, 'EASD03', value)
        
    elif attribut in ( "0206", ):
        # Standard : EASD04
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, 'EASD04', value)
        
    elif attribut in ( "0207", ):
        # Standard : SINSTI (Production)
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut in ( "0208", ):
        # Standard : SMAXIN (Production)
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut in ( "0209", ):
        # Standard : SMAXIN-1 (Production)
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut in ( "0210", ):
        # Standard : CCAIN (Production)
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut in ( "0211", ):
        # Standard : CCAIN-1 (Production)
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut in ( "0212", ):
        # Standard :
        # - SMAXN-1 (Monophasé)
        # - SMAXN1-1 (Triphasé)
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut in ( "0213", ):
        # Standard : SMAXN2-1 (Triphasé)
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut in ( "0214", ):
        # Standard : SMAXN3-1 (Triphasé)
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut in ( "0215", ):
        # Standard : MSG1
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut in ( "0216", ):
        # Standard : MSG2
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)

    elif attribut == "0217":
        # Standard : STGE
        self.log.logging( "ZLinky", "Log", "STGE raw Value: %s" % ( value ), nwkid)
        if isinstance(value,str):
            stge = value
        else:
            try:
                stge = binascii.unhexlify( value ).decode("utf-8")
                self.log.logging( "ZLinky", "Log", "STGE unhexlify Value: %s/%s" % ( value, stge ), nwkid)
            except Exception as e:
                self.log.logging( "ZLinky", "Log", "STGE Value: %s" % ( value ), nwkid)
                stge = value

        self.log.logging( "ZLinky", "Log", "STGE decoded %s : %s" % ( stge, decode_STGE( stge ) ), nwkid)
        store_ZLinky_infos( self, nwkid, "STGE", decode_STGE( stge ))
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, stge)
        
        process_tomorrow_color(self, domoticz_devices, nwkid)

    elif attribut in ( "0218", ):
        # Standard : DPM1
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, "DPM1", value)

    elif attribut in ( "0219", ):
        # Standard : FPM1
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, "FPM1", value)

    elif attribut in ( "0220", ):
        # Standard : DPM2
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, "DPM2", value)

    elif attribut in ( "0221", ):
        # Standard : FPM2
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, "FPM2", value)

    elif attribut in ( "0222", ):
        # Standard : DPM3
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, "DPM3", value)

    elif attribut in ( "0223", ):
        # Standard : FPM3
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, "FPM3", value)

    elif attribut in ( "0224", ):
        # Standard : RELAIS
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, "RELAIS", value)

    elif attribut in ( "0225", ):
        # Standard : NJOURF
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, "NJOURF", value)

    elif attribut in ( "0226", ):
        # Standard : NJOURF+1
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, "NJOURF+1", value)

    elif attribut in ( "0227", ):
        # Standard : PJOURF+1
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, "PJOURF+1", value)

    elif attribut in ( "0228", ):
        # Standard : PPOINTE1
        checkAndStoreAttributeValue(self, nwkid, ep, cluster, attribut, value)
        store_ZLinky_infos( self, nwkid, "PPOINTE1", value)

    elif attribut == "0300":
        # Linky Mode
        update_zlinky_device_model_if_needed( self, nwkid )
        
        
def process_tomorrow_color(self, domoticz_devices, nwkid):

    self.log.logging( "ZLinky", "Log", f"process_tomorrow_color {nwkid}", nwkid)
    
    # We have receive a STGE info, let's check if the Color has been updated, in that case troger an update
    zlinky_infosstge_infos = self.ListOfDevices[ nwkid].get("ZLinky",{}).get("STGE")

    if zlinky_infosstge_infos is None:
        return

    preavis_pointe_mobile = zlinky_infosstge_infos.get("preavis_point_mobile")
    pointe_mobile = zlinky_infosstge_infos.get("pointe_mobile")

    couleur_du_jour = zlinky_infosstge_infos.get("couleur_jour")
    couleur_lendemain = zlinky_infosstge_infos.get("couleur_demain")
    
    self.log.logging( "ZLinky", "Log", f"process_tomorrow_color {nwkid} Jour: {couleur_du_jour} Demain: {couleur_lendemain}", nwkid)
    self.log.logging( "ZLinky", "Log", f"process_tomorrow_color {nwkid} Preavis: {preavis_pointe_mobile} Pointe: {pointe_mobile}", nwkid)

    if couleur_lendemain is None:
        MajDomoDevice(self, domoticz_devices, nwkid, "01", "0009", "00|No information", Attribute_="0001")
        return
    
    if couleur_lendemain in ( "Pas d'annonce", "Bleu", "Blanc", "Rouge"):
        if couleur_lendemain == "Bleu":
            MajDomoDevice(self, domoticz_devices, nwkid, "01", "0009", "1|Tomorrow BLUE day", Attribute_="0001")
        elif couleur_lendemain == "Blanc":
            MajDomoDevice(self, domoticz_devices, nwkid, "01", "0009", "2|Tomorrow WHITE day", Attribute_="0001")
        elif couleur_lendemain == "Rouge":
            MajDomoDevice(self, domoticz_devices, nwkid, "01", "0009", "4|Tomorrow RED day", Attribute_="0001")
        else:
            MajDomoDevice(self, domoticz_devices, nwkid, "01", "0009", "00|No Information yet", Attribute_="0001")
        return
        

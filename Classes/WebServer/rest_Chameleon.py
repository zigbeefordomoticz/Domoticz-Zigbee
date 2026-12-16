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
from datetime import timedelta

from Classes.WebServer.headerResponse import (prepResponseMessage,
                                              setupHeadersResponse)
from Modules.linky import LINKY_GRID, TIC_MODE, decode_registre_status
from Modules.tools import get_device_nickname

CHAMELEON_ERL = "Chameleon"


def _retreive_chameleon_nwkids(self):
    """Returns a list of network IDs that contain a mwa_tic."""
    return [nwid for nwid in self.ListOfDevices if CHAMELEON_ERL in self.ListOfDevices[nwid]]


def _first_tic_value(tic_attributes, *keys):
    """Return the value of the first key the device stored, 'Unknown' if none.

    The Chameleon device configs do not store a TIC field under the same name:
    ERL Z3 uses 'ADCO', 'NGTF/OPTARIF', 'PTEC/LTARF', 'PREF/ISOUSC', the MWA1-TIC
    configs use 'ADSC', 'OPTARIF', 'LTARF', 'PREF' or 'ISOUSC'.
    """
    for key in keys:
        value = tic_attributes.get(key)
        if value not in (None, ""):
            return value
    return 'Unknown'


def _retreive_ticmode_human_readable(mode_tic,):
    return 'Unknown' if mode_tic is None else TIC_MODE.get(mode_tic, 'Unknown')


def _retreive_tic_mode(tic_attributes):
    """TIC mode: LINKY_MODE when the device config stores it (ERL Z3), else 'standard' when the
    meter sent VTIC, a label that only exists in standard mode (MWA1-TIC configs)."""
    if 'LINKY_MODE' in tic_attributes:
        return _retreive_ticmode_human_readable(tic_attributes['LINKY_MODE'])
    if tic_attributes.get('VTIC') not in (None, ""):
        return TIC_MODE[1]
    return 'Unknown'


def _current_tic_labels(self, model):
    """The TIC labels the device's current config stores under 'Chameleon', or None if unknown.

    A label renamed in the certified config (MWA1-TIC 'SINTS' -> 'SINSTS', 'IRM' -> 'IRMS1')
    stays in the device record with its last value, which is never updated again."""
    device_conf = getattr(self, "DeviceConf", None) or {}
    labels = set()
    for ep_conf in device_conf.get(model, {}).get("Ep", {}).values():
        if not isinstance(ep_conf, dict):
            continue
        for cluster_conf in ep_conf.values():
            if not isinstance(cluster_conf, dict):
                continue
            for attribute_conf in cluster_conf.get("Attributes", {}).values():
                if isinstance(attribute_conf, dict) and attribute_conf.get("SpecifStoragelvl1") == CHAMELEON_ERL and attribute_conf.get("SpecifStoragelvl2"):
                    labels.add(attribute_conf["SpecifStoragelvl2"])
    return labels or None


def _retreive_mode_elec_human_readable(mode_elec):
    return 'Unknown' if mode_elec is None else LINKY_GRID.get(mode_elec, 'Unknown')


def rest_chameleon_tic(self, verb, data, parameters): 

    _response = prepResponseMessage(self, setupHeadersResponse())
    _response["Data"] = None

    _chameleon_tic_response = []
    self.logging( "Debug", "rest_mwa_tic - for %s %s %s" % (verb, data, parameters))

    # find if we have a MWA-TIC
    chameleon_tic_list = _retreive_chameleon_nwkids(self)
    self.logging( "Debug", f"rest_mwa_tic - identified {chameleon_tic_list}" )
    
    for chameleon_tic in chameleon_tic_list:
        self.logging( "Debug", f"rest_mwa_tic - processing {chameleon_tic}" )

        chameleon_tic_infos = self.ListOfDevices[ chameleon_tic ]
        chameleon_tic_attributes = chameleon_tic_infos.get(CHAMELEON_ERL)
        chameleon_tic_ep = chameleon_tic_infos.get("Ep",{}).get("01")
        chameleon_tic_0000 = chameleon_tic_ep.get("0000",{})
        chameleon_tic_0b01 = chameleon_tic_ep.get("0b01")
        
        if chameleon_tic_attributes is None:
            continue

        device = {
            'Nwkid': chameleon_tic,
            'ZDeviceName': get_device_nickname( self, NwkId=chameleon_tic),
            'Identifiant': _first_tic_value(chameleon_tic_attributes, 'ADCO', 'ADSC'),
            'Point de livraison (PDL, PRM)': chameleon_tic_attributes.get('PRM','Unknown'),
            'TICMode': _retreive_tic_mode(chameleon_tic_attributes),
            'Type de contrat': _first_tic_value(chameleon_tic_attributes, 'NGTF/OPTARIF', 'NGTF', 'OPTARIF'),
            'Période tarifaire en cours': _first_tic_value(chameleon_tic_attributes, 'PTEC/LTARF', 'LTARF', 'PTEC'),
            'Période tarifaire demain': chameleon_tic_attributes.get('STGE/DEMAIN', 'Unknown'),
            'Puissance Max contrat': _first_tic_value(chameleon_tic_attributes, 'PREF/ISOUSC', 'PREF', 'ISOUSC'),
            'Parameters': []
        }

        device["Parameters"].append( { "Version Firmware": chameleon_tic_0000.get("4000") })
        
        current_labels = _current_tic_labels(self, chameleon_tic_infos.get("Model"))
        for mwa_tic_param in chameleon_tic_attributes:
            if current_labels is not None and mwa_tic_param not in current_labels:
                continue
            if mwa_tic_param == 'MOTDETAT' and chameleon_tic_attributes[ mwa_tic_param ]:
                attr_value = decode_registre_status( chameleon_tic_attributes[ mwa_tic_param ])
            else:
                attr_value = chameleon_tic_attributes[ mwa_tic_param ]
            device["Parameters"].append( { mwa_tic_param: attr_value } )

        _chameleon_tic_response.append( device )
        
    if verb == "GET" and len(parameters) == 0:
        if self.fake_mode():
            _response["Data"] = json.dumps(fake_chameleon_tic(), sort_keys=False)
            return _response

        _response["Data"] = json.dumps(_chameleon_tic_response, sort_keys=False)
    return _response


def fake_chameleon_tic():

    return [
        {
            "Nwkid": "abcd",
            "ZDeviceName": "The Fake chameleon_tic",
            "Parameters": [
                { "ModeTIC": 0 },
                { "PTEC": "HEURES PLEINES" },
                { "HCHC": 1691584 },
                { "HCHP": 1920319 },
                { "Total": 3620688 },
                { "UpTime": 2869423},
                { "OPTARIF": "HCHP 22h-6h"},
                { "date_time": "0000000067e3d963"},
                { "ModeElec": 1}
            ],
        }
    ]

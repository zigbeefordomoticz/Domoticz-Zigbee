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
    Module: domoCreat.py
    Description: Creation of Domoticz Widgets
"""


from Modules.domoticzAbstractLayer import (retreive_free_unit_for_widget, domo_create_api, get_unit_counts,
                                           build_widget_reuse_pool)
from Modules.domoTools import (GetType, remove_all_widgets,
                               subtypeRGB_FromProfile_Device_IDs,
                               subtypeRGB_FromProfile_Device_IDs_onEp2,
                               update_domoticz_widget)
from Modules.switchSelectorWidgets import SWITCH_SELECTORS
from Modules.tools import get_deviceconf_parameter_value, is_domoticz_new_blind

# How many times a recoverable widget-creation failure is re-attempted before the
# plugin stops for this session. The heartbeat schedules one attempt every 5 minutes
# (WIDGET_CREATION_RETRY in Modules/heartbeat.py). Retrying further cannot help: the
# reason Domoticz refused is logged on the Domoticz side and never returned to us, so
# it takes a user action to change the outcome.
WIDGET_CREATION_MAX_RETRIES = 2


def widget_creation_context(self, Devices, NwkId, **extra):
    """Context describing the device a widget-creation failure relates to.

    A widget-creation error carries a Unit number and an IEEE, which is not enough
    for a user - or for us, reading an errors.json from the forum - to tell which
    device is affected or what it was supposed to get. LoggingManagement already
    attaches the whole ListOfDevices entry whenever an Error is logged with a
    nwkid, so this only adds what is *not* in that entry: the Domoticz-side unit
    allocation, and the widget Types still expected per endpoint.

    Values are kept to plain JSON types: the error history is persisted with
    json.dumps() and anything it cannot serialize costs the whole file.
    """
    device = self.ListOfDevices.get(NwkId)
    if device is None:
        context = {"NwkId": NwkId, "Reason": "NwkId not in ListOfDevices"}
        context.update(extra)
        return context

    ieee = device.get("IEEE") or ""
    context = {
        "NwkId": NwkId,
        "IEEE": ieee,
        "Model": device.get("Model") or "unknown",
        "ZDeviceName": device.get("ZDeviceName") or "",
        "Status": device.get("Status") or "unknown",
        "Heartbeat": device.get("Heartbeat") or "0",
        "ExpectedTypes": {
            ep: ep_data.get("Type")
            for ep, ep_data in (device.get("Ep") or {}).items()
            if isinstance(ep_data, dict) and ep_data.get("Type")
        },
        "DeviceType": device.get("Type") or "",
    }

    if ieee:
        # How many Domoticz units this IEEE already holds, and which ones: tells a
        # 'no free unit' apart from a Domoticz that refused an otherwise free one.
        context["Domoticz"] = dict(
            get_unit_counts(self, Devices, ieee),
            units=sorted(Devices[ieee].Units) if Devices and ieee in Devices else [],
        )

    reuse_pool = getattr(self, "widget_reuse_pool", None)
    if reuse_pool:
        context["ReusableUnits"] = sorted(reuse_pool)

    context.update(extra)
    return context


def cleanup_widget_Type(widget_type_list):

    if ("ColorControlFull" in widget_type_list) and ("ColorControl" in widget_type_list):
        widget_type_list.remove("ColorControlFull")
    if ("ColorControlRGB" in widget_type_list) and ("ColorControlRGBWW" in widget_type_list):
        widget_type_list.remove("ColorControlRGB")
    if ("ColorControlWW" in widget_type_list) and ("ColorControlRGBWW" in widget_type_list):
        widget_type_list.remove("ColorControlWW")
    if ("ColorControlRGBWW" in widget_type_list) and ("ColorControl" in widget_type_list):
        widget_type_list.remove("ColorControlRGBWW")

    if ("Switch" in widget_type_list) and ("LvlControl" in widget_type_list):
        widget_type_list.remove("Switch")
    if ("LvlControl" in widget_type_list) and ("ColorControl" in widget_type_list):
        widget_type_list.remove("LvlControl")

    if "" in widget_type_list:
        widget_type_list.remove("")
    if "{}" in widget_type_list:
        widget_type_list.remove("{}")

    return widget_type_list


def deviceName(self, NWKID, DeviceType, IEEE_, EP_):
    """
    Return the Name of device to be created
    """

    _Model = _NickName = None
    devName = ""
    self.log.logging("WidgetCreation", "Debug", "deviceName - %s/%s - %s %s" % (NWKID, EP_, IEEE_, DeviceType), NWKID)
    if "Model" in self.ListOfDevices[NWKID] and self.ListOfDevices[NWKID]["Model"] != {}:
        _Model = self.ListOfDevices[NWKID]["Model"]
        self.log.logging("WidgetCreation", "Debug", "deviceName - Model found: %s" % _Model, NWKID)
        if _Model in self.DeviceConf and "NickName" in self.DeviceConf[_Model]:
            _NickName = self.DeviceConf[_Model]["NickName"]
            self.log.logging("WidgetCreation", "Debug", "deviceName - NickName found %s" % _NickName, NWKID)

    if _NickName is None and _Model is None:
        _Model = ""
    elif _NickName:
        devName = _NickName + "_"
    elif _Model:
        devName = _Model + "_"

    devName += DeviceType + "-" + IEEE_ + "-" + EP_
    self.log.logging("WidgetCreation", "Debug", "deviceName - Dev Name: %s" % devName, NWKID)

    return devName


def createSwitchSelector(self, nbSelector, DeviceType=None, OffHidden=False, SelectorStyle=0):
    """
    Generate an Options attribute to handle the number of required button, if Off is hidden or notand SelectorStype

    Options = {"LevelActions": "|||",
                "LevelNames": "1 Click|2 Clicks|3 Clicks|4+ Clicks",
                "LevelOffHidden": "false", "SelectorStyle": "1"}
    """

    Options = {}
    self.log.logging("WidgetCreation", "Debug", "createSwitchSelector -  nbSelector: %s DeviceType: %s OffHidden: %s SelectorStyle %s " %(
        nbSelector,DeviceType,OffHidden,SelectorStyle))
    if nbSelector <= 1:
        return Options

    Options["LevelNames"] = ""
    Options["LevelActions"] = ""
    Options["LevelOffHidden"] = "false"
    Options["SelectorStyle"] = "0"

    if DeviceType:
        if DeviceType in SWITCH_SELECTORS:
            # In all cases let's populate with the Standard LevelNames
            if "LevelNames" in SWITCH_SELECTORS[DeviceType]:
                Options["LevelNames"] = SWITCH_SELECTORS[DeviceType]["LevelNames"]

            # In case we have a localized version, we will overwrite the standard vesion
            if self.pluginconf.pluginConf["Lang"] != "en-US" and "Language" in SWITCH_SELECTORS[DeviceType]:
                lang = self.pluginconf.pluginConf["Lang"]
                if (
                    lang in SWITCH_SELECTORS[DeviceType]["Language"]
                    and "LevelNames" in SWITCH_SELECTORS[DeviceType]["Language"][lang]
                ):
                    Options["LevelNames"] = SWITCH_SELECTORS[DeviceType]["Language"][lang]["LevelNames"]

            if Options["LevelNames"] != "":
                count = sum(map(lambda x: 1 if "|" in x else 0, Options["LevelNames"]))
                self.log.logging("WidgetCreation", "Debug", "----> How many Levels: %s" %count)
                for _ in range(count):
                    Options["LevelActions"] += "|"
    else:
        for bt in range(nbSelector):
            Options["LevelNames"] += "BT %03s | " % bt
            Options["LevelActions"] += "|"

        Options["LevelNames"] = Options["LevelNames"][:-2]      # Remove the last "| "
        Options["LevelActions"] = Options["LevelActions"][:-1]  # Remove the last "|"

    if SelectorStyle:
        Options["SelectorStyle"] = "%s" % SelectorStyle

    if OffHidden:
        Options["LevelOffHidden"] = "true"

    self.log.logging("WidgetCreation", "Debug", " --> Options: %s" %str(Options))
    return Options


# Maps a Domoticz TypeName (used with Domoticz.Unit(TypeName=...)) to the numeric
# (Type, Subtype, Switchtype) it will be created with. Required so that widgets
# defined by a TypeName (Temp, Hum, ...) can be matched against existing Domoticz
# units when looking for a widget to reuse during (re)pairing.
# Values cross-checked against domoticz/hardware/plugins/PythonObjects.cpp (maptypename).
TYPENAME_TO_TRIO = {
    "Temperature": (80, 5, 0),
    "Humidity": (81, 1, 0),
    "Temp+Hum": (82, 1, 0),
    "Temp+Hum+Baro": (84, 1, 0),
    "Barometer": (243, 26, 0),
    "Air Quality": (249, 1, 0),
    "Voltage": (243, 8, 0),
    "kWh": (243, 29, 0),
    "Usage": (248, 1, 0),
    "Custom": (243, 31, 0),
}


def _resolve_widget_trio(widgetType, Type_, Subtype_, Switchtype_, widgetOptions):
    """Return the (Type, Subtype, Switchtype) the widget will be created with.

    Returns None when it cannot be determined reliably, in which case widget
    reuse is skipped and a brand new widget is created (current behaviour).
    """
    if widgetType:
        return TYPENAME_TO_TRIO.get(widgetType)
    if Type_ is not None and Subtype_ is not None:
        return (Type_, Subtype_, Switchtype_ if Switchtype_ is not None else 0)
    if widgetOptions:
        # Switch-selector default applied by domo_create_api when only widgetOptions is given
        return (244, 62, 18)
    return None


def _widget_bindings(self, nwkid):
    """Map each widget IDX the device already holds to the endpoints it is bound on.

    Returns ``{str(idx): {ep: cluster_type}}``, read from the per-endpoint
    ``ClusterType``. A device record still carrying the legacy device-level
    ``ClusterType`` (v3.0.x) gives no endpoint, so its widgets are left out and
    stay reusable anywhere, as before.
    """
    bindings = {}
    endpoints = self.ListOfDevices.get(nwkid, {}).get("Ep") or {}
    for ep, ep_data in endpoints.items():
        if not isinstance(ep_data, dict):
            continue
        for idx, cluster_type in (ep_data.get("ClusterType") or {}).items():
            bindings.setdefault(str(idx), {})[ep] = cluster_type
    return bindings


def _find_reusable_widget_unit(self, target_trio, target_fullname, ep=None, cluster_type=None, bindings=None):
    """Find an existing, not-yet-claimed Domoticz unit matching the target widget.

    A unit already bound to an endpoint of this device is only a candidate for
    that same endpoint. Otherwise a 'recreate widgets' on a device whose widgets
    partly exist links a widget of one endpoint to another one (the probe
    temperature of a two-sensor device becoming the ambient one too), and the
    widget then shows the values of both. A unit bound to no endpoint - the
    re-pairing case, where the device record is new - is a candidate anywhere.

    Matching policy (conservative, to avoid mis-linking ambiguous widgets such as
    several 'Custom' or selector widgets sharing the same Type/Subtype/Switchtype):
      1. Same signature, already bound on this endpoint as this cluster type
         -> it is that widget, whatever the user renamed it to.
      2. Same (Type, Subtype, Switchtype) AND same widget name.
      3. Same (Type, Subtype, Switchtype) only when there is exactly one candidate.
    Otherwise no reuse (a new widget is created).
    """
    pool = getattr(self, "widget_reuse_pool", None)
    if not pool or target_trio is None:
        return None

    bindings = bindings or {}
    t_type, t_sub, t_switch = target_trio

    def _matches(info):
        return info["Type"] == t_type and info["SubType"] == t_sub and info["SwitchType"] == t_switch

    def _bound_eps(info):
        return bindings.get(str(info["ID"]), {})

    eligible = {
        unit: info for unit, info in pool.items()
        if _matches(info) and (not _bound_eps(info) or ep in _bound_eps(info))
    }

    # 1) Already bound on this endpoint as this cluster type
    if cluster_type is not None:
        for unit, info in eligible.items():
            if _bound_eps(info).get(ep) == cluster_type:
                return unit

    # 2) Same signature AND same name (same physical device / endpoint being re-paired)
    for unit, info in eligible.items():
        if info["Name"] == target_fullname:
            return unit

    # 3) Same signature, only when unambiguous
    if len(eligible) == 1:
        return next(iter(eligible))

    return None


def _try_reuse_widget(self, Devices, nwkid, ieee, ep, cType, widgetName, widgetType, Type_, Subtype_, Switchtype_, widgetOptions, ForceClusterType):
    """Reuse (link) an existing Domoticz widget instead of creating a duplicate.

    Returns the reused unit number on success, or None when no suitable existing
    widget was found (caller then proceeds with normal creation).
    """
    pool = getattr(self, "widget_reuse_pool", None)
    if not pool:
        return None

    target_trio = _resolve_widget_trio(widgetType, Type_, Subtype_, Switchtype_, widgetOptions)
    if target_trio is None:
        return None

    target_fullname = f"{self.pluginParameters['Name']} - {widgetName}"
    unit = _find_reusable_widget_unit(
        self, target_trio, target_fullname,
        ep=ep, cluster_type=ForceClusterType or cType, bindings=_widget_bindings(self, nwkid))
    if unit is None:
        return None

    info = pool.pop(unit)  # claim it so it cannot be reused by another widget
    self.ListOfDevices[nwkid]["Status"] = "inDB"
    _update_cluster_type(self, nwkid, ep, info["ID"], ForceClusterType or cType)
    self.log.logging(
        "WidgetCreation", "Status",
        "Reusing existing Domoticz widget '%s' (IDX %s, unit %s) for %s/%s %s instead of creating a duplicate" % (
            info["Name"], info["ID"], unit, nwkid, ep, cType), nwkid)
    return unit


def createDomoticzWidget( self, Devices, nwkid, ieee, ep, cType, widgetType=None, Type_=None, Subtype_=None, Switchtype_=None, widgetOptions=None, Image=None, ForceClusterType=None, ):
    """
    widgetType are pre-defined widget Type
    Type_, Subtype_ and Switchtype_ allow to create a widget ( Switchtype_ is optional )
    Image is an optional parameter
    forceClusterType if you want to overwrite the ClusterType usally based with cType
    """

    widgetName = deviceName(self, nwkid, cType, ieee, ep)

    # When widgets already exist in Domoticz for this device (e.g. re-pairing a device
    # whose widgets were never removed), reuse a matching widget instead of duplicating it.
    reused_unit = _try_reuse_widget(self, Devices, nwkid, ieee, ep, cType, widgetName, widgetType, Type_, Subtype_, Switchtype_, widgetOptions, ForceClusterType)
    if reused_unit is not None:
        return reused_unit

    unit = retreive_free_unit_for_widget(self, Devices, ieee, nwkid=nwkid)
    if unit is None:
        # Recoverable: no free Domoticz unit. Mark so the heartbeat retries instead of deleting the device.
        self.ListOfDevices[nwkid]["Status"] = "failDB_NoUnit"
        self.log.logging(
            "WidgetCreation", "Error",
            "Domoticz widget creation failed. No available unit for device %s. Cannot create widget." % ieee,
            nwkid,
            widget_creation_context(self, Devices, nwkid, Reason="no free Domoticz unit",
                                    Ep=ep, WidgetType=cType))
        return None

    self.log.logging("WidgetCreation", "Debug", "createDomoticzWidget - unit: %s" % unit, nwkid)
    self.log.logging( "WidgetCreation", "Debug", "--- cType: %s widgetType: %s Type: %s Subtype: %s SwitchType: %s widgetOption: %s Image: %s ForceCluster: %s" % (
        cType, widgetType, Type_, Subtype_, Switchtype_, widgetOptions, Image, ForceClusterType), nwkid, )

    # oldFashionWidgetName = cType + "-" + ieee + "-" + ep

    myDev_ID = domo_create_api(self, Devices, ieee, unit, widgetName, widgetType=widgetType, Type_=Type_, Subtype_=Subtype_, Switchtype_=Switchtype_, widgetOptions=widgetOptions, Image=Image, nwkid=nwkid)

    if myDev_ID == -1:
        # Recoverable: Domoticz refused the creation (e.g. 'Accept New Hardware' is off).
        # Mark so the heartbeat retries instead of deleting the device.
        self.ListOfDevices[nwkid]["Status"] = "failDB_NoHardware"
        self.log.logging(
            "WidgetCreation", "Error",
            "Domoticz widget creation failed for %s/%s %s (unit %s). Check that Domoticz can "
            "Accept New Hardware, and see the Domoticz log for the reason it refused." % (
                nwkid, ep, cType, unit),
            nwkid,
            widget_creation_context(self, Devices, nwkid, Reason="Domoticz refused the creation",
                                    Ep=ep, WidgetType=cType, Unit=unit, WidgetName=widgetName))
        return None

    self.ListOfDevices[nwkid]["Status"] = "inDB"
    _update_cluster_type(self, nwkid, ep, myDev_ID, ForceClusterType or cType  )

    return unit


def over_write_type_from_deviceconf(self, Devices, NwkId):
    """
    Updates the 'Type' of endpoints (Ep) for a given device (NwkId) based on `DeviceConf`.

    This function:
    - Checks if the device exists in `ListOfDevices`.
    - Validates that the device has a model and endpoint data.
    - Updates the 'Type' field for each endpoint if it differs from the configuration.

    Args:
        Devices (dict): Device data (not directly used in this function).
        NwkId (str): The network identifier of the device.

    Returns:
        None
    """
    self.log.logging("WidgetCreation", "Debug", f"over_write_type_from_deviceconf - Processing NwkId: {NwkId}", NwkId)

    device_data = self.ListOfDevices.get(NwkId)
    if not device_data:
        self.log.logging("WidgetCreation", "Log", f"over_write_type_from_deviceconf - NwkId: {NwkId} not found", NwkId)
        return

    ep_data = device_data.get("Ep")
    if not ep_data:
        self.log.logging("WidgetCreation", "Log", f"over_write_type_from_deviceconf - NwkId: {NwkId} 'Ep' not found", NwkId)
        return

    model = device_data.get("Model")
    if not model:
        self.log.logging("WidgetCreation", "Log", f"over_write_type_from_deviceconf - NwkId: {NwkId} 'Model' not found", NwkId)
        return

    device_conf = self.DeviceConf.get(model)
    if not device_conf:
        self.log.logging("WidgetCreation", "Log", f"over_write_type_from_deviceconf - NwkId: {NwkId} Model: {model} not found in DeviceConf", NwkId)
        return

    for ep, ep_conf in ep_data.items():
        conf_ep = device_conf.get("Ep", {}).get(ep)
        if not conf_ep:
            self.log.logging("WidgetCreation", "Log", f"over_write_type_from_deviceconf - NwkId: {NwkId} Ep: {ep} not found in DeviceConf", NwkId)
            continue

        new_type = conf_ep.get("Type")
        if not new_type:
            self.log.logging("WidgetCreation", "Log", f"over_write_type_from_deviceconf - NwkId: {NwkId} Ep: {ep} 'Type' not found in DeviceConf", NwkId)
            continue

        current_type = ep_conf.get("Type", "")
        if current_type == new_type:
            self.log.logging("WidgetCreation", "Debug",
                             f"over_write_type_from_deviceconf - NwkId: {NwkId} Ep: {ep} Type unchanged: {current_type}", NwkId)
            continue

        self.log.logging("WidgetCreation", "Debug",
                         f"over_write_type_from_deviceconf - Updating Ep: {ep} with new Type: {new_type}", NwkId)

        ep_conf["Type"] = new_type



def _type_without_endpoint_type(self, NWKID, Ep):
    """Where the widget Type of an endpoint comes from, when its record holds none.

    Returns ``(ep_type, global_type)``. ``ep_type`` is the Type of this endpoint, or None when
    it is not known here. Then ``global_type`` is the Type of the whole device, or "" to let
    GetType() find the one of the endpoint.

    The device-level "Type" of the record cannot tell: CreateDomoDevice writes there the Types
    of all the widgets it created (update_device_type). It is the configured one until the first
    creation only. Taken as such afterwards, an endpoint without widget, the Green Power one
    (f2) for instance, gets a second set of all the widgets of the device.
    """
    device = self.ListOfDevices.get(NWKID, {})
    recorded_type = device.get("Type", "")
    if recorded_type in [{}, ""]:
        return None, ""

    model = device.get("Model")
    device_conf = self.DeviceConf.get(model) if isinstance(model, str) else None
    if device_conf is None:
        return None, ""

    if device_conf.get("Type"):
        return None, device_conf["Type"]

    # Some configuration files give {} as the Type of an endpoint without widget
    return device_conf.get("Ep", {}).get(Ep, {}).get("Type") or "", ""


def extract_key_infos(self, NWKID, Ep, GlobalEP, GlobalType):
    """
    Extracts and returns the key device type information for a given network ID (NWKID) and endpoint (Ep).

    This function determines the device type by checking:
    1. The device's endpoint data in `ListOfDevices[NWKID]["Ep"][Ep]`.
    2. The configuration file of the model, its device-level type first.
    3. If neither gives one, it calls `GetType()` to determine the type.

    The extracted types are added to `GlobalType` if they are not already present.

    Args:
        NWKID (str): The network identifier of the device.
        Ep (str): The endpoint identifier.
        GlobalEP (bool): A flag indicating if a global endpoint type is being used.
        GlobalType (list): A list of known global types, which may be updated.

    Returns:
        tuple[list, bool, list]:
            - A list of extracted device types (`_Type`).
            - The updated `GlobalEP` flag.
            - The updated `GlobalType` list.
    """

    self.log.logging("WidgetCreation", "Debug",
                     f"extract_key_infos - entering {Ep} {GlobalEP} {GlobalType}", NWKID)

    _Type = []

    # Extract Type from ListOfDevices safely
    ep_data = self.ListOfDevices.get(NWKID, {}).get("Ep", {}).get(Ep, {})
    dev_type = ep_data.get("Type", "")

    if dev_type:
        _Type = dev_type.split("/")
        self.log.logging("WidgetCreation", "Debug",
                         f"extract_key_infos - Type via ListOfDevice: {_Type} Ep: {Ep}", NWKID)
    else:
        # Check global Type if endpoint Type is missing
        ep_type, global_dev_type = _type_without_endpoint_type(self, NWKID, Ep)
        if ep_type is not None:
            _Type = ep_type.split("/")
            self.log.logging("WidgetCreation", "Debug",
                             f"extract_key_infos - Type via the configuration: {_Type} Ep: {Ep}", NWKID)
        elif global_dev_type in [{}, ""]:
            _Type = GetType(self, NWKID, Ep).split("/")
            self.log.logging("WidgetCreation", "Debug",
                             f"extract_key_infos - Type via GetType: {_Type} Ep: {Ep}", NWKID)
        else:
            GlobalEP = True
            _Type = global_dev_type.split("/")
            self.log.logging("WidgetCreation", "Debug",
                             f"extract_key_infos - Type from global device: {_Type}", NWKID)

    # Check if Type is known
    if not _Type or _Type == [""]:
        return None, GlobalEP, GlobalType

    # Add new types to GlobalType if not already present
    for iterType in _Type:
        if iterType and iterType != '{}' and iterType not in GlobalType:
            self.log.logging("WidgetCreation", "Debug",
                             f"adding Type: {iterType} to Global Type: {GlobalType}", NWKID)
            GlobalType.append(iterType)

    self.log.logging("WidgetCreation", "Debug",
                     f"extract_key_infos - returning {_Type} {GlobalEP} {GlobalType}", NWKID)

    return _Type, GlobalEP, GlobalType


def CreateDomoDevice(self, Devices, NWKID):
    """
    CreateDomoDevice

    Create Domoticz Widget accordingly to the Type.

    """

    # Sanity check before starting the processing
    if NWKID == "" or NWKID not in self.ListOfDevices:
        self.log.logging("WidgetCreation", "Error", "CreateDomoDevice - Cannot create a Device without an IEEE or not in ListOfDevice .", NWKID)
        return

    DeviceID_IEEE = self.ListOfDevices[NWKID].get("IEEE", "")
    model_name = self.ListOfDevices[NWKID].get("Model", "")

    self.log.logging("WidgetCreation", "Debug", f"CreateDomoDevice - Starting creation of Domoticz Device for NWKID: {NWKID} IEEE: {DeviceID_IEEE} Model: {model_name}", NWKID)

    # Snapshot any pre-existing Domoticz widgets for this device. When re-pairing a device
    # whose widgets are still present in Domoticz, a matching widget is reused (linked) by
    # createDomoticzWidget() instead of creating a duplicate. Empty for a brand new device,
    # so the behaviour is unchanged in the nominal case.
    self.widget_reuse_pool = build_widget_reuse_pool(self, Devices, DeviceID_IEEE)
    if self.widget_reuse_pool:
        self.log.logging("WidgetCreation", "Debug",
                         "CreateDomoDevice - %s existing Domoticz widget(s) found for %s; matching ones will be reused instead of duplicated" % (
                             len(self.widget_reuse_pool), DeviceID_IEEE), NWKID)

    # When Type is at Global level, then we create all Type against the 1st EP
    # If Type needs to be associated to EP, then it must be at EP level and nothing at Global level
    GlobalEP = False
    GlobalType = []

    self.log.logging( "WidgetCreation", "Debug", "CreateDomoDevice - Ep to be processed : %s " % self.ListOfDevices[NWKID]["Ep"].keys(), NWKID )
    for Ep in self.ListOfDevices[NWKID]["Ep"]:

        # Use "type" at level EndPoint if existe
        self.log.logging("WidgetCreation", "Debug", "CreateDomoDevice - Process EP : %s GlobalEP: %s GlobalType: %s" %( 
            Ep, GlobalEP, str(GlobalType)), NWKID)

        if GlobalEP:
            # We have created already the Devices (as GlobalEP is set)
            break

        Type, GlobalEP, GlobalType = extract_key_infos( self, NWKID, Ep, GlobalEP, GlobalType)
        self.log.logging("WidgetCreation", "Debug", "CreateDomoDevice - Type: >%s< GlobalEp: >%s< GlobalType: >%s<" %( 
            Type, GlobalEP, str(GlobalType)), NWKID)

        if Type is None or Type in ( "", {} ):
            continue

        # In case Type is issued from GetType functions, this is based on Clusters,
        # In such case and the device is a Bulb or a Dimmer Switch we will get a combinaison of Switch/LvlControl and ColorControlxxx
        # We want to avoid creating of 3 widgets while 1 is enought.
        # if self.ListOfDevices[NWKID][ "Model"] not in self.DeviceConf:
        allow_switch_lvlcontrol = get_deviceconf_parameter_value(self, model_name, "AllowSwitchLvlControl", return_default=False)
        self.log.logging("WidgetCreation", "Debug", "---> Check if we need to reduce Type: %s, AllowSwitchLvlControl: %s" % (Type, allow_switch_lvlcontrol), NWKID)

        if not allow_switch_lvlcontrol:
            Type = cleanup_widget_Type(Type)

        self.log.logging("WidgetCreation", "Debug", "CreateDomoDevice - Creating devices based on Type: %s" % Type, NWKID)

        # Prior to start the Creation of the Widget, let's check that we have enought Unit available in Domoticz,
        # to allocate all the required widgets for this device/ep
        nb_occupied_units = get_unit_counts(self, Devices, DeviceID_IEEE)["allocated"]
        self.log.logging("WidgetCreation", "Debug", f"CreateDomoDevice - Device {DeviceID_IEEE} has already {nb_occupied_units} units occupied in Domoticz", NWKID)

        # Widgets that can be served from the reuse pool map onto units that are already
        # allocated (already counted in nb_occupied_units), so they consume no new unit.
        # Only the widgets that cannot be reused require a new free unit.
        reusable_units = len(getattr(self, "widget_reuse_pool", {}) or {})
        new_units_needed = max(0, len(Type) - reusable_units)

        if ( nb_occupied_units + new_units_needed) >= 254:  # Domoticz has a limit of 254 devices per hardware
            self.log.logging(
                "WidgetCreation", "Error",
                f"Domoticz Widget Creation Failed - No available unit for device {DeviceID_IEEE}. ",
                NWKID,
                widget_creation_context(self, Devices, NWKID, Reason="254-unit limit reached for this device",
                                        Ep=Ep, RequestedTypes=Type,
                                        OccupiedUnits=nb_occupied_units, NewUnitsNeeded=new_units_needed))
            self.widget_reuse_pool = {}
            return

        if "ClusterType" not in self.ListOfDevices[NWKID]["Ep"][Ep]:
            self.ListOfDevices[NWKID]["Ep"][Ep]["ClusterType"] = {}

        # Create Combo Temp+Hum and/or Temp+Hum+Baro
        if ( "Hum" in Type or "Humi" in Type) and "Temp" in Type and "Baro" in Type:
            # Detecteur temp + Hum + Baro
            create_native_widget( self, Devices, NWKID, DeviceID_IEEE, Ep, "Temp+Hum+Baro")

        if ( "Hum" in Type or "Humi" in Type) and "Temp" in Type:
            # Temp + Hum
            create_native_widget( self, Devices, NWKID, DeviceID_IEEE, Ep, "Temp+Hum")

        for t in Type:
            self.log.logging( "WidgetCreation", "Debug", "CreateDomoDevice - DevId: %s DevEp: %s Type: %s" % (DeviceID_IEEE, Ep, t), NWKID )

            t = update_widget_type_if_possible( self, NWKID, t)

            if t in ("Aqara", "XCube"):
                # We expect Only 1 Type, so after the creation of the 2 Widgets break
                create_xcube_widgets(self, Devices, NWKID, DeviceID_IEEE, Ep, t)
                break

            native_result = create_native_widget( self, Devices, NWKID, DeviceID_IEEE, Ep, t)
            if native_result:
                continue

            selector_result = create_switch_selector_widget( self, Devices, NWKID, DeviceID_IEEE, Ep, t)
            if selector_result:
                continue

            if native_result is False and selector_result is False:
                # Neither helper recognized this Type at all (as opposed to recognizing it and
                # failing to create the widget, which is already logged as an Error above).
                self.log.logging(
                    "WidgetCreation", "Error",
                    "CreateDomoDevice - Unrecognized widget Type '%s' for %s Ep: %s; no widget created. "
                    "Check device configuration Type spelling against known widget types." % (t, DeviceID_IEEE, Ep),
                    NWKID,
                    widget_creation_context(self, Devices, NWKID, Reason="unrecognized widget Type",
                                            Ep=Ep, WidgetType=t, RequestedTypes=Type))


    # for Ep
    update_device_type( self, NWKID, GlobalType )

    # Reuse pool is scoped to this creation pass only
    self.widget_reuse_pool = {}


def _widget_creation_retries(self):
    """Per-device retry counters for recoverable widget-creation failures.

    Deliberately kept on the plugin instance and not in the ListOfDevices entry:
    the budget is session-scoped, so restarting the plugin grants a fresh one. That
    is the behaviour we want, because restarting is one of the two things a user
    does after fixing the Domoticz side (the other being the WebUI 'recreate
    widgets' button). Storing it in the device entry would also persist it into the
    device database, which is not something a transient counter belongs in.

    Created lazily, like ``widget_reuse_pool``, so plugin startup is untouched.
    """
    retries = getattr(self, "widget_creation_retries", None)
    if retries is None:
        retries = self.widget_creation_retries = {}
    return retries


def reset_widget_creation_retries(self, NwkId=None):
    """Grant a fresh retry budget, for one device or for all of them.

    Called when something has plausibly changed the outcome - a user asking for a
    recreation through the WebUI, or a successful creation.
    """
    retries = _widget_creation_retries(self)
    if NwkId is None:
        retries.clear()
    else:
        retries.pop(NwkId, None)


def request_widget_creation(self, NwkId, reason, remove_existing_widgets=False):
    """Ask for a device's widgets to be (re)created, from any thread.

    Domoticz's Python plugin API must only be used from the thread Domoticz calls
    the plugin on. The WebUI REST endpoints run in their own per-client thread
    (Classes/WebServer/com.py: handle_client), so they cannot create or delete
    widgets themselves - they record the request here and
    process_widget_creation_requests() carries it out from the heartbeat.

    ``self`` is the WebServer for a REST endpoint and the plugin for the heartbeat.
    Both hold the same ``widget_creation_requests`` dict: plugin.py creates it and
    start_web_server() hands it over. It is not created here on demand, as that
    gives the WebServer a queue of its own, which the heartbeat never reads.

    ``remove_existing_widgets`` additionally drops the device's current widgets
    first, which is what changing a device's model requires.

    Returns the number of heartbeats before the request is expected to be served,
    so a caller can tell the user when to look.
    """
    queued = self.widget_creation_requests

    pending = queued.get(NwkId)
    if pending:
        # Already queued: keep the strongest form of the request rather than
        # letting a later, weaker one drop the widget removal.
        pending["remove_existing_widgets"] = (
            pending["remove_existing_widgets"] or remove_existing_widgets)
        pending["reason"] = reason
    else:
        queued[NwkId] = {
            "reason": reason,
            "remove_existing_widgets": remove_existing_widgets,
        }

    self.log.logging(
        "WidgetCreation", "Debug",
        "request_widget_creation - %s queued (%s), remove_existing_widgets: %s" % (
            NwkId, reason, remove_existing_widgets), NwkId)
    return 1


def process_widget_creation_requests(self, Devices):
    """Carry out the widget (re)creations queued by request_widget_creation().

    Must only be called from the thread Domoticz calls the plugin on - that is the
    whole point of the queue - so the heartbeat is its only caller.
    """
    queued = getattr(self, "widget_creation_requests", None)
    if not queued:
        return

    while True:
        try:
            NwkId, request = queued.popitem()
        except KeyError:
            # Emptied; a request queued meanwhile is served on the next heartbeat.
            return

        if NwkId not in self.ListOfDevices:
            self.log.logging(
                "WidgetCreation", "Warning",
                "process_widget_creation_requests - %s is gone, dropping the request (%s)" % (
                    NwkId, request.get("reason")), NwkId)
            continue

        self.log.logging(
            "WidgetCreation", "Status",
            "Creating widgets for %s as requested (%s)" % (NwkId, request.get("reason")), NwkId)

        # A user asking for this is a new chance for a device the retry budget has
        # already given up on, so hand it a fresh one.
        reset_widget_creation_retries(self, NwkId)

        if request.get("remove_existing_widgets"):
            remove_all_widgets(self, Devices, NwkId)

        over_write_type_from_deviceconf(self, Devices, NwkId)
        self.ListOfDevices[NwkId]["Status"] = "CreateDB"
        CreateDomoDevice(self, Devices, NwkId)


def retry_failed_widget_creation(self, Devices, NwkId):
    """Re-attempt a previously-failed (recoverable) widget creation.

    A device left in ``failDB_NoUnit`` / ``failDB_NoHardware`` could not get its
    widgets created because Domoticz refused new hardware or no free unit was
    available. Both are recoverable, so the device is kept (its Ep/Cluster/
    ClusterType are preserved) and creation is retried here. On success
    CreateDomoDevice sets Status back to ``inDB``.

    Widget-creation ownership stays in this module; the heartbeat only schedules
    the call (see Modules/heartbeat.py), so the retry budget is enforced here.

    At most WIDGET_CREATION_MAX_RETRIES attempts are made, 5 minutes apart. Beyond
    that the cause is not something the plugin can clear by trying again: Domoticz
    refuses the creation for a reason it logs on its own side and never returns to
    us, so an unbounded retry only reprints the same error every 5 minutes for the
    lifetime of the session. The device is still kept - its Ep/Cluster/ClusterType
    stay intact - and a restart or a WebUI 'recreate widgets' grants a new budget.

    Note the device identification goes in the *message*, not in a context= dict:
    LoggingManagement only keeps context for logType "Error"
    (process_logging_event), so a context passed on a "Status" log is discarded.
    """
    device = self.ListOfDevices[NwkId]
    status = device.get("Status")
    identification = "%s (%s, Model: %s, IEEE: %s)" % (
        NwkId, device.get("ZDeviceName") or "unnamed",
        device.get("Model") or "unknown", device.get("IEEE") or "unknown")

    retries = _widget_creation_retries(self)
    attempt = retries.get(NwkId, 0) + 1

    if attempt > WIDGET_CREATION_MAX_RETRIES:
        # Report giving up exactly once. The heartbeat keeps scheduling this call
        # for as long as the device stays in a failDB_* state, so the counter is
        # left one past the budget to mark the message as already issued.
        if attempt == WIDGET_CREATION_MAX_RETRIES + 1:
            retries[NwkId] = attempt
            self.log.logging(
                "WidgetCreation", "Error",
                "Widget creation still failing (%s) for %s after %s attempts - giving up for this "
                "session. The device is kept, so nothing is lost. Look in the Domoticz log for the "
                "reason Domoticz refused the creation, check the Domoticz 'Accept New Hardware' "
                "setting and that free device units are available, then either restart the plugin "
                "or use 'recreate widgets' in the WebUI to try again." % (
                    status, identification, WIDGET_CREATION_MAX_RETRIES),
                NwkId,
                widget_creation_context(self, Devices, NwkId,
                                        Reason="retry budget exhausted",
                                        Attempts=WIDGET_CREATION_MAX_RETRIES))
        return

    retries[NwkId] = attempt
    self.log.logging(
        "WidgetCreation", "Status",
        "Widget creation previously failed (%s) for %s - retrying (attempt %s of %s). Check the "
        "Domoticz log for the reason Domoticz refused, the Domoticz 'Accept New Hardware' setting, "
        "and that free device units are available." % (
            status, identification, attempt, WIDGET_CREATION_MAX_RETRIES),
        NwkId)

    CreateDomoDevice(self, Devices, NwkId)

    if self.ListOfDevices[NwkId].get("Status") == "inDB":
        # Recovered: drop the counter so a later failure starts from a full budget.
        reset_widget_creation_retries(self, NwkId)


def update_device_type( self, NWKID, GlobalType ):
    self.log.logging("WidgetCreation", "Debug", "GlobalType: %s" % (str(GlobalType)), NWKID)
    if len(GlobalType) != 0:
        self.ListOfDevices[NWKID]["Type"] = ""
        for iterType in GlobalType:
            if self.ListOfDevices[NWKID]["Type"] == "":
                self.ListOfDevices[NWKID]["Type"] = iterType
            else:
                self.ListOfDevices[NWKID]["Type"] = self.ListOfDevices[NWKID]["Type"] + "/" + iterType
        self.log.logging( "WidgetCreation", "Debug", "CreatDomoDevice - Set Type to : %s" % self.ListOfDevices[NWKID]["Type"], NWKID )


def update_widget_type_if_possible( self, Nwkid, widget_type):
    if ( widget_type == "WindowCovering" and self.ListOfDevices[Nwkid]["ProfileID"] == "0104" ):
        if self.ListOfDevices[Nwkid]["ZDeviceID"] == "0202": 
            # Blind Percentage Inverted
            return "WindowCovering"
            
        elif self.ListOfDevices[Nwkid]["ZDeviceID"] == "0200":
            return "VenetianInverted"

    if ( widget_type == "LvlControl" and self.ListOfDevices[Nwkid]["Model"] in ("", {}) and self.ListOfDevices[Nwkid]["ProfileID"] == "0104" ):
        if self.ListOfDevices[Nwkid]["ZDeviceID"] == "0202":
            # Windows Covering / Profalux -> Inverted
            return "BlindInverted"

        elif self.ListOfDevices[Nwkid]["ZDeviceID"] == "0200":
            # Shade
            return "Venetian"

    if widget_type in ( "ColorControl", ):
        return colorcontrol_if_undefinded( self, Nwkid )
        
    return widget_type    
    

def create_xcube_widgets(self, Devices, NWKID, DeviceID_IEEE, Ep, t):

    # Xiaomi Magic Cube, this one required 2 continuous widget.

    # Do not use the generic createDomoticzWidget , because this one required 2 continuous widget.
    # usage later on is based on that assumption
    #
    # Xiaomi Magic Cube
    self.log.logging( "WidgetCreation", "Debug", f"create_xcube_widgets - Xiaomi Magic Cube {NWKID} {DeviceID_IEEE} {Ep} {t}", NWKID)
    
    self.ListOfDevices[NWKID]["Status"] = "inDB"

    # Create the XCube Widget
    Options = createSwitchSelector(self, 10, DeviceType=t, OffHidden=True, SelectorStyle=1)
    unit = retreive_free_unit_for_widget(self, Devices, DeviceID_IEEE, nbunit_=2, nwkid=NWKID)  # Look for 2 consecutive slots
    
    idx = domo_create_api(self, Devices, DeviceID_IEEE, unit, deviceName(self, NWKID, t, DeviceID_IEEE, Ep), Type_=244, Subtype_=62, Switchtype_=18, widgetOptions=Options, nwkid=NWKID)
    
    if idx == -1:
        self.ListOfDevices[NWKID]["Status"] = "failDB_NoHardware"
        self.log.logging(
            "WidgetCreation", "Error",
            f"Domoticz widget creation failed for {NWKID}/{Ep} {t} (unit {unit}). Check that "
            "Domoticz can Accept New Hardware, and see the Domoticz log for the reason it refused.",
            NWKID,
            widget_creation_context(self, Devices, NWKID, Reason="Domoticz refused the creation",
                                    Ep=Ep, WidgetType=t, Unit=unit))
        return None
    else:
        self.log.logging( "WidgetCreation", "Debug", f"create_xcube_widgets - widgetID {idx} for '{t}'", NWKID)
        _update_cluster_type(self, NWKID, Ep, idx, t)

    # Create the Status (Text) Widget to report Rotation angle
    unit += 1
    idx = domo_create_api(self, Devices, DeviceID_IEEE, unit, deviceName(self, NWKID, "Text", DeviceID_IEEE, Ep), Type_=243, Subtype_=19, Switchtype_=0, nwkid=NWKID)
    
    if idx == -1:
        self.log.logging(
            "WidgetCreation", "Error",
            f"Domoticz widget creation failed for {NWKID}/{Ep} Text (unit {unit}). Check that "
            "Domoticz can Accept New Hardware, and see the Domoticz log for the reason it refused.",
            NWKID,
            widget_creation_context(self, Devices, NWKID, Reason="Domoticz refused the creation",
                                    Ep=Ep, WidgetType="Text", Unit=unit))
        return None
    else:
        self.log.logging( "WidgetCreation", "Debug", f"create_xcube_widgets - widgetID {idx} for 'Text'", NWKID)
        _update_cluster_type(self, NWKID, Ep, idx, "Text")

    return unit


def number_switch_selectors( widget_type ):
    if widget_type not in SWITCH_SELECTORS:
        return 0
    if "LevelNames" not in SWITCH_SELECTORS[ widget_type ]:
        return 0
    levels = SWITCH_SELECTORS[ widget_type ]["LevelNames"]
    return len( levels.split("|") )


def off_hidden( widget_type ):
    if widget_type not in SWITCH_SELECTORS:
        return False
    if "OffHidden" not in SWITCH_SELECTORS[ widget_type ]:
        return False
    return SWITCH_SELECTORS[ widget_type ]["OffHidden"]


def selector_style( widget_type ):
    if widget_type not in SWITCH_SELECTORS:
        return 0
    if "SelectorStyle" not in SWITCH_SELECTORS[ widget_type ]:
        return 0
    return SWITCH_SELECTORS[ widget_type ]["SelectorStyle"]
    

def create_switch_selector_widget( self, Devices, NWKID, DeviceID_IEEE, Ep, t):

    if t not in SWITCH_SELECTORS:
        return False

    _OffHidden=off_hidden( t )
    _SelectorStyle=selector_style( t )
    _num_level = number_switch_selectors( t )
    Options = createSwitchSelector(self, _num_level, DeviceType=t, OffHidden=_OffHidden, SelectorStyle=_SelectorStyle)
    unit = createDomoticzWidget(self, Devices, NWKID, DeviceID_IEEE, Ep, t, widgetOptions=Options)
    if unit is None:
        # Status (failDB_NoUnit / failDB_NoHardware) already set by createDomoticzWidget,
        # which also logged the identified Error. Logging a second Error here only
        # duplicated it in the error history (3 entries per failed widget), so keep the
        # selector-specific detail at Debug level.
        self.log.logging("WidgetCreation", "Debug", "create_switch_selector_widget - failed for %s/%s %s Levels: %s Off: %s Style: %s Options: %s" % (
            DeviceID_IEEE, Ep, t, _num_level, _OffHidden, _SelectorStyle, Options), NWKID)
        return None

    self.log.logging("WidgetCreation", "Debug", "create_switch_selector_widget - t: %s Levels: %s Off: %s Style: %s " % (
        t, _num_level, _OffHidden, _SelectorStyle), NWKID)
    return unit


def colorcontrol_if_undefinded( self, Nwkid ):
    self.log.logging("WidgetCreation", "Debug", "colorcontrol_if_undefinded %s" % (Nwkid), Nwkid)
    # variateur de couleur/luminosite/on-off
    # Generic ColorControl, let's try to find a better one.
    Subtype_ = None
    if "Epv2" in self.ListOfDevices[Nwkid]:
        Subtype_ = subtypeRGB_FromProfile_Device_IDs_onEp2(self.ListOfDevices[Nwkid]["Epv2"])

    if Subtype_ is None:
        if "ColorInfos" in self.ListOfDevices[Nwkid]:
            Subtype_ = subtypeRGB_FromProfile_Device_IDs(
                self.ListOfDevices[Nwkid]["Ep"],
                self.ListOfDevices[Nwkid]["Model"],
                self.ListOfDevices[Nwkid]["ProfileID"],
                self.ListOfDevices[Nwkid]["ZDeviceID"],
                self.ListOfDevices[Nwkid]["ColorInfos"],
            )
        else:
            Subtype_ = subtypeRGB_FromProfile_Device_IDs(
                self.ListOfDevices[Nwkid]["Ep"],
                self.ListOfDevices[Nwkid]["Model"],
                self.ListOfDevices[Nwkid]["ProfileID"],
                self.ListOfDevices[Nwkid]["ZDeviceID"],
                None,
            )

    if Subtype_ == 0x02:
        return "ColorControlRGB"
    if Subtype_ == 0x04:
        return "ColorControlRGBWW"
    if Subtype_ == 0x08:
        return "ColorControlWW"
    
    return "ColorControlFull"


def create_native_widget( self, Devices, NwkId, DeviceID_IEEE, Ep, widget_name):
    self.log.logging( "WidgetCreation", "Debug", "create_native_widget - %s NwkId: %s Ieee: %s Widget %s  Dz2023.1: %s" %(
        widget_name, NwkId, DeviceID_IEEE, widget_name, is_domoticz_new_blind(self)), NwkId)

    if widget_name in SIMPLE_WIDGET:
        widget_record = SIMPLE_WIDGET[ widget_name ]
        if "widgetType" in widget_record:
            self.log.logging( "WidgetCreation", "Debug", "create_native_widget - Type: %s Widget %s for %s" %(
                widget_name, widget_record[ "widgetType" ], NwkId), NwkId)
            unit = createDomoticzWidget(self, Devices, NwkId, DeviceID_IEEE, Ep, widget_name, widget_record[ "widgetType" ])
            if unit is None:
                # Status (failDB_NoUnit / failDB_NoHardware) already set by createDomoticzWidget; don't clobber it.
                self.log.logging("WidgetCreation", "Error", f"Domoticz widget creation failed. {DeviceID_IEEE} {Ep} {widget_record[ 'widgetType' ]} {unit}", NwkId)
                return None
            set_default_value( self, Devices, DeviceID_IEEE, unit, widget_record)
            return unit

    elif is_domoticz_new_blind(self) and widget_name in BLIND_DOMOTICZ_2023:
        widget_record = BLIND_DOMOTICZ_2023[ widget_name ]
        if "widgetType" in widget_record:
            self.log.logging( "WidgetCreation", "Debug", "create_native_widget - BLIND_DOMOTICZ_2023 Type: %s Widget %s for %s" %(
                widget_name, widget_record[ "widgetType" ], NwkId), NwkId)
            unit = createDomoticzWidget(self, Devices, NwkId, DeviceID_IEEE, Ep, widget_name, widget_record[ "widgetType" ])
            if unit is None:
                # Status (failDB_NoUnit / failDB_NoHardware) already set by createDomoticzWidget; don't clobber it.
                self.log.logging("WidgetCreation", "Error", f"Domoticz widget creation failed. {DeviceID_IEEE} {Ep} {widget_record[ 'widgetType' ]} {unit}", NwkId)
                return None
            set_default_value( self, Devices,DeviceID_IEEE, unit, widget_record)
            return True
        
    elif widget_name in BLIND_DOMOTICZ_2022:
        widget_record = BLIND_DOMOTICZ_2022[ widget_name ]
        if "widgetType" in widget_record:
            self.log.logging( "WidgetCreation", "Debug", "create_native_widget - BLIND_DOMOTICZ_2022 Type: %s Widget %s for %s" %(
                widget_name, widget_record[ "widgetType" ], NwkId), NwkId)
            unit = createDomoticzWidget(self, Devices, NwkId, DeviceID_IEEE, Ep, widget_name, widget_record[ "widgetType" ])
            if unit is None:
                # Status (failDB_NoUnit / failDB_NoHardware) already set by createDomoticzWidget; don't clobber it.
                self.log.logging("WidgetCreation", "Error", f"Domoticz widget creation failed. {DeviceID_IEEE} {Ep} {widget_record[ 'widgetType' ]} {unit}", NwkId)
                return None

            set_default_value( self, Devices, DeviceID_IEEE, unit, widget_record)
            return True
 
    else:
        return False
    
    Type = widget_record[ "Type" ] if "Type" in widget_record else None
    Subtype = widget_record[ "Subtype" ] if "Subtype" in widget_record else None
    Switchtype = widget_record[ "Switchtype" ] if "Switchtype" in widget_record else None
    Image = widget_record[ "Image" ] if "Image" in widget_record else None
    ForceClusterType = widget_record[ "ForceClusterType" ] if "ForceClusterType" in widget_record else None

    unit = createDomoticzWidget( 
        self, Devices, NwkId, DeviceID_IEEE, Ep, widget_name, 
        Type_=Type, 
        Subtype_=Subtype, 
        Switchtype_=Switchtype, 
        widgetOptions=None, 
        Image=Image, 
        ForceClusterType=ForceClusterType
    )
    if unit is None:
        # Status (failDB_NoUnit / failDB_NoHardware) already set by createDomoticzWidget; don't clobber it.
        self.log.logging("WidgetCreation", "Error", f"Domoticz widget creation failed. {DeviceID_IEEE} {Ep} {Type} {Subtype} {Switchtype} {unit}", NwkId)
        return None

    set_default_value( self, Devices, DeviceID_IEEE, unit, widget_record)
    return True


def set_default_value( self, Devices, device_id_ieee, device_unit, widget_record):
    # Check if we need to initialize the Widget immediatly
    if device_unit and "sValue" in widget_record and "nValue" in widget_record:
        sValue = widget_record["sValue"] 
        nValue = widget_record["nValue"] 
        update_domoticz_widget(self, Devices, device_id_ieee, device_unit, nValue, sValue, 0, 0, ForceUpdate_=True)


def _update_cluster_type(
    self, nwkid: str, ep: str, widget_idx: int | str, widget_type: str
) -> None:
    """Record the Domoticz widget type associated with an endpoint's cluster.

    Updates ``ListOfDevices[nwkid]["Ep"][ep]["ClusterType"][str(widget_idx)]``
    defensively: if the device or the endpoint is missing, the call is skipped
    and logged rather than raising a ``KeyError``. The ``ClusterType``
    sub-dictionary is created on the fly when absent.

    Args:
        nwkid (str): Zigbee network address of the device (key in ``ListOfDevices``).
        ep (str): Endpoint identifier (e.g. ``"01"``).
        widget_idx (int | str): Domoticz widget index. Cast to a string to be
            used as a key, matching the ``ClusterType`` format.
        widget_type (str): Widget type to associate (e.g. ``"Temp"``, ``"Switch"``).

    Returns:
        None: The update is performed in place on ``self.ListOfDevices``.

    Note:
        An unknown ``nwkid`` or ``ep`` is treated as an anomaly (logged at
        ``Error`` level) because it usually signals an unprovisioned device or
        an out-of-sequence call rather than a nominal case.
    """
    device = self.ListOfDevices.get(nwkid)
    if device is None:
        self.log.logging(
            "Widget", "Error",
            f"_update_cluster_type - unknown nwkid {nwkid}, skipping", nwkid
        )
        return

    endpoints = device.get("Ep")
    if endpoints is None or ep not in endpoints:
        self.log.logging(
            "Widget", "Error",
            f"_update_cluster_type - nwkid {nwkid} has no endpoint {ep}, skipping", nwkid
        )
        return

    cluster_type = endpoints[ep].setdefault("ClusterType", {})
    cluster_type[str(widget_idx)] = widget_type


SIMPLE_WIDGET = {
    "AirPurifierAlarm": {
        "Type": 243,
        "Subtype": 22,
        "Switchtype": 0
    },
    "AirQuality": {
        "widgetType": "Air Quality"
    },
    "Alarm": {
        "Type": 243,
        "Subtype": 22,
        "Switchtype": 0
    },
    # Période tarifaire Linky
    "LinkyCurrentTarif": {
        "Type": 243,
        "Subtype": 22,
        "Switchtype": 0,
        "sValue": "undefined",
        "nValue": 0
    },
    "LinkyNextDayColor": {
        "Type": 243,
        "Subtype": 22,
        "Switchtype": 0,
        "sValue": "undefined",
        "nValue": 0
    },
    "LinkyCurrentDayColor": {
        "Type": 243,
        "Subtype": 22,
        "Switchtype": 0,
        "sValue": "undefined",
        "nValue": 0
    },
    "Alarm_ZL": {
        "Type": 243,
        "Subtype": 22,
        "Switchtype": 0
    },
    "Alarm_ZL2": {
        "Type": 243,
        "Subtype": 22,
        "Switchtype": 0
    },
    "Alarm_ZL3": {
        "Type": 243,
        "Subtype": 22,
        "Switchtype": 0
    },
    "Ampere": {
        "Type": 243,
        "Subtype": 23
    },
    "Ampere3": {
        "Type": 89,
        "Subtype": 1
    },
    "Analog": {
        "Type": 243,
        "Subtype": 31,
        "Switchtype": 0,
        "Options": "1;tbd"
    },
    "Baro": {
        "widgetType": "Barometer"
    },
    "Button": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 9
    },
    "CH2O": {
        "widgetType": "Custom",
        "Options": "1;ppm"
    },
    "CarbonDioxyde": {
        "Type": 243,
        "Subtype": 31,
        "Switchtype": 0,
        "Options": "1;ppm"
    },
    "CarbonMonoxyde": {
        "Type": 243,
        "Subtype": 31,
        "Switchtype": 0,
        "Options": "1;ppm"
    },
    "ColorControlRGB": {
        "Type": 241,
        "Subtype": 2,
        "Switchtype": 7
    },   # RGB
    "ColorControlRGBW": {
        "Type": 241,
        "Subtype": 1,
        "Switchtype": 7
    },   # RGBW
    "ColorControlWW": {
        "Type": 241,
        "Subtype": 8,
        "Switchtype": 7
    },   # Cold white + Warm white
    "ColorControlRGBWW": {
        "Type": 241,
        "Subtype": 4,
        "Switchtype": 7
    },   # RGB + cold white + warm white, either RGB or white can be lit
    "ColorControlRGBWZ": {
        "Type": 241,
        "Subtype": 6,
        "Switchtype": 7
    },   # Like RGBW, but allows combining RGB and white
    "ColorControlFull": {
        "Type": 241,
        "Subtype": 7,
        "Switchtype": 7
    },   # Like RGBWW, but allows combining RGB and white
    "ConsoMeter": {
        "Type": 113,
        "Subtype": 0,
        "Switchtype": 0,
        "sValue": "0",
        "nValue": 0
    },
    "Counter": {
        "Type": 113,
        "Subtype": 0,
        "Switchtype": 0,
        "sValue": "0",
        "nValue": 0
    },
    "Distance": {
        "Type": 243,
        "Subtype": 27,
        "Switchtype": 0
    },
    "Door": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 11
    },
    "DoorLock": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 19
    },
    "DoorSensor": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 11
    },
    "FanSpeed": {
        "Type": 243,
        "Subtype": 6,
        "Switchtype": 0
    },
    "Flow": {
        "Type": 243,
        "Subtype": 30,
        "Switchtype": 0,
        "sValue": "0.0",
        "nValue": 0
    },
    "GazMeter": {
        "Type": 251,
        "Subtype": 2,
        "Switchtype": 0,
        "sValue": "0",
        "nValue": 0
    },
    "HeatingStatus": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0,
        "Image": 15
    },
    "HeatingSwitch": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0,
        "Image": 15
    },
    "Humi": {
        "widgetType": "Humidity"
    },
    "IRCodeText": {
        "Type": 243,
        "Subtype": 19,
        "Switchtype": 0,
    },
    "KeypadText": {
        "Type": 243,
        "Subtype": 19,
        "Switchtype": 0,
    },
    "LiquidLevel": {
        "Type": 243,
        "Subtype": 6,
        "Switchtype": 0
    },
    "LiquidDepth": {
        "Type": 243,
        "Subtype": 27,
        "Switchtype": 0
    },

    "LivoloSWL": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },
    "LivoloSWR": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },
    "Lux": {
        "Type": 246,
        "Subtype": 1,
        "Switchtype": 0
    },
    "Lux20MinAverage": {
        "Type": 246,
        "Subtype": 1,
        "Switchtype": 0
    },
    "LvlControl": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 7
    },
    "Meter": {
        "widgetType": "kWh"
    },
    "Motion": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 8
    },
    "Notification": {
        "Type": 243,
        "Subtype": 19,
        "Switchtype": 0
    },
    "Orientation": {
        "Type": 243,
        "Subtype": 19
    },
    "BatteryPercentage": {
        "Type": 243,
        "Subtype": 6,
        "Switchtype": 0
    },
    "P1Meter": {
        "Type": 250,
        "Subtype": 1,
        "Switchtype": 1,
        "sValue": "0;0;0;0;0;0",
        "nValue": 0

    },
    "P1Meter_HPHC": { "Type": 250, "Subtype": 1, "Switchtype": 1,"sValue": "0;0;0;0;0;0", "nValue": 0 },
    "P1Meter_ZL": {
        "Type": 250,
        "Subtype": 1,
        "Switchtype": 1
    },
    "PAC-SWITCH": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },
    "PM25": {
        "widgetType": "Custom",
        "Options": "1;ppm"
    },
    "Plug": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0,
        "Image": 1
    },
    "Power": {
        "widgetType": "Usage"
    },
    "PowerFactor": {
        "Type": 243,
        "Subtype": 6,
        "Switchtype": 0
    },
    "ProdMeter": {
        "Type": 113,
        "Subtype": 0,
        "Switchtype": 4,
        "sValue": "0",
        "nValue": 0
    },
    "ProdPower": {
        "widgetType": "Usage"
    },
    "SOS": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 9,
        "Image": 13
    },
    "ShutterCalibration": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },
    "Smoke": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 5
    },
    "SmokePPM": {
        "widgetType": "Custom",
        "Options": "1;ppm"
    },
    "WaterVolume": { "widgetType": "Custom", "Options": "1;L" },   # a water volume in liters (e.g. a valve's daily irrigation volume)
    "phMeter": { "widgetType": "Custom", "Options": "1;pH" },
    "ec": { "widgetType": "Custom", "Options": "1;µS/cm" },
    "orp": { "widgetType": "Custom", "Options": "1;mV" },
    "freeChlorine": { "widgetType": "Custom", "Options": "1;mg/L" },
    "salinity": { "widgetType": "Custom", "Options": "1;ppm" },
    "tds": { "widgetType": "Custom", "Options": "1;ppm" },
    "Strength": {
        "Type": 243,
        "Subtype": 31
    },
    "Switch": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },
    "LearningIRCode": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },

    "OccupancySensing": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },
    "Vibration": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },
    "Tilt": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },
    "SwitchAlarm": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0,
        "Image": 13
    },
    "SwitchButton": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },
    "SwitchCalibration": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },
    "KeypadLockout": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },
    "SwitchCleaning": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },
    "Tamper": {
        "Type": 243,
        "Subtype": 22,
        "Switchtype": 0
    },
    "TamperSwitch": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0
    },
    "Temp": {
        "widgetType": "Temperature"
    },
    "OutDoorTemperature": {
        "widgetType": "Temperature"
    },

    "Temp+Hum": {
        "widgetType": "Temp+Hum"
    },
    "Temp+Hum+Baro": {
        "widgetType": "Temp+Hum+Baro"
    },
    "TextStatus": {
        # Free-text status (Domoticz Text sensor); fed through MajDomoDevice(..., "TextStatus", text)
        "Type": 243,
        "Subtype": 19,
        "Switchtype": 0,
    },
    "TempSetCurrent": {
        "Type": 242,
        "Subtype": 1
    },
    "ThermoOnOff": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0,
        "Image": 15
    },
    "ThermoSetpoint": {
        "Type": 242,
        "Subtype": 1
    },
    "UnoccupiedHeatingSetpoint": {
        "Type": 242,
        "Subtype": 1
    },
    "OccupiedCollingSetpoint": {
        "Type": 242,
        "Subtype": 1
    },
    "TuyaDoorLock": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 19
    },
    "Valve": {
        "Type": 243,
        "Subtype": 6,
        "Switchtype": 0
    },
    "Voc": {
        "widgetType": "Custom",
        "Options": "1;ppm"
    },
    "Voltage": {
        "widgetType": "Voltage"
    },
    "Water": {
        "Type": 244,
        "Subtype": 73,
        "Switchtype": 0,
        "Image": 11
    },
    "RainIntensity": { "widgetType": "Custom", "Options": "1;mV" },
    "WaterCounter": {
        "Type": 243,
        "Subtype": 28,
        "Switchtype": 2,
        "Image": 22,
        "sValue": "0",
        "nValue": 0
    }
}


BLIND_DOMOTICZ_2022 = {
    # Blind old version before Domoticz 2023.1
    "Blind": { "Type": 244, "Subtype": 73, "Switchtype": 13, "ForceClusterType": "LvlControl", },

    "VenetianInverted": { "Type": 244, "Subtype": 73, "Switchtype": 15 },
    "Venetian": { "Type": 244, "Subtype": 73, "Switchtype": 15 },

    "WindowCovering": { "Type": 244, "Subtype": 73, "Switchtype": 16 },

    "BlindInverted": { "Type": 244, "Subtype": 73, "Switchtype": 16, "ForceClusterType": "LvlControl", },
    "BSO-Volet": { "Type": 244, "Subtype": 73, "Switchtype": 16 },
    "BSO-Orientation": { "Type": 244, "Subtype": 73, "Switchtype": 16 },

    "VanneInverted": { "Type": 244, "Subtype": 73, "Switchtype": 21 },
    "CurtainInverted": { "Type": 244, "Subtype": 73, "Switchtype": 21 },

    "Vanne": { "Type": 244, "Subtype": 73, "Switchtype": 22 },
    "Curtain": { "Type": 244, "Subtype": 73, "Switchtype": 22 },
} 


BLIND_DOMOTICZ_2023 = {
    # Blinds new version after 2023.1
    #                      Type   Subtype  Switchtype  Options
    # Switch               244     73       0            ReversePosition: false ;ReverseState: false   
    # Blinds               244     73       3            ReversePosition: false ;ReverseState: false   
    # Blinds+Stop          244     73       21           ReversePosition: false ;ReverseState: false    
    # Blinds+Percent       244     73       73           ReversePosition: false ;ReverseState: false   
    # Blinds+Venetian EU   244     73       15           ReversePosition: false ;ReverseState: false   
    # Blinds+Venetian US   244     73       14           ReversePosition: false ;ReverseState: false   

    "Blind": { "Type": 244, "Subtype": 73, "Switchtype": 3, "Options": "ReversePosition: false ;ReverseState: false", "ForceClusterType": "LvlControl", },

    "WindowCovering": { "Type": 244, "Subtype": 73, "Switchtype": 3, "Options": "ReversePosition: true; ReverseState: true", },

    "BlindInverted": { "Type": 244, "Subtype": 73, "Switchtype": 3, "Options": "ReversePosition: true  ;ReverseState: true", "ForceClusterType": "LvlControl", },
    "BSO-Volet": { "Type": 244, "Subtype": 73, "Switchtype": 3, "Options": "ReversePosition: false ;ReverseState: false" },

    "Venetian": { "Type": 244, "Subtype": 73, "Switchtype": 15, "Options": "ReversePosition: false ;ReverseState: false" },
    "VenetianInverted": { "Type": 244, "Subtype": 73, "Switchtype": 15, "Options": "ReversePosition: true  ;ReverseState: true" },

    "BSO-Orientation": { "Type": 244, "Subtype": 73, "Switchtype": 15, "Options": "ReversePosition: false ;ReverseState: false" },

    "Blind+Stop": { "Type": 244, "Subtype": 73, "Switchtype": 21, "Options": "ReversePosition: false ;ReverseState: false" },
    "VanneInverted": { "Type": 244, "Subtype": 73, "Switchtype": 21, "Options": "ReversePosition: false ;ReverseState: false" },
    "CurtainInverted": { "Type": 244, "Subtype": 73, "Switchtype": 21, "Options": "ReversePosition: false ;ReverseState: false" },
    "Vanne": { "Type": 244, "Subtype": 73, "Switchtype": 21, "Options": "ReversePosition: true  ;ReverseState: true" },
    "Curtain": { "Type": 244, "Subtype": 73, "Switchtype": 21, "Options": "ReversePosition: true  ;ReverseState: true" },
}

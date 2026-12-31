#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for Classes.WebServer.rest_Ota, the OTA endpoints of the WebUI.

- get_device_informations() feeds the device list of Admin > Firmware
  (GET /ota-firmware-device-list/<ManufCode>).
- rest_ota_firmware_update() is PUT /ota-firmware-update.

Tests marked xfail(strict=True) document a defect found by the OTA review
of 2026-10-25.
"""

import json
import sys
import types
from unittest.mock import MagicMock

import pytest


@pytest.fixture
def rest_ota(monkeypatch):
    """Import Classes.WebServer.rest_Ota fresh; stubs are undone after the test."""
    stubs = {
        "Modules.bindings": dict(webBind=MagicMock(name="webBind"), webUnBind=MagicMock(name="webUnBind")),
        "Modules.domoticzAbstractLayer": dict(
            domoticz_error_api=MagicMock(name="domoticz_error_api"),
            domoticz_log_api=MagicMock(name="domoticz_log_api"),
            domoticz_status_api=MagicMock(name="domoticz_status_api"),
        ),
        "Modules.zigateConsts": dict(ZCL_CLUSTERS_ACT={}),
    }
    for name, attrs in stubs.items():
        if name not in sys.modules:
            monkeypatch.setitem(sys.modules, name, types.ModuleType(name))
        for attr, value in attrs.items():
            if not hasattr(sys.modules[name], attr):
                monkeypatch.setattr(sys.modules[name], attr, value, raising=False)

    monkeypatch.delitem(sys.modules, "Classes.WebServer.rest_Ota", raising=False)
    import Classes.WebServer.rest_Ota as module
    yield module
    sys.modules.pop("Classes.WebServer.rest_Ota", None)


@pytest.fixture
def webserver():
    ws = MagicMock()
    ws.pluginconf.pluginConf = {"enableKeepalive": False}
    ws.OTA.restapi_firmware_downloaded.return_value = False
    ws.ListOfDevices = {
        "1234": {
            "ZDeviceName": "Bulb",
            "Model": "TRADFRI bulb",
            "SWBUILD_1": "build-1",
            "SWBUILD_3": "build-3",
            "Ep": {"01": {"0006": {}}, "02": {"0019": {}}},
            "OTAUpgrade": {
                "1700000000": {"Time": "2023-11-14 22:13:20", "Version": "01000000", "Type": "2203"},
                "1760000000": {"Time": "2025-10-09 10:53:20", "Version": "01020304", "Type": "2203"},
            },
        }
    }
    return ws


# ─── device list ──────────────────────────────────────────────────────────────

def test_device_information_picks_the_ota_endpoint(rest_ota, webserver):
    info = rest_ota.get_device_informations(webserver, "1234")

    assert info["Nwkid"] == "1234"
    assert info["Ep"] == "02"
    assert info["DeviceName"] == "Bulb"


def test_device_information_software_builds(rest_ota, webserver):
    info = rest_ota.get_device_informations(webserver, "1234")

    assert (info["SWBUILD_1"], info["SWBUILD_3"]) == ("build-1", "build-3")


def test_device_information_last_upgrade(rest_ota, webserver):
    info = rest_ota.get_device_informations(webserver, "1234")

    assert (info["LastUpdate"], info["LastUpdateVersion"], info["LastImageType"]) == ("2025-10-09 10:53:20", "01020304", "2203")


def test_device_information_uses_the_webui_field_names(rest_ota, webserver):
    info = rest_ota.get_device_informations(webserver, "1234")

    assert (info["OTALastTime"], info["OTAVersion"], info["OTAType"]) == ("2025-10-09 10:53:20", "01020304", "2203")


def test_device_information_reports_what_the_device_queried(rest_ota, webserver):
    webserver.ListOfDevices["1234"]["OTAClient"] = {"ManufacturerCode": 0x117C, "ImageType": 0x2203, "CurrentImageVersion": 0x01000000}

    info = rest_ota.get_device_informations(webserver, "1234")

    assert (info["ImageType"], info["CurrentFileVersion"]) == ("2203", "01000000")


def test_device_information_reads_a_legacy_hex_string_query(rest_ota, webserver):
    # Written by the former ZiGate code (Modules/inRawAps.py) and kept in DeviceList.txt
    webserver.ListOfDevices["1234"]["OTAClient"] = {"ManufacturerCode": "117c", "ImageType": "2203", "CurrentImageVersion": "01000000"}

    info = rest_ota.get_device_informations(webserver, "1234")

    assert (info["ImageType"], info["CurrentFileVersion"]) == ("2203", "01000000")


def test_device_information_ignores_an_unreadable_query(rest_ota, webserver):
    webserver.ListOfDevices["1234"]["OTAClient"] = {"ImageType": "zz", "CurrentImageVersion": None}

    info = rest_ota.get_device_informations(webserver, "1234")

    assert (info["ImageType"], info["CurrentFileVersion"]) == ("", "")


def test_device_information_lists_every_image_the_device_queried(rest_ota, webserver):
    """NodOn SIN-4-FP-21: one image for the radio (0x0006), one for the power board (0x0106)."""
    webserver.ListOfDevices["1234"]["OTAClient"] = {
        "ManufacturerCode": 0x128B, "ImageType": 0x0106, "CurrentImageVersion": 0x00030103,
        "Images": {
            "0106": {"ManufacturerCode": 0x128B, "CurrentImageVersion": 0x00030103},
            "0006": {"ManufacturerCode": 0x128B, "CurrentImageVersion": 0x0000030C},
        },
    }

    info = rest_ota.get_device_informations(webserver, "1234")

    assert (info["ImageType"], info["CurrentFileVersion"]) == ("0106", "00030103")
    assert info["Images"] == [
        {"ImageType": "0006", "ManufCode": "128B", "CurrentFileVersion": "0000030C"},
        {"ImageType": "0106", "ManufCode": "128B", "CurrentFileVersion": "00030103"},
    ]


def test_device_information_of_an_entry_without_images(rest_ota, webserver):
    """Device entry written before OTAClient had Images."""
    webserver.ListOfDevices["1234"]["OTAClient"] = {"ManufacturerCode": 0x117C, "ImageType": 0x2203, "CurrentImageVersion": 0x01000000}

    assert rest_ota.get_device_informations(webserver, "1234")["Images"] == []


def test_device_information_of_a_device_never_upgraded(rest_ota, webserver):
    for key in ("OTAUpgrade", "SWBUILD_1", "SWBUILD_3"):
        del webserver.ListOfDevices["1234"][key]

    info = rest_ota.get_device_informations(webserver, "1234")

    assert info["LastUpdate"] == info["OTALastTime"] == info["ImageType"] == info["SWBUILD_1"] == ""


def test_device_information_falls_back_to_the_legacy_ota_key(rest_ota, webserver):
    webserver.ListOfDevices["1234"]["OTA"] = webserver.ListOfDevices["1234"].pop("OTAUpgrade")

    assert rest_ota.get_device_informations(webserver, "1234")["LastUpdateVersion"] == "01020304"


# ─── PUT /ota-firmware-update ─────────────────────────────────────────────────

def _put(rest_ota, webserver, body):
    return rest_ota.rest_ota_firmware_update(webserver, "PUT", json.dumps(body).encode("utf8"), [])


def _request(nwkid):
    return {"NwkId": nwkid, "Ep": "01", "Brand": "Ikea", "FileName": "bulb.ota", "ForceUpdate": False}


def test_update_request_is_handed_to_the_ota_manager(rest_ota, webserver):
    webserver.OTA.restapi_firmware_update.return_value = [{"NwkId": "1234", "Status": "Started", "Reason": None}]

    response = _put(rest_ota, webserver, [_request("1234")])

    webserver.OTA.restapi_firmware_update.assert_called_once_with([_request("1234")])
    assert json.loads(response["Data"])["Name"] == "OTA requested."


def test_update_request_with_a_missing_key_is_rejected(rest_ota, webserver):
    body = [_request("1234")]
    del body[0]["ForceUpdate"]

    response = _put(rest_ota, webserver, body)

    webserver.OTA.restapi_firmware_update.assert_not_called()
    assert json.loads(response["Data"]) == {"Error": "Missing attributes"}
    module, level, _, nwkid, context = webserver.log.logging.call_args.args
    assert (module, level, nwkid, context["Error code"]) == ("WebServer", "Error", "1234", "OTA0401")


def test_update_request_reports_the_result_of_each_device(rest_ota, webserver):
    """Issue #2169: the WebUI is told which devices were rejected, and why."""
    results = [
        {"NwkId": "1234", "Status": "Rejected", "Reason": "Only one device update at a time is supported"},
        {"NwkId": "5678", "Status": "Rejected", "Reason": "Only one device update at a time is supported"},
    ]
    webserver.OTA.restapi_firmware_update.return_value = results

    response = _put(rest_ota, webserver, [_request("1234"), _request("5678")])

    data = json.loads(response["Data"])
    assert data["Name"] == "OTA requested."   # unchanged for the existing WebUI
    assert data["Results"] == results


def test_update_request_reports_no_result_when_the_ota_manager_returns_none(rest_ota, webserver):
    webserver.OTA.restapi_firmware_update.return_value = None

    response = _put(rest_ota, webserver, [_request("1234")])

    assert json.loads(response["Data"])["Results"] == []


def test_update_request_needs_put(rest_ota, webserver):
    response = rest_ota.rest_ota_firmware_update(webserver, "GET", None, [])

    assert response["Data"] is None
    webserver.OTA.restapi_firmware_update.assert_not_called()


def test_firmware_list_rescans_the_folders_first(rest_ota, webserver):
    """A firmware file copied into OTAFirmware/ shows up in the WebUI without a plugin restart."""
    webserver.fake_mode.return_value = False
    webserver.OTA.restapi_list_of_firmware.return_value = [{"Ikea": []}]

    response = rest_ota.rest_ota_firmware_list(webserver, "GET", None, [])

    assert [call[0] for call in webserver.OTA.mock_calls if not call[0].startswith("__")] == ["rescan_firmware_folders", "restapi_list_of_firmware"]
    assert json.loads(response["Data"]) == [{"Ikea": []}]


def test_cancel_request_is_handed_to_the_ota_manager(rest_ota, webserver):
    webserver.OTA.cancel_current_firmware_update.return_value = ["1234"]

    response = rest_ota.rest_ota_firmware_update(webserver, "DELETE", None, ["1234"])

    webserver.OTA.cancel_current_firmware_update.assert_called_once_with("1234")
    assert json.loads(response["Data"])["Results"] == [{"NwkId": "1234", "Status": "Cancelled", "Reason": None}]


def test_cancel_of_a_device_without_firmware_update_is_rejected(rest_ota, webserver):
    webserver.OTA.cancel_current_firmware_update.return_value = []

    response = rest_ota.rest_ota_firmware_update(webserver, "DELETE", None, ["1234"])

    assert json.loads(response["Data"])["Results"][0]["Status"] == "Rejected"


def test_cancel_needs_one_device(rest_ota, webserver):
    response = rest_ota.rest_ota_firmware_update(webserver, "DELETE", None, [])

    assert response["Data"] is None
    webserver.OTA.cancel_current_firmware_update.assert_not_called()


# ─── device list for a manufacturer code ─────────────────────────────────────

def test_device_list_carries_the_files_the_device_never_gets(rest_ota, webserver):
    webserver.fake_mode.return_value = False
    webserver.ListOfDevices["1234"]["Manufacturer"] = "105e"
    webserver.OTA.restapi_excluded_files.return_value = ["EH_LAC_R_04_01_02.zigbee"]

    response = rest_ota.rest_ota_devices_for_manufcode(webserver, "GET", None, ["105e"])

    devices = json.loads(response["Data"])
    assert [device["Nwkid"] for device in devices] == ["1234"]
    assert devices[0]["ExcludedFiles"] == ["EH_LAC_R_04_01_02.zigbee"]
    webserver.OTA.restapi_excluded_files.assert_called_once_with("1234", "105e")


def _listed(rest_ota, webserver, manuf_code):
    webserver.fake_mode.return_value = False
    webserver.OTA.restapi_excluded_files.return_value = []
    response = rest_ota.rest_ota_devices_for_manufcode(webserver, "GET", None, [manuf_code])
    return [device["Nwkid"] for device in json.loads(response["Data"])]


def test_device_list_uses_the_code_the_device_queried_with(rest_ota, webserver):
    """Issue #2436: lumi.switch.n0agl1 has Manufacturer 1037, and asks for its image with 115f."""
    webserver.ListOfDevices["1234"].update({
        "Manufacturer": "1037", "Manufacturer Name": "LUMI",
        "OTAClient": {"ManufacturerCode": 0x115F, "ImageType": 0x1819, "CurrentImageVersion": 29,
                      "Images": {"1819": {"ManufacturerCode": 0x115F, "CurrentImageVersion": 29}}},
    })

    assert _listed(rest_ota, webserver, "115f") == ["1234"]
    assert _listed(rest_ota, webserver, "1037") == ["1234"]   # Manufacturer still counts
    assert _listed(rest_ota, webserver, "117c") == []


def test_device_list_looks_at_every_image_queried(rest_ota, webserver):
    webserver.ListOfDevices["1234"].update({
        "Manufacturer": "1002",
        "OTAClient": {"ManufacturerCode": 0x1002, "ImageType": 1, "Images": {
            "0001": {"ManufacturerCode": 0x1002}, "d3a3": {"ManufacturerCode": 0x1141}}},
    })

    assert _listed(rest_ota, webserver, "1141") == ["1234"]


@pytest.mark.parametrize("ota_client, listed", [
    ({"ManufacturerCode": "115f", "ImageType": "1819"}, ["1234"]),   # hex strings of the former ZiGate code
    ({"ManufacturerCode": "zz"}, []),
    ({}, []),
])
def test_device_list_with_an_older_or_unreadable_query(rest_ota, webserver, ota_client, listed):
    webserver.ListOfDevices["1234"].update({"Manufacturer": "1037", "OTAClient": ota_client})

    assert _listed(rest_ota, webserver, "115f") == listed


def test_device_list_without_a_manufacturer_code(rest_ota, webserver):
    webserver.ListOfDevices["1234"]["Manufacturer Name"] = "LUMI"

    assert _listed(rest_ota, webserver, "115f") == []


# ─── firmware available ──────────────────────────────────────────────────────

def test_firmware_available_lists_an_image_type_once(rest_ota, webserver):
    """An older plugin left the same image type under both an int and its decimal string."""
    webserver.ListOfDevices["1234"]["OTAUpdate"] = {
        "1249": {"currentversion": "42002", "newestversion": "65003", "url": "old"},
        1249: {"currentversion": "42002", "newestversion": "65004", "url": "new"},
        "4204": {"currentversion": "1", "newestversion": "2", "url": "other"},
    }

    response = rest_ota.rest_ota_firmware_available(webserver, "GET", None, [])

    firmwares = json.loads(response["Data"])
    assert [(fw["fwtype"], fw["url"]) for fw in firmwares] == [("1249", "new"), ("4204", "other")]


def test_firmware_available_leaves_out_a_downloaded_firmware(rest_ota, webserver):
    webserver.ListOfDevices["1234"]["OTAUpdate"] = {
        "1249": {"currentversion": "42002", "newestversion": "65004", "url": "downloaded"},
        "4204": {"currentversion": "1", "newestversion": "2", "url": "to download"},
    }
    webserver.OTA.restapi_firmware_downloaded.side_effect = lambda nwkid, fwtype, version: (nwkid, fwtype, version) == ("1234", "1249", "65004")

    response = rest_ota.rest_ota_firmware_available(webserver, "GET", None, [])

    assert [fw["url"] for fw in json.loads(response["Data"])] == ["to download"]
    # The record stays: the firmware is listed again if its file is removed
    assert list(webserver.ListOfDevices["1234"]["OTAUpdate"]) == ["1249", "4204"]


def test_firmware_available_reads_the_firmware_folders_first(rest_ota, webserver):
    """A file dropped into OTAFirmware/ while the plugin runs counts as downloaded."""
    webserver.ListOfDevices["1234"]["OTAUpdate"] = {"1249": {"currentversion": "42002", "newestversion": "65004", "url": "u"}}
    webserver.OTA.rescan_firmware_folders.side_effect = lambda: setattr(webserver.OTA.restapi_firmware_downloaded, "return_value", True)

    response = rest_ota.rest_ota_firmware_available(webserver, "GET", None, [])

    assert json.loads(response["Data"]) == []


def test_firmware_available_without_ota(rest_ota, webserver):
    webserver.OTA = None
    webserver.ListOfDevices["1234"]["OTAUpdate"] = {"1249": {"currentversion": "42002", "newestversion": "65004", "url": "u"}}

    response = rest_ota.rest_ota_firmware_available(webserver, "GET", None, [])

    assert [fw["fwtype"] for fw in json.loads(response["Data"])] == ["1249"]

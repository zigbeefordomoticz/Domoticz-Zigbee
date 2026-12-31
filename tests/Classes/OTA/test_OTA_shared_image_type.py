"""
test_OTA_shared_image_type.py
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Unit tests for the manufacturer codes whose image types do not identify a product
(SHARED_IMAGE_TYPE_MANUF_CODES, issue #2436): Tuya uses 0x1141 / 0xD3A3 for dimmers, plugs,
breakers... A file is sent only to a device it was picked for in the WebUI.

Run with:
    python -m pytest tests/Classes/OTA/test_OTA_shared_image_type.py -v
"""

import hashlib

import pytest
from ota_builders import DEVICE_EP, DEVICE_NWKID, block_request, make_ota_image, query_next_image

TUYA = 0x1141
SHARED = 0xD3A3
NO_IMAGE_AVAILABLE = 0x98


def _tuya_file(version, payload=b"\xAB" * 200):
    return make_ota_image(manuf_code=TUYA, image_type=SHARED, version=version, payload=payload)


DIMMER = _tuya_file(70, b"\x01" * 200)
PLUG = _tuya_file(192, b"\x02" * 200)


def _index_entry(image, version, **restrictions):
    return {"manufacturerCode": TUYA, "imageType": SHARED, "fileVersion": version, "url": "https://example.invalid/%d" % version,
            "sha512": hashlib.sha512(image).hexdigest(), **restrictions}


@pytest.fixture
def dimmer_and_plug(ota, install_image):
    """Both files in the folder; the device is the dimmer, running version 65."""
    install_image("Tuya", "dimmer.bin", DIMMER)
    install_image("Tuya", "plug.bin", PLUG)
    ota.ListOfDevices[DEVICE_NWKID].update({"Manufacturer": "1141", "Manufacturer Name": "_TZ3210_dimmer", "Model": "TS110E"})
    return ota


def _query(ota, version=65):
    ota.query_next_image_request(DEVICE_NWKID, DEVICE_EP, "2a", query_next_image(TUYA, SHARED, version))


def _answer(radio):
    return radio.zcl_raw_ota_query_next_image_response.call_args.args[5:]


def _pick(ota, file_name, force=False):
    return ota.restapi_firmware_update([{"Brand": "Tuya", "FileName": file_name, "NwkId": DEVICE_NWKID, "Ep": DEVICE_EP, "ForceUpdate": force}])[0]


def test_every_file_is_kept(dimmer_and_plug):
    assert set(dimmer_and_plug.ListOfImages["Brands"]["Tuya"]) == {"dimmer.bin", "plug.bin"}


def test_other_codes_still_keep_the_newest_file(ota, install_image):
    install_image("Ikea", "old.ota", make_ota_image(version=1))
    install_image("Ikea", "new.ota", make_ota_image(version=2))

    assert list(ota.ListOfImages["Brands"]["Ikea"]) == ["new.ota"]


@pytest.mark.parametrize("auto_serve", [False, True])
def test_a_device_that_asks_is_never_served_on_its_own(dimmer_and_plug, radio, auto_serve):
    ota = dimmer_and_plug
    ota.pluginconf.pluginConf["autoServeOTA"] = auto_serve

    _query(ota)

    assert _answer(radio) == (NO_IMAGE_AVAILABLE,)
    assert not ota.ota_requests


def test_auto_serve_does_not_use_a_shared_file_in_the_folder_of_another_brand(ota, radio, install_image):
    install_image("Xiaomi", "plug.bin", PLUG)
    ota.pluginconf.pluginConf["autoServeOTA"] = True

    _query(ota)

    assert _answer(radio) == (NO_IMAGE_AVAILABLE,)


def test_the_picked_file_is_served_not_the_newest(dimmer_and_plug, radio):
    ota = dimmer_and_plug

    assert _pick(ota, "dimmer.bin")["Status"] == "Queued"
    _query(ota)
    assert _answer(radio) == (0x00, TUYA, SHARED, 70, len(DIMMER))

    ota.ota_image_block_request(block_request(version=70, image_type=SHARED, manuf_code=TUYA, offset=100))
    sent = radio.zcl_raw_ota_image_block_response_success.call_args
    data = [value for value in (*sent.args, *sent.kwargs.values()) if isinstance(value, (bytes, str)) and len(value) > 20]
    assert data
    assert all(value in (b"\x01" * len(value), "01" * (len(value) // 2)) for value in data)


def test_a_forced_version_stays_in_32_bits(ota, install_image):
    """The files that replace the Tuya firmware may carry version 0xFFFFFFFF."""
    install_image("Tuya", "custom.zigbee", _tuya_file(0xFFFFFFFF))

    assert _pick(ota, "custom.zigbee", force=True)["Status"] == "Queued"
    assert next(iter(ota.ota_requests.values()))["ImageVersion"] == 0xFFFFFFFF


# ─── files known to the online index ──────────────────────────────────────────

def test_a_file_listed_for_other_devices_is_refused(dimmer_and_plug):
    ota = dimmer_and_plug
    ota.zigbee_ota_index = [
        _index_entry(DIMMER, 70, manufacturerName=["_TZ3210_dimmer"]),
        _index_entry(PLUG, 192, manufacturerName=["_TZ3000_plug"]),
    ]

    assert ota.restapi_excluded_files(DEVICE_NWKID, "1141") == ["plug.bin"]
    for force in (False, True):
        assert _pick(ota, "plug.bin", force)["Status"] == "Rejected"
    assert _pick(ota, "dimmer.bin")["Status"] == "Queued"


@pytest.mark.parametrize("index", [
    None,
    [],
    [_index_entry(_tuya_file(192), 192, manufacturerName=["_TZ3000_plug"])],   # another file with the same version
    [_index_entry(PLUG, 192)],                                         # listed without a device name
    [_index_entry(PLUG, 192, manufacturerName=["_TZ3000_plug"]), _index_entry(PLUG, 192, manufacturerName=["_TZ3210_dimmer"])],
    [{"manufacturerCode": TUYA, "imageType": SHARED, "fileVersion": 192, "url": "no hash"}],
])
def test_a_file_not_known_to_be_for_others_can_be_picked(dimmer_and_plug, index):
    dimmer_and_plug.zigbee_ota_index = index

    assert dimmer_and_plug.restapi_excluded_files(DEVICE_NWKID, "1141") == []
    assert _pick(dimmer_and_plug, "plug.bin")["Status"] == "Queued"


def test_the_version_limits_of_the_index_do_not_block_a_picked_file(dimmer_and_plug):
    dimmer_and_plug.zigbee_ota_index = [_index_entry(DIMMER, 70, manufacturerName=["_TZ3210_dimmer"], maxFileVersion=60)]

    assert _pick(dimmer_and_plug, "dimmer.bin")["Status"] == "Queued"


# ─── online proposal ──────────────────────────────────────────────────────────

def test_the_file_of_another_product_does_not_hide_the_online_proposal(ota, radio, install_image):
    install_image("Tuya", "plug.bin", PLUG)
    ota.ListOfDevices[DEVICE_NWKID].update({"Manufacturer Name": "_TZ3210_dimmer", "Model": "TS110E"})
    ota.pluginconf.pluginConf["checkFirmwareAgainstZigbeeOTARepository"] = True
    ota.zigbee_ota_index = [_index_entry(DIMMER, 70, manufacturerName=["_TZ3210_dimmer"])]

    _query(ota)

    assert ota.ListOfDevices[DEVICE_NWKID]["OTAUpdate"][str(SHARED)]["newestversion"] == "70"
    assert ota.restapi_firmware_downloaded(DEVICE_NWKID, str(SHARED), "70") is False
    install_image("Tuya", "dimmer.bin", DIMMER)
    assert ota.restapi_firmware_downloaded(DEVICE_NWKID, str(SHARED), "70") is True

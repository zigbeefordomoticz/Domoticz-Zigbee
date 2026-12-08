"""
test_OTA_hardware_range.py
~~~~~~~~~~~~~~~~~~~~~~~~~~
One firmware file per hardware version range (issue #2334).

A manufacturer may ship several files for one manufacturer code and image type,
each for a range of hardware versions (header field control bit 2). Field case:
Schneider 0x105E / 0x04E1, version 0xA412 for hardware 0x0001 and 0xFDEC for
hardware 0x0100 - 0x01FF; the thermostat with hardware 0x0001 got
NO_IMAGE_AVAILABLE every 5 minutes, because the scan kept 0xFDEC only.

    - scan: the highest version is kept per (manufacturer, type, min hw, max hw);
      the files without a range form one group
    - selection: among the files that fit the device's hardware, the highest
      version; refused only when none fits
    - a file picked in the WebUI: the hardware check is done on that file

Reference: Zigbee Cluster Library rev 8 (07-5123-08) 11.13.4.4: the server SHALL
check the hardware version, when the client sends it, against the minimum /
maximum hardware version of the image.

Run with:
    python -m pytest tests/Classes/OTA/test_OTA_hardware_range.py -v
"""

import pytest
from ota_builders import DEVICE_EP, DEVICE_NWKID, make_ota_image, query_next_image

NO_IMAGE_AVAILABLE = 0x98

WISER_MANUF = 0x105E
WISER_TYPE = 0x04E1
HW1_VERSION = 0x0000A412
HW2_VERSION = 0x0000FDEC


def _wiser(version, min_hw=None, max_hw=None):
    if min_hw is None:
        return make_ota_image(manuf_code=WISER_MANUF, image_type=WISER_TYPE, version=version)
    return make_ota_image(manuf_code=WISER_MANUF, image_type=WISER_TYPE, version=version,
                          field_control=0x04, min_hw=min_hw, max_hw=max_hw)


def _ikea(version, min_hw=None, max_hw=None):
    if min_hw is None:
        return make_ota_image(version=version)
    return make_ota_image(version=version, field_control=0x04, min_hw=min_hw, max_hw=max_hw)


@pytest.fixture
def wiser_pair(ota, install_image):
    """The field case: a Wiser thermostat and the two 0x04E1 files."""
    ota.ListOfDevices[DEVICE_NWKID]["Model"] = "iTRV"
    ota.ListOfDevices[DEVICE_NWKID]["Manufacturer"] = "105e"
    install_image("Schneider", "wiser-hw1.ota", _wiser(HW1_VERSION, 0x0001, 0x0001))
    install_image("Schneider", "wiser-hw2.ota", _wiser(HW2_VERSION, 0x0100, 0x01FF))
    return ota.ListOfImages["Brands"]["Schneider"]


def _query(ota, manuf_code, image_type, version, hw_version):
    ota.query_next_image_request(DEVICE_NWKID, DEVICE_EP, "2a", query_next_image(manuf_code, image_type, version, hw_version))


def _responses(radio):
    """(status, [manuf, type, version, size]) of every Query Next Image Response sent."""
    return [call.args[5:] for call in radio.zcl_raw_ota_query_next_image_response.call_args_list]


# ─── scan ─────────────────────────────────────────────────────────────────────

def test_scan_keeps_one_file_per_hardware_range(wiser_pair):
    assert sorted(wiser_pair) == ["wiser-hw1.ota", "wiser-hw2.ota"]


@pytest.mark.parametrize("order", [("old.ota", "new.ota"), ("new.ota", "old.ota")])
def test_scan_keeps_the_highest_version_within_a_hardware_range(ota, install_image, order):
    versions = {"old.ota": 0x01000000, "new.ota": 0x02000000}
    for name in order:
        install_image("Ikea", name, _ikea(versions[name], 0x0100, 0x01FF))

    assert list(ota.ListOfImages["Brands"]["Ikea"]) == ["new.ota"]


def test_scan_files_without_range_form_one_group(ota, install_image):
    install_image("Ikea", "old.ota", _ikea(0x01000000))
    install_image("Ikea", "new.ota", _ikea(0x02000000))
    install_image("Ikea", "hw.ota", _ikea(0x01500000, 0x0100, 0x01FF))

    assert sorted(ota.ListOfImages["Brands"]["Ikea"]) == ["hw.ota", "new.ota"]


def test_scan_ranges_that_differ_by_one_bound_are_two_groups(ota, install_image):
    install_image("Ikea", "a.ota", _ikea(0x01000000, 0x0100, 0x01FF))
    install_image("Ikea", "b.ota", _ikea(0x02000000, 0x0100, 0x02FF))

    assert sorted(ota.ListOfImages["Brands"]["Ikea"]) == ["a.ota", "b.ota"]


# ─── selection, autoServeOTA ──────────────────────────────────────────────────

@pytest.mark.parametrize("hw_version, expected", [
    (0x0001, HW1_VERSION),
    (0x0100, HW2_VERSION),
    (0x0150, HW2_VERSION),
    (0x01FF, HW2_VERSION),
])
def test_device_gets_the_file_of_its_hardware(ota, radio, wiser_pair, hw_version, expected):
    ota.pluginconf.pluginConf["autoServeOTA"] = True

    _query(ota, WISER_MANUF, WISER_TYPE, 0x00000001, hw_version)

    (response,) = _responses(radio)
    assert response[:4] == (0x00, WISER_MANUF, WISER_TYPE, expected)
    request = next(iter(ota.ota_requests.values()))
    assert request["FileName"] == ("wiser-hw1.ota" if expected == HW1_VERSION else "wiser-hw2.ota")


def test_no_file_for_the_hardware_is_refused_and_logged_once(ota_module, ota, radio, wiser_pair, monkeypatch):
    ota.pluginconf.pluginConf["autoServeOTA"] = True
    refusals = []
    monkeypatch.setattr(ota_module, "logging", lambda self, level, message, *args: refusals.append(level) if "not offered" in message else None)

    _query(ota, WISER_MANUF, WISER_TYPE, 0x00000001, 0x0200)
    _query(ota, WISER_MANUF, WISER_TYPE, 0x00000001, 0x0200)

    assert _responses(radio) == [(NO_IMAGE_AVAILABLE,)] * 2
    assert refusals == ["Log", "Debug"]
    assert ota.ota_requests == {}


def test_a_fitting_file_is_not_reported_as_refused(ota_module, ota, radio, wiser_pair, monkeypatch):
    """The HW-1 thermostat gets 0xA412: the 0xFDEC file outside its range is not worth a log line."""
    ota.pluginconf.pluginConf["autoServeOTA"] = True
    messages = []
    monkeypatch.setattr(ota_module, "logging", lambda self, level, message, *args: messages.append(message))

    _query(ota, WISER_MANUF, WISER_TYPE, 0x00000001, 0x0001)

    assert not [m for m in messages if "not offered" in m]


def test_device_up_to_date_for_its_hardware_is_not_refused(ota_module, ota, radio, wiser_pair, monkeypatch):
    """HW-1 thermostat already on 0xA412: nothing to offer, but no hardware refusal either."""
    ota.pluginconf.pluginConf["autoServeOTA"] = True
    messages = []
    monkeypatch.setattr(ota_module, "logging", lambda self, level, message, *args: messages.append(message))

    _query(ota, WISER_MANUF, WISER_TYPE, HW1_VERSION, 0x0001)

    assert _responses(radio) == [(NO_IMAGE_AVAILABLE,)]
    assert not [m for m in messages if "not offered" in m]


def test_highest_fitting_version_is_offered(ota, radio, install_image):
    """A file with a range and one without both fit: the highest version wins."""
    ota.pluginconf.pluginConf["autoServeOTA"] = True
    install_image("Ikea", "any.ota", _ikea(0x01500000))
    install_image("Ikea", "hw.ota", _ikea(0x01800000, 0x0100, 0x01FF))

    ota.query_next_image_request(DEVICE_NWKID, DEVICE_EP, "2a", query_next_image(0x117C, 0x2203, 0x01000000, 0x0150))

    assert _responses(radio)[0][:4] == (0x00, 0x117C, 0x2203, 0x01800000)


def test_device_without_hardware_version_gets_the_highest_version(ota, radio, wiser_pair):
    ota.pluginconf.pluginConf["autoServeOTA"] = True

    _query(ota, WISER_MANUF, WISER_TYPE, 0x00000001, None)

    assert _responses(radio)[0][:4] == (0x00, WISER_MANUF, WISER_TYPE, HW2_VERSION)


def test_lookup_without_hardware_keeps_the_old_signature(ota_module, ota, wiser_pair):
    lookup = ota_module.is_image_for_query_next_image_request

    assert lookup(ota, DEVICE_NWKID, WISER_MANUF, WISER_TYPE, 0x00000001, False) is wiser_pair["wiser-hw2.ota"]
    assert lookup(ota, DEVICE_NWKID, WISER_MANUF, WISER_TYPE, 0x00000001, False, hardware_version=0x0001) is wiser_pair["wiser-hw1.ota"]
    assert lookup(ota, DEVICE_NWKID, WISER_MANUF, WISER_TYPE, 0x00000001, False, hardware_version=0x0200) is None


# ─── a file picked in the WebUI ───────────────────────────────────────────────

def _pick(ota_module, ota, file_name, force=False):
    result = ota_module.firmware_update(ota, "Schneider", file_name, DEVICE_NWKID, DEVICE_EP, force_update=force)
    assert result["Status"] == "Queued", result


def test_picked_file_that_fits_is_served(ota_module, ota, radio, wiser_pair, request_of):
    """Picked HW-1 file for the HW-1 thermostat: served, although the other file is newer."""
    _pick(ota_module, ota, "wiser-hw1.ota")
    radio.zcl_raw_ota_query_next_image_response.reset_mock()

    _query(ota, WISER_MANUF, WISER_TYPE, 0x00000001, 0x0001)

    assert _responses(radio)[0][:4] == (0x00, WISER_MANUF, WISER_TYPE, HW1_VERSION)
    assert request_of(DEVICE_NWKID)["FileName"] == "wiser-hw1.ota"


def test_picked_file_for_another_hardware_is_dropped(ota_module, ota, radio, wiser_pair):
    """Picked HW-2 file for the HW-1 thermostat: refused on the picked file, not on another one."""
    _pick(ota_module, ota, "wiser-hw2.ota")
    radio.zcl_raw_ota_query_next_image_response.reset_mock()

    _query(ota, WISER_MANUF, WISER_TYPE, 0x00000001, 0x0001)

    assert _responses(radio) == [(NO_IMAGE_AVAILABLE,)]
    assert ota.ota_requests == {}
    assert "hardware version 0x0001" in ota.adminWidgets.updateNotificationWidget.call_args.args[1]


def test_picked_file_forced_is_still_checked_for_hardware(ota_module, ota, radio, wiser_pair):
    _pick(ota_module, ota, "wiser-hw2.ota", force=True)
    radio.zcl_raw_ota_query_next_image_response.reset_mock()

    _query(ota, WISER_MANUF, WISER_TYPE, HW2_VERSION, 0x0001)

    assert _responses(radio) == [(NO_IMAGE_AVAILABLE,)]
    assert ota.ota_requests == {}


def test_picked_file_already_installed_is_dropped_as_up_to_date(ota_module, ota, radio, wiser_pair):
    _pick(ota_module, ota, "wiser-hw1.ota")
    ota.ListOfDevices[DEVICE_NWKID]["OTAClient"] = {}
    radio.zcl_raw_ota_query_next_image_response.reset_mock()

    _query(ota, WISER_MANUF, WISER_TYPE, HW1_VERSION, 0x0001)

    assert _responses(radio) == [(NO_IMAGE_AVAILABLE,)]
    assert ota.ota_requests == {}
    reason = ota.adminWidgets.updateNotificationWidget.call_args.args[1]
    assert "already runs version 0x0000A412" in reason
    assert "hardware" not in reason

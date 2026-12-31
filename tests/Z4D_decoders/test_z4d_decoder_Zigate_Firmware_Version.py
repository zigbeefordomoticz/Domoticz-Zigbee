"""
Tests for Z4D_decoders/z4d_decoder_Zigate_Firmware_Version.py

Covers:
  Decode8010    – firmware version dispatch
  _zigate_firmware – Zigate-format parsing
  zigpy_firmware   – Zigpy-format parsing
  handle_firmware_branch – version-family dispatch
"""

import sys
import importlib
import pytest
from unittest.mock import MagicMock, patch

_MOD = "Z4D_decoders.z4d_decoder_Zigate_Firmware_Version"


@pytest.fixture(scope="module")
def mod():
    sys.modules.pop(_MOD, None)
    return importlib.import_module(_MOD)


LQI = "ff"


# ─── _zigate_firmware ─────────────────────────────────────────────────────────

class TestZigateFirmware:

    def test_sets_major_version(self, mod, plugin):
        mod._zigate_firmware(plugin, "03" + "04" + "31c8")
        assert plugin.FirmwareMajorVersion == "04"

    def test_sets_firmware_version(self, mod, plugin):
        mod._zigate_firmware(plugin, "03" + "04" + "31c8")
        assert plugin.FirmwareVersion == "31c8"


# ─── zigpy_firmware ───────────────────────────────────────────────────────────

class TestZigpyFirmware:

    def test_sets_major_version(self, mod, plugin):
        mod.zigpy_firmware(plugin, "04" + "00" + "0002" + "20220101")
        assert plugin.FirmwareMajorVersion == "04"

    def test_sets_firmware_version(self, mod, plugin):
        mod.zigpy_firmware(plugin, "04" + "00" + "0002" + "20220101")
        assert plugin.FirmwareVersion == "20220101"


# ─── Decode8010 ───────────────────────────────────────────────────────────────

class TestDecode8010:

    def _setup(self, plugin, monkeypatch, mod):
        plugin.FirmwareBranch = "03"
        plugin.ListOfDevices.setdefault("0000", {"Model": {}})
        monkeypatch.setattr(mod, "set_display_firmware_version", MagicMock())

    def test_zigate_8char_msg_calls_zigate_firmware(self, mod, plugin, monkeypatch):
        self._setup(plugin, monkeypatch, mod)
        fn = MagicMock()
        monkeypatch.setattr(mod, "_zigate_firmware", fn)
        mod.Decode8010(plugin, {}, "03" + "04" + "31c8", LQI)  # 8 chars = Zigate
        fn.assert_called_once()

    def test_zigpy_longer_msg_calls_zigpy_firmware(self, mod, plugin, monkeypatch):
        self._setup(plugin, monkeypatch, mod)
        fn = MagicMock()
        monkeypatch.setattr(mod, "zigpy_firmware", fn)
        monkeypatch.setattr(mod, "_zigate_firmware", MagicMock())
        long_msg = "04" + "00" + "0002" + "20220101"  # 16 chars != 8
        mod.Decode8010(plugin, {}, long_msg, LQI)
        fn.assert_called_once()

    def test_sets_pdm_ready(self, mod, plugin, monkeypatch):
        self._setup(plugin, monkeypatch, mod)
        monkeypatch.setattr(mod, "_zigate_firmware", MagicMock())
        plugin.PDMready = False
        mod.Decode8010(plugin, {}, "03" + "04" + "31c8", LQI)
        assert plugin.PDMready is True

    def test_creates_0000_entry_if_missing(self, mod, plugin, monkeypatch):
        self._setup(plugin, monkeypatch, mod)
        monkeypatch.setattr(mod, "_zigate_firmware", MagicMock())
        plugin.ListOfDevices = {}
        mod.Decode8010(plugin, {}, "03" + "04" + "31c8", LQI)
        assert "0000" in plugin.ListOfDevices


# ─── _store_radio_identity ────────────────────────────────────────────────────

class TestStoreRadioIdentity:

    ZIGPY_MSG = "30" + "06" + "0103" + "6.10.3.0 build 297"
    IDENTITY = {
        "Radio Type": "ezsp",
        "Radio Manufacturer": "Elelabs",
        "Radio Board Name": "ELR023",
        "Radio Firmware Version": "6.10.3.0 build 297",
    }

    def _decode(self, mod, plugin, monkeypatch, msg, identity):
        monkeypatch.setattr(mod, "set_display_firmware_version", MagicMock())
        plugin.ControllerLink = MagicMock()
        plugin.ControllerLink.get_radio_identity.return_value = identity
        mod.Decode8010(plugin, {}, msg, LQI)

    def test_stored_next_to_model(self, mod, plugin, monkeypatch):
        monkeypatch.setattr(mod, "FIRMWARE_BRANCH", {"30": "Elelabs, ELR02x"})
        plugin.ListOfDevices["0000"] = {"Model": {}}
        self._decode(mod, plugin, monkeypatch, self.ZIGPY_MSG, self.IDENTITY)
        assert plugin.ListOfDevices["0000"] == {"Model": "Elelabs, ELR02x", **self.IDENTITY}

    def test_stored_for_a_board_unknown_to_the_plugin(self, mod, plugin, monkeypatch):
        monkeypatch.setattr(mod, "FIRMWARE_BRANCH", {"98": "Unknown Silicon Labs"})
        identity = {**self.IDENTITY, "Radio Manufacturer": "Acme", "Radio Board Name": "Board X"}
        self._decode(mod, plugin, monkeypatch, "98" + self.ZIGPY_MSG[2:], identity)
        assert plugin.ListOfDevices["0000"]["Radio Board Name"] == "Board X"
        assert plugin.pluginParameters["CoordinatorModel"] == "Unknown Silicon Labs"

    def test_value_not_given_leaves_nothing_of_the_previous_radio(self, mod, plugin, monkeypatch):
        plugin.ListOfDevices["0000"] = {"Model": "Elelabs, ELR02x", **self.IDENTITY}
        identity = {**self.IDENTITY, "Radio Manufacturer": None, "Radio Board Name": None}
        self._decode(mod, plugin, monkeypatch, self.ZIGPY_MSG, identity)
        assert "Radio Manufacturer" not in plugin.ListOfDevices["0000"]
        assert "Radio Board Name" not in plugin.ListOfDevices["0000"]
        assert plugin.ListOfDevices["0000"]["Radio Type"] == "ezsp"

    def test_not_asked_to_a_zigate(self, mod, plugin, monkeypatch):
        self._decode(mod, plugin, monkeypatch, "03" + "04" + "31c8", self.IDENTITY)
        plugin.ControllerLink.get_radio_identity.assert_not_called()


# ─── handle_firmware_branch ───────────────────────────────────────────────────

class TestHandleFirmwareBranch:

    def test_branch_98_logs_untested(self, mod, plugin):
        plugin.FirmwareBranch = "98"
        plugin.FirmwareMajorVersion = "03"
        plugin.FirmwareVersion = "1234"
        mod.handle_firmware_branch(plugin)
        assert any("Untested" in str(c) for c in plugin.log.logging.call_args_list)

    def test_branch_03_major_04_sets_model(self, mod, plugin):
        plugin.FirmwareBranch = "03"
        plugin.FirmwareMajorVersion = "04"
        plugin.FirmwareVersion = "31c8"
        plugin.ListOfDevices["0000"] = {"Model": {}}
        mod.handle_firmware_branch(plugin)
        assert "OptiPDM" in plugin.ListOfDevices["0000"]["Model"]

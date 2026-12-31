#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import types
import pytest
from unittest.mock import MagicMock


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def make_stub_module(name, **attrs):
    mod = types.ModuleType(name)
    for k, v in attrs.items():
        setattr(mod, k, v)
    return mod


# ---------------------------------------------------------------------------
# Fixture: stub all external dependencies BEFORE importing Modules.input
# ---------------------------------------------------------------------------

@pytest.fixture(scope="module")
def stub_external_modules():
    """Install decoder stubs so Modules.input can be imported without the full
    firmware stack.  Stubs are cleaned up on teardown so they don't interfere
    with Z4D_decoders tests that reimport the real modules later in the session.

    Not autouse — referenced explicitly by the ``input_module`` fixture.
    """
    DECODER_SPECS = [
        ("Z4D_decoders.z4d_decoder_Active_Ep_Rsp",
            {"Decode8045": MagicMock(name="Decode8045")}),
        ("Z4D_decoders.z4d_decoder_Attr_Discovery_Rsp",
            {"Decode8140": MagicMock(name="Decode8140")}),
        ("Z4D_decoders.z4d_decoder_Attr_Discovery_Extended_Rsp",
            {"Decode803C": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_bindings",
            {"Decode8030": MagicMock(), "Decode8031": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Complex_Descriptor_Rsp",
            {"Decode8034": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_config_reporting",
            {"Decode8120": MagicMock(), "Decode8122": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Data_Indication",
            {"Decode8002": MagicMock(name="Decode8002")}),
        ("Z4D_decoders.z4d_decoder_Default_Req",
            {"Decode7000": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Default_Rsp",
            {"Decode8101": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Device_Annoucement",
            {"Decode004D": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Discovery_Rsp",
            {"Decode804B": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Green_Power",
            {"Decode9E00": MagicMock(name="Decode9E00"), "Decode9E01": MagicMock(name="Decode9E01"),
             "Decode9E02": MagicMock(name="Decode9E02"), "Decode9E03": MagicMock(name="Decode9E03"),
             "Decode9E04": MagicMock(name="Decode9E04")}),
        ("Z4D_decoders.z4d_decoder_groups",
            {"Decode8060": MagicMock(), "Decode8061": MagicMock(),
             "Decode8062": MagicMock(), "Decode8063": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_helpers",
            {"extract_message_infos": MagicMock(name="extract_message_infos")}),
        ("Z4D_decoders.z4d_decoder_IAS",
            {"Decode0400": MagicMock(), "Decode8046": MagicMock(),
             "Decode8400": MagicMock(), "Decode8401": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_IEEE_addr_req",
            {"Decode0041": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_IEEE_Addr_Rsp",
            {"Decode8041": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Leave_Notification",
            {"Decode8048": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Leave_Rsp",
            {"Decode8047": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Node_Desc_req",
            {"Decode0042": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Node_Desc_Rsp",
            {"Decode8042": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_NWK_addr_req",
            {"Decode0040": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Nwk_Addr_Rsp",
            {"Decode8040": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Nwk_Map_Rsp",
            {"Decode804E": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Nwk_Scan_Rsp",
            {"Decode804A": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Nwk_Status",
            {"Decode8009": MagicMock(), "Decode8024": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_OTA_Rsp",
            {"Decode8501": MagicMock(), "Decode8502": MagicMock(),
             "Decode8503": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Power_Descriptor_Rsp",
            {"Decode8044": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Pwr_Mgt_Rsp",
            {"Decode8806": MagicMock(), "Decode8807": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Read_Attribute_Request",
            {"Decode0100": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Read_Attribute_Rsp",
            {"Decode8100": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Read_Report_Attribute_Rsp",
            {"Decode8102": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Remotes",
            {"Decode80A7": MagicMock(), "Decode8085": MagicMock(),
             "Decode8095": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Rte_Discovery_Performed",
            {"Decode8701": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Scenes",
            {"Decode80A1": MagicMock(), "Decode80A2": MagicMock(),
             "Decode80A3": MagicMock(), "Decode80A4": MagicMock(),
             "Decode80A5": MagicMock(), "Decode80A6": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Simple_Descriptor_Rsp",
            {"Decode8043": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_User_Desc_Notify",
            {"Decode802B": MagicMock(), "Decode802C": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Write_Attribute_Request",
            {"Decode0110": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Wrt_Attribute_Rsp",
            {"Decode8110": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Zigate_Active_Devices_List",
            {"Decode8015": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Zigate_Authenticate_Rsp",
            {"Decode8028": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Zigate_Clusters",
            {"Decode8003": MagicMock(), "Decode8004": MagicMock(),
             "Decode8005": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Zigate_Cmd_Rsp",
            {"Decode8000_v2": MagicMock(name="Decode8000_v2"),
             "Decode8011": MagicMock(name="Decode8011"),
             "Decode8012": MagicMock(), "Decode8702": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Zigate_Firmware_Version",
            {"Decode8010": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Zigate_Heartbeat",
            {"Decode8008": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Zigate_Pairing",
            {"Decode8014": MagicMock(), "Decode8049": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Zigate_PDM",
            {"Decode0302": MagicMock(), "Decode8006": MagicMock(),
             "Decode8007": MagicMock()}),
        ("Z4D_decoders.z4d_decoder_Zigate_Time_Srv",
            {"Decode8017": MagicMock()}),
        ("Zigbee.decode8002",
            {"decode8002_and_process": MagicMock(name="decode8002_and_process")}),
    ]

    # Inject stubs directly by full dotted name.  Python's sys.modules lookup
    # works by exact key, so the parent package does not need to be registered.
    installed = []
    for mod_name, attrs in DECODER_SPECS:
        sys.modules[mod_name] = make_stub_module(mod_name, **attrs)
        installed.append(mod_name)

    yield

    # Teardown: remove stubs so the Z4D_decoders tests that run later in the
    # same session can reimport the real modules without interference.
    for mod_name in installed:
        sys.modules.pop(mod_name, None)
    # Also remove Modules.input so it gets re-imported fresh next time.
    sys.modules.pop("Modules.input", None)


# ---------------------------------------------------------------------------
# Fixture: import module under test
# ---------------------------------------------------------------------------

@pytest.fixture
def input_module(stub_external_modules):
    import importlib
    mod = importlib.import_module("Modules.input")
    return mod


# ---------------------------------------------------------------------------
# Fixture: plugin mock
# ---------------------------------------------------------------------------

@pytest.fixture
def plugin(input_module):
    p = MagicMock()
    p.Ping = {"Nb Ticks": 5}
    p.log = MagicMock()
    p.log.logging = MagicMock()

    # Default extract_message_infos
    input_module.extract_message_infos.return_value = ("8045", "payload", "ff")

    return p


VALID_DATA = "01aabbccdd03"
INVALID_DATA = "02aabbccdd04"


# ---------------------------------------------------------------------------
# Tests: zigbee_receive_message
# ---------------------------------------------------------------------------

def test_none_data_returns(input_module, plugin):
    input_module.zigbee_receive_message(plugin, {}, None)
    plugin.log.logging.assert_not_called()


def test_valid_frame_no_error(input_module, plugin, monkeypatch):
    monkeypatch.setattr(input_module, "_decode_message", MagicMock())

    input_module.zigbee_receive_message(plugin, {}, VALID_DATA)

    assert not any(c.args[1] == "Error" for c in plugin.log.logging.call_args_list)


@pytest.mark.parametrize("data", [
    "02aabbccdd03",
    "01aabbccdd04",
    INVALID_DATA,
])
def test_invalid_frame_logs_error(input_module, plugin, data):
    input_module.zigbee_receive_message(plugin, {}, data)
    plugin.log.logging.assert_called_once()
    assert "Error" in plugin.log.logging.call_args.args


def _logged_text(plugin):
    return " ".join(str(a) for c in plugin.log.logging.call_args_list for a in c.args)


def test_green_power_record_payload_is_masked(input_module, plugin, monkeypatch):
    # 9e00 carries a Green Power device security key
    input_module.extract_message_infos.return_value = ("9e00", "5345435245544b4559", "ff")
    monkeypatch.setattr(input_module, "_decode_message", MagicMock())

    input_module.zigbee_receive_message(plugin, {}, VALID_DATA)

    assert "5345435245544b4559" not in _logged_text(plugin)
    assert "<masked>" in _logged_text(plugin)


def test_other_payload_is_logged(input_module, plugin, monkeypatch):
    input_module.extract_message_infos.return_value = ("9e01", "0102030405", "ff")
    monkeypatch.setattr(input_module, "_decode_message", MagicMock())

    input_module.zigbee_receive_message(plugin, {}, VALID_DATA)

    assert "0102030405" in _logged_text(plugin)


def test_valid_frame_resets_ping(input_module, plugin, monkeypatch):
    plugin.Ping["Nb Ticks"] = 99
    monkeypatch.setattr(input_module, "_decode_message", MagicMock())

    input_module.zigbee_receive_message(plugin, {}, VALID_DATA)

    assert plugin.Ping["Nb Ticks"] == 0


def test_invalid_frame_does_not_reset_ping(input_module, plugin):
    plugin.Ping["Nb Ticks"] = 99

    input_module.zigbee_receive_message(plugin, {}, INVALID_DATA)

    assert plugin.Ping["Nb Ticks"] == 99


# ---------------------------------------------------------------------------
# Tests: 8002 unwrapping
# ---------------------------------------------------------------------------

def test_8002_unwrap_success(input_module, plugin, monkeypatch):
    input_module.extract_message_infos.side_effect = [
        ("8002", "outer", "aa"),
        ("8045", "inner", "bb"),
    ]

    input_module.decode8002_and_process.return_value = "01inner03"

    mock_dispatch = MagicMock()
    monkeypatch.setattr(input_module, "_decode_message", mock_dispatch)

    input_module.zigbee_receive_message(plugin, {}, VALID_DATA)

    mock_dispatch.assert_called_once()
    assert mock_dispatch.call_args.args[1] == "8045"


def test_8002_unwrap_failure(input_module, plugin, monkeypatch):
    input_module.extract_message_infos.side_effect = [
        ("8002", "outer", "aa"),
    ]

    input_module.decode8002_and_process.return_value = None

    mock_dispatch = MagicMock()
    monkeypatch.setattr(input_module, "_decode_message", mock_dispatch)

    input_module.zigbee_receive_message(plugin, {}, VALID_DATA)

    mock_dispatch.assert_not_called()


# ---------------------------------------------------------------------------
# Tests: _decode_message
# ---------------------------------------------------------------------------

def test_dispatch_known_type(input_module, plugin):
    input_module.DECODERS["8045"].reset_mock()

    input_module._decode_message(plugin, "8045", {}, "raw", "data", "ff")

    input_module.DECODERS["8045"].assert_called_once()


def test_dispatch_8011(input_module, plugin):
    input_module.Decode8011.reset_mock()

    input_module._decode_message(plugin, "8011", {}, "raw", "data", "ff")

    input_module.Decode8011.assert_called_once()


def test_dispatch_8002_raw(input_module, plugin):
    input_module.Decode8002.reset_mock()

    input_module._decode_message(plugin, "8002", {}, "full", "data", "ff")

    input_module.Decode8002.assert_called_once()


def test_unknown_type_logs_error(input_module, plugin):
    input_module._decode_message(plugin, "ffff", {}, "raw", "data", "ff")

    plugin.log.logging.assert_called()
    assert "Error" in plugin.log.logging.call_args.args


def test_unknown_type_logs_payload_and_context(input_module, plugin):
    """#2419: the error names the payload and LQI, and gives an INPT0002 context."""
    input_module._decode_message(plugin, "ffff", {}, "raw", "0a1b2c", "ff")

    args, kwargs = plugin.log.logging.call_args
    assert args[:2] == ("Input", "Error")
    assert "MsgType ffff" in args[2]
    assert "Data: 0a1b2c" in args[2]
    assert "LQI: ff" in args[2]
    assert kwargs["context"] == {
        "Error code": "INPT0002",
        "MsgType": "ffff",
        "MsgData": "0a1b2c",
        "MsgLQI": "ff",
    }


def test_unknown_sensitive_type_masks_payload(input_module, plugin, monkeypatch):
    """A sensitive frame type that reaches the no-decoder branch never logs its payload."""
    monkeypatch.delitem(input_module.DECODERS, "9e00")

    input_module._decode_message(plugin, "9e00", {}, "raw", "00112233445566778899aabbccddeeff", "ff")

    args, kwargs = plugin.log.logging.call_args
    assert "00112233" not in args[2]
    assert "<masked>" in args[2]
    assert kwargs["context"]["MsgData"] == "<masked>"


def test_decoder_exception_is_caught(input_module, plugin):
    decoder = input_module.DECODERS["8045"]
    decoder.side_effect = RuntimeError("boom")

    input_module._decode_message(plugin, "8045", {}, "raw", "data", "ff")

    plugin.log.logging.assert_called()

    decoder.side_effect = None


# ---------------------------------------------------------------------------
# Tests: DECODERS integrity
# ---------------------------------------------------------------------------

def test_8002_not_in_decoders(input_module):
    assert "8002" not in input_module.DECODERS


def test_8011_not_in_decoders(input_module):
    assert "8011" not in input_module.DECODERS


def test_decoder_keys_format(input_module):
    import re
    pattern = re.compile(r"^[0-9a-f]{4}$")

    for key in input_module.DECODERS:
        assert pattern.match(key)


def test_decoder_values_callable(input_module):
    for decoder in input_module.DECODERS.values():
        assert callable(decoder)


def test_green_power_types_in_decoders(input_module):
    assert input_module.DECODERS["9e00"] is input_module.Decode9E00
    assert input_module.DECODERS["9e01"] is input_module.Decode9E01
    assert input_module.DECODERS["9e02"] is input_module.Decode9E02
    assert input_module.DECODERS["9e03"] is input_module.Decode9E03
    assert input_module.DECODERS["9e04"] is input_module.Decode9E04


def test_8139_alias(input_module):
    assert input_module.DECODERS["8139"] is input_module.DECODERS["8140"]


# ---------------------------------------------------------------------------
# Tests: decoder exception context (nwkid + Error code)
# ---------------------------------------------------------------------------

# 8100 Read Attribute Response: SQN(2) SrcAddr(4) SrcEp(2) Cluster(4) ...
MSGDATA_8100 = "1a" + "cbc4" + "01" + "0102" + "0008" + "00" + "20" + "0000"


def _raise_in_decoder(input_module, msg_type):
    decoder = input_module.DECODERS[msg_type]
    decoder.reset_mock()
    decoder.side_effect = TypeError("'<=' not supported between instances of 'int' and 'str'")
    return decoder


def test_decoder_exception_gives_nwkid_and_context(input_module, plugin):
    plugin.ListOfDevices = {"cbc4": {}}
    decoder = _raise_in_decoder(input_module, "8100")

    input_module._decode_message(plugin, "8100", {}, "raw", MSGDATA_8100, "ff")

    decoder.side_effect = None
    args, kwargs = plugin.log.logging.call_args
    assert args[:2] == ("Input", "Error")
    assert "from cbc4" in args[2]
    assert kwargs["nwkid"] == "cbc4"
    assert kwargs["context"]["Error code"] == "INPT0001"
    assert kwargs["context"]["MsgType"] == "8100"
    assert kwargs["context"]["MsgData"] == MSGDATA_8100
    assert kwargs["context"]["Exception"].startswith("TypeError: ")


def test_decoder_exception_unknown_device_has_no_nwkid(input_module, plugin):
    """Address read from MsgData but not a known device: nwkid stays None, context still given."""
    plugin.ListOfDevices = {}
    decoder = _raise_in_decoder(input_module, "8100")

    input_module._decode_message(plugin, "8100", {}, "raw", MSGDATA_8100, "ff")

    decoder.side_effect = None
    args, kwargs = plugin.log.logging.call_args
    assert kwargs["nwkid"] is None
    assert " from " not in args[2]
    assert kwargs["context"]["MsgData"] == MSGDATA_8100


def test_decoder_exception_type_without_address_offset(input_module, plugin):
    plugin.ListOfDevices = {"cbc4": {}}
    decoder = _raise_in_decoder(input_module, "8045")

    input_module._decode_message(plugin, "8045", {}, "raw", MSGDATA_8100, "ff")

    decoder.side_effect = None
    assert plugin.log.logging.call_args.kwargs["nwkid"] is None


@pytest.mark.parametrize("msg_type, msg_data", [
    ("8011", "00" + "cbc4" + "00" + "0006" + "01"),
    ("8011", "-1" + "cbc4" + "00" + "0006" + "01"),
    ("8102", "1a" + "cbc4" + "01" + "0402"),
    ("8110", "1a" + "cbc4" + "01" + "0006"),
    ("8120", "1a" + "cbc4" + "01" + "0006"),
    ("0100", "1a" + "cbc4" + "01" + "01"),
    ("0400", "1a" + "cbc4" + "01" + "0500"),
    ("8085", "1a" + "01" + "0008" + "00" + "cbc4"),
    ("8095", "1a" + "01" + "0006" + "00" + "cbc4"),
    ("80a5", "1a" + "01" + "0005" + "00" + "cbc4"),
    ("80a1", "1a" + "01" + "0005" + "00" + "1001" + "03" + "cbc4"),
    ("80a2", "1a" + "01" + "0005" + "00" + "1001" + "03" + "cbc4"),
    ("80a3", "1a" + "01" + "0005" + "00" + "1001" + "cbc4"),
    ("80a4", "1a" + "01" + "0005" + "00" + "1001" + "03" + "cbc4"),
])
def test_source_nwkid_offsets(input_module, plugin, msg_type, msg_data):
    plugin.ListOfDevices = {"cbc4": {}}
    assert input_module._source_nwkid(plugin, msg_type, msg_data) == "cbc4"


def test_src_nwkid_slice_types_are_dispatched(input_module):
    # 8011 is dispatched on its own, see test_8011_not_in_decoders
    assert set(input_module.SRC_NWKID_SLICE) <= set(input_module.DECODERS) | {"8011"}


@pytest.mark.parametrize("devices, nwkid", [({"cbc4": {}}, "cbc4"), ({}, None)])
def test_the_line_of_an_aps_ack_is_about_its_device(input_module, plugin, monkeypatch, devices, nwkid):
    """Without the nwkid, MatchingNwkId showed the APS ACK of every device."""
    plugin.ListOfDevices = devices
    monkeypatch.setattr(input_module, "extract_message_infos", MagicMock(return_value=("8011", "00cbc400000601", "00")))
    monkeypatch.setattr(input_module, "_decode_message", MagicMock())

    input_module.zigbee_receive_message(plugin, {}, VALID_DATA)

    line, = [call.args for call in plugin.log.logging.call_args_list if "MsgType: 8011" in call.args[2]]
    assert line[3] == nwkid

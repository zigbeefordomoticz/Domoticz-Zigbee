#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Tests for Modules/tools_log.py: no log carries the code typed on an alarm keypad.

A debug log of a whole device record gave the last code typed on a keypad (IAS_KEYPAD) in
clear, in a file which users attach to public issues. The codes below are fake.
"""

import ast

import pytest

from Classes.ThreadSafeDeviceDict import ThreadSafeDeviceDict
from Modules.tools_log import MASKED, device_for_log, devices_for_log, keypad_text_for_log
from tests.Modules.test_database_json_export_local_devices import _run
from tests.Modules.test_error_logs_no_device_entry import ROOT, SOURCES, whole_device_data

FAKE_CODE = "fake-code"


def keypad(code=FAKE_CODE):
    return {
        "Model": "KEPZB-110",
        "Ep": {"2c": {"0501": {}}},
        "IAS_KEYPAD": {
            "Current": {"CurrentArmMode": "00", "CurrentArmModeDescription": "Disarm"},
            "Last": {"LastArmMode": "00", "LastArmModeDescription": "Disarm", "Code": code, "Sqn": "70"},
        },
    }


@pytest.mark.parametrize("wrap", [dict, ThreadSafeDeviceDict])
def test_the_code_is_masked_and_the_rest_is_kept(wrap):
    logged = device_for_log(wrap(keypad()))

    assert FAKE_CODE not in str(logged)
    assert logged["IAS_KEYPAD"]["Last"] == {
        "LastArmMode": "00", "LastArmModeDescription": "Disarm", "Code": MASKED, "Sqn": "70"}
    assert logged["IAS_KEYPAD"]["Current"]["CurrentArmModeDescription"] == "Disarm"
    assert logged["Model"] == "KEPZB-110"


@pytest.mark.parametrize("wrap", [dict, ThreadSafeDeviceDict])
def test_the_record_itself_is_not_modified(wrap):
    device = wrap(keypad())
    device_for_log(device)
    assert device["IAS_KEYPAD"]["Last"]["Code"] == FAKE_CODE


def test_no_code_typed_stays_visible():
    assert device_for_log(keypad(code=""))["IAS_KEYPAD"]["Last"]["Code"] == ""


@pytest.mark.parametrize("device", [
    {"Model": "TS0601"}, {"IAS_KEYPAD": {}}, {"IAS_KEYPAD": {"Current": {}}}, {"IAS_KEYPAD": ""}, {}, None, "text"])
def test_other_records_are_given_as_they_are(device):
    assert device_for_log(device) == device


@pytest.mark.parametrize("wrap", [dict, ThreadSafeDeviceDict])
def test_the_whole_list(wrap):
    logged = devices_for_log(wrap({"1859": keypad(), "0000": {"Status": ""}}))
    assert FAKE_CODE not in str(logged)
    assert logged["0000"] == {"Status": ""}
    assert list(logged) == ["1859", "0000"]


def test_the_text_database_loader_does_not_log_the_code():
    """A record which cannot be read was logged as it is, in an Error."""
    _run(
        """
        import pathlib, tempfile
        good = "{'Version': '3', 'Status': 'inDB', 'IEEE': '0015bc0000000001', 'IAS_KEYPAD': {'Last': {'Code': 'fake-code'}}}"
        calls = []
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "DeviceList-1.txt"
            path.write_text("'1859' : %s\\n'aaaa' : %s\\n'bbbb' : %s\\n" % (good, good[:-1], good.replace("'3'", "1/0")))
            p = make_plugin(folder, {})
            p.log.logging = lambda module, level, message, nwkid=None, context=None: calls.append((level, str(message)))
            p.pluginconf.pluginConf["resetPluginDS"] = False

            # Already known under another short id: "Not Loading ... as no existing IEEE"
            database.Modules.tools.DeviceExist = lambda *args: True
            database.loadTxtDatabase(p, str(path))
            database.CheckDeviceList(p, "cccc", good[:-1])

        errors = [message for level, message in calls if level == "Error"]
        assert "fake-code" not in str(calls), calls
        assert len(errors) == 4, errors
        for key in ("1859", "aaaa", "bbbb", "cccc"):
            assert any(key in message for message in errors), (key, errors)
        """
    )


@pytest.mark.parametrize("text, logged", [
    ("Disarm,fake-code", "Disarm," + MASKED), ("ArmHome,fake,code", "ArmHome," + MASKED),
    ("Disarm,", "Disarm,"), ("Disarm", "Disarm")])
def test_the_keypad_text(text, logged):
    assert keypad_text_for_log(text) == logged


def test_the_widget_gets_the_code_and_the_update_logs_do_not():
    """UpdateDevice is logged without any debug: plugin log and Domoticz log."""
    _run(
        """
        import Modules.readAttributes  # noqa: F401  (first, avoids a circular import)
        import Modules.domoMaj as domoMaj
        import Modules.domoTools as domoTools

        domoMaj.retreive_device_unit = lambda *args: 1
        domoMaj.domo_read_nValue_sValue = lambda *args: (0, "")
        domoMaj.domo_read_SwitchType_SubType_Type = lambda *args: (0, 19, 243)
        domoMaj.RetreiveSignalLvlBattery = lambda *args: (12, 100)
        domoTools.domo_read_BatteryLevel = lambda *args: 100
        domoTools.domo_read_TimedOut = lambda *args: 0
        domoTools.domo_read_Color = lambda *args: ""
        domoTools.domo_read_nValue_sValue = lambda *args: (0, "")
        domoTools.domo_read_Name = lambda *args: "keypad text"
        domoTools.domo_update_api = MagicMock()
        domoTools.domoticz_log_api = MagicMock()

        calls = []
        p = types.SimpleNamespace(
            IEEE2NWK={"0015bc0000000001": "1859"}, ListOfDevices={"1859": {}},
            pluginconf=types.SimpleNamespace(pluginConf={"logDeviceUpdate": 1, "forceSwitchSelectorPushButton": 0}),
            log=types.SimpleNamespace(logging=lambda module, level, message, *args: calls.append((module, level, message)),
                                      is_hidden_by_strict=lambda nwkid: False))

        def update(WidgetType, ClusterType, value):
            calls.clear()
            domoTools.domoticz_log_api.reset_mock()
            domoMaj._domo_maj_one_cluster_type_entry(
                p, {}, "1859", "2c", "0015bc0000000001", "KEPZB-110", ClusterType, [], "0501", value, "", "", "2c", "937", WidgetType)
            assert domoTools.domo_update_api.call_args.args[5] == value, domoTools.domo_update_api.call_args
            logs = [m for _, level, m in calls if level != "Debug"]
            logs += [m for _, _, m in calls if m.startswith(("update_domoticz_widget", "--->  [Unit"))]
            logs += [str(call.args[0]) for call in domoTools.domoticz_log_api.call_args_list]
            assert len(logs) == 4, logs
            return logs

        for message in update("KeypadText", "IAS_ACE", "Disarm,fake-code"):
            assert "fake-code" not in message and "0:Disarm,****" in message, message

        # The other widgets are logged with their value
        for message in update("TextStatus", "TextStatus", "some text"):
            assert "0:some text" in message, message
        """
    )


def logs_of_a_raw_record(tree):
    """The log calls which carry a whole record, or ListOfDevices, not given by tools_log."""
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and ast.unparse(node.func).endswith((".logging", ".Debug", ".Log", ".Error", ".Status"))):
            continue
        masked = sum(
            len(whole_device_data(call)) for call in ast.walk(node)
            if isinstance(call, ast.Call) and ast.unparse(call.func) in ("device_for_log", "devices_for_log"))
        if len(whole_device_data(node)) > masked:
            yield node


def test_every_log_of_a_record_is_masked():
    found = [
        "%s:%s" % (path.relative_to(ROOT), node.lineno)
        for path in SOURCES
        for node in logs_of_a_raw_record(ast.parse(path.read_text(encoding="utf-8")))
    ]
    assert found == []


@pytest.mark.parametrize("source, refused", [
    ("self.log.logging('x', 'Debug', str(self.ListOfDevices[nwkid]))", 1),
    ("self.log.logging('x', 'Debug', f'{self.ListOfDevices}')", 1),
    ("self.log.logging('x', 'Debug', '%s %s' % (device_for_log(self.ListOfDevices[a]), self.ListOfDevices[b]))", 1),
    ("self.log.logging('x', 'Debug', '%s' % device_for_log(self.ListOfDevices[nwkid]))", 0),
    ("self.log.logging('x', 'Debug', self.ListOfDevices[nwkid]['Model'])", 0),
])
def test_the_check_itself(source, refused):
    assert len(list(logs_of_a_raw_record(ast.parse(source)))) == refused

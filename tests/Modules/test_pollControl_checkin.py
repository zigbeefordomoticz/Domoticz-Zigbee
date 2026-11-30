"""
tests/Modules/test_pollControl_checkin.py
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Unit tests for the answer to a Poll Control (0x0020) Check-in, in
Modules/pollControl.py receive_poll_cluster().

- While the device is being paired (interview, then one fast-poll period after
  provisioning): a Check-in Response asking for that period of fast polling, no stop.
  The period is the device Param "PairingFastPollTimeout", else the plugin setting of
  the same name, else 1008 s. 0 disables it.
- After pairing, as ZHA does: a Check-in Response asking for 2 s of fast polling,
  Set Long Poll Interval 6 s (not for IKEA, nor Legrand remotes), then Fast Poll Stop.

The module is imported in isolation against minimal stubs so no Domoticz framework or
radio backend is required.

Run with:
    pytest tests/Modules/test_pollControl_checkin.py -v
"""

import sys
import time
import types
from unittest.mock import MagicMock

import pytest

LEGRAND_REMOTE = "Remote switch"

# Only what Modules/pollControl.py imports at module level.
_POLL_DEPS = {
    "Modules.basicOutputs": dict(raw_APS_request=MagicMock()),
    "Modules.tools": dict(get_and_inc_ZCL_SQN=MagicMock(return_value="a0"), get_device_config_param=MagicMock(return_value=None)),
    "Modules.zigateConsts": dict(LEGRAND_REMOTES=(LEGRAND_REMOTE,)),
}


def _make_stub(name, **attrs):
    mod = types.ModuleType(name)
    for key, value in attrs.items():
        setattr(mod, key, value)
    return mod


@pytest.fixture(scope="module")
def poll():
    """Load pollControl from its file path, with its imports stubbed."""
    import importlib.util
    import pathlib

    module_path = pathlib.Path(__file__).parents[2] / "Modules" / "pollControl.py"

    saved = {name: sys.modules.pop(name, None) for name in _POLL_DEPS}
    for name, attrs in _POLL_DEPS.items():
        sys.modules[name] = _make_stub(name, **attrs)

    spec = importlib.util.spec_from_file_location("Modules.pollControl", module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    yield module

    for name in _POLL_DEPS:
        sys.modules.pop(name, None)
        if saved.get(name) is not None:
            sys.modules[name] = saved[name]


class _FakeSelf:
    def __init__(self, device, plugin_conf=None):
        self.ListOfDevices = {"abcd": device}
        self.pluginconf = types.SimpleNamespace(pluginConf=dict(plugin_conf or {}))
        self.log = types.SimpleNamespace(logging=MagicMock())


def _sent(poll, monkeypatch):
    """Capture raw_APS_request and give the plugin's own commands SQN a0, a1, ..."""
    sent = MagicMock()
    monkeypatch.setattr(poll, "raw_APS_request", sent)
    sqns = iter("%02x" % n for n in range(0xA0, 0xB0))
    monkeypatch.setattr(poll, "get_and_inc_ZCL_SQN", lambda self, nwkid: next(sqns))
    monkeypatch.setattr(poll, "get_device_config_param", lambda self, nwkid, key: self.ListOfDevices.get(nwkid, {}).get("Param", {}).get(key))
    # raw_APS_request(self, nwkid, ep, cluster, profile, payload)
    return lambda: [call.args[5] for call in sent.call_args_list]


def _checkin(poll, monkeypatch, device, plugin_conf=None, plugin=None):
    """Deliver a Check-in (sqn f0) from abcd/01 and return the payloads sent back."""
    payloads = _sent(poll, monkeypatch)
    plugin = plugin or _FakeSelf(device, plugin_conf)
    poll.receive_poll_cluster(plugin, "abcd", "01", "0020", "0000", "01", "f0", None, "00", "")
    return payloads()


def _paired_long_ago(poll, **device):
    return dict(device, PairingInProgress=False, PairingTime=time.time() - poll.PAIRING_FAST_POLL_DEFAULT - 1)


def _provisioned(seconds_ago, **device):
    return dict(device, PairingInProgress=False, PairingTime=time.time() - seconds_ago)


# Check-in Response: frame control 11, sqn f0 (the device's), command 00, StartFastPolling, FastPollTimeout (LE)
PAIRING_FAST_POLL = "11f00001c00f"  # fast poll for 0x0FC0 quarter-seconds (1008 s)
SHORT_FAST_POLL = "11f000010800"  # fast poll for 8 quarter-seconds (2 s)
# Commands the plugin starts itself: frame control 11, own sqn, command
SET_LONG_POLL_6S = "11a00218000000"  # Set Long Poll Interval, uint32 LE 24 quarter-seconds
STOP_AFTER_LONG_POLL = "11a101"  # Fast Poll Stop
STOP = "11a001"


class TestDuringPairing:

    def test_interview_in_progress_asks_for_long_fast_poll(self, poll, monkeypatch):
        assert _checkin(poll, monkeypatch, {"PairingInProgress": True}) == [PAIRING_FAST_POLL]

    def test_just_provisioned_asks_for_long_fast_poll(self, poll, monkeypatch):
        device = {"PairingInProgress": False, "PairingTime": time.time() - 60}
        assert _checkin(poll, monkeypatch, device) == [PAIRING_FAST_POLL]

    def test_legrand_remote_gets_a_stop_right_away(self, poll, monkeypatch):
        device = {"Model": LEGRAND_REMOTE, "PairingInProgress": True}
        assert _checkin(poll, monkeypatch, device) == [PAIRING_FAST_POLL, STOP]

    def test_default_period_is_0x0fc0_quarter_seconds(self, poll):
        assert poll.PAIRING_FAST_POLL_DEFAULT * 4 == 0x0FC0


class TestPairingFastPollSetting:
    """Device Param "PairingFastPollTimeout", else the plugin setting, else 1008 s."""

    PARAM = "PairingFastPollTimeout"

    def test_plugin_setting_sets_timeout_and_window(self, poll, monkeypatch):
        # 120 s = 480 quarter-seconds = 0x01E0
        assert _checkin(poll, monkeypatch, _provisioned(60), {self.PARAM: 120}) == ["11f00001e001"]
        assert _checkin(poll, monkeypatch, _provisioned(130), {self.PARAM: 120}) == [SHORT_FAST_POLL, SET_LONG_POLL_6S, STOP_AFTER_LONG_POLL]

    def test_device_param_wins_over_plugin_setting(self, poll, monkeypatch):
        # 300 s = 1200 quarter-seconds = 0x04B0
        device = _provisioned(200, Param={self.PARAM: 300})
        assert _checkin(poll, monkeypatch, device, {self.PARAM: 120}) == ["11f00001b004"]

    def test_device_param_as_text(self, poll, monkeypatch):
        device = _provisioned(60, Param={self.PARAM: "300"})
        assert _checkin(poll, monkeypatch, device) == ["11f00001b004"]

    def test_zero_disables_fast_poll_while_pairing(self, poll, monkeypatch):
        device = {"PairingInProgress": True, "Param": {self.PARAM: 0}}
        assert _checkin(poll, monkeypatch, device, {self.PARAM: 1008}) == [SHORT_FAST_POLL, SET_LONG_POLL_6S, STOP_AFTER_LONG_POLL]

    def test_maximum_fits_the_uint16(self, poll, monkeypatch):
        # 16383 s = 65532 quarter-seconds = 0xFFFC
        assert _checkin(poll, monkeypatch, {"PairingInProgress": True}, {self.PARAM: 16383}) == ["11f00001fcff"]

    def test_bad_device_param_falls_back_to_plugin_setting_and_is_logged(self, poll, monkeypatch):
        plugin = _FakeSelf(_provisioned(60, Param={self.PARAM: "abc"}), {self.PARAM: 120})
        assert _checkin(poll, monkeypatch, None, plugin=plugin) == ["11f00001e001"]
        logged = [call.args for call in plugin.log.logging.call_args_list if call.args[1] == "Log"]
        assert len(logged) == 1 and "'abc'" in logged[0][2]

    def test_out_of_range_plugin_setting_falls_back_to_default(self, poll, monkeypatch):
        assert _checkin(poll, monkeypatch, {"PairingInProgress": True}, {self.PARAM: 20000}) == [PAIRING_FAST_POLL]

    def test_boolean_is_not_a_period(self, poll, monkeypatch):
        device = {"PairingInProgress": True, "Param": {self.PARAM: True}}
        assert _checkin(poll, monkeypatch, device) == [PAIRING_FAST_POLL]


class TestAfterPairing:
    """As ZHA: short fast poll, long poll interval 6 s, Fast Poll Stop."""

    def test_short_fast_poll_long_poll_then_stop(self, poll, monkeypatch):
        device = _paired_long_ago(poll, Manufacturer="1286", Model="SNZB-02B")
        assert _checkin(poll, monkeypatch, device) == [SHORT_FAST_POLL, SET_LONG_POLL_6S, STOP_AFTER_LONG_POLL]

    def test_no_pairing_record_is_after_pairing(self, poll, monkeypatch):
        """Devices paired before PairingTime existed."""
        assert _checkin(poll, monkeypatch, {}) == [SHORT_FAST_POLL, SET_LONG_POLL_6S, STOP_AFTER_LONG_POLL]

    def test_unusable_pairing_time_is_after_pairing(self, poll, monkeypatch):
        assert _checkin(poll, monkeypatch, {"PairingTime": "garbage"}) == [SHORT_FAST_POLL, SET_LONG_POLL_6S, STOP_AFTER_LONG_POLL]

    def test_ikea_long_poll_interval_left_alone(self, poll, monkeypatch):
        device = _paired_long_ago(poll, Manufacturer="117c", Model="TRADFRI remote control")
        assert _checkin(poll, monkeypatch, device) == [SHORT_FAST_POLL, STOP]

    def test_legrand_remote_long_poll_interval_left_alone(self, poll, monkeypatch):
        device = _paired_long_ago(poll, Manufacturer="1021", Model=LEGRAND_REMOTE)
        assert _checkin(poll, monkeypatch, device) == [SHORT_FAST_POLL, STOP]


class TestEncoders:

    def test_set_long_poll_interval_is_uint32_little_endian(self, poll, monkeypatch):
        payloads = _sent(poll, monkeypatch)
        poll.poll_set_long_poll_interval(_FakeSelf({}), "c5", "abcd", "01", NewLongPollInterval=0x12345678)
        assert payloads() == ["11c50278563412"]


class TestOtherCommands:

    def test_non_checkin_command_sends_nothing(self, poll, monkeypatch):
        payloads = _sent(poll, monkeypatch)
        poll.receive_poll_cluster(_FakeSelf({"PairingInProgress": True}), "abcd", "01", "0020", "0000", "01", "f0", None, "0b", "")
        assert payloads() == []

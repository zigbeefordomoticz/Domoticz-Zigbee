"""
tests/Modules/test_pollControl_checkin.py
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Unit tests for the Check-in Response sent by receive_poll_cluster(), in
Modules/pollControl.py.

A sleepy device bound to Poll Control (0x0020) sends a Check-in, and the reply
tells it whether to start fast polling. Fast polling keeps its radio on, so it is
only asked for while the device is being paired (interview, then one fast-poll
period after provisioning). Afterwards the reply declines fast polling.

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
    def __init__(self, device):
        self.ListOfDevices = {"abcd": device}
        self.log = types.SimpleNamespace(logging=MagicMock())


def _checkin(poll, monkeypatch, device):
    """Deliver a Check-in from abcd/01 and return the payloads sent back."""
    sent = MagicMock()
    monkeypatch.setattr(poll, "raw_APS_request", sent)
    poll.receive_poll_cluster(_FakeSelf(device), "abcd", "01", "0020", "0000", "01", "f0", None, "00", "")
    # raw_APS_request(self, nwkid, ep, cluster, profile, payload)
    return [call.args[5] for call in sent.call_args_list]


# Check-in Response: frame control 11, sqn f0, command 00, StartFastPolling, FastPollTimeout (LE)
FAST_POLL = "11f00001c00f"  # start fast polling for 0x0FC0 quarter-seconds
NO_FAST_POLL = "11f000000000"


class TestCheckinResponse:

    def test_interview_in_progress_asks_for_fast_poll(self, poll, monkeypatch):
        assert _checkin(poll, monkeypatch, {"PairingInProgress": True}) == [FAST_POLL]

    def test_just_provisioned_asks_for_fast_poll(self, poll, monkeypatch):
        device = {"PairingInProgress": False, "PairingTime": time.time() - 60}
        assert _checkin(poll, monkeypatch, device) == [FAST_POLL]

    def test_paired_long_ago_declines_fast_poll(self, poll, monkeypatch):
        device = {"PairingInProgress": False, "PairingTime": time.time() - poll.PAIRING_FAST_POLL_WINDOW - 1}
        assert _checkin(poll, monkeypatch, device) == [NO_FAST_POLL]

    def test_no_pairing_record_declines_fast_poll(self, poll, monkeypatch):
        """Devices paired before PairingTime existed, or loaded from the database."""
        assert _checkin(poll, monkeypatch, {}) == [NO_FAST_POLL]

    def test_unusable_pairing_time_declines_fast_poll(self, poll, monkeypatch):
        assert _checkin(poll, monkeypatch, {"PairingTime": "garbage"}) == [NO_FAST_POLL]

    def test_window_is_one_fast_poll_period(self, poll):
        assert poll.PAIRING_FAST_POLL_WINDOW == poll.FAST_POLL_TIMEOUT // 4 == 1008


class TestLegrandRemotes:
    """Legrand remotes get a Fast Poll Stop right after a fast-poll reply, never after a refusal."""

    def test_pairing_sends_fast_poll_then_stop(self, poll, monkeypatch):
        device = {"Model": LEGRAND_REMOTE, "PairingInProgress": True}
        assert _checkin(poll, monkeypatch, device) == [FAST_POLL, "11f101"]

    def test_after_pairing_sends_refusal_only(self, poll, monkeypatch):
        device = {"Model": LEGRAND_REMOTE, "PairingTime": time.time() - 5000}
        assert _checkin(poll, monkeypatch, device) == [NO_FAST_POLL]


class TestOtherCommands:

    def test_non_checkin_command_sends_nothing(self, poll, monkeypatch):
        sent = MagicMock()
        monkeypatch.setattr(poll, "raw_APS_request", sent)
        poll.receive_poll_cluster(_FakeSelf({"PairingInProgress": True}), "abcd", "01", "0020", "0000", "01", "f0", None, "0b", "")
        sent.assert_not_called()

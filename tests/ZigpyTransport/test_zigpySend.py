#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests for Classes/ZigpyTransport/zigpySend.py

Covers:
  - properyly_display_data         (formatting helper)
  - log_exception                  (structured logging)
  - check_transport_readiness      (per-radio readiness)
  - cleanup_unused_concurrency_state
  - handle_transport_result        (reachability + ACK/NACK forwarding)
  - push_APS_ACK_NACKto_plugin     (0x8011 frame forwarding)
  - _get_destination               (address-mode routing)
  - send_broadcast_command         (app.broadcast wrapper)
  - send_multicast_command         (app.mrequest wrapper)
  - zigpy_request                  (APS encryption of the Keep-Alive cluster)
  - zigpy_request, transport_request (Keep-Alive answers logged under the KeepAlive debug flag)
  - zigpy_request                  (no application: issue #2325)
"""

import asyncio
import contextlib
import queue
import unittest
from unittest.mock import AsyncMock, MagicMock, patch, call


# ---------------------------------------------------------------------------
# Helper
# ---------------------------------------------------------------------------

def run(coro):
    loop = asyncio.new_event_loop()
    try:
        return loop.run_until_complete(coro)
    finally:
        loop.close()


def make_transport():
    t = MagicMock()
    t.log = MagicMock()
    t.log.logging = MagicMock()
    t.app         = MagicMock()
    t._radiomodule = "znp"
    t.forwarder_queue = queue.Queue()
    t.statistics  = MagicMock()
    t.statistics._APSAck = 0
    t.statistics._APSNck = 0
    t.statistics._sent   = 0
    t.statistics._ackKO  = 0
    t._concurrent_requests_semaphores_list = {}
    t._currently_waiting_requests_list     = {}
    t._currently_not_reachable             = []
    t._not_reachable_dropped = {}
    t._last_send_failure = {}
    t._last_hops = {}
    t.pluginconf  = MagicMock()
    t.pluginconf.pluginConf = {"ForceAPSAck": False}
    return t


# ===========================================================================
# properyly_display_data
# ===========================================================================

class TestProperlyDisplayData(unittest.TestCase):

    def test_returns_string(self):
        from Classes.ZigpyTransport.zigpySend import properyly_display_data
        result = properyly_display_data({"key": 255})
        self.assertIsInstance(result, str)

    def test_formats_known_keys_as_hex(self):
        from Classes.ZigpyTransport.zigpySend import properyly_display_data
        # "Profile" and "Cluster" are formatted as 4-digit hex; "TargetEp" as 2-digit hex
        result = properyly_display_data({"Profile": 0x0104, "TargetEp": 0x01})
        self.assertIn("0104", result)
        self.assertIn("01", result)

    def test_handles_empty_dict(self):
        from Classes.ZigpyTransport.zigpySend import properyly_display_data
        result = properyly_display_data({})
        self.assertIsInstance(result, str)

    def test_non_int_values_are_included(self):
        from Classes.ZigpyTransport.zigpySend import properyly_display_data
        result = properyly_display_data({"name": "hello"})
        self.assertIn("hello", result)


# ===========================================================================
# log_exception
# ===========================================================================

class TestLogException(unittest.TestCase):

    def test_logs_at_error_level(self):
        from Classes.ZigpyTransport.zigpySend import log_exception
        t = make_transport()
        log_exception(t, "DeliveryError", Exception("boom"), "RAW-COMMAND", {})
        calls = t.log.logging.call_args_list
        levels = [c.args[1] for c in calls]
        self.assertIn("Error", levels)

    def test_includes_exception_name_in_output(self):
        from Classes.ZigpyTransport.zigpySend import log_exception
        t = make_transport()
        log_exception(t, "TimeoutError", Exception("timeout"), "SEND", {})
        all_text = " ".join(str(c) for c in t.log.logging.call_args_list)
        self.assertIn("TimeoutError", all_text)


# ===========================================================================
# check_transport_readiness
# ===========================================================================

class TestCheckTransportReadiness(unittest.TestCase):

    def test_ezsp_always_ready(self):
        from Classes.ZigpyTransport.zigpySend import check_transport_readiness
        t = make_transport()
        t._radiomodule = "ezsp"
        self.assertTrue(check_transport_readiness(t))

    def test_deconz_always_ready(self):
        from Classes.ZigpyTransport.zigpySend import check_transport_readiness
        t = make_transport()
        t._radiomodule = "deCONZ"
        self.assertTrue(check_transport_readiness(t))

    def test_blz_always_ready(self):
        from Classes.ZigpyTransport.zigpySend import check_transport_readiness
        t = make_transport()
        t._radiomodule = "blz"
        self.assertTrue(check_transport_readiness(t))

    def test_znp_ready_when_znp_handle_set(self):
        from Classes.ZigpyTransport.zigpySend import check_transport_readiness
        t = make_transport()
        t._radiomodule = "znp"
        t.app._znp = MagicMock()  # non-None
        self.assertTrue(check_transport_readiness(t))

    def test_znp_not_ready_when_znp_handle_none(self):
        from Classes.ZigpyTransport.zigpySend import check_transport_readiness
        t = make_transport()
        t._radiomodule = "znp"
        t.app._znp = None
        self.assertFalse(check_transport_readiness(t))

    def test_unknown_radio_returns_false(self):
        from Classes.ZigpyTransport.zigpySend import check_transport_readiness
        t = make_transport()
        t._radiomodule = "unknown_radio"
        self.assertFalse(check_transport_readiness(t))


# ===========================================================================
# cleanup_unused_concurrency_state
# ===========================================================================

class TestCleanupUnusedConcurrencyState(unittest.TestCase):

    def _make_semaphore(self, value):
        """Return an asyncio.Semaphore created inside a temporary event loop."""
        loop = asyncio.new_event_loop()
        try:
            return loop.run_until_complete(self._create_semaphore(value))
        finally:
            loop.close()

    @staticmethod
    async def _create_semaphore(value):
        return asyncio.Semaphore(value)

    def test_removes_idle_entries(self):
        from Classes.ZigpyTransport.zigpySend import (
            cleanup_unused_concurrency_state,
            MAX_CONCURRENT_REQUESTS_PER_DEVICE,
        )
        t = make_transport()
        ieee = "aa:bb:cc:dd:ee:ff:00:11"
        sem = self._make_semaphore(MAX_CONCURRENT_REQUESTS_PER_DEVICE)
        t._concurrent_requests_semaphores_list = {ieee: sem}
        t._currently_waiting_requests_list     = {ieee: 0}
        cleanup_unused_concurrency_state(t)
        self.assertNotIn(ieee, t._concurrent_requests_semaphores_list)

    def test_keeps_entries_with_waiting_requests(self):
        from Classes.ZigpyTransport.zigpySend import (
            cleanup_unused_concurrency_state,
            MAX_CONCURRENT_REQUESTS_PER_DEVICE,
        )
        t = make_transport()
        ieee = "aa:bb:cc:dd:ee:ff:00:11"
        sem = self._make_semaphore(MAX_CONCURRENT_REQUESTS_PER_DEVICE)
        t._concurrent_requests_semaphores_list = {ieee: sem}
        t._currently_waiting_requests_list     = {ieee: 2}  # still waiting
        cleanup_unused_concurrency_state(t)
        self.assertIn(ieee, t._concurrent_requests_semaphores_list)

    def test_empty_state_is_noop(self):
        from Classes.ZigpyTransport.zigpySend import cleanup_unused_concurrency_state
        t = make_transport()
        # Should not raise
        cleanup_unused_concurrency_state(t)
        self.assertEqual(t._concurrent_requests_semaphores_list, {})


# ===========================================================================
# handle_transport_result
# ===========================================================================

class TestHandleTransportResult(unittest.TestCase):

    def test_noop_when_ack_disabled(self):
        from Classes.ZigpyTransport.zigpySend import handle_transport_result
        t = make_transport()
        handle_transport_result(t, "fn", "0006", 1, 0x00,
                                ack_is_disable=True,
                                extended_timeout=False,
                                _ieee="aa:bb", _nwkid="1234", lqi=255)
        self.assertEqual(t.forwarder_queue.qsize(), 0)

    def test_success_removes_from_not_reachable(self):
        from Classes.ZigpyTransport.zigpySend import handle_transport_result
        t = make_transport()
        ieee = "aa:bb:cc:dd:ee:ff:00:11"
        t._currently_not_reachable = [ieee]
        with patch("Classes.ZigpyTransport.zigpySend.push_APS_ACK_NACKto_plugin"):
            handle_transport_result(t, "fn", "0006", 1, 0x00,
                                    ack_is_disable=False,
                                    extended_timeout=False,
                                    _ieee=ieee, _nwkid="1234", lqi=255)
        self.assertNotIn(ieee, t._currently_not_reachable)

    def test_failure_adds_to_not_reachable(self):
        from Classes.ZigpyTransport.zigpySend import handle_transport_result
        t = make_transport()
        ieee = "aa:bb:cc:dd:ee:ff:00:11"
        t._currently_not_reachable = []
        with patch("Classes.ZigpyTransport.zigpySend.push_APS_ACK_NACKto_plugin"):
            handle_transport_result(t, "fn", "0006", 1, 0x01,  # non-zero = failure
                                    ack_is_disable=False,
                                    extended_timeout=False,
                                    _ieee=ieee, _nwkid="1234", lqi=255)
        self.assertIn(ieee, t._currently_not_reachable)

    def test_duplicate_failure_not_duplicated(self):
        from Classes.ZigpyTransport.zigpySend import handle_transport_result
        t = make_transport()
        ieee = "aa:bb:cc:dd:ee:ff:00:11"
        t._currently_not_reachable = [ieee]  # already there
        with patch("Classes.ZigpyTransport.zigpySend.push_APS_ACK_NACKto_plugin"):
            handle_transport_result(t, "fn", "0006", 1, 0x01,
                                    ack_is_disable=False,
                                    extended_timeout=False,
                                    _ieee=ieee, _nwkid="1234", lqi=255)
        self.assertEqual(t._currently_not_reachable.count(ieee), 1)


# ===========================================================================
# push_APS_ACK_NACKto_plugin
# ===========================================================================

class TestPushApsAckNack(unittest.TestCase):

    def test_coordinator_nwkid_is_skipped(self):
        from Classes.ZigpyTransport.zigpySend import push_APS_ACK_NACKto_plugin
        t = make_transport()
        push_APS_ACK_NACKto_plugin(t, "0000", "0006", 1, 0x00, 255)
        self.assertEqual(t.forwarder_queue.qsize(), 0)

    def test_ack_increments_statistics(self):
        from Classes.ZigpyTransport.zigpySend import push_APS_ACK_NACKto_plugin
        t = make_transport()
        with patch("Classes.ZigpyTransport.zigpySend.build_plugin_8011_frame_content",
                   return_value=b"\x80\x11"):
            push_APS_ACK_NACKto_plugin(t, "1234", "0006", 1, 0x00, 255)
        self.assertEqual(t.statistics._APSAck, 1)
        self.assertEqual(t.statistics._APSNck, 0)

    def test_nack_increments_statistics(self):
        from Classes.ZigpyTransport.zigpySend import push_APS_ACK_NACKto_plugin
        t = make_transport()
        with patch("Classes.ZigpyTransport.zigpySend.build_plugin_8011_frame_content",
                   return_value=b"\x80\x11"):
            push_APS_ACK_NACKto_plugin(t, "1234", "0006", 1, 0xA1, 255)
        self.assertEqual(t.statistics._APSNck, 1)
        self.assertEqual(t.statistics._APSAck, 0)

    def test_frame_pushed_to_forwarder_queue(self):
        from Classes.ZigpyTransport.zigpySend import push_APS_ACK_NACKto_plugin
        t = make_transport()
        frame = b"\x80\x11\x00"
        with patch("Classes.ZigpyTransport.zigpySend.build_plugin_8011_frame_content",
                   return_value=frame):
            push_APS_ACK_NACKto_plugin(t, "1234", "0006", 1, 0x00, 255)
        self.assertEqual(t.forwarder_queue.get_nowait(), frame)


# ===========================================================================
# _get_destination
# ===========================================================================

class TestGetDestination(unittest.TestCase):

    def test_broadcast_address_returns_broadcast(self):
        from Classes.ZigpyTransport.zigpySend import _get_destination
        t = make_transport()
        dest, kind = _get_destination(t, "FFFF", 0x02, 0x0104, "0006", 1, 1, 0, b"")
        self.assertEqual(kind, "Broadcast")
        self.assertEqual(dest, 0xFFFF)

    def test_addressmode_01_returns_multicast(self):
        from Classes.ZigpyTransport.zigpySend import _get_destination
        t = make_transport()
        dest, kind = _get_destination(t, "1234", 0x01, 0x0104, "0006", 1, 1, 0, b"")
        self.assertEqual(kind, "Multicast")

    def test_addressmode_02_returns_unicast(self):
        from Classes.ZigpyTransport.zigpySend import _get_destination
        import zigpy.types as zt
        t = make_transport()
        mock_device = MagicMock()
        t.app.get_device = MagicMock(return_value=mock_device)
        dest, kind = _get_destination(t, "1234", 0x02, 0x0104, "0006", 1, 1, 0, b"")
        self.assertEqual(kind, "Unicast")
        self.assertIs(dest, mock_device)

    def test_addressmode_02_device_not_found_returns_none(self):
        from Classes.ZigpyTransport.zigpySend import _get_destination
        t = make_transport()
        t.app.get_device = MagicMock(side_effect=KeyError("unknown nwk"))
        dest, kind = _get_destination(t, "1234", 0x02, 0x0104, "0006", 1, 1, 0, b"")
        self.assertEqual(kind, "Unicast")
        self.assertIsNone(dest)

    def test_invalid_addressmode_returns_none_none(self):
        from Classes.ZigpyTransport.zigpySend import _get_destination
        t = make_transport()
        dest, kind = _get_destination(t, "1234", 0xFF, 0x0104, "0006", 1, 1, 0, b"")
        self.assertIsNone(dest)
        self.assertIsNone(kind)


# ===========================================================================
# send_broadcast_command
# ===========================================================================

class TestSendBroadcastCommand(unittest.TestCase):

    def test_calls_app_broadcast_and_returns_result(self):
        from Classes.ZigpyTransport.zigpySend import send_broadcast_command
        t = make_transport()
        t.app.broadcast = AsyncMock(return_value=(0x00, "ok"))
        with patch("Classes.ZigpyTransport.zigpySend.asyncio.sleep", new=AsyncMock()):
            result, msg = run(send_broadcast_command(t, 0x0104, "0006", 1, 1, 0, b"\x01"))
        self.assertEqual(result, 0x00)
        t.app.broadcast.assert_called_once()


# ===========================================================================
# send_multicast_command
# ===========================================================================

class TestSendMulticastCommand(unittest.TestCase):

    def test_calls_app_mrequest(self):
        from Classes.ZigpyTransport.zigpySend import send_multicast_command
        t = make_transport()
        t.app.mrequest = AsyncMock(return_value=(0x00, ""))
        with patch("Classes.ZigpyTransport.zigpySend.asyncio.sleep", new=AsyncMock()):
            result, msg = run(send_multicast_command(t, "0005", 0x0104, "0006", 1, 0, b"\x01"))
        t.app.mrequest.assert_called_once()
        self.assertEqual(result, 0x00)


# ===========================================================================
# zigpy_request — APS encryption
# ===========================================================================

class TestZigpyRequestApsEncryption(unittest.TestCase):
    """ZCL r8 3.18.4: the Keep-Alive Read Attributes Response must be APS encrypted (issue #2324)."""

    def _tx_options(self, profile, cluster, ack_is_disable=False):
        from Classes.ZigpyTransport import zigpySend
        t = make_transport()
        t.app.send_packet = AsyncMock()
        t.app.config = {zigpySend.zigpy.config.CONF_SOURCE_ROUTING: False}
        with patch.object(zigpySend.t, "ZigbeePacket") as packet, \
                patch.object(zigpySend.t, "AddrModeAddress"), \
                patch.object(zigpySend.t, "SerializableBytes"):
            run(zigpySend.zigpy_request(t, MagicMock(), profile, cluster, 1, 1, 5, b"\x18\x05\x01",
                                        ack_is_disable=ack_is_disable))
        t.app.send_packet.assert_awaited_once()
        return packet.call_args.kwargs["tx_options"]

    def test_keep_alive_is_encrypted_and_acked(self):
        import zigpy.types as zt
        self.assertEqual(self._tx_options(0x0104, 0x0025),
                         zt.TransmitOptions.ACK | zt.TransmitOptions.APS_Encryption)

    def test_keep_alive_is_encrypted_without_ack(self):
        import zigpy.types as zt
        self.assertEqual(self._tx_options(0x0104, 0x0025, ack_is_disable=True),
                         zt.TransmitOptions.APS_Encryption)

    def test_other_clusters_are_not(self):
        import zigpy.types as zt
        for cluster in (0x0000, 0x0006, 0x000a, 0x0019, 0x0500):
            self.assertEqual(self._tx_options(0x0104, cluster), zt.TransmitOptions.ACK)

    def test_zdo_cluster_with_the_same_id_is_not(self):
        import zigpy.types as zt
        self.assertEqual(self._tx_options(0x0000, 0x0025), zt.TransmitOptions.ACK)


# ===========================================================================
# KeepAlive debug flag
# ===========================================================================

class TestKeepAliveDebugFlag(unittest.TestCase):

    def _keep_alive_logs(self, profile, cluster, send_error=None):
        from Classes.ZigpyTransport import zigpySend
        t = make_transport()
        t.app.send_packet = AsyncMock(side_effect=send_error)
        t.app.config = {zigpySend.zigpy.config.CONF_SOURCE_ROUTING: False}
        device = MagicMock()
        device.nwk.serialize.return_value = b"\x34\x12"
        with patch.object(zigpySend.t, "ZigbeePacket"), \
                patch.object(zigpySend.t, "AddrModeAddress"), \
                patch.object(zigpySend.t, "SerializableBytes"):
            run(zigpySend.zigpy_request(t, device, profile, cluster, 1, 1, 5, b"\x18\x05\x01", ack_is_disable=False))
        return [c.args for c in t.log.logging.call_args_list if c.args[0] == "KeepAlive"]

    def test_answer_sent_is_logged_with_the_nwkid(self):
        logs = self._keep_alive_logs(0x0104, 0x0025)
        self.assertEqual(len(logs), 1)
        self.assertEqual(logs[0][1], "Debug")
        self.assertIn("AckIsDisable: False", logs[0][2])
        self.assertEqual(logs[0][3], "1234")

    def test_reason_of_a_failure_is_logged(self):
        from Classes.ZigpyTransport import zigpySend
        for error in (zigpySend.zigpy.exceptions.DeliveryError("no link key"), RuntimeError("no link key")):
            logs = self._keep_alive_logs(0x0104, 0x0025, error)
            self.assertEqual(len(logs), 1)
            self.assertIn("ZCL FAILURE: no link key", logs[0][2])

    def test_timeout_is_logged(self):
        self.assertIn("TimeoutError", self._keep_alive_logs(0x0104, 0x0025, asyncio.TimeoutError())[0][2])

    def test_other_traffic_is_not(self):
        self.assertEqual(self._keep_alive_logs(0x0104, 0x0006), [])
        self.assertEqual(self._keep_alive_logs(0x0000, 0x0025), [])

    def test_answer_skipped_for_a_not_reachable_device_is_logged(self):
        from Classes.ZigpyTransport import zigpySend
        t = make_transport()
        device = MagicMock(ieee="00:11")
        device.nwk.serialize.return_value = b"\x34\x12"
        t._currently_not_reachable = ["00:11"]

        @contextlib.asynccontextmanager
        async def waiting(self, destination, sequence):
            t._currently_waiting_requests_list["00:11"] = 1
            yield

        with patch.object(zigpySend, "_limit_concurrency", waiting), \
                patch.object(zigpySend, "check_transport_readiness", return_value=True):
            run(zigpySend.transport_request(t, "fct", device, 0x0104, 0x0025, 1, 1, 5, b""))
        logs = [c.args for c in t.log.logging.call_args_list if c.args[0] == "KeepAlive"]
        self.assertEqual(len(logs), 1)
        self.assertIn("skipped", logs[0][2])


# ===========================================================================
# Not reachable: queued requests of a device being paired are not dropped
# ===========================================================================

IEEE = "aa:bb:cc:dd:ee:ff:00:11"


class TestIsSkippedAsNotReachable(unittest.TestCase):

    def _transport(self, not_reachable, waiting):
        t = make_transport()
        t._currently_not_reachable = [IEEE] if not_reachable else []
        t._currently_waiting_requests_list = {IEEE: waiting}
        return t

    def test_reachable_device_is_not_skipped(self):
        from Classes.ZigpyTransport.zigpySend import is_skipped_as_not_reachable
        self.assertFalse(is_skipped_as_not_reachable(self._transport(False, 3), IEEE, "abcd", 1, False))

    def test_not_reachable_without_queue_is_not_skipped(self):
        from Classes.ZigpyTransport.zigpySend import is_skipped_as_not_reachable
        self.assertFalse(is_skipped_as_not_reachable(self._transport(True, 0), IEEE, "abcd", 1, False))

    def test_not_reachable_with_queue_is_skipped(self):
        from Classes.ZigpyTransport.zigpySend import is_skipped_as_not_reachable
        self.assertTrue(is_skipped_as_not_reachable(self._transport(True, 1), IEEE, "abcd", 1, False))

    def test_not_reachable_with_queue_but_pairing_is_sent(self):
        from Classes.ZigpyTransport.zigpySend import is_skipped_as_not_reachable
        self.assertFalse(is_skipped_as_not_reachable(self._transport(True, 5), IEEE, "abcd", 1, True))


class TestTransportRequestPairing(unittest.TestCase):
    """The case seen on a HEIMAN water sensor: one timeout during its link-key exchange, the queue behind it."""

    def _run(self, pairing):
        from Classes.ZigpyTransport import zigpySend
        t = make_transport()
        t._radiomodule = "ezsp"
        t._currently_not_reachable = [IEEE]
        t.pluginconf.pluginConf = {"ForceAPSAck": False}
        destination = MagicMock()
        destination.ieee = IEEE
        destination.nwk.serialize.return_value = bytes.fromhex("5a9d")
        send = AsyncMock(return_value=0x00)
        real_sleep = asyncio.sleep  # the module's asyncio.sleep is patched below, the scenario must still yield

        async def scenario():
            # Hold the device slot, so that the request below queues behind it like during the pairing
            semaphore = asyncio.Semaphore(zigpySend.MAX_CONCURRENT_REQUESTS_PER_DEVICE)
            t._concurrent_requests_semaphores_list[IEEE] = semaphore
            await semaphore.acquire()
            task = asyncio.ensure_future(zigpySend.transport_request(
                t, "IAS_Zone_enrollment_response", destination, 0x0104, 0x0500, 1, 1, 0x16, b"\x19\x16\x00\x00\x00",
                ack_is_disable=False, pairing=pairing))
            await real_sleep(0)
            self.assertEqual(t._currently_waiting_requests_list[IEEE], 1)
            semaphore.release()
            return await task

        with patch.object(zigpySend, "_send_request", new=send), \
                patch.object(zigpySend.asyncio, "sleep", new=AsyncMock()):
            result = run(scenario())
        return send, result

    def test_queued_request_of_a_pairing_device_is_sent(self):
        send, result = self._run(pairing=True)
        send.assert_awaited_once()
        self.assertEqual(result, 0x00)

    def test_queued_request_of_another_device_is_still_skipped(self):
        send, result = self._run(pairing=False)
        send.assert_not_awaited()
        self.assertIsNone(result)


class TestProcessRawCommandPairing(unittest.TestCase):

    def _data(self, **extra):
        data = {
            "Function": "fn", "timestamp": 0, "Profile": 0x0104, "Cluster": 0x0500, "TargetNwk": 0x9D5A,
            "TargetEp": 1, "SrcEp": 1, "payload": "1001", "AddressMode": 0x02, "RxOnIdle": True,
        }
        data.update(extra)
        return data

    def _pairing_passed(self, data):
        from Classes.ZigpyTransport import zigpySend
        t = make_transport()
        unicast = AsyncMock(return_value=(0x00, ""))
        with patch.object(zigpySend, "_get_destination", return_value=(MagicMock(), "Unicast")), \
                patch.object(zigpySend, "send_unicast_command", new=unicast):
            run(zigpySend.process_raw_command(t, data, AckIsDisable=False, Sqn=1))
        return unicast.call_args.kwargs["pairing"]

    def test_pairing_flag_reaches_the_unicast_send(self):
        self.assertTrue(self._pairing_passed(self._data(Pairing=True)))
        self.assertFalse(self._pairing_passed(self._data(Pairing=False)))

    def test_request_without_the_flag_is_not_pairing(self):
        # e.g. the raw command of the WebUI
        self.assertFalse(self._pairing_passed(self._data()))


# ===========================================================================
# Requests dropped while a device is not reachable: visible in the log
# ===========================================================================

def _levels(t):
    return [c.args[1] for c in t.log.logging.call_args_list]


class TestDroppedRequestsAreLogged(unittest.TestCase):

    def test_first_drop_is_logged_the_next_ones_in_debug(self):
        from Classes.ZigpyTransport.zigpySend import report_dropped_request
        t = make_transport()
        for sqn in range(4):
            report_dropped_request(t, IEEE, "9d5a", "IAS_Zone_enrollment_response", 0x0500, sqn)
        self.assertEqual(_levels(t), ["Log", "Debug", "Debug", "Debug"])
        first = t.log.logging.call_args_list[0].args[2]
        self.assertIn("9d5a", first)
        self.assertIn("IAS_Zone_enrollment_response", first)
        self.assertIn("0x0500", first)
        self.assertEqual(t._not_reachable_dropped, {IEEE: 4})

    def test_count_is_logged_when_the_device_answers_again(self):
        from Classes.ZigpyTransport.zigpySend import report_dropped_request, report_reachable_again
        t = make_transport()
        for sqn in range(3):
            report_dropped_request(t, IEEE, "9d5a", "fn", 0x0001, sqn)
        t.log.logging.reset_mock()
        report_reachable_again(t, IEEE, "9d5a")
        self.assertEqual(_levels(t), ["Log"])
        self.assertIn("3 request(s)", t.log.logging.call_args.args[2])
        self.assertEqual(t._not_reachable_dropped, {})

    def test_nothing_logged_when_nothing_was_dropped(self):
        from Classes.ZigpyTransport.zigpySend import report_reachable_again
        t = make_transport()
        report_reachable_again(t, IEEE, "9d5a")
        t.log.logging.assert_not_called()

    def test_a_new_burst_is_logged_again(self):
        from Classes.ZigpyTransport.zigpySend import report_dropped_request, report_reachable_again
        t = make_transport()
        report_dropped_request(t, IEEE, "9d5a", "fn", 0x0001, 1)
        report_reachable_again(t, IEEE, "9d5a")
        t.log.logging.reset_mock()
        report_dropped_request(t, IEEE, "9d5a", "fn", 0x0001, 2)
        self.assertEqual(_levels(t), ["Log"])

    def test_successful_send_reports_the_dropped_requests(self):
        from Classes.ZigpyTransport.zigpySend import handle_transport_result
        t = make_transport()
        t._currently_not_reachable = [IEEE]
        t._not_reachable_dropped = {IEEE: 2}
        with patch("Classes.ZigpyTransport.zigpySend.push_APS_ACK_NACKto_plugin"):
            handle_transport_result(t, "fn", 0x0006, 1, 0x00, ack_is_disable=False, extended_timeout=False,
                                    _ieee=IEEE, _nwkid="9d5a", lqi=255)
        self.assertNotIn(IEEE, t._currently_not_reachable)
        self.assertEqual(t._not_reachable_dropped, {})
        self.assertIn("2 request(s)", t.log.logging.call_args.args[2])


class TestDropLogTellsWhyAndWhere(unittest.TestCase):
    """A Wiser valve heard through a bulb the coordinator had no route through: the log showed neither."""

    def _first_drop(self, failure=None, last_hop=None, relays=None):
        from Classes.ZigpyTransport.zigpySend import report_dropped_request
        t = make_transport()
        if failure:
            t._last_send_failure[IEEE] = failure
        if last_hop:
            t._last_hops["9e75"] = last_hop
        report_dropped_request(t, IEEE, "9e75", "fn", 0x0201, 190, relays=relays)
        return t.log.logging.call_args.args[2]

    def test_reason_of_the_failure(self):
        self.assertIn("did not acknowledge a request (NWK_NO_ROUTE):", self._first_drop(failure="NWK_NO_ROUTE"))
        self.assertIn("(reason unknown):", self._first_drop())

    def test_last_hop(self):
        self.assertIn("From the device: last heard through 212a, no route record", self._first_drop(last_hop="212a"))
        self.assertIn("last heard directly", self._first_drop(last_hop="9e75"))
        self.assertIn("last hop unknown", self._first_drop())

    def test_route_record(self):
        self.assertIn("route record: 8965 > 5e06", self._first_drop(relays=[0x8965, 0x5E06]))
        self.assertIn("route record: direct", self._first_drop(relays=[]))

    def test_a_frame_does_not_restart_the_log(self):
        # Heard but not reached: each frame clears the mark, the next send fails again
        from Classes.ZigpyTransport.zigpySend import clear_not_reachable, report_dropped_request
        t = make_transport()
        for sqn in range(3):
            t._currently_not_reachable.append(IEEE)
            report_dropped_request(t, IEEE, "9e75", "fn", 0x0201, sqn)
            clear_not_reachable(t, IEEE)
            self.assertEqual(t._currently_not_reachable, [])
        self.assertEqual(_levels(t), ["Log", "Debug", "Debug"])

    def test_acknowledgement_after_a_frame_gives_the_whole_count(self):
        from Classes.ZigpyTransport.zigpySend import clear_not_reachable, handle_transport_result
        t = make_transport()
        t._currently_not_reachable = [IEEE]
        t._not_reachable_dropped = {IEEE: 420}
        clear_not_reachable(t, IEEE)
        t.log.logging.assert_not_called()
        with patch("Classes.ZigpyTransport.zigpySend.push_APS_ACK_NACKto_plugin"):
            handle_transport_result(t, "fn", 0x0201, 1, 0x00, ack_is_disable=False, extended_timeout=False,
                                    _ieee=IEEE, _nwkid="9e75", lqi=255)
        self.assertIn("acknowledges requests again: 420 request(s)", t.log.logging.call_args.args[2])


class TestTransportRequestDropIsLogged(unittest.TestCase):
    """The case seen on a HEIMAN water sensor: the requests queued behind a timeout were dropped in Debug only."""

    def test_queued_request_of_a_not_reachable_device_is_logged(self):
        from Classes.ZigpyTransport import zigpySend
        t = make_transport()
        t._radiomodule = "ezsp"
        t._currently_not_reachable = [IEEE]
        destination = MagicMock()
        destination.ieee = IEEE
        destination.nwk.serialize.return_value = bytes.fromhex("5a9d")
        send = AsyncMock(return_value=0x00)
        real_sleep = asyncio.sleep  # the module's asyncio.sleep is patched below, the scenario must still yield

        async def scenario():
            semaphore = asyncio.Semaphore(zigpySend.MAX_CONCURRENT_REQUESTS_PER_DEVICE)
            t._concurrent_requests_semaphores_list[IEEE] = semaphore
            await semaphore.acquire()
            task = asyncio.ensure_future(zigpySend.transport_request(
                t, "IAS_Zone_enrollment_response", destination, 0x0104, 0x0500, 1, 1, 0x16, b"\x19\x16\x00\x00\x00",
                ack_is_disable=False))
            await real_sleep(0)
            semaphore.release()
            return await task

        with patch.object(zigpySend, "_send_request", new=send), \
                patch.object(zigpySend.asyncio, "sleep", new=AsyncMock()):
            result = run(scenario())

        self.assertIsNone(result)
        send.assert_not_awaited()
        logged = [c.args for c in t.log.logging.call_args_list if c.args[1] == "Log"]
        self.assertEqual(len(logged), 1)
        self.assertIn("IAS_Zone_enrollment_response", logged[0][2])
        self.assertEqual(t._not_reachable_dropped, {IEEE: 1})


# ===========================================================================
# zigpy_request with no application (issue #2325)
# ===========================================================================

class TestZigpyRequestNoApp(unittest.TestCase):
    """zigpy_request used to return Status.DELIVERY_ERROR, which zigpy has no
    member for: the path raised AttributeError instead of reporting."""

    def _request(self, t):
        from Classes.ZigpyTransport.zigpySend import zigpy_request
        return run(zigpy_request(t, MagicMock(), 0x0104, 0x0006, 1, 1, 0x10, b"\x01"))

    def test_returns_failure_status(self):
        import zigpy.zcl.foundation as foundation
        t = make_transport()
        t.app = None
        status, msg = self._request(t)
        self.assertIs(status, foundation.Status.FAILURE)
        self.assertEqual(msg, "ZCL FAILURE: app is None")

    def test_failure_is_a_nack_in_send_request(self):
        """The caller reports the status as a NACK, not as an exception."""
        import zigpy.zcl.foundation as foundation
        from Classes.ZigpyTransport.zigpySend import _send_request
        t = make_transport()
        t.app = None
        destination = MagicMock()
        destination.lqi = 200
        with patch("Classes.ZigpyTransport.zigpySend.handle_transport_result") as htr:
            result = run(_send_request(
                t, "test", destination, 0x0104, 0x0006, "1234", 1, 1, 0x10, b"\x01",
                False, "00:11:22:33:44:55:66:77", False, False, 0,
            ))
        self.assertIs(result, foundation.Status.FAILURE)
        htr.assert_called_once()
        self.assertIs(htr.call_args.args[4], foundation.Status.FAILURE)
        warnings = [c for c in t.log.logging.call_args_list
                    if "Warning while submitting" in str(c)]
        self.assertEqual(warnings, [])


if __name__ == "__main__":
    unittest.main()

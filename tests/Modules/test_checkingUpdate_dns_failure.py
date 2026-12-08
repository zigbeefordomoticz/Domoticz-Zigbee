#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Modules.checkingUpdate: a failed DNS query is cross-checked against the
Internet probe.

- Internet down  → one Log line, no Error (the outage is expected).
- Internet up    → one Error with a DNS error code (a real DNS problem).
- Either way, self.internet_available is left as it was, so the next
  periodic check (and Matomo) tries again once the line is back.
"""

import threading
import types
from unittest.mock import MagicMock, patch

import dns.exception
import dns.resolver
import pytest

import Modules.checkingUpdate as cu


class _FailingResolver:
    """Stands in for dns.resolver.Resolver: every query raises *exc*."""

    def __init__(self, exc):
        self.exc = exc
        self.calls = []
        self.timeout = None
        self.lifetime = None

    def resolve(self, record, rdtype, tcp=False):
        self.calls.append(tcp)
        raise self.exc


def _plugin(exc):
    return types.SimpleNamespace(
        log=MagicMock(),
        internet_available=True,
        resolver_lock=threading.Lock(),
        dns_resolver=_FailingResolver(exc),
    )


def _levels(plugin):
    return [c.args[1] for c in plugin.log.logging.call_args_list]


def _errors(plugin):
    return [c for c in plugin.log.logging.call_args_list if c.args[1] == "Error"]


DNS_ERROR = dns.resolver.NoNameservers()
DNS_TIMEOUT = dns.resolver.Timeout()


@pytest.mark.parametrize("exc", [DNS_ERROR, DNS_TIMEOUT], ids=["error", "timeout"])
def test_internet_down_logs_no_error(exc):
    plugin = _plugin(exc)
    with patch.object(cu, "is_internet_available", return_value=False) as probe:
        assert cu._query_txt(plugin, cu.PLUGIN_TXT_RECORD) is None

    probe.assert_called_once()
    assert _errors(plugin) == []
    assert _levels(plugin).count("Log") == 1
    assert "Internet is not reachable" in plugin.log.logging.call_args.args[2]
    assert plugin.internet_available is True


@pytest.mark.parametrize(
    "exc, code", [(DNS_ERROR, "DNS0002"), (DNS_TIMEOUT, "DNS0001")], ids=["error", "timeout"]
)
def test_internet_up_logs_one_coded_error(exc, code):
    plugin = _plugin(exc)
    with patch.object(cu, "is_internet_available", return_value=True):
        assert cu._query_txt(plugin, cu.PLUGIN_TXT_RECORD) is None

    errors = _errors(plugin)
    assert len(errors) == 1
    context = errors[0].kwargs["context"]
    assert context["Error code"] == code
    assert context["Record"] == cu.PLUGIN_TXT_RECORD
    assert context["Exception"] == type(exc).__name__
    assert plugin.internet_available is True


def test_dns_error_retries_tcp_before_reporting():
    plugin = _plugin(DNS_ERROR)
    with patch.object(cu, "is_internet_available", return_value=False) as probe:
        cu._query_txt(plugin, cu.PLUGIN_TXT_RECORD)

    assert plugin.dns_resolver.calls == [False, True]
    probe.assert_called_once()


def test_timeout_does_not_retry_tcp():
    plugin = _plugin(DNS_TIMEOUT)
    with patch.object(cu, "is_internet_available", return_value=False):
        cu._query_txt(plugin, cu.PLUGIN_TXT_RECORD)

    assert plugin.dns_resolver.calls == [False]


def test_version_check_during_outage_logs_no_error():
    """The case of the user report: nightly Internet cut, version check at 03:29."""
    plugin = _plugin(DNS_ERROR)
    with patch.object(cu, "is_internet_available", return_value=False):
        result = cu.check_plugin_version_against_dns(plugin, "zigpy", "stable9", None)

    assert result == (0, 0, 0)
    assert _errors(plugin) == []


def test_version_check_recovers_after_timeout_outage():
    """A timeout no longer latches internet_available: the next check queries DNS again."""
    plugin = _plugin(DNS_TIMEOUT)
    with patch.object(cu, "is_internet_available", return_value=False):
        cu.check_plugin_version_against_dns(plugin, "zigpy", "stable9", None)

    answer = MagicMock()
    answer.strings = [b"stable9=9.1.011"]
    plugin.dns_resolver.resolve = MagicMock(return_value=[answer])
    assert cu.check_plugin_version_against_dns(plugin, "zigpy", "stable9", None) == ("9.1.011", 0, 0)
    assert _errors(plugin) == []


@pytest.mark.parametrize("exc", [ConnectionResetError(), TimeoutError(), OSError("no route")])
def test_internet_probe_any_network_error_means_unreachable(exc):
    with patch.object(cu.urllib.request, "urlopen", side_effect=exc):
        assert cu.is_internet_available() is False

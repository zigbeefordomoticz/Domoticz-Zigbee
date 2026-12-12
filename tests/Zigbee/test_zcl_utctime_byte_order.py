#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for the byte order of ZCL UTCTime (0xE2) attribute values on zigpy radios.

Regression: Zigbee.encoder_tools.decode_endian_data had no case for 0xE2, so a UTCTime
read or reported by a device kept its little-endian wire order, and
Modules.zclClusterHelpers.decoding_attribute_data then read it as big-endian. A
Chameleon MWA1-TIC reporting 0x0702/0x045e (SMAXSN-T) = 2026-12-12 00:14:29 was stored
as 1699655474 (2053-11-09 in ZCL time) instead of 850349669.

The same function converts the other way when the plugin writes an attribute or sends
a Configure Reporting change, so the round trip is tested too.

Zigbee.zclDecoders and Modules.zclClusterHelpers import the real Modules.* package,
which conflicts with the stubs tests/conftest.py installs for the session, so the calls
run in a subprocess.
"""

import json
import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

# 2026-12-12 00:14:29 UTC = 850349669 s since 2000-01-01 = 0x32af4e65, sent LSB first
SMAXSN_T_WIRE = "654eaf32"
SMAXSN_T_SECONDS = 850349669



@pytest.fixture(scope="module")
def results():
    snippet = textwrap.dedent(
        """
        import json, sys, types
        for name in ("Domoticz", "DomoticzEx"):
            sys.modules[name] = types.ModuleType(name)
        from Zigbee.encoder_tools import decode_endian_data
        from Zigbee.zclDecoders import extract_value_size
        from Modules.zclClusterHelpers import decoding_attribute_data

        wire = sys.argv[1]
        idx, size, value = extract_value_size(None, wire, 0, "e2")
        print(json.dumps({
            "extracted": [idx, size, value],
            "decoded": decoding_attribute_data("e2", value),
            "encoded_for_write": decode_endian_data("32af4e65", "e2"),
            "invalid_time": decode_endian_data("ffffffff", "e2"),
            "date_untouched": decode_endian_data("7a0c0c05", "e1"),
            "time_of_day_untouched": decode_endian_data("000e1d00", "e0"),
        }))
        """
    )
    result = subprocess.run(  # nosec B603
        [sys.executable, "-c", snippet, SMAXSN_T_WIRE],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    return json.loads(result.stdout)


def test_utctime_is_swapped_to_big_endian(results):
    assert results["extracted"] == [0, 8, "32af4e65"]


def test_utctime_decodes_to_zcl_seconds(results):
    assert results["decoded"] == SMAXSN_T_SECONDS


def test_utctime_written_little_endian(results):
    assert results["encoded_for_write"] == SMAXSN_T_WIRE


def test_invalid_utctime_unchanged(results):
    assert results["invalid_time"] == "ffffffff"


def test_date_and_time_of_day_octets_not_swapped(results):
    assert results["date_untouched"] == "7a0c0c05"
    assert results["time_of_day_untouched"] == "000e1d00"

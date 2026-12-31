#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Implementation of Zigbee for Domoticz plugin.
#
# SPDX-License-Identifier:    GPL-3.0 license

"""
A setpoint set from Domoticz must be written to its widget in the same text as
the one the device reports back.

domoMaj writes a reported setpoint (0x0201/0x0012, 0x0014) with 2 decimals
("22.50"). The command path wrote str(round(x, 2)) ("22.5"), so the readback of
every setpoint change updated the widget a second time, for a value that had
not changed. Seen on Schneider EH-ZB-VACT and Tuya eTRV6 valves.

Modules.command imports the real Modules.* package, which conflicts with the
stubs tests/conftest.py installs for the rest of the session. The checks are
therefore executed in a subprocess, fully isolated from the pytest session.
"""

import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

PREAMBLE = textwrap.dedent(
    """
    import sys, types
    from unittest.mock import MagicMock

    domoticz = types.ModuleType("DomoticzEx")
    for _name in ("Unit", "Connection", "Log", "Debug", "Error", "Status"):
        setattr(domoticz, _name, MagicMock(name=_name))
    domoticz.Configuration = MagicMock(name="Configuration", return_value={})
    sys.modules["DomoticzEx"] = domoticz

    import Modules.command as command
    from Modules.tools import str_round

    class Log:
        def logging(self, *args, **kwargs):
            pass

    def run(function_name, sender_name, level):
        plugin = types.SimpleNamespace(log=Log())
        sent = []
        widget = []
        setattr(command, sender_name, lambda self, nwkid, value: sent.append(value))
        command.update_domoticz_widget = lambda self, Devices, DeviceID, Unit, nValue, sValue, *a, **k: widget.append((nValue, sValue))
        command.get_deviceconf_parameter_value = lambda *a, **k: False
        getattr(command, function_name)(plugin, {}, "ieee", 1, "ceec", "0b", "EH-ZB-VACT", level, 100, 100, "ThermoSetpoint", False)
        return sent, widget
    """
)


def _run(body):
    code = PREAMBLE + textwrap.dedent(body)
    result = subprocess.run(  # nosec B603
        [sys.executable, "-B", "-c", code], cwd=REPO_ROOT, capture_output=True, text=True, timeout=60
    )
    assert result.returncode == 0, result.stdout + result.stderr


FUNCTIONS = [
    ("_set_level_setpoint", "thermostat_Setpoint"),
    ("_set_level_unoccupied_heating_setpoint", "thermostat_unoccupied_heat_setpoint"),
]


@pytest.mark.parametrize("function_name, sender_name", FUNCTIONS)
@pytest.mark.parametrize("level, expected_svalue, expected_sent", [
    (22.5, "22.50", 2250),
    (22.0, "22.00", 2200),
    (21.25, "21.25", 2125),
    ("19.5", "19.50", 1950),
])
def test_widget_text_has_two_decimals(function_name, sender_name, level, expected_svalue, expected_sent):
    _run(
        f"""
        sent, widget = run({function_name!r}, {sender_name!r}, {level!r})
        assert sent == [{expected_sent!r}], sent
        assert widget == [(0, {expected_svalue!r})], widget
        """
    )


@pytest.mark.parametrize("function_name, sender_name", FUNCTIONS)
def test_widget_text_matches_the_reported_value(function_name, sender_name):
    # The text domoMaj writes when the device reports the same setpoint back.
    _run(
        f"""
        for level in (22.5, 12, 7.0, 30.25):
            _, widget = run({function_name!r}, {sender_name!r}, level)
            assert widget[0][1] == str_round(float(level), 2), (level, widget)
        """
    )

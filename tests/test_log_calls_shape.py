#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_log_calls_shape.py
~~~~~~~~~~~~~~~~~~~~~~~
A log call with an unknown level writes nothing, and a misspelled method or a missing argument
raises where the line was meant to report a problem. Neither shows until the line is needed.

The sources are parsed, not imported: the rule is on how the calls are written.

Run with:
    pytest tests/test_log_calls_shape.py -v
"""

import ast
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCES = ["plugin.py"] + [
    str(path.relative_to(REPO_ROOT))
    for folder in ("Classes", "DevicesModules", "Modules", "Z4D_decoders", "Zigbee")
    for path in sorted((REPO_ROOT / folder).rglob("*.py"))
]
LEVELS = {"Debug", "Log", "Status", "Warning", "Error"}
# Written nowhere, on purpose or not: left as they are
SILENT_LEVELS = {"Debug2", "Delay"}

TRANSPORT = "Classes/ZigateTransport/Transport.py"


def _tree(path):
    return ast.parse((REPO_ROOT / path).read_text(encoding="utf-8"))


TRANSPORT_WRAPPERS = {
    node.name for node in ast.walk(_tree(TRANSPORT))
    if isinstance(node, ast.FunctionDef) and node.name.startswith("logging_")
}


def faults(tree):
    """The faulty log calls, as "line: what"."""
    found = []
    for call in ast.walk(tree):
        if not isinstance(call, ast.Call) or not isinstance(call.func, ast.Attribute):
            continue
        name = call.func.attr
        if name == "logging":
            # self.log.logging(module, level, message), or the logging(level, message) of a class
            level = 1 if ast.unparse(call.func.value).endswith("log") else 0
        elif name in TRANSPORT_WRAPPERS:
            level = 0
        elif "logging_" in name and name not in ("open_logging_mode", "start_logging_thread"):
            found.append(f"{call.lineno}: unknown method {name}")
            continue
        else:
            continue
        if len(call.args) < level + 2 and not {"logType", "message"} & {k.arg for k in call.keywords}:
            found.append(f"{call.lineno}: level or message missing")
        elif len(call.args) > level:
            value = call.args[level]
            if isinstance(value, (ast.BinOp, ast.JoinedStr)):
                found.append(f"{call.lineno}: the message is given as the level")
            elif isinstance(value, ast.Constant) and value.value not in LEVELS | SILENT_LEVELS:
                found.append(f"{call.lineno}: unknown level {value.value!r}")
    return found


@pytest.mark.parametrize("path", SOURCES)
def test_log_calls_are_well_formed(path):
    assert faults(_tree(path)) == []


@pytest.mark.parametrize("call", [
    "self.log.logging('Lumi', 'Eror', 'message')",
    "self.log.logging('IAS_ACE', 'Warn', 'message')",
    "self.log.logging('Widget', 'Debug' 'message %s' % x, nwkid)",
    "self.logging_8012('message', _context=context)",
    "self.loggilogging_transportng_send('Error', 'message')",
])
def test_the_rule_itself(call):
    assert len(faults(ast.parse(call))) == 1


class TestStructuredDeviceTrace:
    """loggingMessages() compared the whole MatchingNwkId: with two devices selected it wrote nothing."""

    @staticmethod
    def traced(matching, nwkid):
        node = next(x for x in ast.walk(_tree("Modules/tools_device_lifecycle.py"))
                    if isinstance(x, ast.FunctionDef) and x.name == "loggingMessages")
        namespace = {}
        exec(compile(ast.Module(body=[node], type_ignores=[]), "loggingMessages", "exec"), namespace)  # nosec B102
        plugin = SimpleNamespace(
            log=MagicMock(), IEEE2NWK={}, ListOfDevices={"a1b2": {"IEEE": "00124b000425ea71"}, "3c4d": {"IEEE": "00124b000425ea72"}},
            pluginconf=SimpleNamespace(pluginConf={"enableStructuredDeviceTrace": 1, "MatchingNwkId": matching}))
        namespace["loggingMessages"](plugin, "8002", nwkid, None, "80", "01")
        return plugin.log.logging.called

    @pytest.mark.parametrize("matching", ["ffff", "a1b2", "A1B2", "3c4d,a1b2", "3c4d, a1b2"])
    def test_selected(self, matching):
        assert self.traced(matching, "a1b2")

    @pytest.mark.parametrize("matching", ["3c4d", "3c4d,5e6f"])
    def test_not_selected(self, matching):
        assert not self.traced(matching, "a1b2")

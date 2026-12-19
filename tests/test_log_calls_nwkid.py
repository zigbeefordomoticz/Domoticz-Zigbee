#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_log_calls_nwkid.py
~~~~~~~~~~~~~~~~~~~~~~~
A log line about a device passes its nwkid to logging(): MatchingNwkId filters on it, and an Error
records the device with it. Printing the nwkid in the message is not enough, as 604 Debug calls did.

The sources are parsed, not imported: the rule is on how the calls are written.

Run with:
    pytest tests/test_log_calls_nwkid.py -v
"""

import ast
from pathlib import Path
from unittest.mock import MagicMock

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCES = ["plugin.py"] + [
    str(path.relative_to(REPO_ROOT))
    for folder in ("Classes", "DevicesModules", "Modules", "Z4D_decoders", "Zigbee")
    for path in sorted((REPO_ROOT / folder).rglob("*.py"))
]
LEVELS = {"Debug", "Log", "Status", "Warning", "Error"}

# The names the plugin gives to the nwkid of the device being handled
NWKID_NAMES = {"nwkid", "_nwkid", "msgsrcaddr", "srcnwkid", "msgdatashaddr", "msgshortaddress"}


def _is_log_call(call):
    name = call.func.attr if isinstance(call.func, ast.Attribute) else getattr(call.func, "id", "")
    return name in ("logging", "_zdp_log") or name.startswith("logging_")


def _level_position(call):
    for position, arg in enumerate(call.args[:3]):
        if isinstance(arg, ast.Constant) and arg.value in LEVELS:
            return position
    return None


def _passes_nwkid(call, level):
    if any(keyword.arg and keyword.arg.lower() == "nwkid" for keyword in call.keywords):
        return True
    rest = call.args[level + 2:]
    return bool(rest) and not (isinstance(rest[0], ast.Constant) and rest[0].value is None)


def calls_without_nwkid(source, name="<source>"):
    """The log calls printing the nwkid of a device without passing one, as "file:line function"."""
    found = []

    def visit(node, function):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            function = node.name
        if isinstance(node, ast.Call) and _is_log_call(node):
            level = _level_position(node)
            if level is not None and len(node.args) > level + 1 and not _passes_nwkid(node, level):
                printed = {x.id.lower() for x in ast.walk(node.args[level + 1]) if isinstance(x, ast.Name)}
                if printed & NWKID_NAMES:
                    found.append(f"{name}:{node.lineno} {function}")
        for child in ast.iter_child_nodes(node):
            visit(child, function)

    visit(ast.parse(source), None)
    return found


@pytest.mark.parametrize("path", SOURCES)
def test_a_line_about_a_device_passes_its_nwkid(path):
    assert calls_without_nwkid((REPO_ROOT / path).read_text(encoding="utf-8"), path) == []


@pytest.mark.parametrize("call, expected", [
    ("self.log.logging('Tuya', 'Debug', 'x %s' % nwkid)", 1),
    ("self.log.logging('Tuya', 'Debug', f'x {NwkId}', None)", 1),
    ("self.logging('Error', 'x %s' % MsgSrcAddr)", 1),
    ("self.log.logging('Tuya', 'Debug', 'x %s' % nwkid, nwkid)", 0),
    ("self.log.logging('Tuya', 'Debug', 'x %s' % nwkid, nwkid=nwkid)", 0),
    ("self.log.logging('Tuya', 'Debug', 'no device')", 0),
])
def test_the_rule_itself(call, expected):
    assert len(calls_without_nwkid(call)) == expected


# ---------------------------------------------------------------------------
# The classes have their own logging(), which must forward the nwkid
# ---------------------------------------------------------------------------

def _method(path, name):
    """The function as written in the source, without importing its module."""
    tree = ast.parse((REPO_ROOT / path).read_text(encoding="utf-8"))
    node = next(x for x in ast.walk(tree) if isinstance(x, ast.FunctionDef) and x.name == name)
    namespace = {}
    exec(compile(ast.Module(body=[node], type_ignores=[]), path, "exec"), namespace)  # nosec B102
    return namespace[name]


WRAPPERS = [
    ("Classes/IAS.py", "logging"),
    ("Classes/NetworkMap.py", "logging"),
    ("Classes/NetworkEnergy.py", "logging"),
    ("Classes/AssociatedDevicesScan.py", "logging"),
    ("Classes/WebServer/WebServer.py", "logging"),
    ("Zigbee/zdpRawCommands.py", "_zdp_log"),
] + [("Classes/ZigateTransport/Transport.py", "logging_" + name) for name in (
    "transport", "8000", "8002", "8011", "8012", "forwarded", "writer", "serial", "tcpip", "reader", "proto")]


@pytest.mark.parametrize("path, name", WRAPPERS)
def test_wrapper_forwards_the_nwkid(path, name):
    plugin = MagicMock()
    _method(path, name)(plugin, "Debug", "message", "a1b2")
    assert plugin.log.logging.call_args.args[1:4] == ("Debug", "message", "a1b2")


class TestNwkidOfADomoticzDevice:

    nwkid_of = staticmethod(_method("Modules/domoticzAbstractLayer.py", "_nwkid_of"))

    def test_known_and_unknown(self):
        plugin = MagicMock(IEEE2NWK={"00124b000425ea71": "a1b2"})
        assert self.nwkid_of(plugin, "00124b000425ea71") == "a1b2"
        assert self.nwkid_of(plugin, "0002") is None

    def test_a_caller_without_the_table_does_not_raise(self):
        assert self.nwkid_of(object(), "00124b000425ea71") is None

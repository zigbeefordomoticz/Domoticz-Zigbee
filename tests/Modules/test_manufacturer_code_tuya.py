"""is_made_by_tuya: a Tuya device, or another brand with the same chip maker's IEEE prefix."""

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

MODULE = Path(__file__).resolve().parents[2] / "Modules" / "manufacturer_code.py"


@pytest.fixture
def is_made_by_tuya(monkeypatch):
    # Loaded on its own: importing the real Modules.tools here would disturb the stubs of the other tests
    monkeypatch.setitem(sys.modules, "Modules.tools", ModuleType("Modules.tools"))
    spec = importlib.util.spec_from_file_location("manufacturer_code_under_test", MODULE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.is_made_by_tuya


@pytest.mark.parametrize("device, expected", [
    ({"Manufacturer Name": "_TZ3000_abcdefgh", "Manufacturer": "1002"}, True),
    ({"Manufacturer Name": "_TYZB01_abcdefgh", "Manufacturer": ""}, True),
    ({"Manufacturer Name": "Zbeacon", "Manufacturer": "1141"}, True),
    ({"Manufacturer Name": "innr", "Manufacturer": "1166"}, False),
    ({"Manufacturer Name": "SONOFF", "Manufacturer": "1286"}, False),
    # Not known yet: the plugin stores {} or "" until the device answers
    ({}, True),
    ({"Manufacturer Name": {}, "Manufacturer": "1166"}, True),
    ({"Manufacturer Name": "", "Manufacturer": "1166"}, True),
])
def test_is_made_by_tuya(is_made_by_tuya, device, expected):
    assert is_made_by_tuya(device) is expected

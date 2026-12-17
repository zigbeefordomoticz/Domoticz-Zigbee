#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
A queued command is sent at once, it does not wait for the next check of the queue.

worker_loop used to look at the writer_queue every 250 ms. A Default Response could
leave 250 ms late, and Tuya devices send a report again after 200 ms without one.

  - ZigpyTransport.sendData() wakes worker_loop up, from another thread
  - the wake-up is armed again for each command, none is lost in a burst
  - sendData() does not fail when there is no worker to wake up

The periodic check is set to 5 s here: only the wake-up can explain a fast answer.

The tests use the real ZigpyTransport.sendData(). Transport imports
Classes.ZigateTransport.sqnMgmt, which tests/conftest.py stubs for the rest of the
session: they run in a subprocess, as in test_appGeneric_initialize.py.
"""

import importlib.util
import json
import subprocess  # nosec B404
import sys
import textwrap
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

pytestmark = pytest.mark.skipif(
    importlib.util.find_spec("zigpy") is None, reason="requires the real zigpy package")

_SCRIPT = textwrap.dedent('''
    import asyncio, json, queue, sys, threading, time
    from unittest.mock import MagicMock, patch

    sys.path.insert(0, sys.argv[1])
    for name in ("Domoticz", "DomoticzEx"):
        sys.modules.setdefault(name, MagicMock())

    from Classes.ZigpyTransport import Transport, workerLoop

    mode, count, pause = sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
    workerLoop.QUEUE_CHECK_INTERVAL = 5.0
    Transport.instrument_sendData = MagicMock()

    t = Transport.ZigpyTransport.__new__(Transport.ZigpyTransport)
    t.log = MagicMock()
    t.pluginconf = MagicMock(pluginConf={})
    t.statistics = MagicMock(_MaxLoad=0)
    t._currently_waiting_requests_list = {}
    t._concurrent_requests_semaphores_list = {}
    t._periodic_reset = None
    t.zigpy_running = True
    t.writer_queue = queue.Queue()
    t.zigpy_loop = None
    t._command_queued = None

    sent = []

    async def dispatch(transport, data):
        sent.append((data["Sqn"], time.time() - data["TimeStamp"]))

    workerLoop.dispatch_command = dispatch

    def send():
        for sqn in range(count):
            t.sendData("GET-TIME", {}, sqn=sqn)
            time.sleep(pause)

    async def with_worker():
        t.zigpy_loop = asyncio.get_running_loop()
        t.zigpy_loop.set_debug(True)   # refuses the calls which are not thread-safe
        worker = asyncio.create_task(workerLoop.worker_loop(t))
        await asyncio.sleep(0.05)      # the worker is now waiting on an empty queue
        thread = threading.Thread(target=send)
        thread.start()
        deadline = time.monotonic() + 3.0
        while len(sent) < count and time.monotonic() < deadline:
            await asyncio.sleep(0.01)
        worker.cancel()
        await worker
        thread.join()

    if mode == "worker":
        asyncio.run(with_worker())
    elif mode == "closed loop":
        t.zigpy_loop = asyncio.new_event_loop()
        t._command_queued = asyncio.Event()
        t.zigpy_loop.close()
        send()
    else:
        send()

    print(json.dumps({"sent": sent, "queued": t.writer_queue.qsize()}))
''')


def _run(mode, count=1, pause=0.0):
    result = subprocess.run(  # nosec B603
        [sys.executable, "-c", _SCRIPT, str(REPO_ROOT), mode, str(count), str(pause)],
        capture_output=True, text=True, timeout=60, cwd=REPO_ROOT, check=False)
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout.strip().splitlines()[-1])


def test_command_is_sent_at_once():
    sent = _run("worker")["sent"]
    assert len(sent) == 1
    assert sent[0][1] < 0.2


def test_each_command_wakes_the_worker_up():
    sent = _run("worker", count=5, pause=0.05)["sent"]
    assert len(sent) == 5
    assert max(delay for _, delay in sent) < 0.2


def test_burst_is_sent_complete_and_in_order():
    sent = _run("worker", count=200)["sent"]
    assert [sqn for sqn, _ in sent] == list(range(200))


@pytest.mark.parametrize("mode", ["no worker", "closed loop"])
def test_send_data_without_a_worker(mode):
    """Nothing is raised, the command stays in the queue."""
    result = _run(mode)
    assert result == {"sent": [], "queued": 1}

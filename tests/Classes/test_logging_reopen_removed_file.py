#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_logging_reopen_removed_file.py
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Unit tests for the plugin log file handlers reopening a file removed on disk
(Classes/LoggingManagement.py: _ReopenWhenRemovedMixin).

A rotating handler kept writing to the file it had opened: once Logs/PluginZigbee_NN.log
was deleted by hand, every line went to the deleted file until the next rotation or
plugin restart, and the WebUI had no log to offer. The handlers now open the file again
at its path with the next line.

Run with:
    pytest tests/Classes/test_logging_reopen_removed_file.py -v
"""

import logging
import logging.handlers
import os

import pytest

# tests/conftest.py installs the DomoticzEx fake at import time, before collection
import Classes.LoggingManagement as lm  # noqa: E402


def _timed(path):
    return lm._ReopeningTimedRotatingFileHandler(path, when="midnight", interval=1, backupCount=7, encoding="utf-8")


def _sized(path):
    return lm._ReopeningRotatingFileHandler(path, maxBytes=1024 * 1024, backupCount=7, encoding="utf-8")


def _record(message):
    return logging.LogRecord("test", logging.WARNING, __file__, 0, message, None, None)


@pytest.fixture(params=[_timed, _sized], ids=["time-based", "size-based"])
def handler_and_path(request, tmp_path):
    path = tmp_path / "PluginZigbee_02.log"
    handler = request.param(path)
    handler.setFormatter(logging.Formatter("%(message)s"))
    yield handler, path
    handler.close()


def test_plain_handlers_are_not_used(tmp_path):
    # Both rotation modes keep their stdlib behaviour, with the reopen check added
    assert issubclass(lm._ReopeningTimedRotatingFileHandler, logging.handlers.TimedRotatingFileHandler)
    assert issubclass(lm._ReopeningRotatingFileHandler, logging.handlers.RotatingFileHandler)


def test_removed_file_comes_back_with_the_next_line(handler_and_path):
    handler, path = handler_and_path
    handler.emit(_record("before"))
    os.remove(path)

    handler.emit(_record("after"))

    assert path.read_text(encoding="utf-8") == "after\n"


def test_replaced_file_is_written_at_its_path(handler_and_path):
    handler, path = handler_and_path
    handler.emit(_record("before"))
    moved = path.with_name("moved.log")
    os.replace(path, moved)
    path.write_text("new file\n", encoding="utf-8")

    handler.emit(_record("after"))

    assert path.read_text(encoding="utf-8") == "new file\nafter\n"
    assert moved.read_text(encoding="utf-8") == "before\n"


def test_file_in_place_keeps_its_stream(handler_and_path):
    handler, path = handler_and_path
    handler.emit(_record("one"))
    stream = handler.stream

    handler.emit(_record("two"))

    assert handler.stream is stream
    assert path.read_text(encoding="utf-8") == "one\ntwo\n"


def test_size_rotation_still_rotates(tmp_path):
    path = tmp_path / "PluginZigbee_02.log"
    handler = lm._ReopeningRotatingFileHandler(path, maxBytes=10, backupCount=2, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(message)s"))
    try:
        for message in ("line-1", "line-2", "line-3"):
            handler.emit(_record(message))
    finally:
        handler.close()

    assert path.read_text(encoding="utf-8") == "line-3\n"
    assert (tmp_path / "PluginZigbee_02.log.1").read_text(encoding="utf-8") == "line-2\n"
    assert (tmp_path / "PluginZigbee_02.log.2").read_text(encoding="utf-8") == "line-1\n"


def test_unreadable_path_keeps_writing_where_it_is(handler_and_path, monkeypatch):
    handler, path = handler_and_path
    handler.emit(_record("one"))
    stream = handler.stream

    def denied(*args, **kwargs):
        raise PermissionError("denied")

    monkeypatch.setattr(lm.os, "stat", denied)
    handler.emit(_record("two"))
    monkeypatch.undo()

    assert handler.stream is stream
    assert path.read_text(encoding="utf-8") == "one\ntwo\n"

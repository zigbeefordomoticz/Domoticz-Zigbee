#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HTTP behaviour of the WebUI server: file serving, cookies and caching.

Classes/WebServer/com.py is a raw-socket HTTP server bound to 0.0.0.0:9440 with
no authentication, so what it serves and which headers it sends are the whole
security boundary. These tests drive the real request path --
parse_http_request() -> onMessage() -> sendResponse() -- against a fake socket
and assert on the bytes that would go on the wire.
"""

import base64
import gzip
import hashlib
import json
import os
import types
from dataclasses import dataclass
from email.utils import formatdate, parsedate_to_datetime
from html.parser import HTMLParser
from pathlib import Path

import pytest

from Classes.WebServer import dispatcher, rest_logging
from Classes.WebServer.com import (decode_http_data, handle_client,
                                   parse_http_request)
from Classes.WebServer.compressedFiles import CompressedFiles
from Classes.WebServer.headerResponse import (prepResponseMessage,
                                              setupHeadersResponse)
from Classes.WebServer.onMessage import onMessage
from Classes.WebServer.rest_logging import rest_csp_report
from Classes.WebServer.sendresponse import sendResponse

HASHED_BUNDLE = "main.0123456789abcdef.js"   # webpack builder
ESBUILD_BUNDLE = "chunk-5NFAGTK3.js"          # esbuild (application) builder
# Real names from an Angular 22 application-builder build (UI #471): lazy chunks have mixed-case hashes
ESBUILD_MAIN = "main-MX2FDMYY.js"
ESBUILD_CHUNKS = ("chunk-SsoXdNU3.js", "chunk-sfbrMY3-.js", "chunk-DQbvI_vU.js")
ESBUILD_FONT = "media/fa-solid-900-EFITDVWS.woff2"
# Not hashed, though a dash and eight letters come before the extension: must not be cached for good
UNHASHED_LOOKALIKE = "assets/logo-ticmeter.png"
SECRET = b"TOP-SECRET-OUTSIDE-WWW"
INDEX_MTIME = 1_790_000_000  # Mon, 21 Sep 2026 14:13:20 GMT
# Domoticz session cookie: browsers send it to :9440 too, cookies are not scoped by port
DOMOTICZ_COOKIE = "DMZSID=0123abcd_c2VjcmV0dG9rZW4.1790000000"


class FakeSocket:
    def __init__(self):
        self.sent = b""

    def sendall(self, data):
        self.sent += data

    def close(self):
        pass


class FakeClientSocket(FakeSocket):
    """A client connection that sends one request, then closes."""

    def __init__(self, request):
        super().__init__()
        self.pending = [request.encode("utf-8")]

    def settimeout(self, timeout):
        pass

    def recv(self, size):
        return self.pending.pop(0) if self.pending else b""


class FakeWebServer:
    """The attributes of Classes.WebServer.WebServer that the request path reads."""

    def __init__(self, home, **conf):
        self.homedirectory = str(home) + "/"
        self.pluginconf = types.SimpleNamespace(pluginConf={
            "enableKeepalive": 1,
            "enableCache": 1,
            "enableGzip": 0,
            "enableDeflate": 0,
            "enableChunk": 0,
            "WebUIReactTime": 0,
            "pluginLogs": str(home / "Logs"),
            **conf,
        })
        self.compressed_files = CompressedFiles()
        self.logs = []

    def logging(self, level, message):
        self.logs.append((level, message))

    def sendResponse(self, connection, response, AcceptEncoding=None):
        sendResponse(self, connection, response, AcceptEncoding)

    def do_rest(self, connection, verb, data, version, command, parameters):
        raise AssertionError(f"unexpected REST call {command}")

    def onMessage(self, connection, data):
        onMessage(self, connection, data)


@dataclass
class Reply:
    status: int
    headers: dict
    body: bytes
    raw: bytes


def get(ws, path, headers=None):
    raw = f"GET {path} HTTP/1.1\r\nHost: pi:9440\r\n"
    raw += "".join(f"{name}: {value}\r\n" for name, value in (headers or {}).items())
    raw += "\r\n"
    method, url, request_headers, body = parse_http_request(raw)
    sock = FakeSocket()
    onMessage(ws, sock, decode_http_data(ws, method, url, request_headers, body.encode("utf-8")))

    return parse_reply(sock)


def send(ws, response):
    """Send a response built by a REST handler and parse what went on the wire."""
    sock = FakeSocket()
    sendResponse(ws, sock, response)
    return parse_reply(sock)


def parse_reply(sock):
    head, _, payload = sock.sent.partition(b"\r\n\r\n")
    status_line, *header_lines = head.decode("utf-8").split("\r\n")
    response_headers = {}
    for line in header_lines:
        name, value = line.split(":", 1)
        response_headers[name.strip()] = value.strip()
    return Reply(int(status_line.split()[1]), response_headers, payload, sock.sent)


@pytest.fixture
def home(tmp_path):
    (tmp_path / "www" / "z4d" / "assets").mkdir(parents=True)
    (tmp_path / "www" / "z4d" / "index.html").write_bytes(b"<html>index</html>")
    os.utime(tmp_path / "www" / "z4d" / "index.html", (INDEX_MTIME, INDEX_MTIME))
    (tmp_path / "www" / "z4d" / HASHED_BUNDLE).write_bytes(b"console.log(1)")
    (tmp_path / "www" / "z4d" / ESBUILD_BUNDLE).write_bytes(b"console.log(2)")
    (tmp_path / "www" / "z4d" / "media").mkdir()
    for name in (ESBUILD_MAIN, *ESBUILD_CHUNKS, ESBUILD_FONT, UNHASHED_LOOKALIKE):
        (tmp_path / "www" / "z4d" / name).write_bytes(b"content")
    (tmp_path / "www" / "z4d" / "assets" / "z4d_logo.png").write_bytes(b"\x89PNG")
    (tmp_path / "Logs").mkdir()
    (tmp_path / "Logs" / "PluginZigbee_01.log").write_bytes(b"plugin log line")
    (tmp_path / "secret.txt").write_bytes(SECRET)
    return tmp_path


@pytest.fixture
def ws(home):
    return FakeWebServer(home)


# ─── Static files stay under www/ ─────────────────────────────────────────────

def test_serves_a_file_under_www(ws):
    reply = get(ws, "/z4d/" + HASHED_BUNDLE)
    assert reply.status == 200
    assert reply.body == b"console.log(1)"


def test_query_string_is_not_part_of_the_filename(ws):
    reply = get(ws, "/z4d/" + HASHED_BUNDLE + "?v=1")
    assert reply.body == b"console.log(1)"


@pytest.mark.parametrize("path", ["/../secret.txt", "/z4d/../../secret.txt", "/z4d/assets/../../../secret.txt"])
def test_dot_dot_cannot_leave_www(ws, path):
    # Refused and answered, like any wrong path, with the WebUI index.html
    reply = get(ws, path)
    assert reply.body == b"<html>index</html>"
    assert SECRET not in reply.body
    assert any("outside of www/" in message for _level, message in ws.logs)


def test_dot_dot_inside_www_is_allowed(ws):
    reply = get(ws, "/z4d/assets/../index.html")
    assert reply.status == 200
    assert reply.body == b"<html>index</html>"


# ─── /download serves the plugin log files only ───────────────────────────────

def _log_url(home, name="PluginZigbee_01.log"):
    # The URL rest_logging.rest_logPlugin() hands to the WebUI
    return "/download" + str(home / "Logs") + "/" + name


def test_download_serves_the_plugin_log(ws, home):
    reply = get(ws, _log_url(home))
    assert reply.status == 200
    assert reply.body == b"plugin log line"


@pytest.mark.parametrize("target", [
    lambda home: "/download/etc/hosts",
    lambda home: "/download" + str(home / "secret.txt"),
    lambda home: _log_url(home, "../secret.txt"),
    lambda home: "/download",
])
def test_download_refuses_anything_outside_the_log_directory(ws, home, target):
    # Refused and answered, like any wrong path, with the WebUI index.html
    reply = get(ws, target(home))
    assert reply.body == b"<html>index</html>"
    assert any("not a plugin log file" in message for _level, message in ws.logs)


def test_download_of_a_missing_log_falls_back_to_index_html(ws, home):
    reply = get(ws, _log_url(home, "PluginZigbee_99.log"))
    assert reply.body == b"<html>index</html>"


def test_download_refused_when_the_log_directory_is_unknown(home):
    ws = FakeWebServer(home, pluginLogs="")
    assert get(ws, _log_url(home)).body == b"<html>index</html>"


# ─── The Domoticz session cookie is never sent back ───────────────────────────

@pytest.mark.parametrize("path", ["/z4d/index.html", "/z4d/devices", "/z4d/" + HASHED_BUNDLE])
def test_request_cookie_is_not_echoed_in_the_response(ws, path):
    # A response "Cookie" header made DMZSID (HttpOnly) readable by any script on :9440
    reply = get(ws, path, {"Cookie": DOMOTICZ_COOKIE})
    assert reply.status == 200
    assert "Cookie" not in reply.headers
    assert b"DMZSID" not in reply.raw


# ─── Credentials never reach the plugin log ───────────────────────────────────

CREDENTIALS = {"Cookie": DOMOTICZ_COOKIE, "Authorization": "Basic YWRtaW46c2VjcmV0"}


def _logged(ws):
    return "\n".join(message for _level, message in ws.logs)


def test_onmessage_debug_log_redacts_credentials(ws):
    get(ws, "/z4d/index.html", CREDENTIALS)
    assert "/z4d/index.html" in _logged(ws)
    assert "DMZSID" not in _logged(ws)
    assert "YWRtaW46c2VjcmV0" not in _logged(ws)


@pytest.mark.parametrize("cookie_header", ["Cookie", "cookie", "COOKIE"])
def test_handle_client_debug_log_redacts_credentials(ws, cookie_header):
    ws.clients, ws.webui_running = {}, True
    request = (f"GET /z4d/index.html HTTP/1.1\r\nHost: pi:9440\r\n{cookie_header}: {DOMOTICZ_COOKIE}\r\n"
               "Authorization: Basic YWRtaW46c2VjcmV0\r\n\r\n")
    client = FakeClientSocket(request)

    handle_client(ws, client, ("192.0.2.1", 50000))

    assert client.sent.startswith(b"HTTP/1.1 200 OK")
    assert "<redacted>" in _logged(ws)
    assert "DMZSID" not in _logged(ws)
    assert "YWRtaW46c2VjcmV0" not in _logged(ws)


# ─── Header names are case-insensitive ────────────────────────────────────────

def test_parse_http_request_canonicalises_header_names():
    method, path, headers, body = parse_http_request(
        "POST /rest-z4d/1/x HTTP/1.1\r\nhost: pi\r\ncontent-length: 5\r\nIF-MODIFIED-SINCE: x\r\n\r\nhello")
    assert headers == {"Host": "pi", "Content-Length": "5", "If-Modified-Since": "x"}
    assert body == "hello"


@pytest.mark.parametrize("name", ["Accept-Encoding", "accept-encoding"])
def test_gzip_is_negotiated_whatever_the_header_case(home, name):
    ws = FakeWebServer(home, enableGzip=1)
    reply = get(ws, "/z4d/" + HASHED_BUNDLE, {name: "gzip, deflate"})
    assert reply.headers["Content-Encoding"] == "gzip"
    assert gzip.decompress(reply.body) == b"console.log(1)"


# ─── If-Modified-Since is compared as a date ──────────────────────────────────

@pytest.mark.parametrize("if_modified_since", [
    "Mon, 21 Sep 2026 14:13:20 GMT",     # the Last-Modified the server sent
    "Mon, 21 Sep 2026 14:13:20 +0000",   # same instant, numeric zone
    "Mon, 21 Sep 2026 16:13:20 +0200",   # same instant, another zone
    "Tue, 22 Sep 2026 08:00:00 GMT",     # later than the file
])
def test_unchanged_file_is_answered_304(ws, if_modified_since):
    reply = get(ws, "/z4d/index.html", {"If-Modified-Since": if_modified_since})
    assert reply.status == 304
    assert reply.body == b""


@pytest.mark.parametrize("if_modified_since", ["Mon, 21 Sep 2026 14:13:19 GMT", "yesterday", ""])
def test_changed_file_or_bad_date_is_sent_in_full(ws, if_modified_since):
    reply = get(ws, "/z4d/index.html", {"If-Modified-Since": if_modified_since})
    assert reply.status == 200
    assert reply.body == b"<html>index</html>"


def test_no_304_when_the_cache_is_disabled(home):
    ws = FakeWebServer(home, enableCache=0)
    reply = get(ws, "/z4d/index.html", {"If-Modified-Since": "Tue, 22 Sep 2026 08:00:00 GMT"})
    assert reply.status == 200


# ─── Wrong or missing paths get index.html, typed as such ─────────────────────

@pytest.mark.parametrize("path", [
    "/", "/z4d/", "/z4d/device", "/z4d/settings/advanced",                       # Angular routes
    "/z4d/main.fedcba9876543210.js", "/z4d/assets/missing.png", "/favicon.ico",  # missing files
    "/rest-z4d/1",                                                              # incomplete REST URL
])
def test_wrong_or_missing_path_gets_index_html(ws, path):
    reply = get(ws, path)
    assert reply.status == 200
    assert reply.body == b"<html>index</html>"
    # Typed from the file served: a missing .js used to come back as HTML typed text/javascript
    assert reply.headers["Content-Type"].startswith("text/html")


def test_content_type_comes_from_the_served_file(ws):
    reply = get(ws, "/z4d/" + HASHED_BUNDLE + "?v=1")
    assert reply.headers["Content-Type"].startswith("text/javascript")


# ─── Cache policy ─────────────────────────────────────────────────────────────

IMMUTABLE = "public, max-age=31536000, immutable"
NO_STORE = "no-cache, no-store, must-revalidate"


@pytest.mark.parametrize("path, cache_control", [
    ("/z4d/" + HASHED_BUNDLE, IMMUTABLE),
    ("/z4d/" + ESBUILD_BUNDLE, IMMUTABLE),
    ("/z4d/" + ESBUILD_MAIN, IMMUTABLE),
    *(("/z4d/" + chunk, IMMUTABLE) for chunk in ESBUILD_CHUNKS),
    ("/z4d/" + ESBUILD_FONT, IMMUTABLE),
    ("/z4d/" + UNHASHED_LOOKALIKE, "no-cache"),
    ("/z4d/index.html", "no-cache"),
    ("/z4d/device", "no-cache"),            # Angular route -> index.html
    ("/z4d/main.fedcba9876543210.js", "no-cache"),  # missing bundle -> index.html, never immutable
    ("/z4d/assets/z4d_logo.png", "no-cache"),
])
def test_cache_control_per_resource(ws, path, cache_control):
    reply = get(ws, path)
    assert reply.status == 200
    assert reply.headers["Cache-Control"] == cache_control
    assert "Pragma" not in reply.headers
    assert "Expires" not in reply.headers


def test_index_html_can_be_revalidated(ws):
    first = get(ws, "/z4d/index.html")
    again = get(ws, "/z4d/index.html", {"If-Modified-Since": first.headers["Last-Modified"]})
    assert again.status == 304
    assert again.headers["Cache-Control"] == "no-cache"


def test_log_download_is_never_stored(ws, home):
    reply = get(ws, _log_url(home))
    assert reply.headers["Cache-Control"] == NO_STORE


@pytest.mark.parametrize("path", ["/z4d/" + HASHED_BUNDLE, "/z4d/index.html"])
def test_nothing_is_stored_when_the_cache_is_disabled(home, path):
    reply = get(FakeWebServer(home, enableCache=0), path)
    assert reply.headers["Cache-Control"] == NO_STORE
    assert reply.headers["Pragma"] == "no-cache"


@pytest.mark.parametrize("enableCache", [0, 1])
def test_rest_answers_are_never_stored(home, enableCache):
    response = prepResponseMessage(FakeWebServer(home, enableCache=enableCache), setupHeadersResponse())
    assert response["Headers"]["Cache-Control"] == NO_STORE


def test_every_response_is_dated(ws):
    for path in ("/z4d/index.html", "/../secret.txt"):
        assert parsedate_to_datetime(get(ws, path).headers["Date"]).tzinfo is not None


@pytest.mark.parametrize("accept_encoding", ["gzip", None])
def test_vary_accept_encoding_when_compression_is_enabled(home, accept_encoding):
    ws = FakeWebServer(home, enableGzip=1)
    reply = get(ws, "/z4d/" + HASHED_BUNDLE, {"Accept-Encoding": accept_encoding} if accept_encoding else None)
    assert reply.headers["Vary"] == "Accept-Encoding"


def test_no_vary_when_compression_is_disabled(ws):
    assert "Vary" not in get(ws, "/z4d/" + HASHED_BUNDLE, {"Accept-Encoding": "gzip"}).headers


# ─── Response header hygiene ──────────────────────────────────────────────────

@pytest.mark.parametrize("path", ["/z4d/index.html", "/z4d/" + HASHED_BUNDLE])
def test_request_only_headers_are_not_sent_back(home, path):
    for ws in (FakeWebServer(home), FakeWebServer(home, enableCache=0)):
        reply = get(ws, path, {"Referer": "http://pi:9440/z4d/"})
        assert not {"Accept", "User-Agent", "Referer"} & set(reply.headers)


def test_rest_answers_carry_no_request_only_headers(ws):
    response = prepResponseMessage(ws, setupHeadersResponse())
    assert not {"Accept", "User-Agent"} & set(response["Headers"])


@pytest.mark.parametrize("path, content_type", [
    ("/z4d/index.html", "text/html; charset=utf-8"),
    ("/z4d/" + HASHED_BUNDLE, "text/javascript; charset=utf-8"),
    ("/z4d/assets/z4d_logo.png", "image/png"),
])
def test_charset_only_on_text_types(ws, path, content_type):
    assert get(ws, path).headers["Content-Type"] == content_type


def test_range_request_gets_the_whole_file(ws):
    # Range is not supported: answering 200 with the full body is valid HTTP
    reply = get(ws, "/z4d/" + HASHED_BUNDLE, {"Range": "bytes=0-3"})
    assert reply.status == 200
    assert reply.body == b"console.log(1)"


# ─── A complete request is answered without waiting for more bytes ────────────

class RecordingClientSocket(FakeClientSocket):
    """Records, for each recv(), whether the reply was already sent.

    On a real socket, a recv() before the reply blocks until the 1 s timeout.
    """

    def __init__(self, *packets):
        super().__init__(packets[0])
        self.pending += [packet.encode("utf-8") for packet in packets[1:]]
        self.reads_after_reply = []

    def recv(self, size):
        self.reads_after_reply.append(bool(self.sent))
        return super().recv(size)


@pytest.fixture
def recording_ws(ws):
    ws.clients, ws.webui_running = {}, True
    ws.received = []

    def answer(connection, data):
        ws.received.append(data)
        connection.sendall(b"HTTP/1.1 204 No Content\r\n\r\n")

    ws.onMessage = answer
    return ws


@pytest.mark.parametrize("request_", [
    "GET /rest-z4d/1/plugin HTTP/1.1\r\nHost: pi:9440\r\n\r\n",
    'POST /rest-z4d/1/setting HTTP/1.1\r\nHost: pi:9440\r\nContent-Length: 2\r\n\r\n{}',
])
def test_complete_request_is_answered_before_reading_again(recording_ws, request_):
    client = RecordingClientSocket(request_)

    handle_client(recording_ws, client, ("192.0.2.1", 50000))

    # one read for the request, the next one only once the reply is sent (keep-alive)
    assert client.reads_after_reply == [False, True]
    assert len(recording_ws.received) == 1


def test_body_sent_after_the_headers_is_still_read(recording_ws):
    client = RecordingClientSocket(
        "POST /rest-z4d/1/setting HTTP/1.1\r\nHost: pi:9440\r\nContent-Length: 2\r\n\r\n", "{}")

    handle_client(recording_ws, client, ("192.0.2.1", 50000))

    assert recording_ws.received[0]["Data"] == b"{}"


# ─── Other web pages cannot read the answers ──────────────────────────────────

def rest_answer(ws):
    response = prepResponseMessage(ws, setupHeadersResponse())
    response["Data"] = '{"PermitToJoin": 0}'
    return send(ws, response)


@pytest.mark.parametrize("path", ["/z4d/index.html", "/z4d/" + HASHED_BUNDLE, "/z4d/missing"])
def test_static_files_carry_no_cors_header(ws, path):
    assert not [name for name in get(ws, path).headers if name.startswith("Access-Control-")]


def test_rest_answers_carry_no_cors_header(ws):
    reply = rest_answer(ws)
    assert reply.body == b'{"PermitToJoin": 0}'
    assert not [name for name in reply.headers if name.startswith("Access-Control-")]


# ─── The browser never guesses a Content-Type ─────────────────────────────────

@pytest.mark.parametrize("path", ["/z4d/index.html", "/z4d/" + HASHED_BUNDLE, "/z4d/missing.js",
                                  "/z4d/assets/z4d_logo.png", "/../secret.txt"])
def test_static_files_are_never_sniffed(ws, path):
    assert get(ws, path).headers["X-Content-Type-Options"] == "nosniff"


def test_rest_answers_are_never_sniffed(ws):
    assert rest_answer(ws).headers["X-Content-Type-Options"] == "nosniff"


def test_not_modified_is_never_sniffed(ws):
    reply = get(ws, "/z4d/index.html", {"If-Modified-Since": formatdate(INDEX_MTIME, usegmt=True)})
    assert reply.status == 304
    assert reply.headers["X-Content-Type-Options"] == "nosniff"


def test_error_status_is_never_sniffed(ws):
    sock = FakeSocket()
    onMessage(ws, sock, {"Verb": "OPTIONS", "URL": "/rest-z4d/1/plugin", "Headers": {}})
    reply = parse_reply(sock)
    assert reply.status == 405
    assert reply.headers["X-Content-Type-Options"] == "nosniff"


# ─── Content-Security-Policy of the WebUI page (report-only) ──────────────────

CSP = "Content-Security-Policy-Report-Only"


def csp_directives(reply):
    return dict(directive.split(" ", 1) for directive in reply.headers[CSP].split("; "))


@pytest.mark.parametrize("path", ["/z4d/index.html", "/z4d/dashboard", "/../secret.txt"])
def test_webui_page_carries_the_policy(ws, path):
    directives = csp_directives(get(ws, path))
    assert directives["default-src"] == "'self'"
    assert directives["object-src"] == "'none'"
    assert "'unsafe-eval'" not in directives["script-src"]
    # the Domoticz custom menu frames the WebUI from another origin: never forbid it
    assert "frame-ancestors" not in directives
    assert "X-Frame-Options" not in get(ws, path).headers


def sha256_source(code):
    return "'sha256-" + base64.b64encode(hashlib.sha256(code.encode()).digest()).decode() + "'"


def test_policy_allows_the_theme_script_of_index_html(ws):
    # The light/dark theme script of the WebUI's src/index.html, as the build ships it
    theme = (Path(__file__).parents[3] / "www" / "z4d" / "index.html").read_text(encoding="utf-8")
    script = inline_code(theme).inline_scripts[0]
    assert "data-bs-theme" in script
    assert sha256_source(script) in csp_directives(get(ws, "/z4d/index.html"))["script-src"]


def test_policy_allows_no_inline_handler(ws):
    # 'unsafe-hashes' would let a hashed on* attribute run: the WebUI has none left
    assert "'unsafe-hashes'" not in csp_directives(get(ws, "/z4d/index.html"))["script-src"]


def test_policy_is_report_only(ws):
    assert "Content-Security-Policy" not in get(ws, "/z4d/index.html").headers


@pytest.mark.parametrize("path", ["/z4d/" + HASHED_BUNDLE, "/z4d/assets/z4d_logo.png"])
def test_policy_only_on_the_page(ws, path):
    assert CSP not in get(ws, path).headers


def test_no_policy_on_rest_answers(ws):
    assert CSP not in rest_answer(ws).headers


class InlineCode(HTMLParser):
    """Collects what a CSP must allow inline: the body of each <script> without src, and on* event handlers."""

    def __init__(self):
        super().__init__()
        self.inline_scripts = []
        self.handlers = []
        self._in_inline_script = False

    def handle_starttag(self, tag, attrs):
        # HTMLParser lowercases tag and attribute names, whatever their case in the file
        if tag == "script" and not dict(attrs).get("src"):
            self._in_inline_script = True
            self.inline_scripts.append("")
        self.handlers += [value for name, value in attrs if name.startswith("on") and value]

    def handle_endtag(self, tag):
        if tag == "script":
            self._in_inline_script = False

    def handle_data(self, data):
        # the browser hashes the script text exactly as written, whitespace included
        if self._in_inline_script:
            self.inline_scripts[-1] += data


def inline_code(html):
    parser = InlineCode()
    parser.feed(html)
    parser.close()
    return parser


def test_inline_code_is_found_whatever_the_case():
    found = inline_code('<SCRIPT>x()</SCRIPT><Script SRC="a.js"></Script><LINK ONLOAD="y()"><img onerror=z()>')
    assert found.inline_scripts == ["x()"]
    assert found.handlers == ["y()", "z()"]


def test_policy_covers_the_shipped_index_html():
    # A WebUI refresh that adds, changes or drops an inline script must update the hashes of WEBUI_CSP
    from Classes.WebServer.onMessage import WEBUI_CSP
    shipped = inline_code((Path(__file__).parents[3] / "www" / "z4d" / "index.html").read_text(encoding="utf-8"))
    assert not shipped.handlers, f"inline event handler in index.html, WEBUI_CSP does not allow it: {shipped.handlers}"
    allowed = {source for source in WEBUI_CSP.split("; script-src ")[1].split(";")[0].split() if source.startswith("'sha256-")}
    needed = {sha256_source(script) for script in shipped.inline_scripts}
    assert needed - allowed == set(), "inline <script> of index.html not in WEBUI_CSP"
    assert allowed - needed == set(), "hash in WEBUI_CSP for no inline <script> of index.html: drop it"


# ─── The browser reports policy violations to the plugin log ──────────────────

class ReportingWebServer(FakeWebServer):
    """Routes /rest-z4d/1/csp-report through the real dispatcher to the real handler."""

    def __init__(self, home, **conf):
        super().__init__(home, **conf)
        self.REST_COMMANDS = {"csp-report": {"Name": "csp-report", "Verbs": {"POST"},
                                             "function": lambda verb, data, parameters: rest_csp_report(self, verb, data, parameters)}}

    def do_rest(self, connection, verb, data, version, command, parameters):
        dispatcher.do_rest(self, connection, verb, data, version, command, parameters)


def csp_violation(blocked="https://evil.example/x.js", directive="script-src-elem", **extra):
    return {"csp-report": {"document-uri": "http://pi:9440/z4d/devices", "violated-directive": directive,
                           "effective-directive": directive, "blocked-uri": blocked,
                           "original-policy": "default-src 'self'", "disposition": "report", **extra}}


def post_report(ws, body):
    body = body if isinstance(body, str) else json.dumps(body)
    raw = (f"POST /rest-z4d/1/csp-report HTTP/1.1\r\nHost: pi:9440\r\nContent-Type: application/csp-report\r\n"
           f"Content-Length: {len(body)}\r\n\r\n{body}")
    method, url, request_headers, request_body = parse_http_request(raw)
    sock = FakeSocket()
    onMessage(ws, sock, decode_http_data(ws, method, url, request_headers, request_body.encode("utf-8")))
    return parse_reply(sock)


def csp_log_lines(ws):
    return [message for level, message in ws.logs if level == "Log" and "Content-Security-Policy" in message]


@pytest.fixture
def reporting_ws(home):
    return ReportingWebServer(home)


def test_policy_reports_to_the_plugin(ws):
    assert csp_directives(get(ws, "/z4d/index.html"))["report-uri"] == "/rest-z4d/1/csp-report"


def test_report_endpoint_is_registered_for_post():
    class Handlers:
        REST_COMMANDS = {}

        def __getattr__(self, name):
            return name

        def logging(self, level, message):
            pass

    handlers = Handlers()
    dispatcher.setup_list_rest_commands(handlers)
    assert handlers.REST_COMMANDS["csp-report"]["Verbs"] == {"POST"}
    assert handlers.REST_COMMANDS["csp-report"]["function"] == "rest_csp_report"


def test_violation_is_logged_once(reporting_ws):
    for _ in range(3):
        reply = post_report(reporting_ws, csp_violation(**{"source-file": "http://pi:9440/z4d/main.js", "line-number": 7}))
        assert reply.status == 204
        assert reply.body == b""
    [line] = csp_log_lines(reporting_ws)
    assert "'https://evil.example/x.js' (script-src-elem) on http://pi:9440/z4d/devices" in line
    assert "from http://pi:9440/z4d/main.js:7" in line


def test_distinct_violations_are_capped(reporting_ws):
    for n in range(rest_logging.MAX_CSP_REPORTS + 10):
        assert post_report(reporting_ws, csp_violation(blocked=f"https://cdn{n}.example/x.js")).status == 204
    assert len(csp_log_lines(reporting_ws)) == rest_logging.MAX_CSP_REPORTS


def test_long_fields_are_cut(reporting_ws):
    post_report(reporting_ws, csp_violation(blocked="https://x.example/" + "a" * 5000))
    [line] = csp_log_lines(reporting_ws)
    assert len(line) < 2 * rest_logging.MAX_CSP_FIELD + 200


@pytest.mark.parametrize("body", ["not json", "{}", '{"csp-report": "text"}', "[1, 2]", '{"csp-report": null}'])
def test_junk_report_is_ignored(reporting_ws, body):
    reply = post_report(reporting_ws, body)
    assert reply.status == 204
    assert not csp_log_lines(reporting_ws)

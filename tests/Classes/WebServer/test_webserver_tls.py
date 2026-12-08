#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TLS context of the WebUI server.

check_cert_and_key() builds the SSLContext the WebUI socket is wrapped with
when server.crt / server.key (or the SSLCertificate / SSLPrivateKey settings)
are present. It must refuse TLS 1.0 and 1.1 on its own, whoever calls it
(CodeQL py/insecure-protocol, code-scanning alert #1).
"""

import datetime
import os
import ssl
import types

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID

from Classes.WebServer.com import (check_cert_and_key,
                                 webui_certificate_paths, webui_uses_tls)


def _fake_webserver():
    return types.SimpleNamespace(logging=lambda *args, **kwargs: None)


def _write_self_signed(tmp_path):
    key = ec.generate_private_key(ec.SECP256R1())
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "localhost")])
    now = datetime.datetime.now(datetime.timezone.utc)
    cert = (
        x509.CertificateBuilder()
        .subject_name(name)
        .issuer_name(name)
        .public_key(key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now)
        .not_valid_after(now + datetime.timedelta(days=1))
        .sign(key, hashes.SHA256())
    )
    cert_path = tmp_path / "server.crt"
    key_path = tmp_path / "server.key"
    cert_path.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
    key_path.write_bytes(
        key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.TraditionalOpenSSL,
            serialization.NoEncryption(),
        )
    )
    return str(cert_path), str(key_path)


def test_context_refuses_tls_below_1_2(tmp_path):
    cert_path, key_path = _write_self_signed(tmp_path)

    context = check_cert_and_key(_fake_webserver(), cert_path, key_path)

    assert isinstance(context, ssl.SSLContext)
    assert context.minimum_version == ssl.TLSVersion.TLSv1_2


def test_no_context_without_certificate(tmp_path):
    _, key_path = _write_self_signed(tmp_path)

    assert check_cert_and_key(_fake_webserver(), str(tmp_path / "missing.crt"), key_path) is None


def test_no_context_with_invalid_certificate(tmp_path):
    cert_path, key_path = _write_self_signed(tmp_path)
    with open(cert_path, "w") as f:
        f.write("not a certificate")

    assert check_cert_and_key(_fake_webserver(), cert_path, key_path) is None


def test_certificate_paths_from_settings_else_plugin_folder(tmp_path):
    home = str(tmp_path)
    assert webui_certificate_paths({}, home) == (
        os.path.join(home, "server.crt"), os.path.join(home, "server.key"))
    assert webui_certificate_paths({"SSLCertificate": "/c.crt", "SSLPrivateKey": "/k.key"}, home) == (
        "/c.crt", "/k.key")


def test_webui_uses_tls_with_a_usable_certificate(tmp_path):
    """The custom menu page and run_server() agree on https."""
    cert_path, key_path = _write_self_signed(tmp_path)
    assert webui_uses_tls({"SSLCertificate": cert_path, "SSLPrivateKey": key_path}, str(tmp_path))
    # Defaults: server.crt / server.key in the plugin folder
    assert webui_uses_tls({}, str(tmp_path))


def test_webui_uses_no_tls_without_or_with_a_bad_certificate(tmp_path):
    assert not webui_uses_tls({}, str(tmp_path))
    cert_path, key_path = _write_self_signed(tmp_path)
    with open(cert_path, "w") as f:
        f.write("not a certificate")
    assert not webui_uses_tls({}, str(tmp_path))


# ---------------------------------------------------------------------------
# TLS handshake off the accept loop
#
# With the listening socket wrapped by wrap_socket(server_side=True), accept()
# ran the TLS handshake on the server loop thread, on a blocking socket. A client
# that opened the TCP connection and never sent its ClientHello stopped every
# other connection from being accepted, with no timeout. The handshake now runs
# in handle_client(), on the client thread, bounded by TLS_HANDSHAKE_TIMEOUT.
# ---------------------------------------------------------------------------

import socket  # noqa: E402
import threading  # noqa: E402
import time  # noqa: E402

import Classes.WebServer.com as com  # noqa: E402


def _start_tls_server(tmp_path):
    cert_path, key_path = _write_self_signed(tmp_path)
    received = []
    ws = types.SimpleNamespace(
        httpPort=None,
        httpIp=None,
        homedirectory=str(tmp_path),
        pluginconf=types.SimpleNamespace(pluginConf={"SSLCertificate": cert_path, "SSLPrivateKey": key_path}),
        hardwareID=1,
        client_threads=[],
        clients={},
        server=None,
        webui_running=False,
        logging=lambda *args, **kwargs: None,
        onMessage=lambda sock, data: received.append(data),
    )
    thread = threading.Thread(target=com.run_server, args=(ws, "127.0.0.1", 0), daemon=True)
    thread.start()

    deadline = time.monotonic() + 5
    while not ws.webui_running and time.monotonic() < deadline:
        time.sleep(0.01)
    assert ws.webui_running, "WebUI server did not start"
    return ws, ws.server.getsockname()[1], received


def _stop_tls_server(ws):
    ws.webui_running = False


def _client_context():
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    # Same floor as the WebUI server context (check_cert_and_key)
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2
    ctx.check_hostname = False
    # The test certificate is self-signed
    ctx.verify_mode = ssl.CERT_NONE  # nosec B501
    return ctx


def test_silent_client_does_not_block_other_tls_clients(tmp_path):
    ws, port, received = _start_tls_server(tmp_path)
    silent = socket.create_connection(("127.0.0.1", port), timeout=2)
    try:
        time.sleep(0.2)  # let the server loop accept the silent client first

        with socket.create_connection(("127.0.0.1", port), timeout=3) as raw:
            with _client_context().wrap_socket(raw, server_hostname="localhost") as tls:
                tls.sendall(b"GET /rest-z4d/1/plugin HTTP/1.1\r\nHost: localhost\r\n\r\n")

                deadline = time.monotonic() + 3
                while not received and time.monotonic() < deadline:
                    time.sleep(0.01)

        assert received, "a TLS client was not served while another client held its handshake"
        assert received[0]["Verb"] == "GET"
        assert received[0]["URL"] == "/rest-z4d/1/plugin"
    finally:
        silent.close()
        _stop_tls_server(ws)


def test_stalled_handshake_is_closed_after_the_timeout(tmp_path, monkeypatch):
    monkeypatch.setattr(com, "TLS_HANDSHAKE_TIMEOUT", 0.3)
    ws, port, _ = _start_tls_server(tmp_path)
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=3) as silent:
            # The server gives up on the handshake and closes the connection.
            assert silent.recv(1) == b""
    finally:
        _stop_tls_server(ws)


def test_plain_http_on_the_tls_port_is_refused(tmp_path):
    logged = []
    ws, port, received = _start_tls_server(tmp_path)
    ws.logging = lambda log_type, message: logged.append((log_type, message))
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=3) as plain:
            plain.sendall(b"GET / HTTP/1.1\r\nHost: localhost\r\n\r\n")
            try:
                plain.recv(1024)
            except ConnectionResetError:
                pass

        deadline = time.monotonic() + 3
        while not any(t == "Error" for t, _ in logged) and time.monotonic() < deadline:
            time.sleep(0.01)

        assert not received
        assert any(t == "Error" and "make sure to use https" in m for t, m in logged)
    finally:
        _stop_tls_server(ws)

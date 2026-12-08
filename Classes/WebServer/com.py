#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Implementation of Zigbee for Domoticz plugin.
#
# This file is part of Zigbee for Domoticz plugin. https://github.com/zigbeefordomoticz/Domoticz-Zigbee
# (C) 2015-2024
#
# Initial authors: zaraki673 & pipiche38
#
# SPDX-License-Identifier:    GPL-3.0 license

import os
import socket
import ssl
import threading
import time
import traceback


from Classes.WebServer.tools import (MAX_BLOCK_SIZE, redact_headers,
                                     redact_raw_request)

# Seconds a client has to complete the TLS handshake
TLS_HANDSHAKE_TIMEOUT = 10

def startWebServer(self):

    self.logging("Debug", "WebUI thread started")
    if self.server_thread:
        self.logging("Error", "start_logging_thread - Looks like logging_thread already started !!!")
        return

    # Create and start the server thread
    self.server_thread = threading.Thread( name="ZigbeeWebUI_%s" % self.hardwareID, target=run_server, args=(self,) )
    self.server_thread.daemon = False
    self.server_thread.start()


def close_all_clients(self):
    self.logging("Log", "Closing all WebUI client connections...")
    for client_addr, client_socket in self.clients.items():
        self.logging("Log", f"  - Closing {client_addr}")
        client_socket.close()
    self.clients.clear()


def canonical_header_name(name):
    """HTTP header names are case-insensitive: store 'content-length' as 'Content-Length'."""
    return "-".join(part.capitalize() for part in name.strip().split("-"))


def parse_http_request(data):
    """
    Parse an HTTP request string into its components.

    This function splits the HTTP request data into the request line, headers, and body. It assumes that
    the data follows the standard HTTP request format.

    Args:
        data (str): The HTTP request data as a string.

    Returns:
        tuple: A tuple containing:
            - method (str): The HTTP method (e.g., 'GET', 'POST').
            - path (str): The requested path (e.g., '/index.html').
            - headers (dict): A dictionary of headers where keys are header names (canonical case, e.g.
              'Content-Length') and values are header values.
            - body (bytes): The body of the request as a bytes object.

    Raises:
        ValueError: If the request line is malformed or the headers cannot be parsed correctly.
    """

    lines = data.split("\r\n")
    request_line = lines[0].strip()
    method, path, http_proto = request_line.split(" ", 2)

    headers = {}
    body = ""

    # Parse headers
    for line in lines[1:]:
        if not line.strip():
            break
        key, value = line.split(":", 1)
        headers[canonical_header_name(key)] = value.strip()

    # Parse body if present
    if "Content-Length" in headers:
        content_length = int(headers["Content-Length"])
        body = lines[-1] if content_length > 0 else ""

    return method, path, headers, body


def receive_data(self, client_socket, length=None):
    """
    Receive data from the client socket.

    Parameters:
    - client_socket: The socket from which to receive data.
    - length: The specific amount of data to receive (optional).

    Returns:
    - The received data as bytes.
    """
    chunks = []
    bytes_recd = 0
    try:
        while not (length and bytes_recd >= length):
            chunk = client_socket.recv(min(MAX_BLOCK_SIZE, length - bytes_recd) if length else MAX_BLOCK_SIZE)

            if not chunk:
                self.logging("Debug", "receive_data ----- No Data received!!!")
                break
            self.logging("Debug", f"receive_data ----- read {len(chunk)}")
            chunks.append(chunk)
            bytes_recd += len(chunk)
            if len(chunk) < MAX_BLOCK_SIZE:
                break

    except socket.error as e:
        self.logging("Debug", f"receive_data - Socket error with: {e}")
        return b""

    self.logging("Debug", f"receive_data ----- received {len(chunks)} chuncks")

    return b"".join(chunks)


def handle_client(self, client_socket, client_addr):
    """
    Handle an individual client connection.

    This method manages the interaction with a client, including receiving data,
    parsing HTTP requests, decoding the data, and invoking the appropriate message
    handler. It handles timeouts, socket errors, and unexpected exceptions gracefully,
    ensuring the client connection is closed properly.

    Args:
        client_socket (socket.socket): The socket object representing the client connection.
        client_addr (tuple): The address of the client.

    Steps:
        1. Log the connection and add the client socket to the clients dictionary.
        2. Set a timeout on the client socket.
        3. Enter a loop to handle incoming data while the server is running.
        4. Receive data from the client, decode it, and parse the HTTP request.
        5. Decode the HTTP data and call the onMessage handler.
        6. Handle socket timeouts, errors, and unexpected exceptions.
        7. Remove the client from the clients dictionary and close the socket on exit.

    Exceptions:
        socket.timeout: Logs and continues on socket timeout.
        socket.error: Logs and breaks the loop on socket error.
        Exception: Logs and breaks the loop on any other unexpected error.
    """
    self.logging("Debug", f"handle_client from {client_addr} {client_socket}")
    self.clients[str(client_addr)] = client_socket

    try:
        if isinstance(client_socket, ssl.SSLSocket) and not tls_handshake(self, client_socket, client_addr):
            return

        client_socket.settimeout(1)

        while self.webui_running:
            try:
                # Let's receive the first chunck (to get the headers)
                incoming_data = receive_data(self, client_socket)
                self.logging("Debug", f"incoming_data {len(incoming_data)} bytes")

                try:
                    incoming_data = incoming_data.decode('utf-8')
                    self.logging("Debug", f"incoming_data decoded {redact_raw_request(incoming_data)}")

                except UnicodeDecodeError:
                    self.logging("Debug", "Received non-UTF-8 data, handling as binary")
                    continue

                if not incoming_data:
                    self.logging("Debug", f"no data from {client_addr}")
                    break

                method, path, headers, body = parse_http_request(incoming_data)
                content_length = int(headers.get('Content-Length', 0))

                self.logging("Debug", f"handle_client from method: {method} path: {path} content_length: {content_length} len_body: {len(body)} headers: {redact_headers(headers)}")

                received_length = len(body)

                while received_length < content_length:
                    self.logging("Debug", f"handle_client received_length: {received_length} content_length: {content_length} {content_length - received_length}")
                    additional_data = receive_data(self, client_socket, content_length - len(body)).decode('utf-8')
                    if not additional_data:
                        self.logging("Debug", f"no additional_data from {client_addr}")
                        break
                    body += additional_data
                    received_length += len(additional_data)

                self.logging("Debug", f"handle_client content_length: {content_length} len_body: {len(body)}")
                self.onMessage(client_socket, decode_http_data(self, method, path, headers, body.encode('utf-8')))

            except socket.timeout:
                self.logging("Debug", f"Socket timeout {client_addr}")
                continue

            except socket.error as e:
                self.logging("Debug", f"Socket error with {client_addr}: {e}")
                break

            except Exception as e:
                self.logging("Log", f"Unexpected error with {client_addr}: {e}")
                self.logging("Log", f"{traceback.format_exc()}")
                break

    finally:
        self.logging("Debug", f"Closing connection to {client_addr}.")
        if str(client_addr) in self.clients:
            del self.clients[str(client_addr)]
        client_socket.close()


def webui_certificate_paths(plugin_conf, home_directory):
    """(certificate, private key) the WebUI uses: the SSLCertificate / SSLPrivateKey settings, else server.crt / server.key in the plugin folder."""
    certificate = plugin_conf.get("SSLCertificate") or os.path.join(home_directory, "server.crt")
    private_key = plugin_conf.get("SSLPrivateKey") or os.path.join(home_directory, "server.key")
    return certificate, private_key


def load_tls_context(cert_path, key_path):
    """The SSLContext the WebUI socket is wrapped with; raises if the files are missing or unusable."""
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(certfile=cert_path, keyfile=key_path)
    return context


def webui_uses_tls(plugin_conf, home_directory):
    """True when the WebUI will serve https: same files and same check as run_server(), without logging."""
    try:
        load_tls_context(*webui_certificate_paths(plugin_conf, home_directory))
    except Exception:
        return False
    return True


def tls_handshake(self, client_socket, client_addr):
    """
    Run the TLS handshake of an accepted client, on its own client thread.

    The listening socket is wrapped with do_handshake_on_connect=False, so accept()
    returns before the handshake. Done in accept(), a client that opens the TCP
    connection and never completes its ClientHello blocked the server loop, with no
    timeout, and every other connection waited in the listen backlog.

    Returns True when the handshake succeeded, False when the connection must be closed.
    """
    client_socket.settimeout(TLS_HANDSHAKE_TIMEOUT)
    try:
        client_socket.do_handshake()
        return True

    except ssl.SSLError as e:
        self.logging("Error", f"handle_client - SSL Error {e}, make sure to use https !!!")

    except (socket.timeout, TimeoutError):
        self.logging("Debug", f"handle_client - TLS handshake timeout with {client_addr}")

    except OSError as e:
        self.logging("Debug", f"handle_client - TLS handshake socket error with {client_addr}: {e}")

    return False


def check_cert_and_key(self, cert_path, key_path):
    """
    Check for the existence and validity of the SSL certificate and key files.

    This method verifies that the specified certificate and key files exist and are
    correctly formatted for use in an SSL context. If the certificate or key files
    are missing or invalid, SSL will not be enabled.

    Args:
        cert_dir (str): The directory where the certificate and key files are located.
        cert_filename (str): The filename of the certificate file. Defaults to "server.crt".
        key_filename (str): The filename of the key file. Defaults to "server.key".

    Returns:
        ssl.SSLContext or None: An SSL context if the certificate and key files are valid,
                                None otherwise.

    Steps:
        1. Construct full paths to the certificate and key files.
        2. Check if the certificate directory exists.
        3. Check if the certificate and key files exist.
        4. Attempt to load the certificate and key files into an SSL context to verify correctness.
        5. Log appropriate messages at each step for missing or invalid files.
        6. Return the SSL context if successful, or None if there are errors.

    Exceptions:
        ssl.SSLError: Logs SSL-specific errors encountered during certificate and key loading.
        Exception: Logs any other general errors encountered during the process.
    """
    # Check if cert and key files exist
    if not os.path.exists(cert_path):
        self.logging( "Log",f"Certificate file '{cert_path}' does not exist.")
        return None

    if not os.path.exists(key_path):
        self.logging( "Log",f"Key file '{key_path}' does not exist.")
        return None

    try:
        # Attempt to load cert and key to verify correctness
        context = load_tls_context(cert_path, key_path)

    except ssl.SSLError as e:
        self.logging( "Error",f"SSL error: {e}")
        return None

    except Exception as e:
        self.logging( "Error",f"Error: {e}")
        return None

    self.logging( "Debug", "Certificate and key files exist and are correct.")
    return context


def set_keepalive(sock, keepalive_time=60, keepalive_interval=10, keepalive_probes=5):
    """
    Enable TCP keep-alive on a socket and configure keep-alive parameters.

    This function enables the TCP keep-alive mechanism on the specified socket
    and sets the parameters for keep-alive probes. Keep-alive helps to detect
    broken connections by sending periodic probes when the connection is idle.

    Parameters:
    sock (socket.socket): The socket on which to enable keep-alive.
    keepalive_time (int, optional): The time (in seconds) the connection needs to remain
                                     idle before TCP starts sending keep-alive probes.
                                     Default is 60 seconds.
    keepalive_interval (int, optional): The time (in seconds) between individual keep-alive probes.
                                        Default is 10 seconds.
    keepalive_probes (int, optional): The maximum number of keep-alive probes TCP should send before
                                      dropping the connection. Default is 5 probes.

    Notes:
    - The availability of keep-alive parameters (TCP_KEEPIDLE, TCP_KEEPINTVL, TCP_KEEPCNT)
      may vary based on the operating system.
    - This function does not guarantee keep-alive will be effective on all platforms;
      it sets parameters only if the platform supports them.
    """

    sock.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)

    # The following options are platform-dependent.
    if hasattr(socket, 'TCP_KEEPIDLE'):
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPIDLE, keepalive_time)
    if hasattr(socket, 'TCP_KEEPINTVL'):
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPINTVL, keepalive_interval)
    if hasattr(socket, 'TCP_KEEPCNT'):
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPCNT, keepalive_probes)


def run_server(self, host='0.0.0.0', port=9440):   # nosec
    """
    Start the web server by creating and binding a socket on the specified IP and port.

    This method initializes the web server, optionally setting up SSL if the required 
    certificate and key files are found. The server listens for incoming connections 
    and handles them in separate threads.

    Args:
        host (str): The IP address to bind the server to. Defaults to '0.0.0.0'.
        port (int): The port number to bind the server to. Defaults to 9440.

    Steps:
        1. Logs the server start message.
        2. Uses configured IP and port if available.
        3. Creates a socket for the server.
        4. Checks for SSL certificates and sets up SSL context if available.
        5. Sets socket options and binds it to the specified host and port.
        6. Sets the socket to listen for incoming connections.
        7. Logs the status message indicating whether SSL is enabled.
        8. Starts the server loop to accept and handle client connections.

    Exceptions:
        Exception: Logs any errors encountered during the server setup and startup process.
    """

    self.logging( "Log", f"WebUI - server starting on {host} {port}")

    try:
        # Set up the server
        if self.httpPort:
            port = int(self.httpPort)
        if self.httpIp:
            host = self.httpIp

        self.logging( "Log", "++ WebUI - create socket")
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Check certificate and key
        server_certificate, server_private_key = webui_certificate_paths(self.pluginconf.pluginConf, self.homedirectory)
        self.logging( "Log", f"++ WebUI - SSL Certificate {server_certificate}")
        self.logging( "Log", f"++ WebUI - SSL Private key {server_private_key}")

        context = check_cert_and_key(self, server_certificate, server_private_key)
        if context:
            # The handshake runs in handle_client(), on the client thread, not in accept()
            self.server = context.wrap_socket( self.server, server_side=True, do_handshake_on_connect=False, )

        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        set_keepalive(self.server)

        self.logging( "Log", f"++ WebUI - bin socket on {host}:{port}")
        self.server.bind((host, port))
        # A browser opens about 6 connections at once on a page load; a backlog of 5
        # made the kernel drop the 6th SYN (TcpExtListenOverflows). The kernel caps it
        # at net.core.somaxconn.
        self.server.listen(socket.SOMAXCONN)
        self.server.settimeout(10)

        if context:
            self.logging("Log", f"WebUI Server started on SSL https://{host}:{port}")
        else:
            self.logging("Log", f"WebUI Server started on {host}:{port}")

        server_loop(self, )

        self.logging( "Log", "WebUI - server stopped")

    except Exception as error:
        self.logging( "Error", f"webui_thread - error in run_server {host} {port}")
        self.logging( "Error", f"               {error}")
        self.logging( "Error", f"               {str(traceback.format_exc())}")


def server_loop(self, ):
    """
    Main server loop for handling incoming client connections.

    This method runs the main server loop that accepts incoming client connections, 
    starts a new thread to handle each client, and manages exceptions and errors 
    that occur during the process. The server continues to run as long as the `self.webui_running` 
    attribute is set to True.

    The method performs the following tasks:
    1. Sets the `self.webui_running` attribute to True to start the server loop.
    2. Accepts incoming client connections using `self.server.accept()`.
    3. Logs the accepted connection and starts a new thread for each client using the `handle_client` method.
    4. Appends each client thread to `self.client_threads` for tracking.
    5. Handles `socket.timeout` exceptions by continuing the loop.
    6. Handles `ssl.SSLError` exceptions by logging an error message and continuing the loop.
    7. Handles generic exceptions by logging an error message and breaking the loop.
    8. On termination, calls `close_all_clients` to close all client connections and shuts down the server socket.

    Exceptions:
        socket.timeout: Logs a debug message and continues the loop.
        ssl.SSLError: Logs an SSL error message and continues the loop.
        Exception: Logs a generic error message and breaks the loop.

    """
    try:
        self.webui_running = True
        while self.webui_running:
            try:
                client_socket, client_addr = self.server.accept()

                set_keepalive(client_socket)

                self.logging("Debug", f"Accepted connection from {client_addr} {client_socket}")
                client_thread = threading.Thread( name=f"ZigbeeWebUIClient_{self.hardwareID}", target=handle_client, args=(self, client_socket, client_addr) )
                client_thread.daemon = True
                client_thread.start()
                self.client_threads.append(client_thread)
                
                # Clean up completed threads
                self.client_threads = [t for t in self.client_threads if t.is_alive()]

            except (socket.timeout, TimeoutError):
                self.logging("Debug", "server_loop timeout")
                continue

            except ssl.SSLError as e:
                self.logging("Error", f"server_loop - SSL Error {e}, make sure to use https !!!")
                continue

            except (ConnectionError, OSError) as e:
                self.logging("Debug", f"server_loop - Socket error {e}")
                continue

            except Exception as e:
                self.logging("Error", f"server_loop - Unexpected error: {e}")
                break

    finally:
        close_all_clients(self)
        self.server.close()
        self.logging("Debug", "Server shut down")


def decode_http_data(self, method, path, headers, body):
    return {
        "Verb": method,
        "URL": path,
        "Headers": headers,
        "Data": body
    }

            
def onConnect(self, Connection, Status, Description):

    self.logging("Error", "Connection: %s, description: %s onConnect for WebUI deprecated" % (Connection, Description))


def onDisconnect(self, Connection):

    self.logging("Error", "onDisconnect %s on WebUI deprecated" % (Connection))

def cleanup_threads(self):
    """Background thread to clean up completed client threads periodically."""
    while self.webui_running:
        self.client_threads = [t for t in self.client_threads if t.is_alive()]
        time.sleep(15)


def onStop(self):

    self.logging("Log", "WebUI shutdown in process...")
    # Make sure that all remaining open connections are closed
    
    self.webui_running = False
    
    time.sleep(1)  # Give some time for the server to stop accepting new connections

    if hasattr(self, "cleanup_thread") and self.cleanup_thread.is_alive():
        self.cleanup_thread.join()  # Wait for cleanup thread to exit

    for t in self.client_threads:
        if t.is_alive():
            t.join(timeout=2)  # Gracefully wait for client threads to finish
    
    self.server_thread.join()
    self.logging("Status", "++ WebUI shutdown completed [3/3]")
    

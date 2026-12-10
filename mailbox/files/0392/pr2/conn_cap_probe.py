#!/usr/bin/env python3
"""0392 PR2 live probe: the deployed bridge's connection cap, on loopback.

Opens 40 idle sockets to the service (its cap is 32), holds them ~0.4 s, then
makes one normal request and reports the status. Every socket is closed before
the script exits; the whole window is under a second.
"""
import socket
import http.client

HOST, PORT = "127.0.0.1", 8768
HELD = 40

held = []
try:
    for _ in range(HELD):
        try:
            held.append(socket.create_connection((HOST, PORT), timeout=3))
        except OSError as exc:
            print("connect %d failed: %r" % (len(held) + 1, exc))
            break
    print("held %d idle sockets" % len(held))
    import time
    time.sleep(0.4)
    conn = http.client.HTTPConnection(HOST, PORT, timeout=5)
    conn.request("GET", "/health")
    res = conn.getresponse()
    body = res.read().decode("utf-8", "replace")
    print("probe /health -> %d %s" % (res.status, body[:80]))
    conn.close()
finally:
    for sock in held:
        try:
            sock.close()
        except OSError:
            pass
    print("closed %d sockets" % len(held))

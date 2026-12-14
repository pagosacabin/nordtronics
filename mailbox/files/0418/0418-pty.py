#!/usr/bin/env python3
"""0418 probe: does an interactive `hermes chat` session start on v1.0.4?"""
import os, pty, select, signal, sys, time

cmd = ["hermes", "chat"]
pid, fd = pty.fork()
if pid == 0:
    os.environ["TERM"] = "xterm-256color"
    os.execvp(cmd[0], cmd)

buf = b""
deadline = time.time() + 25
started = False
while time.time() < deadline:
    r, _, _ = select.select([fd], [], [], 0.5)
    if r:
        try:
            chunk = os.read(fd, 65536)
        except OSError:
            break
        if not chunk:
            break
        buf += chunk
        if (b"Hermes" in buf or b"\xe2\x9f\xa5" in buf) and len(buf) > 50:
            started = True
    if started and time.time() > deadline - 12:
        break

# polite exit
try:
    os.write(fd, b"/exit\r")
    time.sleep(1.5)
    os.write(fd, b"\x03")
except OSError:
    pass

try:
    wp, status = os.waitpid(pid, os.WNOHANG)
    if wp == 0:
        os.kill(pid, signal.SIGTERM)
        time.sleep(0.5)
        wp, status = os.waitpid(pid, os.WNOHANG)
        if wp == 0:
            os.kill(pid, signal.SIGKILL)
            wp, status = os.waitpid(pid, 0)
except ChildProcessError:
    status = 0

text = buf.decode("utf-8", "replace")
print("BYTES:", len(buf))
print("STARTED:", started)
print("---- first 1200 chars ----")
print(text[:1200].replace("\x1b", "\\e"))
print("---- last 600 chars ----")
print(text[-600:].replace("\x1b", "\\e"))
print("WAIT STATUS:", status)

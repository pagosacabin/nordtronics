#!/usr/bin/env python3
"""0358 read-only console probe: ONE open of /dev/ttyUSB0, no termios/DTR/RTS changes.

Sends newline-terminated commands and logs every byte with a timestamp.
Read-only commands only (rep, list, free) -- no plant/del/reboot.
"""
import os, sys, time, select

PORT = "/dev/ttyUSB0"
log_path = sys.argv[1]
cmds = sys.argv[2:]

fd = os.open(PORT, os.O_RDWR | os.O_NONBLOCK)
out = open(log_path, "w", buffering=1)


def log(s):
    out.write(s)
    sys.stdout.write(s)


def drain(seconds, label):
    t0 = time.time()
    buf = bytearray()
    while time.time() - t0 < seconds:
        r, _, _ = select.select([fd], [], [], 0.2)
        if not r:
            continue
        try:
            d = os.read(fd, 65536)
        except BlockingIOError:
            continue
        except OSError as e:
            log(f"[err {e}]\n")
            break
        buf += d
    log(f"--- {label}: {len(buf)} B in {seconds:.0f}s ({len(buf)/seconds:.1f} B/s)\n")
    log(bytes(buf).decode("utf-8", "replace"))
    return bytes(buf)


log(f"=== open {time.strftime('%Y-%m-%d %H:%M:%S')}, cmds={cmds}, "
    f"O_NONBLOCK read/write, no termios writes (stty already raw -echo -hupcl)\n")
boot = drain(4.0, "pre-command drain")
for marker in (b"cardctl    : serial card access ready", b"boot       :", b"ESP-ROM"):
    log(f"marker {marker.decode()!r}: {boot.count(marker)}\n")
for c in cmds:
    log(f"\n>>> {c}\n")
    os.write(fd, (c + "\n").encode())
    t0 = time.time()
    drain(8.0 if c == "rep" else 6.0, f"after {c}")
log(f"=== end {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
os.close(fd)
out.close()

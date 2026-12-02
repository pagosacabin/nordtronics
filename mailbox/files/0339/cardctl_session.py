#!/usr/bin/env python3
"""0339 bench serial driver: open the frame console, send command lines, log both ways.

Usage: cardctl_session.py <logfile> [--seconds N] [cmd ...]

Opens /dev/ttyUSB0 with DTR/RTS deasserted so the board is not held in reset,
drains for --seconds, sends each command followed by a drain window, and writes
every byte (RX and TX, TX prefixed) to the logfile with a timestamp.
"""
import sys, time, serial

PORT = "/dev/ttyUSB0"
BAUD = 115200

def main():
    log_path = sys.argv[1]
    args = sys.argv[2:]
    idle = 12.0
    if args and args[0] == "--seconds":
        idle = float(args[1]); args = args[2:]
    s = serial.Serial()
    s.port = PORT
    s.baudrate = BAUD
    s.timeout = 0.2
    s.dtr = False
    s.rts = False
    s.open()
    s.reset_input_buffer()
    f = open(log_path, "a", buffering=1)
    f.write(f"=== session {time.strftime('%Y-%m-%d %H:%M:%S')} idle={idle}s cmds={args}\n")

    def drain(seconds):
        end = time.time() + seconds
        while time.time() < end:
            data = s.read(4096)
            if data:
                text = data.decode("utf-8", "replace")
                f.write(text)
                sys.stdout.write(text)
    drain(idle)
    for c in args:
        wait = 4.0
        if "@" in c:
            c, w = c.rsplit("@", 1)
            wait = float(w)
        f.write(f"\n>>> {c}\n")
        sys.stdout.write(f"\n>>> {c}\n")
        s.write((c + "\n").encode())
        s.flush()
        drain(wait)
    drain(2.0)
    s.close()
    f.write(f"=== session end {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.close()

if __name__ == "__main__":
    main()

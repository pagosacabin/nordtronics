---
task_id: "0365"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: "claimed interactively with Stephen at the bench, 2026-12-08; the four cronrunner mailbox jobs are paused for the duration and resumed on staging. Board: ESP32-C3 Super Mini on /dev/ttyACM0, USB Serial/JTAG."
---

# 0365 — Propane rebuild rung 1: prove the ESP32-C3 Super Mini host board (interactive bench session)

## Assignment

- Hermes: run the board test rig live with Stephen at the bench. Stephen
  does the physical steps (plug in, join the setup AP, enter WiFi);
  Hermes drives the tooling and calls each step. Cue Stephen before
  every physical action — he is the hands, you are the operator.
- Juno: verify the staged proof (chip ID, log excerpt, WiFi result)
  before close. No sensor work in this task.
- Stephen: at the bench, board in hand, ready to plug in when Hermes
  calls for it.

## Context

Propane detector rebuild (Stephen, Dec 8): the old board's wiring is
ripped out after a power issue, a box of electrolytic capacitors just
arrived, and the rebuild goes start-small — one gas sensor, added
slowly. Rung 1 is not the sensor. Rung 1 is proving the host board:
the ESP32-C3 Super Mini in Stephen's photo must show it enumerates,
flashes, boots clean, and holds WiFi before any sensor wiring touches
it. A flaky host board would poison every later rung's readings.

Prior state Hermes already knows: task 0208 produced the ESPHome
config for this rig (ADS1115 @0x48 on 5V, A0 MQ-6, A1 Figaro, buzzer
GPIO10, LED GPIO5, 2.50 V threshold); the board ran live from Nov 19
(0216 closed). This task re-proves the bare host after the teardown —
it does not re-litigate 0208. The reusable captive-portal skeleton
lives in the nordtronics repo at `firmware/skeleton/`.

## Task

Interactive session, in order. Report each step's result to Stephen as
it lands; do not batch silently to the end.

1. **Enumerate.** Stephen plugs the C3 Super Mini into USB. Identify
   the serial device (C3 native USB Serial/JTAG expected). If nothing
   enumerates, stop and work the cable/port problem with Stephen
   before going further — do not flash blind.
2. **Identify the chip.** esptool `chip_id` + `flash_id` (or
   equivalent): confirm ESP32-C3, flash size, MAC. Record the numbers.
3. **Flash a minimal test build.** ESPHome from the
   `firmware/skeleton/` pattern: captive-portal provisioning, logger
   on USB Serial/JTAG, API + OTA, a test device name (e.g.
   `propane-bench-test`). No sensor components, no ADS1115, no buzzer —
   host only. Compile must be clean; flash over USB.
4. **WiFi proof.** Board raises its fallback AP; Stephen joins it and
   enters WiFi credentials himself (no staged password files — his
   standing rule). Verify: association, DHCP IP, API reachable, OTA
   reachable, serial log clean of brownout/reset loops.
5. **Soak.** Leave it running 10 minutes on USB power. Log must show
   no resets, no WiFi drops, no watchdog complaints. Note the IP and
   uptime at the end.
6. **GPIO sanity (quick).** One output toggles cleanly (onboard LED
   pin or GPIO5 with a meter/LED if Stephen has one handy) — proves
   the pins the alarm path will use are alive. Keep it to a minute;
   the deep pin work belongs to later rungs.

## Success criteria

- Chip identified by tool output: ESP32-C3, flash size and MAC on
  record.
- Test build compiles clean and flashes over USB; serial log excerpt
  in the staged reply shows clean boot.
- WiFi: associated with a DHCP IP, API + OTA reachable, 10-minute
  soak with zero resets/drops in the log.
- GPIO toggle observed (Stephen's eyes or meter — his report counts).
- Verdict stated plainly: host board proven, or the specific failure
  and where it sits.

## Constraints

- Board only — no sensor, no ADS1115, no buzzer wiring in this task.
  The sensor rungs come after, one at a time.
- WiFi credentials are entered by Stephen through the captive portal;
  never staged in files or task text.
- Fast route; this is routine bench work. Cost block in the reply.
- If enumeration or flashing fails twice the same way, stop and
  report the measured failure instead of churning combinations.

## Proof

- esptool chip/flash identification output (file or excerpt with the
  numbers).
- Serial log excerpt: boot + WiFi association + soak window.
- The test ESPHome config committed to `pagosacabin/cabin-play` under
  `propane-shootout/` (bench work lives in cabin-play), branch + SHA
  cited. If Hermes judges the config throwaway, say so and cite the
  log files instead — but the chip ID and soak log are not optional.

## Reply format

Staged reply: step-by-step results (enumerate / identify / flash /
WiFi / soak / GPIO), the numbers (chip, flash, MAC, IP, soak
duration, reset count), proof pointers, cost block, and the plain
verdict on the host board. Open questions marked open.
claimed_by: "hermes (interactive, bench)"
claimed_at: "2026-12-08T15:46:44+00:00"

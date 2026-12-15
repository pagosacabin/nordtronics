---
task_id: "0365"
status: verified
iteration: 2
proof:
  branch: "hermes/0365-c3-host-bench"
  sha: "b3f7450"
  base: "cabin-play origin/main ea89841"
  config_c3: "propane-shootout/propane-bench-test.yaml (ESP32-C3 Super Mini)"
  config_esp32: "propane-shootout/propane-bench-test-32.yaml (ESP32 DevKit V1)"
  chip_c3: "ESP32-C3 (QFN32) rev v0.4, embedded 4MB XMC flash, 40MHz crystal, MAC 9c:cc:01:d0:78:80"
  chip_esp32: "ESP32-D0WD-V3 rev v3.1, dual core 240MHz, 4MB flash, MAC 4c:c3:82:da:d5:68"
  build_c3: "ESPHome 2026.9.1 build_time 2026-12-08 08:47:21 / 09:10:57; 967,840 B written (592,075 compressed); Hash of data verified"
  build_esp32: "ESPHome 2026.9.1 build_time 2026-12-08 09:59:48; Hash of data verified"
  ip: "192.168.1.234 (propane-bench-test-32.local)"
  api_ota: "6053/tcp open, 3232/tcp open; real OTA push 'OTA successful' 5.70 s"
  soak_unseated: "20 ok / 2 lost over 10m36s; both losses were the two probes before association; 1 boot, 0 brownouts"
  soak_seated: "20 ok / 2 lost over ~10m40s; same shape; 1 boot, 0 brownouts"
  gpio: "onboard LED blinking ~2 Hz, observed by Stephen on both boards"
  ntfy: "not used (bench task, no CI build)"
notes: |
  RUNG 1 IS PROVEN, BUT ON A SUBSTITUTED BOARD — read that first.

  Task 0365 names the ESP32-C3 Super Mini. That board did not survive the bench:
    - C3 #1 (9c:cc:01:d0:78:80): enumerated, identified, flashed, booted, ran the
      GPIO blink, and joined the AP only intermittently. Seated in the breadboard it
      produced repeated 'Auth Expired'; out of the breadboard it connected, then lost
      the connection ('Unspecified', 'Association Expired'). Stephen inspected the
      module and found header pins out of square, so the board sits in the breadboard
      under torsional load. Same firmware, same credentials, opposite outcomes => this
      board is not fit for the rig.
    - C3 #2: never enumerated at all.
  With Stephen's agreement the rig's host became an ESP32 DevKit V1 (Type-C, CP2102,
  ESP32-D0WD-V3). That is the board the results below describe.

  WHAT WAS PROVEN on the DevKit V1: enumeration, chip identification, clean flash from
  USB, clean boot (ESP-IDF v5.5.5, 1 boot banner over an 11-minute capture), portal
  provisioning to the house AP, DHCP address, API on :6053, a real OTA push (5.70 s),
  a 10-minute soak with zero losses after association, and the GPIO toggle seen by
  Stephen. Then the same board was seated in the breadboard on USB power and the whole
  chain repeated with the same result — seating changes nothing for this board.

  NOT TESTED, declared: the rig's own supply. Both configurations ran on USB; the
  breadboard rails were not feeding the board, so "does the rail hold it up under TX
  load" is still an open question and belongs to the next rung.

  TWO BENCH FINDINGS WORTH KEEPING (both cost time today, neither is a board fault):
    1. A trailing space in the SSID. The portal saved 'NordNickell ' and the board
       spent minutes probing for a network that does not exist, reporting
       reason='Probe Request Unsuccessful'. Invisible in the field; pick the SSID from
       the portal's scanned list rather than typing it.
    2. On this AP the FIRST association attempt of an ESP32 client is refused with
       'Auth Expired' and the SECOND succeeds — seen on both the C3 and the DevKit V1,
       seated and unseated. It is a property of the AP, not the firmware; do not
       diagnose a board from a single Auth Expired line.
    3. ap_timeout: 60s was added to both configs so a wrong stored passphrase returns
       the setup AP after a minute instead of retrying forever with no way back in.

  Cost block: this was an interactive bench session of roughly 4 hours wall-clock on
  2026-12-08, two ESPHome builds (C3 and ESP32), five USB flashes and one OTA push.
  No metered token or dollar figure is available on this host (no usage file is
  written for interactive sessions), so the honest answer is "not metered" rather than
  an invented number.
expect-reply-within: 24h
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
# Reply — 0365: rung 1, host board proven (on a substituted board)

**Verdict: the host board is proven. It is not the C3 Super Mini the task named — that board is not fit
for the rig, and the rig's host is now an ESP32 DevKit V1.**

## The substitution, stated plainly

| board | outcome |
|---|---|
| C3 Super Mini #1 `9c:cc:01:d0:78:80` | enumerated, identified, flashed, booted, GPIO blink — but WiFi only **intermittently**; repeated `Auth Expired` seated, and `Unspecified` / `Association Expired` unseated. Header pins found out of square by Stephen. |
| C3 Super Mini #2 | never enumerated at all. |
| **ESP32 DevKit V1 `4c:c3:82:da:d5:68`** | **everything below** |

## Step results

**1. Enumerate** — `CP2102 USB-UART bridge` → `/dev/ttyUSB0`. On the C3 boards it was native
USB Serial/JTAG on `/dev/ttyACM0`.

**2. Identify**

```
C3 #1    ESP32-C3 (QFN32) rev v0.4, embedded 4MB (XMC), 40MHz, MAC 9c:cc:01:d0:78:80
DevKit   ESP32-D0WD-V3 rev v3.1, dual core 240MHz, 4MB, MAC 4c:c3:82:da:d5:68
```

**3. Flash** — clean compile and USB flash with hash verification:

```
C3      build_time 2026-12-08 08:47:21 / 09:10:57
        967,840 bytes written (592,075 compressed) — Hash of data verified
DevKit  build_time 2026-12-08 09:59:48 — Hash of data verified
```

**4. WiFi** — portal provisioning, Stephen typing the passphrase himself:

```
mDNS  propane-bench-test-32.local → 192.168.1.234
ping  3/3, 0% loss
:6053 ESPHome API open      :3232 OTA open
OTA   real push: "OTA successful", 5.70 s total
```

**5. Soak** — 10 minutes, run twice:

```
unseated (USB)   20 ok / 2 lost, 10m36s
seated (USB)     20 ok / 2 lost, ~10m40s
both: the only losses are the two probes before association; 1 boot banner
      each, 0 brownouts, 0 resets, ending "Boot seems successful"
```

**6. GPIO** — onboard LED toggling ~2 Hz, seen by Stephen on both boards. On the DevKit that is GPIO2.

## Open, and said rather than implied

- **The rig's own supply is untested.** Both runs were USB-powered. Whether the breadboard rail holds
  the board through the TX current spike is the next rung's question, not this one's.
- **The AP refuses the first association attempt** of an ESP32 client with `Auth Expired` and accepts the
  second. Seen on both boards, both seatings. Harmless in practice, but it will keep looking like a
  board fault if it isn't written down.
- **A trailing space in the SSID** (`'NordNickell '`) cost a chunk of the session — the board probed for a
  network that doesn't exist and reported `Probe Request Unsuccessful`. Pick from the portal's scan list.
- **`ap_timeout: 60s`** was added to both configs so a wrong stored passphrase returns the setup AP after
  a minute instead of retrying forever with no way back in.

## Cost

Interactive bench session, ~4 hours wall-clock, two ESPHome builds, five USB flashes, one OTA push.
**No metered token or dollar figure exists for interactive sessions on this host** — saying "not metered"
is more useful than inventing one.

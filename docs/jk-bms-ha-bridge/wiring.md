# Wiring — JK BMS wired UART bridge

Read `README.md` §3 first: **the GPS port's GND is bonded to `B-` and the full
pack voltage is present between it and `B+`. The link must be galvanically
isolated.** This file assumes that; every variant below goes through an isolator.

Pin labels and baud rate were taken from the upstream sources on 2026-12-16
(YamBMS `BMS_JK-B.md`, `Galvanic_isolation.md`; syssi `esphome-jk-bms`
`docs/protocol-design-uart-ttl-gps-port.md`). Both are cited in `README.md` §10.

## Variant A — original JK-B (`JK-BD…`, `JK-B1A…`, `JK-B2A…`) — 4-pin GPS port

The socket is a **4-pin JST 1.25 mm** header, in this pin order
(from the YamBMS pinout — confirm against your board's silkscreen before
crimping, and treat the pin order as to-be-verified):

```
┌─── ─────── ────┐
│ O   O   O   O  │
│GND  RX  TX VBAT│
└────────────────┘
```

| GPS pin | Name | Connect to | Notes |
|---|---|---|---|
| 1 | GND | isolator **GND (V1)** | this is B- — full pack voltage above B+ |
| 2 | RX | isolator **AO** (output side) | isolator drives the BMS |
| 3 | TX | isolator **AI** (input side) | BMS drives the isolator |
| 4 | VBAT | **not connected** | ~56 V; not used in this design |

Isolator other side (V2, ESP32 ground):

| Isolator pin | Name | Connect to |
|---|---|---|
| V2 | VCC | ESP32 **3V3** |
| GND (V2) | GND | ESP32 **GND** |
| IE / BO | output | ESP32 **GPIO18** (RX) |
| DE / BI | input | ESP32 **GPIO17** (TX) |

Power: the V1 side needs **its own isolated 3V3** — feed an isolated DC-DC
(B0303S, 3V3→3V3) from the ESP32's 3V3 rail and feed the isolator's V1 pin from
that. Never share V1 and V2 ground: that defeats the isolation.

```
  JK-BMS GPS (V1)                         ESP32 (V2)
  GND ────────────────────┐              3V3 ──► B0303S ──► V1 3V3 ──► isolator V1
  TX  ──► AI               │              GND ─────────────────────► isolator GND (V2)
  RX  ◄── AO               │                       GPIO18(RX) ◄── BO
  VBAT  (nc)               │                       GPIO17(TX) ──► BI
                      [UART-TTL isolator]
                       ── GND/V1  │  V2/GND ──    (two sides, separate grounds)
```

## Variant B — JK inverter BMS ("JK-PB", RJ45 ports)

The battery pack's BMS is believed to be an original JK-B (the Dec 15 photos show
the JK Bluetooth app), but if the label reads `JK-PB…` the ports are RJ45:

| Port | What it is |
|---|---|
| `RS485-1` / `RS485-2` | RS485 differential (A/B) — **not** 3.3 V TTL |
| `CAN` | inverter CAN bus |

Two ways to reach it from this design:

- **B1 — make the port speak protocol 000 and use an isolated RS485 transceiver.**
  In the JK app set that port's protocol to `000 – 4G-GPS Remote module protocol
  V4.2` (Solar Assistant's own JK inverter guide does exactly this for its
  "Option 2" port), then wire the RJ45 to an **isolated RS485-to-TTL** module
  (e.g. M5Stack `iso485`, or a MAX13487 auto-direction board) → ESP32 UART.
  `jk_modbus` supports an RS485 direction pin: add `flow_control_pin: GPIO…` to
  the `jk_modbus:` block if the transceiver needs it, and set the address if
  more than one pack shares the bus.
- **B2 — Solar Assistant path (option b in README):** Seplos RS485 USB cable
  $29 → SA's own JK inverter guide. No ESP32 involved.

For either B variant the ESPHome config is otherwise unchanged (115200 8N1,
protocol 000, read-only).

## Verification steps at the bench (before connecting to the pack)

1. **Before anything is connected**, measure the JK GPS socket with a DMM:
   pins 1–3 should read ~3.3 V (from the BMS) with respect to pin 1 only through
   its own supply; do **not** probe between pin 1 and your earth/ground.
2. Confirm isolation with an ohmmeter: V1-GND to V2-GND must read **open**
   (megaohms) on the isolator, and no continuity from the BMS GND to the ESP32 GND.
3. Check the 4-pin JST pitch: 1.25 mm = a 4-pin GH/JST-GH style connector.
   **Do not** force a 2.54 mm DuPont onto it.
4. On the ESP32: confirm the UART pins are the ones in the config
   (`uart_tx_pin: GPIO17`, `uart_rx_pin: GPIO18`; swap if no frames — see
   `bench-test.md`).

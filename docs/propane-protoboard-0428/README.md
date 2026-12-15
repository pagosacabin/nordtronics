# 0428 — Propane rig: breadboard → protoboard build package

Source circuit: 0377 iteration 10, firmware `0377.1`,
`pagosacabin/cabin-play` branch `hermes/0377-propane-alarm-logic` @
`63c1bcf7d7f5e0cc39e3d5ad05ad784f22457c17`
(`propane-shootout/propane-377-alarm.yaml` header wiring block).
**No firmware, threshold, net or GPIO change in this move.** The board below
reproduces that wiring net-for-net; the only additions are decoupling and
test points, called out in §6.

Rig state on transfer: disarmed (since 2026-12-11 21:51Z), powered off since
Dec 13. Thresholds warn ≈10 %LEL / alarm ≈25 %LEL are 0405's derived,
unverified mapping — final arming is Stephen's call. **This package builds
and bench-checks wiring only: no arming, no gas test.**

## 1. Wiring map (net-for-net from 0377.1)

| From | To | Notes |
|---|---|---|
| USB 5 V (DevKit USB-C/micro) | `+5V` rail | feeds MQ-6 heater + electrode; measure at sensor, firmware assumes 5.0 V |
| DevKit `3V3` | ADS1115 `VDD` | logic rail only |
| DevKit `GND` | `GND` rail | single ground net: ADS, RL foot, divider foot, parked channels, LED, buzzer |
| GPIO21 | ADS1115 `SDA` | I2C 100 kHz |
| GPIO22 | ADS1115 `SCL` | |
| ADS1115 `ADDR` | `GND` | address **0x48** |
| MQ-6 heater pins (2/5) | `+5V` / `GND` | direct, short fat runs — see §3 |
| MQ-6 `A` | `+5V` | electrode supply |
| MQ-6 `B` | node `Vs` → ADS `A0` via divider; `Vs` → `RL` 10 kΩ → `GND` | Rs = RL·(5.0−Vs)/Vs |
| Divider | `Vs` —100 kΩ→ `A0` —100 kΩ→ `GND` | firmware `divider_scale = 2.1` (100 kΩ load folded in); **socket both resistors** (§5) |
| ADS `A1`, `A2`, `A3` | 10 kΩ each → `GND` | parking resistors, diagnostics read ~0 V |
| GPIO25 | 330 Ω → LED anode; LED cathode → `GND` | alarm/fault indicator |
| GPIO26 | 100 Ω → piezo `+`; piezo `−` → `GND` | passive buzzer, LEDC 2700 Hz tone (not a level) |

## 2. Layout (solderable perfboard / protoboard, ~165×55 mm class)

Grid is 2.54 mm. Reserve a 15×5-hole field per block; exact hole numbers are
Stephen's at the bench — **block separation and net identity are the spec**,
not absolute coordinates. Keep the four blocks apart, in this order, top→bottom:

1. **Power strip (top edge):** two long horizontal rails — `+5V` (upper) and
   `GND` (lower) — soldered bus wire along the full board length. ESP32
   DevKit plugs into a socket row field at the left; its 5 V/GND/3V3 pins land
   on the rails. Heater leads take the shortest path to this strip.
2. **ADS1115 block (centre-left):** 4-pin header footprint (VDD/GND/SDA/SCL),
   `ADDR` pad wired straight to the GND rail. A0 lands on a test pad (§4).
   Two 100 kΩ socketed positions between `Vs`, `A0`, GND stand immediately
   right of the ADS — this is the swap field for a post-baseline divider change.
3. **Sensor block (right, physically off the main field):** MQ-6 on its own
   small perfboard header, ≥30 mm from the ADS block on a short 4-wire loom
   (`+5V`, `GND`, `A`/`B` looped as heater+/heater−/electrode/`Vs`). RL
   (10 kΩ, **socketed**) sits at the sensor end of the `Vs` line, foot to GND,
   so a baseline-driven RL change is a plug swap at the sensor, not a board
   rework. Heater + electrode `A` both run back to the `+5V` rail.
4. **Outputs block (bottom-left, under the DevKit field):** GPIO25 → 330 Ω →
   LED → GND; GPIO26 → 100 Ω → piezo → GND. LED and piezo face up/outward so
   state is readable with the rig closed.

Airflow: drill/slot a vent cluster under and around the sensor head, and
mount the sensor board on 10 mm standoffs so air reaches the underside grid;
the heater end must not sit against the perfboard. Keep the buzzer's sound
holes uncovered.

## 3. Power runs that matter

- Heater (≈5 V / 31 Ω ≈ 160 mA nominal — verify by measurement, §7 step 2)
  and electrode `A` are the only heavy runs: rail-to-sensor in ≥24 AWG solid
  or soldered bus wire, no daisy-chaining through signal pads.
- `Vs` is a high-impedance sense node (Rs 50–80 kΩ): keep its run short,
  away from the heater leads, and **do not** route it parallel to GPIO26.
  Long `Vs` wire = antenna into a 20 s-mean input.
- One ground: star at the DevKit GND pin. No ground loops around the board.

## 4. Test points (label with permanent marker; 1-hole pads, ringed)

| TP | Net | Expected (clean air, §7) |
|---|---|---|
| TP1 | `+5V` at sensor | 4.9–5.1 V under heater load |
| TP2 | 3V3 at ADS VDD | 3.3 V ±0.06 |
| TP3 | `Vs` (MQ-6 B node) | ≈0.59–0.77 V (see §7 arithmetic) |
| TP4 | `A0` (ADS input, divider output) | ≈0.28–0.37 V |
| TP5 | GND (meter ref, next to TP1) | 0.000 V vs TP1's return |
| TP6 | GPIO25 | 0 V idle; ≈3.3 V alarming |
| TP7 | GPIO26 (at piezo +) | 0 V idle; 2.7 kHz burst while alarming |

## 5. Swap provisions (baseline may force a divider/RL change)

- **RL 10 kΩ socketed** at the sensor (§2.3). Post-baseline change = pull,
  plug new value, re-derive Rs with the new RL in the firmware constant.
- **Both divider 100 kΩ socketed** (§2.2). A divider change (e.g. scaling
  the node for a different RL) keeps every other net untouched; the firmware
  `divider_scale` must then be recomputed — with load RLd to GND,
  scale = (100k+100k)/100k adjusted for the parallel `Vs`-side load…
  simply: measure TP3/TP4 ratio at the bench and put that number in
  `divider_scale`. Do not guess it.
- Parked A1–A3 resistors soldered (not socketed): they never change.
- Two spare socketed 2-hole positions on the GND rail beside the ADS field
  for a future BME280 (0405's compensation question rides the same I2C bus,
  GPIO21/22, 3V3) — holes only, nothing fitted in this build.

## 6. Declared additions (not in the 0377.1 breadboard circuit)

1. **Decoupling:** 100 nF ceramic across ADS1115 VDD–GND, as close to the
   chip as the perfboard allows; 100 µF electrolytic across the `+5V` rail
   at the sensor end (heater inrush/current steps). These change no netlist
   member and no firmware constant.
2. **Test points TP1–TP7** (§4).
3. **Socketed RL and divider** (§5) — same values, different mounting.

Nothing else is added: no ack button (no spare GPIO — HA-only ack stands),
no BME280 fitted, no enclosure.

## 7. Bench verification procedure (post-build, Stephen at the bench)

Expected readings are stated **before** power-up, from the 0377 record:
clean-air Rs 55–75 kΩ ⇒ Vs = 5·10/(Rs+10) = **0.59–0.77 V**; A0 = Vs/2.1 ≈
**0.28–0.37 V** (matches the rig's logged 0.31–0.37 V). Parked channels
**< 0.05 V** (logged 0.034–0.048 V with resistors fitted).

0. **Cold checks (power off, USB unplugged):** continuity DevKit GND → every
   GND pad; MQ-6 B → RL → GND ≈ 10 kΩ from the `Vs` pad; divider TP3→TP4 and
   TP4→GND ≈ 100 kΩ each; A1/A2/A3 → GND ≈ 10 kΩ each; no `+5V`↔GND short.
1. **Rails, sensor unplugged:** USB in; TP1 4.9–5.1 V, TP2 3.3 V ±0.06.
   I2C scan in the ESPHome log finds `0x48`.
2. **Heater:** plug sensor in; TP1 still ≥4.9 V (a sag here = supply or run
   too thin); heater current ≈130–190 mA in the `+5V` leg (5 V / 31 Ω ≈
   160 mA nominal packet value — record the measured number, it is this
   sensor's).
3. **Clean air, ≥10 min warm-up** (heater stabilises first): TP3 within
   0.59–0.77 V, TP4 within 0.28–0.37 V, TP3/TP4 ratio ≈2.1 ±0.15. HA entities:
   `ADS A0` ≈ TP4, `Rs` 55–75 kΩ, `Rs/R0` whatever the restored R0 gives —
   **do not capture a new baseline or arm in this task**; record the numbers.
4. **Parked channels:** A1/A2/A3 each < 0.05 V in HA and at the pads.
5. **Hysteresis re-check by injection** (no gas, no resistor pulling):
   `Bench Inject A0` = 0.90 V held ≥25 s → trip at ratio ≤0.55, LED on
   (TP6 ≈3.3 V), buzzer bursts (TP7 2.7 kHz); Acknowledge while injected →
   60 s quiet → re-sound; inject off (−1), wait for averaged recovery above
   the 0.75 reset, Acknowledge → cleared, TP6/TP7 back to 0 V. Single-sample
   spike case (inject 0.45-ratio equivalent for 1 s) must **not** trip.
   (Same cases proven on the breadboard 2026-12-09; this re-proves the new
   wiring/ADC path, not the logic.)
6. **Fault guard, physical this time:** lift the `Vs` wire at TP3 for 30 s →
   A0 collapses toward 0 V → Sensor Fault at ≈30 s (20 s window + 10 s
   dwell), distinct LED pattern; reconnect → fault clears ≈4 s after the
   value returns into 0.02–2.00 V. (This upgrades 0377's injected-only proof
   to a physical disconnect — the one proof the breadboard never got.)
7. **Mobility check:** rig unplugged from the bench supply, carried as one
   unit (sensor loom flexed through its full arc, board tapped) — no
   intermittent A0 jumps in the HA graph, no connector fretting. Re-seat or
   strain-relieve (cable tie through perfboard holes at the loom exit)
   anything that moves.
8. **Leave it:** alarm **disarmed**, injection off (−1), photo of the built
   board filed to this task. Baseline capture at the tank is a later rung.

## 8. Parts list

On-hand first — everything below is already on the breadboard rig except the
perfboard, bus wire and test-point pads. **Missing = verify stock before
ordering; no purchase without Stephen.**

| # | Part | Value / spec | Qty | Source |
|---|---|---|---|---|
| 1 | ESP32 DevKit V1 | esp32doit-devkit-v1 (existing rig board) | 1 | reuse |
| 2 | ADS1115 breakout | @ 0x48 (existing) | 1 | reuse |
| 3 | MQ-6 module | existing sensor (heater 5 V) | 1 | reuse |
| 4 | Load resistor RL | 10 kΩ, **socketed** | 1 | rig / stock |
| 5 | Divider resistors | 100 kΩ, **socketed** | 2 | rig / stock |
| 6 | Parking resistors | 10 kΩ | 3 | rig (already fitted) |
| 7 | LED series | 330 Ω | 1 | rig |
| 8 | Buzzer series | 100 Ω | 1 | rig |
| 9 | LED, red 3 mm | — | 1 | rig |
| 10 | Piezo buzzer | Same Sky CPI-2316-5-85T passive 5 V | 1 | rig |
| 11 | Perfboard | solderable, 165×55 mm class | 1 | **verify stock** |
| 12 | Sensor sub-board + standoffs | perfboard offcut, 10 mm standoffs ×4 | 1 set | **verify stock** |
| 13 | IC/ component sockets | pin-header strips (DevKit, ADS, RL, 2× divider) | set | **verify stock** |
| 14 | Bus wire | solid-core ≥24 AWG for rails/heater | ~1 m | **verify stock** |
| 15 | Decoupling | 100 nF ceramic ×1, 100 µF 16 V electrolytic ×1 | 2 | **verify stock** |
| 16 | Test pads | 1-hole perfboard pads TP1–TP7 | 7 | board §2 |

## 9. Open calls carried forward (post-baseline, not build blockers)

- **Temperature compensation vs fixed R0** — 0377 iteration 10 verdict:
  burn-in mature, drift temperature-dominated; Stephen/Juno decision owed
  (BME280 + rolling baseline via 0405, or accept fixed R0 in writing).
  The two spare I2C socket positions (§5) keep that door open without a
  board respin.
- **R0 display defect** — HA `R0 Baseline` reads 0.0 after reboot while the
  restored 61.0679 kΩ is used by the alarm; fix queued with the next
  firmware edit (on_boot publish). Not a board change.
- **Mean vs median averaging** — disclosed weakness (a deep outlier can pull
  the 20 s mean across the trip line); selectable mode rides the next
  firmware edit. Not a board change.
- **Baseline (S_air clean vs combustible)** — captured at the tank, after
  this build, under Stephen's gas protocol and in his presence. May force
  the RL/divider swap §5 already provisions for.

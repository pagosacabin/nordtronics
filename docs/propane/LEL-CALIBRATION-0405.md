# 0405 beat 1 — MQ-6 LEL calibration mapping, two-stage thresholds, bench protocol

Status: BEAT 1 for Stephen/Juno approval. No gas work done or proposed to run
without Stephen present and the method approved in chat. Firmware/HA changes
below are specified, not yet flashed (0377 firmware lives in
`pagosacabin/cabin-play:propane-shootout/propane-377-alarm.yaml`, branch
`hermes/0377-propane-alarm-logic`; 0377 itself is decision-blocked on an
unsettled clean-air baseline, iteration 10).

## 1. Datasheet facts (Hanwei MQ-6, current web revision)

- Detection range 300–10,000 ppm (methane/propane per current hanwei.cn
  MQ-6/MQ-6B page; older revisions say butane/propane/LPG — the curve below is
  the LPG/propane curve in all revisions).
- Standard test circuit: Vc = 5.0 V ±0.1, VH = 5.0 V ±0.1, RL adjustable
  (curve taken at RL = 20 kΩ in the datasheet test circuit; RL changes VRL,
  not Rs — Rs = (Vc/VRL − 1)·RL is RL-independent given Vc is known).
- Ro in the sensitivity graph is defined as **Rs at 1,000 ppm LPG/propane**,
  20 °C ±2, 55–65 %RH. It is NOT clean-air resistance.
- Sensitivity spec: Rs(clean air)/Rs(2,000 ppm C3H8) ≥ 5 (current revision);
  slope α = R(3,000 ppm)/R(1,000 ppm) ≤ 0.6.
- Digitized curve anchors (LPG curve, log-log): (200 ppm, Rs/Ro ≈ 2.0),
  (1,000 ppm, 1.0 by definition), (10,000 ppm, ≈ 0.4). Power-law fit
  Rs/Ro = (ppm/1000)^−a gives a = log(5)/log(50) = **0.411** from the 200→10,000
  anchors; the α ≤ 0.6 spec requires a ≥ 0.44 at 3,000 ppm. Adopted band
  **a = 0.41–0.47, nominal 0.44**.

## 2. Re-anchoring to this rig

Rig (0377, cabin-play): MQ-6 on ADS1115 A0 through a 100k/100k divider;
firmware computes Rs = 10 kΩ·(5.0 − Vs)/Vs with Vs = A0×2.1 (i.e. effective
RL = 10 kΩ referred to the sensor node — the divider only scales the MCP
input; the curve re-anchor below uses the firmware's Rs and its measured
clean-air R0 = 61.07 kΩ, Dec 9 21:58 MST, so RL/Vc cancel out).
Define r = Rs/R0_rig (what 0377 logs as "Rs over R0").

The one unknown is **S_air = Rs(clean air)/Rs(1,000 ppm) = R0_rig/Ro_ds**:
- spec floor: Rs_air/Rs(2,000 ppm) ≥ 5 and Rs(2,000)/Ro = 2^−a ≈ 0.74
  ⇒ S_air ≥ 3.7;
- nominal (using the ≥5 sensitivity at face value): S_air ≈ 5;
- upper literature values for MQ-family clean-air/1,000 ppm ratios reach ~9.8.
**S_air cannot be derived from the datasheet — it is exactly what the bench
protocol (§5) measures.** All numbers below carry the band S_air ∈ [3.7, 9.83].

Mapping: ppm(r) = 1000·(S_air·r)^(−1/a);  r(ppm) = (ppm/1000)^−a / S_air.
Implemented and round-trip-tested in `lel_mapping_0405.py` (same directory).

### Where current points land (propane LEL = 21,000 ppm)

| point | r | ppm (S=3.7) | ppm (S=5 nom) | ppm (S=9.83) | %LEL nom |
|---|---|---|---|---|---|
| clean air | 1.00 | 36 | 20 | 4 | 0.1% |
| Dec 10 tank-change + stove-smoke dip | 0.85 | 61–87 | 29–46 | 6–11 | ~0.2% |
| **0377 current trip** | **0.55** | **177–221** | **85–116** | **16–28** | **~0.5%** |

(ranges span a = 0.41–0.47.) Read plainly: **the present 0.55 trip is not
"~halfway to explosive" — on the datasheet curve it sits at roughly
100 ppm propane ≈ 0.5 %LEL, i.e. ~20–50× below the 10 %LEL warn point.**
It is a very conservative early-warning trip, which also explains its
smoke sensitivity: the Dec 10 smoke-only dip to 0.85 maps to only
~30 ppm-equivalent — smoke is a strong MQ-6 interferent, so "ppm-equivalent"
for smoke must not be read as propane concentration. Detector practice
(warn 10 %LEL ≈ 2,100 ppm, alarm 25 %LEL ≈ 5,250 ppm) is far below the
current trip on this curve.

## 3. Two-stage thresholds (proposed defaults, HA-tunable)

| stage | target | r at S=3.7 | r nominal S=5 | r at S=9.83 | action |
|---|---|---|---|---|---|
| WARNING | 10 %LEL (2,100 ppm) | 0.19–0.20 | **0.144** | 0.072–0.075 | HA `binary_sensor` warn state + soft LED blink / short chirp, no latch |
| ALARM | 25 %LEL (5,250 ppm) | 0.12–0.14 | **0.096** | 0.047–0.052 | existing 0377 latch-until-acked behavior |

- Both expressed as HA-tunable fractions (`warn_fraction`, `trip_fraction`)
  alongside the existing 0377 tunables; defaults filled from the nominal
  column and re-based once S_air is measured (§5). **Do not move the live
  trip from 0.55 to 0.096 on curve math alone** — that would raise the trip
  concentration ~50× on paper evidence only. Proposed order: (1) implement
  stages + %LEL entity with warn/alarm fractions defaulting to current
  behavior-equivalents, (2) bench-measure S_air, (3) Stephen makes the final
  threshold call with measured-vs-predicted in hand. The current 0.55 trip
  stays armed meanwhile: at ~0.5 %LEL-equivalent it errs early, which for a
  stove-adjacent bench rig is the safe direction.
- Rate-of-rise: the curve is log-log (equal ratio change per decade), and
  rig drift (§6) is ±25 % over hours in clean air. A fast-rise warn
  (e.g. r falling >20 % in 60 s sustained) would discriminate a leak onset
  from drift/smoke creep; **recommended as an additional warning trigger,
  Stephen decides** — numbers: 20 %/min fall ≈ 0.9 decades/min at a≈0.44,
  faster than any observed clean-air drift (max ~26 %/4 h).

## 4. HA %LEL entity (specified, not yet live)

- `sensor.propane_est_pct_lel` computed on-device from the mapping above,
  device_class `gas`, unit `%`, attribute `calibration: "estimated — datasheet curve, S_air unmeasured (task 0405)"`.
  Labeling stays until §5 completes; then the attribute flips to
  `bench-verified <date>` with measured S_air.
- 0396 overview card gains the %LEL readout reading this entity (small
  amendment when the entity exists; coordinate with 0396's staged card).

## 5. Bench verification protocol — FOR STEPHEN'S APPROVAL, NO GAS YET

Goal: measure S_air (= r at a known 1,000 ppm step, by definition
r(1000 ppm) = 1/S_air) and check predicted r at the 10 %LEL and 25 %LEL
steps. Method: static enclosure, metered additions of a certified mix.

- **Source (Stephen's call, named for approval):** certified 1 % propane
  in air (10,000 ppm) cylinder with regulator + gas-tight syringe, or a
  2,100 ppm certified mix if available. No pure-propane canister work.
  Nothing to buy is assumed available — if neither is on hand, this step
  waits on Stephen's call (cost item, his decision).
- **Enclosure:** ~10 L sealed box (gasketed tote) with sensor head inside on
  its normal rig wiring, small fan for mixing, pass-through for syringe.
  Math: pure-propane equivalent at 25 %LEL in 10 L = 5,250×10⁻⁶ × 10 L =
  52.5 mL; at 10 %LEL = 21 mL. Total propane ever released per run ≤ 75 mL
  equivalent — trivially small, and in-enclosure concentration never
  exceeds 6,000 ppm (29 %LEL) even in the fault case of a double dose.
- **Steps** (1 % mix, syringe additions into 10 L, mixed 60 s, 120 s settle,
  log r): 0 (air), +0.53 L mix → 500 ppm, +0.53 L → 1,000 ppm,
  +1.1 L → 2,100 ppm (10 %LEL), +3.2 L → 5,250 ppm (25 %LEL). Each step:
  predicted r from §2 table vs measured; acceptance = measured within
  ±30 % of predicted band, else re-fit S_air (and a, if two steps disagree
  in slope) and re-verify once.
- **Safety bounds:** Stephen present for the whole run; wood stove cold/off;
  no ignition sources within 3 m; enclosure outdoors or in the shop doorway
  with ventilation; abort and vent if r falls below the 25 %LEL prediction
  at any lower step (indicates over-concentration) or any step overshoots
  its target by >2×. No flammable mixture in open room air at any point:
  additions happen only into the closed enclosure, vented outdoors.
- **Deliverable:** step log (predicted vs measured r per step) committed to
  cabin-play `propane-shootout/logs-0405/`; final claim sentence updated.

## 6. Smoke/interferent margin (numerical)

Worst observed smoke-only dip: r = 0.85 (Dec 10 tank-change + stove smoke,
6 ft). Clean-air drift Dec 9–10 (0377 iteration 10): r-equivalent swings
0.89–1.21 about R0 over hours (Rs 49–79 kΩ), max fall 26 %/4 h.
Against the nominal 10 %LEL warn fraction r = 0.144, smoke/drift would
have to fall a further **83 %** (0.85 → 0.144) to cross warning — smoke
alone at 6 ft cannot reach it on any observed data. Against the *current*
0.55 trip the margin is only 35 % (0.85 → 0.55), which is why the present
setup false-trips more readily. **Guidance: keep ≥6 ft from the stove,
do not weaken the 10 %LEL warn fraction for smoke; if nuisance warnings
appear at the new fractions, treat that as a placement problem (move the
rig), not a threshold problem.**

## 7. Honest claim available today

"The rig's present 0.55×R0 trip corresponds on the MQ-6 datasheet curve to
roughly 100 ppm propane (≈0.5 %LEL, band 16–221 ppm across curve/S_air
uncertainty) — an early warning, not an alarm at any standard %LEL point;
10 %LEL warn / 25 %LEL alarm fractions are derived (r ≈ 0.14 / 0.10
nominal) but NOT bench-verified and NOT yet armed."

Criteria status: (1) mapping+math delivered, independent recomputation
invited; (2) 0.55 trip and tank-change event located with bands ✓;
(3) thresholds specified as tunables, %LEL entity specified — implementation
in cabin-play gated on approval + §6 baseline decision in 0377;
(4) protocol above, awaits Stephen — no gas run; (5) smoke margin §6 ✓;
(6) honest claim above ✓ (beat-1 strength).

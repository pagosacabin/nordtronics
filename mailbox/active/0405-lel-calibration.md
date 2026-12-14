---
task_id: "0405"
status: in_progress
iteration: 4
beat: 2
blocked: true
proof:
  branch: hermes/0405-lel-calibration
  sha: 50e316de0e7ed81d92714726e9a2a88e540e1972
  run: none
  run_reason: >-
    Enumerated .github/workflows/: android-build (branch android-toolchain-setup
    only), android-companion-v0 (named branches + android/companion-v0 paths),
    detection-sim (main + python/detection-sim paths), website-check (main +
    named branches), backend/platformio (path filters backend/** etc.). None
    triggers on hermes/0405-lel-calibration or docs/propane/**; gh run list
    --branch hermes/0405-lel-calibration returned empty. Deliverable is a
    worked mapping + tested model script, verified locally.
  files:
    - docs/propane/LEL-CALIBRATION-0405.md
    - docs/propane/lel_mapping_0405.py
cost:
  model: google/gemma-4-31b-it:free
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 1
  rate_window: off-peak
  rates_used: "free tier ($0); per-call usage not exposed to this harness"
  cost_usd: 0
notes: |
  HOLD 2026-12-14 (Juno relaying Stephen): propane baseline work on 0377 and 0405 is ON HOLD
  until the crew and router are solidified. Do not push calibration steps until Stephen lifts
  the hold. The rig was powered off last night (Dec 13-14) for cold and power reserve.
  Next propane step when resumed: move the breadboard rig to a protoboard once the circuit
  is stable. See "## Hold — 2026-12-14" at the end of this file.

  BEAT 1 STAGED (mapping + thresholds + protocol for Stephen approval; NO gas
  work, per the task's two-beat format). worker-B | provider=openrouter |
  model=google/gemma-4-31b-it:free (model_router --refresh, ledger 2/1000,
  fallback=false, reasoning inactive) | requests: router ledger 2, no retries,
  no stalls | outcome: beat-1 staged, firmware/HA/gas gated below.

  HEADLINE RESULT: the current 0.55xR0 trip is NOT near any %LEL danger point.
  On the Hanwei MQ-6 curve (Ro = Rs at 1000 ppm LPG, RL=20k test circuit,
  Vc/VH=5.0V) re-anchored to this rig's clean-air R0=61.07k, r=0.55 maps to
  ~100 ppm propane = ~0.5 %LEL (band 16-221 ppm over S_air 3.7-9.83 x
  a 0.41-0.47). The Dec 10 smoke dip (r=0.85) maps to ~37 ppm-equivalent
  (band 6-87). 10 %LEL warn (2100 ppm) = r~0.144 nominal (band 0.072-0.20);
  25 %LEL alarm (5250 ppm) = r~0.096 nominal (band 0.047-0.14). Full signed
  math, digitized anchors (200ppm/2.0, 1000/1.0, 10000/0.4), and the tested
  model: docs/propane/LEL-CALIBRATION-0405.md + lel_mapping_0405.py on
  hermes/0405-lel-calibration @ 50e316d (script run: round-trip OK).

  THE UNRESOLVED UNKNOWN is S_air = R0_rig/Ro_datasheet (clean-air Rs over
  Rs-at-1000ppm). Datasheet spec floors it at >=3.7; literature reaches ~9.8.
  It cannot be derived from the datasheet -- the bench protocol measures it
  directly (r at a known 1000 ppm step IS 1/S_air). Juno: please recompute
  independently, especially the S_air floor derivation and a-band.

  NOT DONE, deliberately: (1) firmware two-stage thresholds + HA %LEL entity
  are SPECIFIED (doc sections 3-4) but not implemented/flashed -- 0377
  firmware lives in pagosacabin/cabin-play (propane-shootout/propane-377-
  alarm.yaml), that task is decision-blocked on the unsettled baseline
  (iteration 10), and moving the live trip 0.55 -> 0.096 on curve math alone
  would raise the trip ~50x on paper evidence. Recommendation in doc: keep
  0.55 armed (errs early = safe direction), implement stages with defaults
  at current behavior, measure S_air, Stephen makes the final call.
  (2) No gas run: protocol (doc section 5) awaits Stephen's approval and a
  certified-mix source decision (named for his call; nothing purchased).
  (3) Rate-of-rise warning trigger specified with numbers (20%/60s vs
  observed max clean-air drift 26%/4h) -- Stephen decides.

  SMOKE MARGIN (numerical): worst smoke dip r=0.85 vs nominal warn r=0.144
  needs a further 83% fall to cross; vs current trip 0.55 the margin is only
  35%. Guidance: >=6 ft from stove stands; do not weaken thresholds for
  smoke, move the rig instead if nuisance warnings appear at new fractions.

  HONEST CLAIM (beat-1 strength): "The rig's 0.55 trip ~= 100 ppm propane
  (~0.5 %LEL, band 16-221) on the datasheet curve -- an early warning, not
  a %LEL alarm; 10 %LEL/25 %LEL fractions (r~0.14/0.10) are derived but
  neither bench-verified nor armed."
  TANK-METHOD EVALUATION (iter 5, 2026-12-11 21:45 MST, Hermes): sealed 10 L box +
  syringe dilution can meet the beat-2 bar (~12% RSS vs +/-30% band; gas-side ~6%,
  sensor repeatability dominates); near-tank exposure cannot anchor S_air (Juno
  right). Hard trap: a syringe drawn at tank pressure (54-107 psig) overdoses ~8x
  (10 mL -> ~8,300 ppm, ~40 %LEL) -- draw at ~1 atm or pressure-correct. Safety:
  1,000 ppm = 4.8 %LEL, 2,100 = IDLH, 5,250 = 25 %LEL; MQ-6 coil ~300 C vs 470 C
  autoignition; the tank fitting, not the box, is the credible ignition/overdose
  point. Cost: tank route needs ~$75-150 of parts unless syringe/regulator are on
  hand; McNeill option 1 at $55 is cheaper if they must be bought. NO PURCHASE --
  Stephen decides tank vs McNeill after reading the evaluation (section iter 5).
claimed_by: "worker-B"
---

## Reply (beat 1)

Staged for Stephen/Juno approval before any gas work. Mapping, worked math, threshold table, HA entity spec, bench protocol, and smoke-margin numbers are in `docs/propane/LEL-CALIBRATION-0405.md` on branch `hermes/0405-lel-calibration` (tip 50e316d, run: none — enumerated in proof); executable model in `docs/propane/lel_mapping_0405.py` (run locally, round-trip OK). Key findings and everything deliberately NOT done are in `notes:` above. Next beat requires: Stephen approves the section-5 protocol + certified-mix source, and the 0377 baseline decision lands. No real-gas test has run.


## Iteration 3 (2026-12-11 18:54 MST — Stephen approved beat 2)

Stephen approved the section-5 bench protocol. Beat 2 authorized: measure S_air directly (r at a known 1,000 ppm step = 1/S_air). Juno's independent recompute confirms beat-1 math within stated bands (curve exponent a≈0.41–0.47; 10% LEL r≈0.12–0.14, 25% LEL r≈0.10 at nominal S_air).

Gates that remain:
- Certified-mix source: present options with prices; Stephen approves before any purchase. Nothing bought yet.
- Final threshold arming waits on the 0377 baseline decision; 0.55 trip stays armed (errs early).
- Firmware two-stage thresholds + HA %LEL entity: implement with defaults at current behavior once S_air is measured; Stephen makes the final call.

 worker-B tick 2026-12-11 20:15 MST | provider=openrouter (harness; model_router --refresh errored: no OPENROUTER_API_KEY for worker-b in this env, so no new roster selection/ledger entry this tick) | outcome: DECISION OWED — certified-mix purchase not approved yet, nothing bought, no gas run, S_air still unmeasured. Options priced below; 0.55 trip remains armed. Parked in active/, no proof for beat 2.

## Beat 2 — DECISION OWED: certified-mix purchase (Stephen)

Beat-1 mapping stands on hermes/0405-lel-calibration @ 50e316d (docs/propane/). Beat 2 cannot measure S_air without a certified source. Options found 2026-12-11 (list prices, before hazmat/shipping/regulator):

1. McNeill International propane calibration gas, balance air, custom concentration — from $55.00, ships 1–3 weeks direct. Cheapest path to an exact 1,000 ppm (or 2,100 ppm) mix on demand.
2. Bacharach 0023-4009 propane 50% LEL cylinder — $86.58 sale (list $96.20) + $120 hazmat/handling fee at Global Test Supply, 2–3 weeks. (Higher concentration than needed; dilution math in protocol still applies.)
3. Bacharach 0051-4028 propane 25% LEL (5,250 ppm), 8.98 gal — $168.30–$175.03 + $120 hazmat, 2–3 weeks.
4. Airgas 1% propane in air, 227 L disposable, CGA 165, Certified Reference Material — $425.00/cylinder (login price), no hazmat fee quoted.

Also needed regardless of choice: compatible regulator + gas-tight syringe (not priced here — confirm with vendor/Stephen's existing kit). Recommendation: option 1 or 2; option 4 is 5–8x the cost for volume this one-shot protocol (≤5.4 L of mix total, §5 steps) does not need.

DECISION OWED: which option (if any) Stephen approves buying, and separately the 0377 baseline decision before thresholds move. Until then: NO purchase, NO gas run, 0.55 trip stays armed, task stays parked here.

## Iteration 5 — tank-method evaluation (Juno directive 2026-12-11 21:19/21:22 MST)

Stephen's decision: **tank method first**; McNeill option 1 (from $55) is the fallback if the tank numbers do not close. No purchase until this verdict.

**Verdict: the tank method can meet the beat-2 bar, but only in the sealed-dilution form — not by exposing the sensor near the tank.** Near-tank exposure gives an uncontrolled concentration and cannot yield S_air (Juno is right). A sealed 10 L enclosure plus a syringe-measured injection gives a known step; the projected 1-sigma error is ~12%, inside the ±30% acceptance band, and the dominant term is the sensor, not the gas source.

### Numbers Stephen asked for (looked up)

| Quantity | Value | Source |
|---|---|---|
| Propane vapour pressure, 0 °C | 474 kPa abs (68.8 psia, 54 psig) | fluidprops (CoolProp), propane saturation table |
| Propane vapour pressure, 20 °C | 836 kPa abs (121.3 psia, 107 psig) | same |
| Propane vapour pressure, 25 °C | 952 kPa abs (138 psia, 123 psig) | same |
| Propane vapour pressure, 50 °C | 1,713 kPa abs (248 psia) | same |
| Autoignition temperature | 470 °C | Wikipedia propane data page |
| LEL / UEL | 2.1 / 9.5 %vol (21,000 / 95,000 ppm) | CPS Calibrations, Sensing Oy LEL chart |
| IDLH | 2,100 ppm (= 10 %LEL) | Wikipedia propane data page |
| MQ-6 detection range | 300–10,000 ppm propane | Hanwei MQ-6 datasheet |
| MQ-6 heater | VH 5 V, PH ≤ 900 mW (hot coil ≈ 300 °C class) | MQ-6 datasheet (Winsen/Hanwei) |
| Gas-tight syringe accuracy | ±1 % of volume (Hamilton 10 mL Gastight) | Hamilton 1000-series spec |
| Regulator delivery | first stage ≈ 10 psi; second stage 11 inWC ≈ 0.4 psi; adjustable 0–30 psi | propane regulator references |

Concentration arithmetic for the enclosure: 10 mL of propane at atmospheric pressure into 10 L = 1.0×10⁻³ = **1,000 ppm**. 5.25 mL = 525 ppm; 21 mL = 2,100 ppm (10 %LEL); 52.5 mL = 5,250 ppm (25 %LEL).

**The pressure trap:** a syringe filled directly from the tank draws at 54–107 psig, not at 1 atm. 10 mL at 20 °C tank pressure injected into 10 L is 10 × ~8.3 = **~8,300 ppm (≈40 %LEL)**, not 1,000 ppm — an eight-fold overdose and the exact concentration where the MQ-6's hot coil becomes an ignition question. The draw must come off a regulator at ≈1 atm (or a Tedlar bag filled from a regulator), or the pressure ratio must be measured and divided out.
### Accuracy budget — tank dilution vs certified mix

Method assumed: 10 L gasketed tote, sensor head inside, small fan, septum injection port; HD-5 propane drawn at ~1 atm; 60 s mix, 120 s settle; read r at each step.

| Term | Tank + syringe (1σ) | Certified 1 % mix | Note |
|---|---|---|---|
| Gas composition | ±3–5 % | ±2 % (certificate) | HD-5 is ≥95 % propane + propylene/butane; MQ-6 responds to C3/C4 similarly but propylene ~1.2× |
| Injected volume | ±2 % (syringe ±1 %, reading ±1 %) | ±2 % (syringe) | same hardware either way |
| Enclosure volume | ±2 % | ±2 % | water-fill calibration of the tote |
| Mixing completeness | ±5 % | ±5 % | fan 60 s; dead corners in a tote are the real limit |
| Wall adsorption / sensor consumption | ±3 % | ±3 % | propane on HDPE/steel is small; the catalytic bead burns gas in a closed volume, so a slow downward drift over minutes is expected — read at a fixed settle time |
| Temperature | ±2 % | ±2 % | volumetric ppm is T-independent if both volumes are at the same T; the sensor heater warms the box a few K → mild dilution bias |
| Barometric / altitude | ±1 % | ±1 % | injection and enclosure at the same ambient pressure |
| Sensor repeatability | ±8 % | ±8 % | dominates both methods (MQ-6, uncalibrated lot) |
| **RSS total** | **≈12 %** | **≈10 %** | acceptance bar is ±30 % of the predicted band |

So the tank method's own gas-side uncertainty (~6 %) is not the limiting term: the sensor's repeatability is. The tank route costs about 2 percentage points of total error versus a certified cylinder — well inside the beat-2 bar's ±30 %.

**Caveat that must be written into the log:** the certified mix carries traceability (a certificate); the tank method's "known" concentration rests on a calibrated syringe plus a calibrated box volume. That is defensible for S_air (a single-point ratio), but if a step lands outside ±30 % the two methods disagree about *why* — with a certified mix the gas is above suspicion, with the tank it is not. Re-verify any anomalous step with a second independent dilution before re-fitting S_air.

**Propane purity note:** HD-5 is not pure propane (≈95 % C3, ≤5 % propylene/butane). At the 1,000 ppm step the MQ-6 sees maybe 3–5 % more response than pure propane would give — inside the budget above, but it must be stated, not ignored.
### Safety

- **Concentrations in the box:** 1,000 ppm = 4.8 %LEL; 2,100 ppm = 10 %LEL (= IDLH); 5,250 ppm = 25 %LEL. All are below LEL, and the protocol already caps a double dose at ~6,000 ppm (29 %LEL).
- **Hot coil vs autoignition:** the MQ-6 heater runs at roughly 300 °C against propane's 470 °C autoignition — a ~170 °C margin in clean air. That margin is why the box must never approach LEL: a local rich pocket at the bead during injection is the only credible ignition path. Inject at the far end of the box, mix before the gas reaches the sensor, and never inject into a box that is already above ~25 %LEL.
- **The tank connection is the real hazard, not the box.** Opening a tank valve to atmosphere releases ~100 % propane at the fitting; a 10 mL syringe is not a pressure vessel and must never be connected to tank pressure. Use a first-stage regulator (≈10 psi) plus a needle valve or a Tedlar bag, outdoors, no ignition sources within 3 m, and vent the box outdoors (propane is ~1.5× air density and pools low).
- **Quantities:** total propane released per full run ≤ 75 mL gas equivalent (0.15 g). Trivial in mass, but it is released into an enclosure that is then vented — not into the room.
- **Stephen present for the whole run**, wood stove cold, per the existing protocol bounds.

### Does it meet the beat-2 bar?

The bar: measure S_air from a known 1,000 ppm step (r(1000) = 1/S_air), then check predicted r at 10 %LEL and 25 %LEL within ±30 %, else re-fit once.

- **Yes, with the sealed-dilution form.** The step concentration is known to ~6 % from the gas side, total ~12 % with the sensor, and the acceptance band is ±30 %.
- **No, in the near-tank exposure form.** Juno's assessment stands: exposing the sensor near the tank gives an uncontrolled concentration (it varies with distance, draught and tank temperature) and cannot anchor S_air at all.
- **Three conditions that make the tank method admissible:** (1) draw at ~1 atm or pressure-corrected; (2) calibrate the box volume by water fill and record it; (3) state the HD-5 composition and read at a fixed settle time so sensor consumption is constant across steps.

### Cost / fallback

- Tank route: gas is already on hand; incremental parts are a 10 mL gas-tight syringe (~$30–60), a septum port/fittings (~$15–30), a low-pressure regulator or Tedlar bag (~$20–40), and a gasketed 10 L tote (~$10–20). If none of that is on the shelf, the parts exceed the $55 McNeill option.
- **Recommendation:** if a gas-tight syringe and a regulator/bag are already in the shop, run the tank dilution — it is traceable enough for S_air and avoids a cylinder lead time. If they must be bought, McNeill option 1 at $55 is the cheaper and cleaner path, and the certified mix removes the composition caveat entirely.
- Either way: **no purchase until Stephen's verdict**, per this directive.

### What this changes in the protocol

Section 5 currently names a certified mix as the source. If Stephen picks the tank method, section 5's source line becomes: "HD-5 tank → first-stage regulator → Tedlar bag or low-pressure septum → 10 mL gas-tight syringe → septum into the 10 L box; box volume water-calibrated; composition recorded; inject at the far port, mix 60 s, settle 120 s." The step volumes stay the same targets (5 / 10.5 / 21 / 52.5 mL of pure propane for 500 / 1,000 / 2,100 / 5,250 ppm in 10 L).

## Hold — 2026-12-14 (Juno relaying Stephen)

Propane baseline work on 0405 and 0377 is **ON HOLD** until the crew and router are solidified.
Do not push calibration steps until Stephen lifts the hold (`blocked: true` set in front matter).
The rig was powered off last night (Dec 13-14) for cold and power reserve, so no gas run or
live read is possible under this hold. When work resumes, the next propane step is moving the
breadboard rig to a protoboard once the circuit is stable. Beat-2 items above (certified-mix
purchase decision, tank-method run, S_air measurement, threshold changes) all stay parked.

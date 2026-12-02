# 0336 audit summary (2026-12-02)

Branch `hermes/0336-siege-tech` @ `3b8e516` (origin), base = the 0338 fog-off fix
`6c092b9`, itself on 0335 `89f9781` / 0332 `3ce0e23`. Repo: `pagosacabin/cabin-play`.

## Harness

`proof_0336.py` drives the real page in Chromium with the 0338 page as the control
server. 16 checks: **15 PASS, 1 FAIL** (P6, below). Full output in
`proof-0336-final.log`. Bridge-side rules are covered by `proof_techs.py` (11 checks,
all PASS at this tip).

## Results against the task's success criteria

| Criterion | Result |
|---|---|
| Conqueror's first tech is Siege in >=90% of sampled games | PASS (10/10) |
| A stack that loses to a militia-2 town without Siege wins with it (same dice) | PASS (`without=neutral/2`, `with=nord/0`) |
| Town timing: Conqueror earliest and earlier than pre-0336 | **FAIL** — see below |
| Paired audit: first-mover share / draws / Siege purchase rate per archetype | PASS (45% vs 45%, 0 draws; no non-Conqueror buys Siege second) |
| Fog-off regression vs the 0338 page | PASS (5/5 byte-identical, excluding nothing: the techs field is identical too) |
| Share codes keep Siege | PASS |
| Prompt width <= 4000 | PASS (page 3266; bridge prompt 3995) |
| No page errors; suites green | PASS (4 verify suites, 0335 proof 28/28 at this tip) |

## P6 — town timing (the one failed criterion)

Literal metric (median ply of first town capture of any kind, 40 seeds, fog on,
Advanced side):

| archetype | with Siege | pre-0336 base |
|---|---|---|
| Economist | 5 | 7 |
| Explorer | 12 | 12 |
| Conqueror | 5 | **5** |
| Balanced | 12 | 11 |

The Conqueror does not capture its first town earlier than the pre-0336 Conqueror,
and it ties the Economist rather than being uniquely earliest. Diagnosis: the metric
is dominated by **undefended** towns (militia 0), which fall at ply 1-2 with or
without the tech, and no code path can improve on that.

The same measurement restricted to the **first town that had militia > 0** (the
targets the tech is about), 40 seeds, quote `p6-defended-town-timing.log`:

| archetype | with Siege | pre-0336 base |
|---|---|---|
| Economist | 5 | 5 |
| Explorer | 10 | 10 |
| Conqueror | **5** | **9** |
| Balanced | 11 | 11 |

So the rule does what 0336 asked of it — the Conqueror reaches its first defended
town 4 plies earlier — but the spec's chosen metric cannot see it. That is a spec
defect to fix in the next balance task, not a page defect; no code was changed to
chase the number.

## Paired audit (40 games per arm, same seeds, fog on)

Nord = Advanced with the archetype cycled; Ember = Normal. Both arms 45% Nord win,
0 draws — first-mover share unchanged within noise. Siege purchase rate:
Economist 70%, Explorer 80%, Conqueror 100% (median ply 1), Balanced 70%; **0%** of
non-Conqueror games buy Siege as their second tech (not a mandatory-tech smell).

## Regression

- `proof_0336.py` P5/P5b: five seeded fog-off Normal-vs-Normal games decode
  byte-identically to the 0338 page, and neither side buys Siege in that arm
  (so the identity is not vacuous).
- `proof_0335.py` re-run against this tip: 28/28 PASS (`rerun-0335-proof-at-tip.log`).
- Page suites at the tip: verify_taps / verify_moved / verify_personality = ALL PASS,
  verify_splash = 0 failures.

## Review

Copilot pass 1 (pane t17): three findings, Verdict FIX — (1) Siege applied to
barbarians holding a town, (2) bridge Cartography gate accepted a fog object on a
6x5 board, (3) bridge prompt said "4 flat techs", omitted Siege, and the reply
regex / tactical hints did not know it. All three fixed at `3b8e516`; pass 2:
**No findings, Verdict: SHIP** (`copilot-review-pass2.txt`).

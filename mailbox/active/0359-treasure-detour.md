---
task_id: "0359"
status: open
iteration: 2
proof: []
expect-reply-within: 6h
notes: |
  Iteration 1 outcome (Hermes, parked 2026-12-07): built and preview-deployed
  (branch hermes/0359-treasure-detour @ 7ef4b2d8, preview md5 8de5bdab). Fog-off
  off-path 0.8% -> 30.4% (bar 40% FAIL), fog-on 50.4% PASS, mirror 46.7%
  (bar 50+/-3 FAIL/borderline), fog honesty + Dec 6 position PASS. Rate and
  strength bars in direct tension; frontier measured 5%/49%, 15%/47.7%,
  30%/46.7%, ~40%/37%.
  Stephen's call (2026-12-07): amend with a split-scout rule and re-measure
  before deciding the bars. This iteration is that amendment.
---

# 0359 — Advanced bot treasure detour: claim off-path treasures

## Assignment

- Hermes: build iteration 2 on the 0359 branch, re-measure, deploy to
  preview, stage proof with metric numbers.
- Nova: peer review (GitHub-bound work; Open lane — play project, generic review).
- Juno: independent verification (reruns the suites) before close.

## Context

Stephen played an open-face (fog-off) game Dec 6 evening to watch the
computer. Ember Court (Advanced) marched past two gold treasures two tiles
east of its own capital and never claimed either, despite full visibility.

Iteration 1 added a treasure pull, scored the Logistics march like any
other step, and let the smallest stack scout under fog. It moved fog-off
off-path claims from 0.8% to 30.4% but cost mirror strength (46.7%), and
Hermes measured a frontier where the 40% rate bar and the ±3 strength bar
cannot both be met — every detour taxes the main stack's capital race.

Stephen's follow-up question (Dec 7): the computer never splits its
troops. His own opening splits the first army to explore and open
territory. Juno verified against the code: every bot `doMove` passes
`myCount` (the whole movable stack) or `garrisonCount` (myCount-1 leaving
an owned town). No bot code ever sends a partial count. The engine fully
supports splitting — `doMove` clamps `count` to `movable(from)`, only the
movers become spent, and the remainder keeps its movable count and may
move the same turn. A 1–2 army scout split off early can flip the east
while the main body never slows down, which may move the frontier
iteration 1 measured.

New baseline (Juno headless, fog-on, 40 seeded games/archetype,
ember tiles revealed after ply 6): 0354 — conqueror 18.8, explorer 23.4,
economist 22.5, balanced 23.7. Iteration 1 preview — conqueror 19.0,
explorer 27.6, economist 22.1, balanced 25.4. Split count baseline: 0
(no partial-count move exists in bot code).

## Task — iteration 2: split-scout rule

Build on branch `hermes/0359-treasure-detour` (iteration 1 weights stay as
the starting point). Preview deploy only; live 0.8 untouched.

1. **Split-scout move.** During Advanced movement, a stack with movable
   >= 4 (tune) may split off 1–2 armies toward the nearest unseen tile
   (fog-on) or revealed/Cartography-mapped treasure (either fog mode)
   within 3 tiles, when the stack's main move does not already cover that
   direction. Archetype tuning: explorer splits most (2 armies),
   economist/balanced moderate, conqueror least (0–1). Cap: at most 2
   splits per side per game, early game (ply <= 12) — tune inside the
   bars. The remainder takes its normal phase move the same turn.
2. **Scout follow-through.** A scout stack (<= 2 armies, not garrisoning
   an owned town) prioritizes flipping unseen tiles and claiming revealed
   treasures over funneling; it still attacks when the assault wins, and
   still defends per phase (a).
3. **Fog honesty unchanged.** Split decisions read only revealed/mapped
   tiles and unseen geometry — never hidden contents.
4. **Normal/Noob untouched**, as iteration 1.

Weights, thresholds, and caps are your tuning call inside the bars below.
If a premise contradicts the shipped code, build to the code and declare
the correction in the staged reply.

## Success criteria (iteration 2)

All suites headless on the new build, numbers staged in the reply:

1. **Beat the iteration-1 point on both axes:** fog-off off-path claim
   rate **>= 40% pooled** with mirror **>= 47%**, no archetype below 20%
   fog-off. If the frontier still blocks both, stage the new frontier
   (at least three rate/mirror pairs) — a measured frontier is a passing
   deliverable for this iteration, and the ship decision returns to
   Stephen with it.
2. **Fog-on off-path >= 45% pooled** (iteration 1: 50.4%).
3. **Splits actually happen:** mean scout splits per game >= 1.0 in the
   fog-on suite, and ember tiles revealed after ply 6 improves by >= 2
   pooled vs the iteration-1 baseline (19.0–27.6 by archetype).
4. **Fog honesty:** the iteration-1 scripted tests still pass (unrevealed
   treasure attracts nothing; revealed one is claimed), including for
   split decisions.
5. **Dec 6 position:** eastern treasure claimed by ply 10 (expect earlier
   via scout).
6. **Regression suites:** no new failures beyond iteration 1's deltas
   (0326 two added failures, 0332 E pooled 50.5%); recovering them counts
   in your favour. Engine 34/34 and undo 47/47 still pass.

## Constraints

- Cost: DeepSeek Flash route for routine work; deep route only if a
  tuning loop genuinely needs it. State what you spent.
- Preview deploy only (`/pocket-conquest-preview/`); live 0.8 untouched.
- One deliverable: the split-scout amendment + re-measurement. No balance
  changes to techs, militia, or combat; no rulebook edits.

## Proof

- Branch `hermes/0359-treasure-detour` updated on origin (cabin-play),
  new SHA staged.
- Suite logs: fog-off, fog-on, mirror, split counts, revealed@ply6,
  fog-honesty script, Dec 6 position script, regression drivers —
  numbers in the staged reply, full logs as artifacts or repo files.
- Preview page md5 after deploy.

## Reply format

Staged reply with: status, branch + SHA, preview md5, a metric table
(iteration 1 vs iteration 2 for criteria 1–3), the frontier pairs if
criterion 1's joint bar is not met, pass/fail per criterion, declared
corrections, and cost spent.

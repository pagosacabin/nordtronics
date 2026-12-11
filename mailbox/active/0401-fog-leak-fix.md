---
task_id: "0401"
status: in_progress
iteration: 2
proof: []
notes: "Stephen playtest find, Dec 10 2026 07:07 MST: select your town (order mode), then select a fogged tile — the tile's contents under fog are revealed. Fog-honesty leak in the client selection/inspector path. Filed on Stephen's explicit word 07:08 MST."
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-11T21:47:36+00:00"
expect-reply-within: 6h
---

# 0401 — Fog leak: order-mode tile selection reveals fogged contents

## Assignment
- Hermes: find and fix the leak on the preview lineage; Nova peer review; stage proof.
- Juno: verify branch + preview md5 independently; confirm the regression test covers Stephen's exact repro.
- Stephen: phone playtest gates close (his repro no longer reveals contents).

## Context
Stephen's repro (Dec 10, 2026, 07:07 MST): select your own town to give it orders, then select a tile that has fog on it — the game allows you to see what is under the fog.

Juno's mechanism read (verify against shipped code before fixing): with a town selected, the UI is in order-giving mode and the target-tile inspector reads true tile contents to preview the order, skipping the fog gate that ordinary tile selection applies. In solo play the client holds full board state, so this render path is the leak. PR #8's server-side per-seat fog filtering (PC-04, merged Dec 10) protects networked seats; it does not cover this client render path.

Fog honesty is a hard design line: hidden tiles must never be readable through any UI path — selection, inspector, order preview, animation timing, or war log.

## Task
1. **Reproduce first.** Confirm Stephen's repro on the current preview build (fog on, select own town, select fogged tile, contents visible). Record the exact code path that renders the contents (function names, file locations in the preview source).
2. **Fix the gate.** The tile inspector and order preview must render fogged tiles as fogged regardless of selection mode. Order legality (can this stack move/act there) may be shown; tile contents (terrain identity beyond fog appearance, units, treasures, towns under fog) must not. Audit sibling paths for the same class: army-selected order mode, attack staging panel, merge selection, long-press/hover inspect — any path that reads tile truth for display gets the same gate.
3. **Regression tests.** Add tests covering: (a) Stephen's exact repro (town selected → fogged tile tap → no contents); (b) army selected → fogged tile tap; (c) attack staging against a fogged tile; (d) fog-off control case still shows contents normally. Tests must fail on the pre-fix build and pass after.
4. **No regressions.** Fog reveal rules unchanged (adjacent-stack reveal still works); paper-playability untouched; frame time not worsened beyond noise at full zoom.

## Success criteria
1. Stephen's repro no longer reveals fogged contents (proof: before/after screenshots or harness capture, fog on).
2. All sibling selection/inspector paths audited; any additional leaks found are fixed in this task or explicitly listed with evidence they are clean.
3. Regression tests (a)–(d) pass; Nova SHIP; Juno verifies branch tip + preview md5; live 0.8 untouched.
4. Stephen confirms on his phone: town selected, fogged tile tapped, fog holds.

## Constraints
- Preview only. No engine, bridge, or balance changes — render/inspector gating only.
- Do not weaken fog to fix this (e.g., no "reveal on select" semantics change). Fog rules are Stephen's design; this task enforces them, not redesigns them.
- Cost: standard tier; no model/provider changes needed.

## Proof
Branch + tip SHA on origin, preview md5/size, before/after repro evidence, regression test output, sibling-path audit list, Nova verdict.

## Reply format
Staged reply with front matter (status: staged, iteration, proof pointers, notes). Name the leaking code path found, the fix applied, and each sibling path audited with its verdict.

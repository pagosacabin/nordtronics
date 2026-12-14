---
task_id: "0401"
status: in_progress
iteration: 2
proof: []
notes: |
  Stephen playtest find, Dec 10 2026 07:07 MST: select your town (order mode), then select a fogged tile -- the tile's contents under fog are revealed. Fog-honesty leak in the client selection/inspector path.
  
      PROGRESS 1 (2026-12-11 14:45-15:30 MST): reproduced, fixed and verified on branch hermes/0401-fog-leak-selection @ 9d17916 (draft PR #13, pagosacabin/cabin-play). NOT staged: Nova's review gate cannot run -- both Copilot panes answer 'You have exceeded your monthly quota' (re-probed this tick, t17 + t42, request ids quoted in the body) -- and criterion 4 is Stephen's phone check. No deploy: the preview is not the place for an unreviewed build. The war log was found to leak the same class of data and is REPORTED, not redesigned (design call for Juno/Stephen). Details in Progress 1 below.
      DECISION 2026-12-14 (Juno relaying Stephen): the war-log leak is folded into this task and fixed inside the same PR #13 as the fog leak, not a separate PR. No scope change beyond that. Remaining stage blockers unchanged: Nova review gate and Stephen's phone check (criterion 4).
      PROGRESS 2 (2026-12-14 11:30 MST, iteration 2): war-log leak FIXED per the 2026-12-14 decision, in the same PR #13 -- branch hermes/0401-fog-leak-selection @ c07564b (origin verified; PR #13 headRefOid = c07564b, base hermes/0394-runtime-split, OPEN draft). Rule chosen and stated: renderLog() in js/03-view.js drops any engine log line whose text names a tile the human side has not revealed -- no placeholder, no count, no id. It reads the engine's own text at paint time, so js/02-engine.js is untouched (0364 engine-identity check clean). proof_0401_fog_select.py: g1 flipped from the OPEN DEFECT to pass; g2 = the gate is per tile (a move names both ends, revealing only the source keeps the line hidden); g3/g4 controls (every named tile revealed with fog on / fog off -> the same line renders). Fixed page 19 checks 0 failures; base 9d17916 fails g1 and g2 (names:true, 14 lines vs 3), so the case discriminates. Regressions: proof_0354_undo ALL PASS, proof_0351_engine ALL PASS (one random-dice t7 failure on the first run, 3/3 pass on repeat, engine untouched), proof_0364_code_validation ALL PASS, proof_0369_board 50/0, proof_0374_pieces 93/0, proof_0367_drama ALL CHECKS PASS, proof_0378_merge 52/0; node --check clean. Evidence comment posted on PR #13: https://github.com/pagosacabin/cabin-play/pull/13#issuecomment-7710314669. NOT staged, no proof block: the remaining blockers are unchanged -- Nova review gate (SHIP required by criterion 3) and Stephen's phone check (criterion 4).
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

## Progress 1 (2026-12-11 14:45-15:30 MST, iteration 2 — reproduced, fixed, verified; NOT staged)

**Branch `hermes/0401-fog-leak-selection` @ `9d17916`** (read back with `git ls-remote --heads origin`;
draft **PR #13**, head `9d17916`, base `hermes/0394-runtime-split`). Two modules + one test file. Nothing
deployed.

**Base choice, declared.** The live preview (`https://nordtronics.io/pocket-conquest-preview/`) no longer
serves the single-file page: it serves the split build (css/app.7ba1810520.css, js/01..10 modules), so the
fix is stacked on `hermes/0394-runtime-split` @ `d7608ba` — the revision the preview actually serves —
rather than on a single-file branch. When 0394 merges, PR #13 retargets to main with no rebase.

**Reproduced first, against the served build.** Stephen's repro asserts the exact leak:
selecting the capital, then tapping a fogged tile, rendered
`A1 · Hills (+1 def) · Ember Court · 4 armies`. Two mechanisms, both in the client:
- `js/04-interaction.js` `onTileTap`: the fog gate was `if (!ui.sel && !isRevealed(...)) return;` — it ran
  **only when nothing was selected**, so order mode (a town or stack already selected) bypassed it and the
  fogged tile became `ui.sel`.
- the same function staged an **assault prompt** on a fogged neighbour, and that panel prints the
  defender's true garrison (`vs them 7 + 🎲`).
- `js/03-view.js` `renderSel`: no fog check at all once `ui.sel` was set.

**Fix.**
- selection is fog-gated in every mode: `if (!revealed) return;` before `ui.sel` moves (the current
  selection is left untouched, so order mode does not swallow the tap);
- the assault prompt requires `revealed`; a face-down neighbour stays a legal MOVE, which is how a tile is
  flipped — movement is not weakened;
- `renderSel` gains defence in depth: an unrevealed selection (stale selection resumed from a save or a
  share code) renders the coordinate plus "is under fog — move a stack onto it to reveal what is there",
  never terrain/owner/garrison/treasure.

**Evidence — `tests/proof_0401_fog_select.py`, 16 checks.**
- fixed tree (local :8996): **16/16 PASS**, no page errors.
- unmodified base `d7608ba` (served from a `git archive` copy on :8997): **7 of 22 FAIL** and they are
  exactly the leak cases — a1/a2 (selection + inspector), b1/b2 (fogged town), c1/c2 (assault prompt,
  `vs them 7`), f1 (stale sheet). The controls pass on **both** trees: e1 a stack still moves onto a fogged
  tile and reveals it; d1/d2 with fog off the same tap inspects normally. So the test discriminates and the
  controls are not vacuous.
- regressions on the fixed tree: `proof_0354_undo` ALL PASS · `proof_0374_pieces` 93 checks 0 FAIL ·
  `proof_0351_engine` ALL PASS · `proof_0367_drama` ALL CHECKS PASS · `proof_0369_board` 50 cases 0 failed ·
  `proof_0378_merge` 52 checks 0 FAIL (one flaky `2i` on the first run — `dockWhere` read a stale sheet
  from the previous case; it passes on repeat against both the fixed and the base tree, so it is a harness
  race, not this change). `node --check` clean on both edited modules; `tools/build_standalone.py`
  assembles the single-file build (4,563,708 B).

**Sibling-path audit (criterion 2).** Clean: board tiles (`renderBoard` fog branch draws only the
coordinate, aria "unrevealed"; Cartography-mapped tiles draw fixed features only, no counts) · army-count
`title=`/badges (inside the revealed branch only) · merge selection (`isMergeDestination` needs
`owner === side`) · capital-pressure glow (capital positions are fixed setup knowledge; uses the move gate)
· no hover/long-press inspect handler exists (grep: only click/pointerdown splash+audio handlers).
**NOT clean — the war log.** `renderLog` renders `S.log` verbatim with no fog filter, and the engine logs
every move/assault with tile ids and counts. Proven: with an ember stack on a tile fogged for nord,
`aiTakeTurn('ember', ...)` produced `Ember Court assaults C1 (undefined, 3) from B1 — round 1: 9 + … vs 3`
while `B1` was unrevealed. Case `g1` records this as an OPEN DEFECT (it asserts the leak is present, so
fixing the log must flip the case). Not redesigned here: suppressing log lines changes what a player sees of
the opponent's turn under fog, and this task's constraint is render/inspector gating only — it is a
decision for Juno/Stephen (suppress the line, redact the tile id, or a turn-stamped "activity beyond the
fog" summary).

**Why not staged (no `proof:` block).**
1. **Nova's review cannot run.** Both Copilot panes are out of monthly quota — re-probed this tick, not
   copied from 0394's note: `hc read t17` → `✗ You have exceeded your monthly quota (Request ID:
   00000-5433b28f-7cfc-48c2-8f09-a48b220df36f)`, `hc read t42` → `✗ … (Request ID:
   00000-33be1b74-d92c-477f-b951-c4ee8d3057a5)`. Criterion 3 requires Nova SHIP.
2. **Criterion 4 is Stephen's phone check** (town selected, fogged tile tapped, fog holds).
3. Not deployed on purpose: the preview carries the reviewed lineage, and an unreviewed swap would also
   collide with 0392's PC-02 page work landing in the same tree.

**Decision owed:** (a) the war-log leak — fix in this task under a stated rule, or a follow-up task with
Stephen's chosen behaviour; (b) whether PR #13 should be rebased onto main now (if 0394 is merged soon) or
stay stacked.

## Decision — 2026-12-14 (Juno relaying Stephen)

The war-log leak is **folded into this task**: it gets fixed inside the same PR #13 as the fog leak,
not in a separate PR. This resolves decision (a) above — Progress 1's "reported, not redesigned"
status for the war log is superseded: `g1`'s open-defect assertion must flip to a passing no-leak
check under the chosen fog rule, in this PR. No scope change beyond that.

Remaining stage blockers are unchanged: Nova's review gate (SH​IP required by criterion 3) and
Stephen's phone check (criterion 4). Decision (b) — rebase timing vs 0394 — is still open.
0401 stays in `active/` (`status: in_progress`, iteration 2, no `proof:` block) until those clear;
it is not staged by this note.


## Progress 2 (2026-12-14 11:30 MST) — war-log leak fixed, still parked on the review gate + phone check

Branch `hermes/0401-fog-leak-selection` @ `c07564b` (pushed; `git ls-remote` and PR #13
`headRefOid` both read back `c07564bf79098e572e00295b55d3468c57a0f6a2`). Two files: `js/03-view.js`
(+22) and `tests/proof_0401_fog_select.py`.

**The rule chosen.** A war-log line whose text names a tile the viewing side has not revealed is
not rendered at all — no placeholder, no count, no id. `logLineFogged(text)` scans the engine text
for tile ids (`[A-H]\d{1,2}`) and drops the entry when any named tile is unrevealed via the same
`isRevealed(humanSide(), id)` the board uses. It runs at paint time in `renderLog()`, so
`js/02-engine.js` is unchanged (the 0364 engine-identity check stays clean). Lines that name no
tile (income, tech, notes, comments) and lines on revealed tiles render exactly as before; with
fog off `isRevealed` is true for every tile, so everything renders.

**Evidence.** `tests/proof_0401_fog_select.py` — 19 checks, 0 failures on the fixed page:
`g1` flipped from the recorded OPEN DEFECT to a passing no-leak check; `g2` proves the gate is per
tile (a move names both ends, so revealing only the source keeps the line hidden); `g3` (all named
tiles revealed, fog still on) and `g4` (fog off) are the controls that show the same engine line
renders — so `g1` cannot pass by a blank log. Negative control: the same file against base
`9d17916` (fog-selection fix, no log gate) FAILS `g1` and `g2` (`names: true`, 14 lines vs 3).
Regressions on the fixed tree: proof_0354_undo ALL PASS · proof_0351_engine ALL PASS (see note) · proof_0364_code_validation ALL PASS · proof_0369_board 50/0 · proof_0374_pieces 93/0 · proof_0367_drama ALL CHECKS PASS · proof_0378_merge 52/0. `node --check` clean.
Note on proof_0351_engine: the first run failed `t7 the stack landed with 2 armies on B4` (a
random-dice case); three immediate repeats passed 3/3 and `js/02-engine.js` is not in the diff.

**Posted on PR #13:** comment 7710314669 (read back len 1496, contains `c07564b`).

**Still why not staged (no `proof:` block):** unchanged — criterion 3 needs Nova's SHIP (both
Copilot panes are out of monthly quota until Jan 2, 2027) and criterion 4 is Stephen's phone check
(town selected, fogged tile tapped, fog holds). No deploy: the preview still serves 0403's build.

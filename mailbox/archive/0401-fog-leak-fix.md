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
      PROGRESS 3 (2026-12-14 14:00-15:00 MST, iteration 2): peer review done by OpenCode covering the Nova seat (Nova/Copilot pane logged out + monthly quota to 2027-01-02 per 0416; OpenCode named as the reviewer seat in 0420/0421 filed Dec 14). Verdict FIX at c07564b (comment 7714262619, 2 MAJOR + 14 MINOR + 3 NIT). Both MAJORs fixed at 4cc98ff: town-growth war-log line now carries its tile id on its own line per town; reach highlight + tap gate use moveDestinationsView (as-seen reach). proof_0401_fog_select.py 23 checks 0 failures; pre-fix build fails h1/h2/i2. Response comment 7714498036. NOT staged: criterion 4 (Stephen's phone check) remains.
  PROGRESS 4 (2026-12-14 15:00 MST, iteration 2): round-2 OpenCode review of 4cc98ff posted (PR #13 comment 7715528129, session ses_d898a5362ffeu1SwLZVIA38OpA resumed after the 14:00 tick ended mid-review) -> Verdict: FIX. Both round-1 MAJORs confirmed resolved; one NEW MAJOR: with Logistics, a hidden defender on the intermediate tile leaves a revealed 2-tile destination highlighted (view reach) whose tap doMove refuses (true reach), so the tap is a silent no-op and itself an oracle for the hidden defender. Reproduced by probe (mailbox/files/0401/probe-0401-tap-oracle.{py,log}). DECISION OWED: the coherent fix (fall through to the first step of the ordered path, as the AI's 0371 fallback does) is a human interaction/rules change, outside this task's 'render/inspector gating only, no balance changes' constraint. NOT staged, no proof block; blocked: true.
      DECISION 2026-12-14 15:44 MST (Juno relaying Stephen) -- RESOLVED: NO fall-through fix. Stephen's rule: you move only as far as you can see, even with Logistics. Fix is render-gating inside the original constraint: do not highlight a 2-tile destination when any tile on its path is fogged, even if the destination is revealed by another unit/town; highlight only when every path tile is revealed. Criterion 4 (Stephen's phone check) still owed after. See the Decision section at the end of this file.
      PROGRESS 5 (2026-12-14 16:45-17:20 MST, iteration 2): round-2 MAJOR fixed per Stephen's rule in branch hermes/0401-fog-leak-selection @ 9ea204c (test follow-up 087e8f6; origin verified, PR #13 headRefOid = 087e8f6, OPEN draft). Rule implemented: new moveDestinationsHuman() in js/01-board.js -- range 1 unchanged; a 2-tile Logistics destination is offered to the human only when the source, the intermediate and the destination are all revealed for that side (isRevealed) and viewDefense is clear; renderBoard() highlight and onTileTap() gate both use it; moveDestinationsView/05-ai.js/02-engine.js untouched. Tests: proof_0401_fog_select.py case i rewritten (i2/i3 FAIL on 4cc98ff, fixed page 49 checks 0 failures); verify_taps.py case 6 updated at 087e8f6 (it asserted the removed behaviour) -> ALL PASS; regressions 0354/0351/0364/0369 50-0/0374 93-0/0367/0378 52-0 all pass. Round-3 OpenCode review (ses_d898a5362ffeu1SwLZVIA38OpA, opencode/deepseek-v4.1-flash-free, $0) of 4cc98ff..9ea204c: Verdict SHIP, no BLOCKER/MAJOR (5 MINOR + 3 NIT: reach loop is a third copy; verify_taps case 6 [fixed]; rulebook text lacks the fog caveat; human/AI asymmetry is Stephen's decision; random-board fixture). Comments on PR #13: review 7718542761, response 7718546711. Evidence in mailbox/files/0401/ (review-opencode-9ea204c-round3.md, proof-0401-round3.log, verify-taps-round3.log, regressions-round3.log, response-round3.md). NOT staged, no proof block: criterion 4 (Stephen's phone check) is still owed.
blocked: false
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

## Progress 3 (2026-12-14 14:00-15:05 MST, iteration 2 — peer review run by OpenCode; MAJORs fixed at `4cc98ff`; NOT staged)

**Reviewer.** Nova/Copilot is logged out and out of monthly quota to 2027-01-02 (0416), and
OpenCode is the reviewer seat named in the tasks Juno filed today (0420, 0421: "OpenCode covers
Nova seat until Jan 2, 2027"), with 0403 iteration 3f as precedent. So this tick ran the peer
review on PR #13 with OpenCode v2.5.1 (`opencode/deepseek-v4.1-flash-free`, $0, session
`ses_d89a36eeaffeUGn2FdbN9PiG7D`) and posted it: 18 numbered findings, **Verdict: FIX**
(comment 7714262619, read back 9538 chars, contains `c07564b`). Bounded review only — reviewer,
never the proof.

**Both MAJOR findings were reproduced, then fixed at `4cc98ff`** (origin verified;
PR #13 headRefOid = 4cc98ff, base hermes/0394-runtime-split, OPEN draft):

1. **MAJOR 1 — town-growth war log.** `growTownsIfDue` (`js/01-board.js:741`) built
   `(t.name || id) + " " + militia` joined into one line, so named towns printed with **no tile
   id** and `logLineFogged`'s `[A-H]\d` scan could not see them: every third turn the log named
   unrevealed towns and their new militia counts. Fix: each grown town carries its tile id and
   gets its own line (`"Town growth — every third turn: C3 Northford 2 militia."`), so the
   existing gate drops exactly the hidden ones; no rule/balance change.
2. **MAJOR 2 — reach highlight.** `renderBoard` (`js/03-view.js`) and `onTileTap`
   (`js/04-interaction.js`) used true-state `moveDestinations()`, so with Logistics a hidden
   defender on the intermediate/end tile read off the absence of a highlight. Fix: both use
   `moveDestinationsView()` (the fog-honest twin the AI plans with). `doMove` still validates
   against the true state, so a two-tile path into a hidden defender is refused by the engine
   exactly as the AI's plans are. `js/02-engine.js` untouched.

**Proof.** `tests/proof_0401_fog_select.py` gains case **h** (h1: hidden town's id and name
absent from the log; h2: control, renders when revealed) and case **i** (i1: a revealed
destination the as-seen reach offers and the true-state reach does not; i2: it carries
`.reachable`). On the fixed page **23 checks, 0 failures**
(`mailbox/files/0401/proof-0401-iter2-fixed.log`); the same file against the pre-fix build
`c07564b` **fails h1, h2, i2** (`mailbox/files/0401/proof-0401-iter2-fixed-vs-prefix.log`), so
the controls discriminate. Regressions on the fixed tree: 0364 ALL PASS · 0351 ALL PASS · 0354
ALL PASS · 0369 board 50/0 · 0378 merge 52/0 · 0367 drama ALL CHECKS PASS · 0374 pieces 93/0.

**Posted on PR #13:** review comment 7714262619 (full text also in
`mailbox/files/0401/review-opencode-c07564b.md`) and the response comment 7714498036.

**Declared, not changed this round:** the review's MINOR/NIT findings (renderAttack
belt-and-braces gate, stale-selection comment cause, mapped-tile inspector wording and aria, the
regex's scope, the unmasked Juno comment payload, `humanSide()` legacy fallback, and the test
nits) — pre-existing or cosmetic; none BLOCKER/MAJOR. This tick's logs and the review text are in
`mailbox/files/0401/`.

**Still why not staged (no `proof:` block):** criterion 3's reviewer SHIP is not yet in hand
(the FIX verdict is round 1; a round-2 re-review of `4cc98ff` was requested and is pending — a
first attempt in a fresh OpenCode session drifted into an unrelated prompt and was killed
without a verdict, so nothing from it is quoted), and
criterion 4 is Stephen's phone check (town selected, fogged tile tapped, fog holds). No deploy:
the preview still serves 0403's build.


## Progress 4 (2026-12-14 15:00-15:20 MST, iteration 2 — round-2 peer review posted; one new MAJOR verified, needs a decision; NOT staged)

**Round-2 review (OpenCode v2.5.1, `opencode/deepseek-v4.1-flash-free`, $0, session
`ses_d898a5362ffeu1SwLZVIA38OpA`).** The previous tick's round-2 session was interrupted at
14:50:47 when its run ended (open-code store: `idle_outcome: interrupted`, no final text). This
tick resumed that same session with "continue and give the final answer" and it returned the
verdict in ~90 s. Scope: `git diff c07564b..4cc98ff` only (the round-1 fix commit).

- **Verdict: FIX** — and round-1 MAJOR 1 (town-growth war-log line now carries its id, one line
  per town, gate drops hidden ones) and MAJOR 2 (highlight + tap gate use
  `moveDestinationsView`) are both confirmed **resolved**; all earlier MINORs stay MINOR.
- **One NEW MAJOR** (04-interaction.js:62-63 with 02-engine.js:249-250): with Logistics, a hidden
  defender on the intermediate tile leaves a *revealed* 2-tile destination **highlighted** (as-seen
  reach) while `doMove` refuses it (true reach). The tap falls into the `!moved` branch: no move,
  no message, selection unchanged, highlight still painted — a glowing destination that does
  nothing, and the refusal itself is an oracle for the hidden defender. The code comment claiming
  the engine "refuses it exactly as it is for the AI" is factually wrong: the AI (0371,
  05-ai.js:1577-1591) **falls through** to a legal one-tile step; the human tap is a dead end.
- **The rest of the findings**: MINOR — no tap-gate regression test (case i has no tap, so the
  MAJOR passes the suite); case i picks a random-board destination and can spuriously fail; a
  refused tap pops `ui.undoStack` unconditionally. NIT — unused locals in case i; `id name`
  duplicates `label()` and repeats the growth prefix per town.

**Independently reproduced (mailbox/files/0401/probe-0401-tap-oracle.py + .log).** Deterministic
setup — Logistics for nord, hidden ember stack at `mid`, a revealed 2-tile destination reachable
*only* through `mid`: `viewHasDst=true, trueHasDst=false`; the tap leaves armies/owner/ply
unchanged, the log unchanged (no message), no pendingAttack, `ui.sel` still on the source, the
`.reachable` class still on the tile, no JS error. 6/6 checks pass.

**DECISION OWED (this is why the task stays parked, `blocked: true`, no `proof:` block):**
the coherent fix is the one the reviewer names — on a refused view-legal two-tile tap, fall
through to the first step of the ordered path (toward the destination), mirroring the AI's 0371
fallback — but that changes what a human tap *does* (it would move or assault into the
intermediate tile), and this task's constraint is "Preview only. No engine, bridge, or balance
changes — render/inspector gating only". Options, with this run's read:
(a) fall through to the first step of the ordered path — coherent, but a rules/interaction change
and ambiguous when two intermediates are possible; (b) acknowledge the refused order with a
neutral message ("the path is contested") — honest, still an oracle; (c) leave the phantom
highlight and record the rule as intended behaviour. This run did not apply any of them.
Still open and unchanged: criterion 4 is Stephen's phone check; criterion 3 needs a round-3
verdict after the MAJOR is settled.

**Evidence committed:** `mailbox/files/0401/review-opencode-4cc98ff-round2.md`,
`probe-0401-tap-oracle.py`, `probe-0401-tap-oracle.log`. PR #13 comment: 7715528129.

## Decision — 2026-12-14 15:44 MST (Juno relaying Stephen)

**NO fall-through fix. Option (a) above is rejected.**

Stephen's rule: *you move only as far as you can see, even with Logistics.* The fix is
render-gating, inside this task's original constraint (preview only, no engine/bridge/balance
changes):

- Do **not** highlight a 2-tile destination when **any tile on its path is fogged** for the
  human side — even if the destination itself is revealed by another unit or a town.
- Highlight the destination **only when every tile on the path is revealed**.

No tap fall-through to the first step of the ordered path, and no change to what a tap does;
the phantom highlight is removed at the render gate instead. This resolves the DECISION OWED
in Progress 4: the task is unblocked (`blocked: false`) for implementation; a round-3 review
verdict is still needed under criterion 3, and **criterion 4 (Stephen's phone check) is still
owed after the fix.

## Progress 5 (2026-12-14 16:45-17:20 MST, iteration 2 — round-2 MAJOR fixed per Stephen's rule; round-3 review SHIP; NOT staged)

**Branch `hermes/0401-fog-leak-selection` @ `087e8f6`** (code commit `9ea204c`, test
follow-up `087e8f6`; `git ls-remote --heads origin` read back; PR #13 `headRefOid` =
`087e8f652f05ef812fc0897785838151ca59dfa7`, OPEN, draft).

**What changed (`4cc98ff..9ea204c`).** Stephen's rule (relayed by Juno 15:44 MST) is
"you move only as far as you can see, even with Logistics", implemented as a render/tap gate
inside the task's "render/inspector gating only" constraint:

- `js/01-board.js`: new `moveDestinationsHuman(id, side)`. Range 1 is unchanged (moving onto a
  face-down neighbour still flips it); a two-tile Logistics destination is offered only when the
  source, the intermediate AND the destination are all revealed for that side (`isRevealed`) and
  `viewDefense` is clear at both hops. `moveDestinationsView` (the AI planner's range) and
  `js/02-engine.js` / `js/05-ai.js` are byte-identical to `4cc98ff`.
- `js/03-view.js` (`renderBoard` reach highlight) and `js/04-interaction.js` (`onTileTap`
  destination gate) both call `moveDestinationsHuman`, so highlight and tap agree; the phantom
  highlight whose tap `doMove` refused is gone.
- `tests/proof_0401_fog_select.py` case i rewritten: i1 fixture (revealed dst beyond a fogged
  mid, `moveDestinationsView` still offers it), i2 the tile is not highlighted / not offered,
  i3 a tap on it moves nothing (no phantom order), i4 control — once the whole path is revealed
  the destination IS highlighted. **Fixed page 49 checks, 0 failures; pre-fix page (4cc98ff)
  fails i2 and i3** (there it carried `.reachable` and the tap executed a two-tile move), plus
  h1/h2 from the earlier war-log fix.
- `tests/verify_taps.py` case 6 updated at `087e8f6` (round-3 review finding 2): it asserted
  the removed behaviour (a two-tile tap onto a face-down tile executes). Now: the face-down tile
  is not offered at range 2 and the tap moves nothing, with a revealed-path control. ALL PASS.
- Regressions (fixed page): proof_0354_undo, proof_0351_engine, proof_0364_code_validation,
  proof_0369_board 50/0, proof_0374_pieces 93/0, proof_0367_drama, proof_0378_merge 52/0 all
  pass; `node --check` clean on the three touched files.

**Round-3 review — Verdict: SHIP, no BLOCKER/MAJOR.** OpenCode v2.5.1
(`opencode/deepseek-v4.1-flash-free`, $0, session `ses_d898a5362ffeu1SwLZVIA38OpA`), scope
`4cc98ff..9ea204c`. Findings: 5 MINOR (a third hand-maintained reach loop; verify_taps case 6
[fixed at `087e8f6`]; the rulebook still states an unconditional two-tile move and does not
state the fog caveat; the human-now-narrower-than-AI offer is Stephen's decision — confirmed in
the decision above, recorded not fixed; random-board fixture in case i) and 3 NIT (narrative
wording of case i; a dead `isRevealed(side, id)` guard; i3 could also assert the tap was
processed). None affects the fix's correctness. PR #13 comments: review 7718542761, response
7718546711. Evidence: `../files/0401/review-opencode-9ea204c-round3.md`,
`proof-0401-round3.log`, `verify-taps-round3.log`, `regressions-round3.log`,
`response-round3.md`.

**Still not staged (no `proof:` block).** Criterion 4 — Stephen's phone check (town selected,
fogged tile tapped, fog holds; with Logistics a two-tile destination behind fog no longer glows)
— is Stephen's and still owed; no deploy was made.

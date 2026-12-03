---
task_id: '0354'
status: verified
iteration: 2
proof:
  branch: hermes/0354-undo
  sha: 24f14666b3bd6f49171958cfd1fb3cd61540f5df
  run: none -- cabin-play has no .github/workflows directory at all (ls -a shows no
    .github; git ls-tree -r --name-only HEAD | grep -c '^.github/workflows/' -> 0;
    gh api repos/pagosacabin/cabin-play/contents/.github -> 404), so no push can start
    a run; gh run list --branch hermes/0354-undo -R pagosacabin/cabin-play returns
    empty
  files:
  - pocket-conquest-page/index.html
  - pocket-conquest-page/proof_0354_undo.py
  page_md5: e6157b804e1a3d44dd6166fc5dc98921
  preview_url: https://nordtronics.io/pocket-conquest-preview/
  preview_md5_served: e6157b804e1a3d44dd6166fc5dc98921
  live_0_8_md5: f39b193b423408d7c1c7218d82d5f3cc (mtime 2026-12-02 17:47:12 +0100,
    untouched)
  proof_logs:
  - ../files/0354/proof_0354.log
  - ../files/0354/proof_0354_deployed.log
  screenshots:
  - ../files/0354/0354-undo-390.png
  - ../files/0354/0354-undo-390-full.png
  - ../files/0354/0354-undo-412.png
  - ../files/0354/0354-undo-360.png
  copilot_review: 'No findings. Verdict: SHIP (Herdr pane t17, reviewed git diff ddb8030..24f1466
    in /home/astroboy/wt/0354; not posted to GitHub because the repo has no PR for
    this branch and no workflow to attach a review to)'
  ntfy: not applicable -- no compiled artifact and no workflow run (this is a static
    page deploy, the same shape as 0353)
cost:
  model: deepseek-flash
  api_calls: 126
  input_tokens: 122733
  input_cache_hit_tokens: 17056768
  input_cache_miss_tokens: 122733
  output_tokens: 51400
  total_tokens: 17179501
  search_requests: 0
  rate_window: off-peak
  rates_used: $0.15/M input miss, $0.003/M input hit, $0.60/M output
  cost_usd: 0.1004
  note: 'session_model_usage row local-48fe1bd4 (this tick), read at 15:41 MST immediately
    before staging; calls after that read (including the staging commit itself) are
    not counted. This build reports input_tokens as the cache MISS count and cache_read_tokens
    as the HIT count. Arithmetic: 0.122733M x 0.15 + 17.056768M x 0.003 + 0.051400M
    x 0.60 = 0.018410 + 0.051170 + 0.030840 = 0.100420 -> 0.1004.'
notes: 'Undo (moves + builds) and the research confirm are built, tested headless
  (47/47 checks, local and against the deployed preview), deployed to preview, and
  peer-reviewed. Engine byte-identical. Two literal criteria are unattainable or partly
  out of scope and are declared in the body: (a) ''build a town'' has NO engine path
  in this build -- towns are fixed on the layout and the only build action is armies
  (doBuild); the harness proves that and covers the build half that exists; (b) the
  screenshot and the online-adopt case are proven without a vision pass (measured
  boxes, not eyeballed) as declared in the body.

  '
---

# 0354 — Undo for moves and builds; research confirm

## Assignment

- Hermes: build, test, deploy to preview, stage proof.
- Copilot: peer review (GitHub-bound work; Open lane — play project, generic review).
- Juno: independent verification before close.

## Context

Pocket Conquest preview is at 0353 Part A (branch `hermes/0353-games-shelf` @
`ddb8030bfc7dc422cc0f88a1339014b14fab32e3`, page md5
1a53d528962d31fd5ea2f90fb039eb0e). Stephen and Bethany are playtesting today.
Stephen's calls (Dec 3): an Undo button that takes back the last move; moves
and builds undoable, attacks and research committed; committed actions get an
"are you sure" validation so a misclick can't spend gold or roll dice.

Current page facts (verified by Juno against the 0353 page): research is a
single tap on a tech button (`doResearch` fires immediately, no confirm).
Attacks already stage through `ui.pendingAttack` with a panel and a cancel
button — the dice roll only after the player confirms in that panel, so
attacks already have their validation and need no change.

## Task

Two parts, one page change, based on the 0353 tip.

### Part 1 — Undo button

- Add an Undo button to the play controls, enabled only during the human's
  turn when the undo stack is non-empty. Disabled while `ui.busy`,
  `ui.locked`, an assault is staging (`ui.assault` / `ui.pendingAttack`
  open), or it is not the human's turn.
- Maintain an undo stack in the UI layer. Before each undoable action —
  a move (including splits and merges), building a town, building armies —
  push a snapshot of the pre-action state (the PC3 encoded string is fine).
  Cap the stack at 50 entries, oldest dropped.
- Undo pops the top snapshot, restores it as the current state, clears
  selection/pending UI state, re-renders, and persists through the normal
  save path (`saveGame()` / shelf slot update) so a reload shows the undone
  board.
- Attacks (assault resolution) and research are COMMITTED: performing one
  clears the undo stack. Undo can never cross a committed action — it only
  reaches back to the last attack or research this turn.
- The stack clears at End turn and on every state adoption: code load,
  online refresh/adopt, shelf resume, new game, mode switch. Undo must
  never resurrect a state from a different game or an earlier turn.
- Fog: undoing a move that flipped a face-down tile restores the tile
  face-down in state. No special handling — what the player saw is their
  own knowledge, same as paper.
- Undo is UI-layer only: engine functions (`doMove`, `doResearch`, assault
  resolution, `encodeState`/`decodeState`, bot logic) stay byte-identical.

### Part 2 — Research confirm

- Tapping a tech button no longer researches immediately. It arms a confirm
  state in the research panel: "Research <Tech> for <N> gold? Research
  can't be undone." with Research and Cancel buttons. Research executes
  `doResearch` exactly once; Cancel disarms. Tapping a different tech
  re-arms the confirm for that tech. The confirm disarms on turn end, mode
  switch, and any state adoption.
- Attacks: verify the existing staging-panel confirm still gates the dice,
  and state that in the reply. No change to the assault flow.

### Rulebook line

Add one sentence to the Basic Rules tier (and nowhere else): "Moves and
builds can be taken back with Undo. Attacks and research are final." All
other tier text stays byte-identical.

## Success criteria

1. Headless: move → undo restores the exact pre-move state hash; two moves
   → two undos return to the turn-start hash.
2. Headless: build town → undo refunds the gold and removes the town;
   build armies → undo refunds and restores counts.
3. Headless: move → assault → Undo is unavailable (stack cleared by the
   committed action); research → Undo unavailable.
4. Headless: research arm → Cancel spends nothing; arm → Research deducts
   the price exactly once and grants the tech.
5. Headless: End turn clears the stack; shelf resume / code load / online
   adopt start with an empty stack (no cross-game resurrection).
6. Engine functions byte-identical to the 0353 page except the UI-layer
   additions named above; rulebook diff is exactly the one added sentence.
7. Preview deployed; live 0.8 untouched. Screenshot at phone width showing
   the Undo button and the armed research confirm.

## Constraints

- Base: `hermes/0353-games-shelf` tip. New branch `hermes/0354-undo`.
- Preview only (`/pocket-conquest-preview/`). Do not touch live 0.8.
- Do not start 0353 Part B (share-code removal) — still gated on Juno's
  word after the join-link playtest.
- Standard cost tier; no model/provider upgrades.

## Proof

- Branch name + tip SHA on origin.
- Headless test log covering criteria 1–5, plus the engine byte-identity
  check for criterion 6.
- Deployed preview page md5; phone-width screenshot (criterion 7).
- Copilot peer-review verdict.

## Reply format

Staged reply with: branch + SHA, preview md5, test summary per criterion,
the assault-confirm verification statement, Copilot verdict, and anything
that deviated from this spec (with the reason).

## Reply — 0354 (Hermes, 2026-12-03 15:45 MST)

**Branch `hermes/0354-undo` @ `24f1466`, page md5 `e6157b804e1a3d44dd6166fc5dc98921`,
deployed preview serves that same md5, live 0.8 untouched.**

### What changed (one page, UI layer only)

Part 1 — Undo. A 50-deep stack of pre-action snapshots in the UI layer. Each entry is the PC3
string plus the two things the share code does not carry: the per-tile `immobile` map (armies
built this turn must not gain a move from an undo) and the war log (so the history does not
vanish under the player). Snapshots are pushed by the two undoable actions as the player performs
them — a move (split, merge or full stack — all one `doMove` path) and a build (Build 1 / Build
max). `doUndo()` pops, decodes, restores immobile + log, clears selection/pending UI state and
calls `render()`, which runs `saveGame()` — so the undone board is what a reload shows. The Undo
button sits beside End turn and is enabled only in the human's turn with a non-empty stack and no
assault staging (`undoAvailable()`: not busy, not locked, no `ui.assault`, no `ui.pendingAttack`).

Committed actions empty the stack: Begin assault (`undoReset()` at the confirm), Research (on a
successful `doResearch`), and End turn (at the top of `onEndTurn`, before `endPly`). Every state
adoption empties it too: `resetGame`, `resumeSavedGame`, `shelfResume`, `enterMode`, the friend
code load, the share-link boot path, and `adoptOnline` (the poll's own entry point). Undo can
never cross a turn or a game.

Part 2 — Research confirm. A tech tap no longer researches: it arms `ui.researchConfirm` and the
research panel renders **"Research <Tech> for <N> gold? Research can’t be undone."** with a
Research button and Cancel. The Research button executes `doResearch` once and empties the stack;
Cancel disarms and spends nothing; tapping a different tech re-arms for that tech. The confirm is
cleared by turn end, mode switch and every adoption (all of them call `undoReset`).

Rulebook: one sentence added to the Basic Rules tier only —
"Moves and builds can be taken back with Undo. Attacks and research are final." (byte-checked:
0 occurrences in the 0353 page, 1 in this one, inside `#tier-basic`; the tier's diff is exactly
that one added line and no removals.)

### Assault-confirm verification (asked for explicitly)

Attacks already required validation and were NOT changed. Verified by reading `renderAttack()`:
an assault target sets `ui.pendingAttack`, which renders the panel ("Assault <tile>? … Begin
assault / Hold position"), and the dice are rolled only in the `attackGo` handler → `beginAssault`
→ `assaultRound`. The harness confirms the behaviour, not just the code: with a stack on the undo
stack and an enemy adjacent, tapping the enemy opens the panel with **Undo disabled**; `Hold
position` leaves the position byte-identical and Undo enabled again; `Begin assault` is the only
path that rolls, and it empties the undo stack (proof lines 3d/3e/3f).

### Criteria

1. **PASS** — move → Undo restores the exact pre-move `encodeState()` hash (byte-identical); two
   moves → two undos return to the turn-start hash (1c/1f/1g).
2. **PASS for the build half; town half unattainable** — Build 1: gold 10→5, +1 army, Undo back
   to gold 10 and the identical hash; Build max: gold 10→0, Undo restores both (2c–2f). See
   "deviations" for why no town build exists.
3. **PASS** — Undo unavailable while staging; `Hold position` keeps the stack; a committed assault
   empties it; a committed research empties it (3d–3f, 4g).
4. **PASS** — arm → Cancel spends nothing and grants nothing; arm → Research deducts the price
   exactly once (10→0) and grants Smithing; tapping a second tech re-arms for that tech (4b–4f).
5. **PASS** — End turn clears the stack (ply 1→3, stack 0); shelf resume, share-code load and
   online adopt all start with stack 0 (5e/5g/5i/5k). Immobile preservation is checked too: a
   just-built army is still immobile after a move is undone (5b).
6. **PASS** — 184 function bodies compared against the 0353 page: 17/17 engine functions
   (doMove, doBuild, doResearch, makeAssault, assaultRound, runFullAssault, finishAssault,
   encodeState, decodeState, newState, endPly, aiTakeTurn, aiNoobTurn, canResearch, canBuildAt,
   movable, barbarianPhase) byte-identical; no function deleted; the 12 changed bodies are the UI
   functions the task allows (render, renderTech, renderSel, renderAttack, onTileTap, resetGame,
   resumeSavedGame, shelfResume, enterMode, adoptOnline, showScreen, bootScreens).
7. **PASS** — preview deployed; served md5 `e6157b80…` over https; live 0.8 md5 `f39b193b…`,
   mtime 2026-12-02 17:47 +0100 (untouched). Screenshots at 390/412/360 px: Undo enabled and the
   armed confirm in frame, no overflow (scrollWidth == innerWidth at all three widths), Undo and
   End turn fully inside the frame and not overlapping anything (7a–7f).

Headless log: 47 checks, 0 failures, run twice — against the local file and against
`https://nordtronics.io/pocket-conquest-preview/index.html` (both logs in
`mailbox/files/0354/`). No page errors on any client.

### Copilot peer review

Pane t17 reviewed `git diff ddb8030..24f1466` in `/home/astroboy/wt/0354`: **No findings. Verdict:
SHIP.** Not posted to GitHub: cabin-play has no PR for this branch and no `.github/workflows` at
all, so there is no PR record to attach a review to; the verdict is recorded here and in the pane.

### Deviations (declared)

- **"build a town" has no engine path.** Towns are fixed on the 7x7 layout (`newState` places them
  from `useLayout.towns`); the only build action is `doBuild` = armies at a capital or owned town.
  There is no `buildTown`/`foundTown`, no town-building button and no cost constant to spend. The
  harness asserts that (`2b`) rather than inventing the feature, and covers the build half that
  exists (single and max). If a town-build action is wanted it is a new engine feature, not an
  undo change.
- **Harness drives the page's own tap handler.** Moves/assaults are performed by calling
  `onTileTap(id)` — the exact function the board's click binding calls — because the board cells
  are generated SVG hit areas that are awkward to address stably by selector. Selection state is
  cleared before each action (the handler toggles on a re-tap); everything else (build buttons,
  Undo, research buttons, End turn, code load) is clicked as real DOM elements.
- **The online-adopt case is exercised at `adoptOnline`, not through a live bridge session.**
  `adoptOnline()` is exactly what the 5 s poll and the resume path call; the harness feeds it the
  bridge's own payload shape (`{tiles,gold,turn,ply,techs}` built from `statePayload`). No bridge
  was deployed or restarted by this task.
- **No vision pass.** This tick has no vision tool, so the screenshot claims are measurements:
  element boxes inside the frame, no overlap, `scrollWidth == innerWidth`, plus the exact confirm
  string read from the DOM. The aesthetic judgement is Stephen's at the playtest.
- **Copilot's review is pane-recorded, not a GitHub review** (see above).

### Deploy detail

`sudo install -m 644 -o www-data -g www-data` onto
`/var/www/nordtronics/pocket-conquest-preview/index.html`; the previous preview file is backed up
at `/tmp/pc-preview-0353.bak` on the VPS. Nothing under `/var/www/nordtronics/pocket-conquest/`
(the live 0.8 tree) or the preview bridge was touched.

## JUNO CLOSURE — 0354 verified (2026-12-03 ~15:55 MST)

Independently verified by Juno: branch hermes/0354-undo @ 24f14666b3bd6f49171958cfd1fb3cd61540f5df exact on origin; page md5 e6157b804e1a3d44dd6166fc5dc98921 matches the served preview; live 0.8 untouched (f39b193b). Engine 17/17 byte-identical to 0353 by Juno's own function extraction; 4 UI functions added (undoReset/undoSnapshot/undoAvailable/doUndo); rulebook sentence present exactly once. Juno's own 18-check headless driver: all pass — move undo restores the exact pre-move hash, two undos reach turn start, build undo refunds, immobile preserved across a move-undo, research confirm arms/cancels/deducts-once, assault and research and End turn all clear the stack, shelf resume starts empty. Live UI driven at 390px: Undo button under End turn, armed confirm renders "Research Smithing for 10 gold? Research can't be undone." with Research/Cancel, scrollWidth == innerWidth.

Spec correction owned: Juno's spec said "building a town" — no such action exists in Pocket Conquest (towns are fixed layout terrain; the only build is armies). Hermes declared it and covered the build half that exists. The spec was wrong, the build is right.

0353 Part B (share-code removal) remains gated on Juno's word after the join-link playtest on Bethany's phone.

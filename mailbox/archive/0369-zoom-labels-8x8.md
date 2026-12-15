---
task_id: "0369"
status: verified
iteration: 2
proof:
  branch: hermes/0369-zoom-labels-8x8
  sha: 6b05f308d95d1a9fbc794e733d815b718fc2217b
  base: 84b7026e39492e39c1960fd4a63edaf0df923906
  run: none
  run_reason: >-
    This repo has no CI. `.github/` holds 0 files in the tree on main and on the branch
    (`git ls-tree -r --name-only <ref> | grep -c '^\.github/'` -> 0 and 0); the GitHub contents API
    for `.github/workflows` answers 404; and the Actions runs endpoint filtered to the branch
    reports total_count 0. Every check below was run by hand on the tree at this SHA.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/tests/proof_0369_board.py
    - pocket-conquest-page/tests/proof_0367_drama.py
    - pocket-conquest-page/run_regressions_0369.sh
    - pocket-conquest-page/README.md
  evidence:
    - mailbox/files/0369/suite-engine.log
    - mailbox/files/0369/suite-0354-undo.log
    - mailbox/files/0369/suite-0364-validation.log
    - mailbox/files/0369/suite-drama-0368.log
    - mailbox/files/0369/suite-board-0369.log
    - mailbox/files/0369/negative-control-prefix.log
    - mailbox/files/0369/nova-review.txt
    - mailbox/files/0369/zoom-midpan-390.png
    - mailbox/files/0369/8x8-diamond-390.png
    - mailbox/files/0369/8x8-flat-390.png
  deploy:
    preview_url: https://nordtronics.io/pocket-conquest-preview/index.html
    preview_md5: 79a8e8e8621bc20b126769c493d8da7c
    preview_bytes: 2683991
    live_08_md5: f39b193b423408d7c1c7218d82d5f3cc
    live_08_unchanged: true
  review: "Nova, three passes: FIX (1 MAJOR + 2 MINOR) -> FIX (1 MINOR) -> SHIP at 6b05f30"
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output (off-peak, DeepSeek flash, as published 2026-09-25)"
  cost_usd: unknown
notes: |
  STAGED. Branch hermes/0369-zoom-labels-8x8 is on origin at 6b05f30 (5 commits off 84b7026),
  suites green at 227 PASS / 0 FAIL, preview deployed and md5-verified over HTTPS, live 0.8
  untouched, Nova SHIP at the branch tip.

  WHO DID WHAT — stated plainly, because two runs contributed: the page work, the tests, the
  docs and the runner script (commits dbcd18a, 9b845dd, 0bc43cd) were produced by the 16:00 tick,
  which ran out of time before it could verify the deploy or stage. This run found that work on
  the branch, requested Nova's review, fixed her findings (972ecae, 6b05f30), re-ran every suite
  itself on the final tree, captured the zoom screenshot the earlier run never took, deployed the
  final artifact, re-requested review, and staged this reply. Nothing in the earlier run's work was
  taken on trust: every count quoted below comes from a log in mailbox/files/0369/.

  PART A — board-only zoom. The board sits in its own wrapper (#boardZoom); pinch, wheel and the
  +/-/reset controls transform only that wrapper, the legend beside it keeps its width (336 px
  before and after a pinch), and the page never page-zooms (touch-action: none while zoomed,
  pan-y at 1x; page scrollWidth == innerWidth at 320/360/390). Range 1x-2.5x, pan clamped to the
  frame, reset returns to exactly 1x, a new game resets zoom, and zoom works with drama off.

  PART B — labels. In the diamond the header column letters and the per-tile coordinates are
  hidden (display:none asserted on both, not just "not visible"); the flat presentation keeps
  both; the war log still names tiles ("Nordhold moves 1 from D7 to D6"), and tile ids remain
  the internal identity everywhere (barbarian tie-breaks untouched).

  PART C — fog-gated floaters. Every tile-anchored effect now passes one gate (FX_TILE_KINDS +
  fxTileVisible) before a node or a sound cue exists, and a fogged event is counted (FX.fogged)
  rather than silently lost. Audit of everything fxPlay can draw:
    * dice, damage, capture, treasure, encounter — tile-gated; dropped if the viewing side has not
      revealed the tile.
    * barb (barbarian pulse) — fires only for tiles newly added to the human fog snapshot, i.e.
      the moment they become visible. Own-knowledge by construction.
    * fog (reveal) — is the reveal itself.
    * income (income tick) — per-side tally on a ply change; own knowledge, deliberately ungated.
  Regression coverage: a battle on an unrevealed tile draws nothing of any kind and increments
  the fogged counter; the same battle on a revealed tile still draws dice + damage (the gate is
  not a mute).

  PART D — 8x8. 64 tiles, capitals in opposite corners, 5 towns, 4 camps, 9 hills, 4-5 treasures.
  Reasoning for the counts: straight area scaling from 7x7 (49 -> 64 tiles) is x1.31; towns 4 -> 5
  (+1.31 rounds to 5, and 5 keeps every capital within two moves of a town), camps 3 -> 4 (one per
  quadrant-ish so no corner is free of pressure), hills 7 -> 9 (keeps the hills:plains ratio and
  the defensive texture of the bigger map), treasures 4 -> 4-5 (4 or 5 randomly, so the treasure
  race stays a decision rather than a fixed route). Ember's 4-v-3 second-player compensation
  carries unchanged. No new state fields: the state and per-tile key sets are identical to 7x7
  (asserted), so an 8x8 paper board with the same tokens still plays.
  Sims (32 games per cell, seats mirrored, Advanced; fog on and off; 4 archetypes):
    fog off: conqueror 41/59, explorer 44/56, economist 41/59, balanced 44/56 (nord/ember %)
    fog on : conqueror 47/53, explorer 50/47, economist 53/47, balanced 59/41
  No seat above 65% and no archetype collapse, so no balance change was made or proposed. AI cost
  on 8x8: worst 1.15 ms/move (explorer, fog on) — well inside a phone budget. Ten headless 8x8
  starts all reached a winner. Share-code round trip on 8x8 round-trips the board.

  ONE FINDING TO CARRY FORWARD (not a regression, no fix shipped): fog-on bot-vs-bot games can
  deadlock with no winner (8x8 1/128, 7x7 control 1/128 over the same sweep, plus up to 4/40 on
  another seed family). It is a pre-existing Advanced-bot property (EV fixpoint against an
  unrevealed enemy capital). A late-game gate relaxation (4 -> 3 stalls) was trialled and
  reverted, because 0369 says report balance changes first; the measurement and the proposed fix
  live as a code comment. Balance call is Stephen's.

  REVIEW — Nova (Copilot pane t17) reviewed three times; the transcript is committed at
  ../files/0369/nova-review.txt. Pass 1 at 0bc43cd: FIX, 1 MAJOR (at 1x, pointer movement never
  set ZOOM.moved and pointercancel was handled like pointerup, so a page scroll over the board
  could end as a tap and select or move a stack) + 2 MINOR (cursor-anchored zoom ignored the
  existing pan; the dice/encounter parsers matched only columns A-G so an 8x8 column-H fight lost
  its tile). All three are fixed: movement is tracked at every zoom level, the tap uses the down
  point, cancelled pointers (wrapper and window) never tap, the wheel anchor adds the pan back,
  and the tile regexes are [A-H]. Pass 2 at 972ecae found one remaining MINOR (the window-level
  pointercancel fallback still called zoomOnUp); fixed in 6b05f30. Pass 3 at 6b05f30: SHIP, no
  findings.

  CASE COUNT — the board suite is 50 cases, not 45: four regression cases were added for Nova's
  findings (A3d 1x slide, A3e cancelled pointer, A4c pan-aware wheel anchor, D7 column-H fight)
  and one for the re-review (A3f window-level cancel). Totals at the tip: engine 34, undo 47,
  validation 24, drama 72, board 50 = 227 PASS, 0 FAIL; movement-dot emitters 0.
  NEGATIVE CONTROL — the same suite run against the pre-fix page (HEAD's index.html at 0bc43cd,
  served from a scratch dir) fails A3e, A4c and D7, so those cases discriminate. A3d passes on
  the old page: the CDP drag path delivers pointercancel, so the cancel guard alone hides the 1x
  defect — quoted in ../files/0369/negative-control-prefix.log rather than claimed as a clean
  four-way discriminator.

  DEPLOY — byte-identical to the branch artifact: the file installed on the VPS
  (deploy@89.117.21.105:/var/www/nordtronics/pocket-conquest-preview/index.html) and the file
  served over HTTPS are both md5 79a8e8e8621bc20b126769c493d8da7c, 2,683,991 B. The previous
  preview build was kept as index.html.bak-0369 and the 0bc43cd build as index.html.bak-0369-iter2;
  8 .bak files in total, so every earlier back-out is still there. Live 0.8
  (/pocket-conquest/index.html) is byte-identical to main's artifact,
  f39b193b423408d7c1c7218d82d5f3cc — untouched.

  CREDIBILITY LIMIT ON THE SCREENSHOTS — I have no vision tool on this run. What the shots are
  backed by is measurable: the DOM assertions (header letters and tile coordinates display:none in
  the diamond, visible in the flat), the no-scroll measurements at 390/360/320 px, and the zoom
  state captured with the shot (z=2.5, pan clamped, legend still 336 px, page width still 390).
  Whether they LOOK right is Stephen's call at the playtest gate.

  WHAT STEPHEN SHOULD LOOK AT FIRST — (1) two-finger pinch on a portrait phone and a one-finger
  pan, then a tap straight after the pan (that tap used to be the buggy one); (2) the diamond with
  no column letters and no tile coordinates — is the board readable without them; (3) an 8x8 game
  long enough to reach a town and a barbarian camp, to judge whether 5 towns / 4 camps feels like
  the right density; (4) one fogged fight, to confirm nothing leaks through the fog.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-08T23:00:43+00:00"
lease_until: "2026-12-09T00:30:43+00:00"
---

# 0369 — Pocket Conquest: board zoom, label cleanup, floater fog-gate, 8×8 board

**Staged.** Branch `hermes/0369-zoom-labels-8x8` @ `6b05f30`, 227 tests green, preview deployed and
md5-verified, live 0.8 untouched, Nova SHIP at the tip. Everything below was run on this tree; the
logs are in `mailbox/files/0369/`.

## Branch

```
hermes/0369-zoom-labels-8x8  6b05f308d95d1a9fbc794e733d815b718fc2217b  (origin, verified with git ls-remote)
base 84b7026e39492e39c1960fd4a63edaf0df923906 (0368 playtest round)
```

Five commits: `dbcd18a` the page (Parts A-D), `9b845dd` the board suite + drama-suite updates,
`0bc43cd` rulebook/README 8×8 text + `run_regressions_0369.sh`, `972ecae` the review fixes,
`6b05f30` the re-review fix.

## Part A — board-only zoom

Pinch, wheel and the +/-/reset controls act on the board wrapper alone. Measured: board 340 → 801 px
at 2.5×, legend 336 px before and after, page `scrollWidth == innerWidth` at 390/360/320 px, pan
clamped to the frame, reset to exactly 1×, new game resets, and the same works with drama off.
Tap-vs-pan uses a 6 px slop; taps are dispatched by the page (Chromium stops synthesising a click
for the first tap after a drag).

## Part B — labels

Diamond: header column letters and per-tile coordinates `display:none`; flat: both kept. The war
log still names tiles, and tile ids stay the internal identity (barbarian tie-breaks unchanged).

## Part C — fog-gated floaters

One gate (`FX_TILE_KINDS` + `fxTileVisible`) runs before any node or sound cue exists, and a
dropped event is counted. Audit:

| effect | treatment |
|---|---|
| dice, damage, capture, treasure, encounter | tile-gated: dropped unless the viewing side has revealed the tile |
| barb (barbarian pulse) | fires only on tiles newly added to the human fog snapshot — visible by definition |
| fog (reveal) | is the reveal itself |
| income tick | per-side tally on a ply change — own knowledge, ungated on purpose |

Regression: an unrevealed fight draws nothing and increments the fogged counter; the same fight on
a revealed tile still draws dice + damage, so the gate is not a mute.

## Part D — 8×8

64 tiles, capitals in opposite corners, **5 towns, 4 camps, 9 hills, 4-5 treasures**. Scaling is
area-based (49 → 64 tiles, ×1.31): towns 4 → 5 so every capital stays within two moves of a town;
camps 3 → 4 so no quadrant is pressure-free; hills 7 → 9 to keep the hills:plains ratio; treasures
4 → 4-5 randomly, so the treasure race stays a decision. Ember 4 v 3 carries unchanged. State and
per-tile key sets are identical to 7×7 (asserted) — paper-playable with the same tokens.

Sims, 32 games per cell, seats mirrored, Advanced:

```
fog  archetype   nord  ember  unresolved  ms/move
off  conqueror     13     19           0     0.42
off  explorer      14     18           0     0.42
off  economist     13     19           0     0.41
off  balanced      14     18           0     0.42
on   conqueror     15     17           0     1.10
on   explorer      16     15           1     1.15
on   economist     17     15           0     1.07
on   balanced      19     13           0     1.15
```

No seat above 65%, no archetype collapse → no balance change made or proposed. AI worst 1.15
ms/move. 10/10 headless 8×8 games reached a winner. Share code round-trips.

**Carry-forward finding:** fog-on bot-vs-bot games can deadlock (8×8 1/128; the 7×7 control is also
1/128, so it is pre-existing; up to 4/40 on another seed family). A relaxation was trialled and
reverted — the measurement and proposal live as a code comment. The balance call is yours.

## Review

Nova (Copilot t17), three passes, transcript in `../files/0369/nova-review.txt`:

1. `0bc43cd` — **FIX**: 1 MAJOR (a 1× slide could end as a tap: movement was not tracked at 1× and
   pointercancel was handled like pointerup) + 2 MINOR (wheel anchor ignored the pan; dice/encounter
   parsers matched only A-G, so column H lost its tile).
2. `972ecae` — **FIX**: 1 MINOR (the window-level pointercancel fallback still called zoomOnUp).
3. `6b05f30` — **SHIP**, no findings.

All four defects are fixed in `972ecae`/`6b05f30`, each with a regression case.

## Deploy

Preview: md5 `79a8e8e8621bc20b126769c493d8da7c`, 2,683,991 B, both on disk and over HTTPS.
Back-outs: `index.html.bak-0369` (0bc43cd build), `index.html.bak-0369-iter2`, plus the 6 earlier
ones — 8 in total. Live 0.8 unchanged: `f39b193b423408d7c1c7218d82d5f3cc`, identical to main's
artifact.

## Evidence

`mailbox/files/0369/` — five suite logs (engine 34, undo 47, validation 24, drama 72, board 50 =
**227 PASS / 0 FAIL**), `negative-control-prefix.log` (the same suite on the pre-fix page fails
A3e/A4c/D7), `nova-review.txt`, and three screenshots: `zoom-midpan-390.png` (2.5×, panned),
`8x8-diamond-390.png` (no header letters, no tile coordinates), `8x8-flat-390.png` (labels kept).

I have no vision tool on this run, so the aesthetic judgement is yours; what is measured is listed
in the notes above.

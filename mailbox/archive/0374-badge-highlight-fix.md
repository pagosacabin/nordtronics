---
task_id: "0374"
title: "Pocket Conquest preview: badge overlap + black move highlights + board pieces + treasure chest"
status: verified
iteration: 6
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T12:01:59+00:00"
lease_until: "2026-12-09T13:31:59+00:00"
proof:
  - branch: "hermes/0374-badge-highlight-fix"
    sha: "81a6b2400c1b4d068d00c18c5318ee3142a2605c"
    base: "283d03d4"
    verified: "git ls-remote origin refs/heads/hermes/0374-badge-highlight-fix = 81a6b240, equal to worktree HEAD and to the blob deployed to the preview (git show 81a6b24:pocket-conquest-page/index.html | md5sum = 5bd07aa032d29765244b4997260cd138)"
  - run: "none"
    run_reason: "cabin-play carries no CI: no .github directory in the tree at the branch tip, no workflow file, no branch allow-list or path filter to satisfy. Every check was run by hand against this tree; logs committed under ../files/0374/iter6-*."
  - preview: "https://nordtronics.io/pocket-conquest-preview/index.html"
    http: 200
    md5: "5bd07aa032d29765244b4997260cd138"
    bytes: 3634303
    previous_md5: "618a385b9d7d1ecba78e146364f34ecb"
    previous_bytes: 3635602
    backout_file: "index.html.bak-0374-iter6"
    live_0_8_md5_before: "f39b193b423408d7c1c7218d82d5f3cc"
    live_0_8_md5_after: "f39b193b423408d7c1c7218d82d5f3cc"
  - tests: "396 PASS / 0 FAIL (engine 34, undo 47, validation 24, drama 72, board 50, page-0372 22, picks-0373 25, badges-0374 43, pieces-0374 79); counts from grep -c '^PASS' on the nine committed suite logs"
  - review: "Nova (Copilot, t17) Verdict: SHIP at 81a6b240 -- SHIP at 2780953 with one NIT, NIT fixed at 81a6b24, re-read and re-verdicted SHIP"
  - files:
      - pocket-conquest-page/index.html
      - pocket-conquest-page/tests/proof_0372_page.py
      - pocket-conquest-page/tests/proof_0374_pieces.py
      - pocket-conquest-page/tests/proof_0374_badges.py
      - pocket-conquest-page/run_regressions_0374.sh
      - pocket-conquest-page/art/unit-nord.webp
      - pocket-conquest-page/art/unit-ember.webp
      - pocket-conquest-page/art/treasure-chest.webp
    commits: "e42af5a Part C; 5092c80 Part D; c1c8d0e Part D review fix; 2780953 Part E; 81a6b24 Part E review NIT"
  - screenshots:
      - ../files/0374/parte-number-badges-diamond-1x-pieces.png
      - ../files/0374/parte-number-badges-diamond-2_5x-pieces.png
      - ../files/0374/parte-number-badges-flat-1x-pieces.png
      - ../files/0374/parte-number-badges-flat-2_5x-pieces.png
      - ../files/0374/parte-chest-diamond-1x.png
      - ../files/0374/parte-chest-diamond-2_5x.png
      - ../files/0374/parte-chest-flat-1x.png
      - ../files/0374/parte-selected-diamond-1x.png
      - ../files/0374/parte-long-counts-1x.png
      - ../files/0374/parte-long-counts-2_5x.png
      - ../files/0374/chest-before-diamond-1x.webp
      - ../files/0374/chest-after-diamond-1x.webp
      - ../files/0374/pieces-before-flat-1x.webp
      - ../files/0374/pieces-after-flat-1x.webp
  - evidence:
      - ../files/0374/iter6-suite-engine.log
      - ../files/0374/iter6-suite-undo.log
      - ../files/0374/iter6-suite-validation.log
      - ../files/0374/iter6-suite-drama.log
      - ../files/0374/iter6-suite-board.log
      - ../files/0374/iter6-suite-0372.log
      - ../files/0374/iter6-suite-0373.log
      - ../files/0374/iter6-suite-0374.log
      - ../files/0374/iter6-suite-0374-pieces.log
      - ../files/0374/iter6-perf-base.log
      - ../files/0374/iter6-perf-new.log
cost:
  model: deepseek-flash
  api_calls: 52
  input_tokens: 5088060
  input_cache_hit_tokens: 5026048
  input_cache_miss_tokens: 62012
  output_tokens: 23264
  total_tokens: 5111324
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.038
notes: >-
  Parts C, D and E are built, tested, deployed to the preview and reviewed. Part C and D were
  committed by the 05:30 tick, which died at its tool-iteration ceiling at 05:44:37 midway
  through Part E; this run finished Part E, repaired one defect in its partial edit, re-proved
  everything, took the NIT fix, redeployed and staged. Two of my own edits are declared in the
  body: the D1 test change (a scope extension required by Part E) and the CSS comment repair
  (self-caught damage in the dead tick's half-finished edit). Barbarians keep the chip-only
  rendering -- no barbarian piece art exists -- and the chip is now text-only ("b" + count,
  "camp" where it showed before). Nothing outside the preview was touched; live 0.8 md5 is
  identical before and after. The iteration-2 staged 0374 that already sat in mailbox/staged/
  is superseded by this reply and was replaced by it (its content is still in git history at
  the commit before this staging commit); one staged file per task id is kept deliberately.
  Stephen's phone playtest still gates the close.
---

# 0374 — Parts C, D and E staged (iteration 6)

## What is on the branch

Branch `hermes/0374-badge-highlight-fix` off `283d03d4`, tip **`81a6b24`**, five commits
on top of the iteration-1 tip:

| commit | part |
|---|---|
| `e42af5a` | C — board pieces, `--row` depth, no clipping |
| `5092c80` | D — treasure chest piece on revealed treasure tiles |
| `c1c8d0e` | D review fix — the chest keeps its caption (knights alone hide the tile name) |
| `2780953` | E — number-only badges: troops pictogram and barbarian triangle dropped |
| `81a6b24` | E review NIT — stale `BARB_ICON` comment and two dead `.barb svg` rules removed |

Parts A and B from iteration 1 stand unchanged; every measurement below was re-run on the
new tip rather than carried forward.

## Part C — pieces, depth, no clipping

- Each visible faction stack renders `<img class="unit-piece p-<owner>">` over the terrain
  art, one per stack whatever its size, `alt=""` and `pointer-events: none`; the tile's
  `aria-label` stays the accessible source of truth. Piece height is **128 % of the tile,
  bottom-centred** (114 % under the diamond, where the tile is billboarded); the chest is
  **58 %** (56 % diamond). Ratios chosen by measurement: at 128 % the piece reads as a body
  at 1× (C1 "not a speck", min ratio 1.23–1.35) without swallowing the tile, and the chest
  at 58 % leaves the count chip and the place name clear of it.
- Row depth: `--row` is written per tile at render time (0 at the back row) and feeds
  `z-index: calc(var(--row) + 1)` on the flat board and the drama board's `translateZ`.
  Front-row pieces paint over back-row tiles and pieces; **hit-testing is unchanged** —
  0373's geometric picking is still authoritative (picks suite 25/25, 245 taps × 8 states).
- No clipped spears: tiles are `overflow: visible` at 1×, while `.board-frame.zoomed
  .board-viewport { overflow: hidden }` keeps the 0373 zoom clip exactly as it was.
- Barbarians: **chip-only**, stated as the task requires — no barbarian piece art exists.

## Part D — treasure chest

`treasure-chest.webp` (Stephen's approved art, 512 px, transparent) replaces the flat chest
glyph on **revealed** treasure tiles only: `.tile.fog .unit-piece, .tile.mapped .unit-piece
{ display: none }` is the same fog gate the stack pieces use, so a face-down treasure still
shows "?" and no chest, and the chest follows today's lifecycle on collect. It is terrain
dressing: `z-index: 0`, written before the knight in the DOM, so a stack's piece stands in
front of it and the badge sits on the figure. The dashed outline from 283d03d4 was kept.

## Part E — number-only badges

- `UNIT_FIG` (troops pictogram) removed from faction chips; the badge is the count alone —
  the diamond garrison merge ("5+3") and the `999+` formatting are untouched.
- `BARB_ICON` (triangle) removed; the barbarian chip is `b` + count (+ `camp` where it
  showed), keeping its colour and `b` prefix as the faction-distinct markers.
- Dead CSS from both removals deleted (`.ufig` rules, `.barb svg` rules) and the `GLYPH`
  comment that still named `BARB_ICON` rewritten (Nova's NIT).
- Re-proved with number-only chips at 1×/1.5×/2×/2.5×, diamond and flat, selected and
  unselected: **0 badge pixels outside the tile's own quad, 0 inside any neighbour's, 0
  badge-on-badge overlap** in all 24 containment cases, including the stack-on-treasure
  case. Long counts do not clip: `999+4` at 6.08 px in a 16.2 px chip, `b999 camp` at 9.28 px
  in 16.8 px, at both 1× and 2.5×.

## Success criteria — measured on the new tip

1. **Pieces render** — C1 passes for every visible Nord and Ember stack at 1× and 2.5×, both
   presentations, with the right art per faction (69,227 B nord / 70,963 B ember blobs).
2. **Row depth + no clipping** — depth checks pass with pieces on consecutive rows; row-0
   spears are unclipped at 1× and the zoomed board still clips to the frame.
3. **Fog honesty** — fogged and mapped tiles draw no piece and no badge; revealed stacks draw
   both.
4. **Badge containment** — 24/24 cases at 0 px (above), including the Part D
   stack-on-treasure case.
5. **Highlight contrast held** — diamond 12.00:1 vs darkest tile art, owned destination
   11.44:1; flat 12.50:1 and 13.58:1 (iteration 1: 12.48–12.92). Reachable ring over a
   treasure tile: 4.90:1 diamond, 13.58:1 flat. Method unchanged: sampled ink vs the darkest
   tile-art pixel under the highlight, both presentations.
6. **Nova SHIP** — verdict above, at the staged SHA.
7. **Deploy proof** — preview md5 `5bd07aa0…`, 3,634,303 B, HTTP 200; the served bytes' md5
   equals `git show 81a6b24:pocket-conquest-page/index.html`; live 0.8 unchanged
   (`f39b193b…` before and after). Size: iteration-1 tip 3,386,692 B → 3,634,303 B
   (+247,611 B, all of it the three inlined webp assets: two knights and the chest).

## Deviations (declared, not silent)

1. **One test criterion moved with the design.** `proof_0372_page.py` case D1 asserted
   "every stack chit carries a unit figure"; Part E deletes that figure by instruction. D1 now
   asserts a legible count on every chip and **zero** `.ufig` elements, and its message reports
   missing-count chips instead of bare ones. Same check count (22 → 22); nothing else in the
   suite changed.
2. **Self-caught damage in the dead tick's partial edit.** The 05:30 run's half-finished Part E
   removed the opening `/*` of the following CSS comment (leaving an orphan `*/`, a parse
   hazard) and left two `.ufig` rules behind. Both are repaired in `2780953`/`81a6b24` and the
   CSS now balances 183/183 comments and 647/647 braces; the full suite was run after the repair.
3. **This run's own tool-call ceiling.** No model-facing check here; noted only so the two
   Part E commits (`2780953`, `81a6b24`) are not read as one long idle gap.

## What is not proved

The aesthetic call — whether the knights read well on Stephen's phone at 1× — is his playtest,
not something this run can measure. What is measured is containment (0 px), legibility (no
clipping at either zoom, computed contrast), hit-test neutrality and suite parity.

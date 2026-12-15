---
task_id: "0382"
title: "Board-first full-viewport layout: board to every edge, zero-opacity bar"
status: verified
iteration: 2
filed_by: juno
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T20:00:33+00:00"
lease_until: "2026-12-09T21:30:33+00:00"
proof:
  - branch: "hermes/0382-fullviewport"
    repo: "pagosacabin/cabin-play"
    sha: "edf59a93c3633a0e1b0407fa9969fa3d8f614d2c"
    base: "355ba7fec3cbaacd9f624a4323b8d08bfde0307c"
    base_note: >-
      355ba7f is the 0381 tip the task named ("Stack on 0381 tip 355ba7f"),
      so 0382 is stacked on it exactly as asked.
    verified: >-
      git ls-remote --heads origin hermes/0382-fullviewport =
      edf59a93c3633a0e1b0407fa9969fa3d8f614d2c, equal to the worktree HEAD, and the page
      md5 274462802615f1d84c962d74ece89dcb is what the preview serves (re-fetched over
      https after deploy, same byte count 4458845).
    commits:
      - "edf59a9 0382: board-first full-viewport layout -- board to every edge, zero-opacity bar"
  - run: "none"
    run_reason: >-
      cabin-play carries no CI: `ls .github/workflows` in the worktree returns "No such
      directory", and `find . -name '*.yml' -o -name '*.yaml'` outside node_modules finds
      only propane-shootout data files. There is no workflow, no branch allow-list and no
      path filter, so no run could fire on this branch and there is none to cite.
  - preview:
      url: "https://nordtronics.io/pocket-conquest-preview/"
      http: 200
      md5: "274462802615f1d84c962d74ece89dcb"
      bytes: 4458845
      previous_md5: "d727ded43458173a7afb81e4125e76a0"
      previous_bytes: 4456697
      backout_file: "index.html.bak-0382"
      hosted_at: "/var/www/nordtronics/pocket-conquest-preview/index.html"
  - live_0_8:
      url: "https://nordtronics.io/pocket-conquest/"
      md5_before: "f39b193b423408d7c1c7218d82d5f3cc"
      md5_after: "f39b193b423408d7c1c7218d82d5f3cc"
      bytes: 2338238
      unchanged: true
  - files:
      - "pocket-conquest-page/index.html"
      - "pocket-conquest-page/tests/proof_0382_fullviewport.py"
      - "pocket-conquest-page/tests/proof_0381_shell.py"
      - "pocket-conquest-page/tests/proof_0375_shell.py"
      - "pocket-conquest-page/run_regressions_0382.sh"
  - tests:
      new: "tests/proof_0382_fullviewport.py -- 102 checks, 0 FAIL, run against the SERVED page at 360x640, 384x832, 1280x800"
      existing: "562 checks across 10 suites, 0 FAIL (run_regressions_0382.sh; logs committed)"
      suites:
        - "engine 34, undo 47, validation 24, board 50, sheet0380 140, icons0379 26, merge0378 52, shell0375 32, picks0373 26, shell0381 98"
  - evidence:
      - "mailbox/files/0382/0382-360x640-empty.png"
      - "mailbox/files/0382/0382-360x640-selected.png"
      - "mailbox/files/0382/0382-384x832-empty.png"
      - "mailbox/files/0382/0382-384x832-selected.png"
      - "mailbox/files/0382/0382-1280x800-empty.png"
      - "mailbox/files/0382/0382-1280x800-selected.png"
      - "mailbox/files/0382/0382-rect-table.txt"
      - "mailbox/files/0382/0382-preview-md5.txt"
      - "mailbox/files/0382/fullviewport-live.log"
      - "mailbox/files/0382/suite-*.log"
  - nova:
      verdict: "SHIP"
      pane: "t17 (copilot-main, crew / Nova)"
      scope: "diff 355ba7f..edf59a9, index.html + tests; requested the 0372/0373/0375/0380 suites"
      findings:
        - "1 NIT: at 360x640 on an 8x8 board tiles measure 34.9x35.6 px, below the old 52 px tap floor (the declared 0381 aspect-ratio trade-off); hit-testing passes"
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
  rates_used: "unknown"
  cost_usd: unknown
  note: >-
    this cron tick exposes no per-call DeepSeek usage object, so the token and cost fields
    are recorded as unknown rather than estimated. The pre-run digest reported PEAK: OFF-PEAK
    (20:00 UTC), so any billed calls were at the off-peak rate.
notes: "0381 playtest failure (Stephen, Dec 9 2026): board did not reach the bottom edge behind the buttons. Rebuilt board-first: the band and frame are absolute inset:0 and run to every screen edge; the bar is zero-opacity (no gradient, blur, border or shadow) with pointer-events pass-through between its buttons; the collapsed dock is hidden when nothing is selected and a translucent pill when a stack is; fitBoard() reserves the HUD as the frame's top padding and the bar as the viewport's bottom padding, so reservations can no longer shorten the board. Measured on the served preview: frame.bottom - innerHeight = 0 at 360x640, 384x832 and 1280x800; 102-check proof 0 FAIL; existing suites 562 checks 0 FAIL; live 0.8 md5 unchanged. The phone-specific 127 px shortfall did NOT reproduce in headless Chromium at 384x832 against the served 0381 page (4 px there), so the fix is structural rather than a confirmed reproduction - Stephen's phone playtest remains the gate. Nova SHIP with one NIT (8x8 tiles 34.9x35.6 px at 360 px, the declared 0381 trade-off)."
---

# 0382 — Board-first full-viewport layout

## Summary

The board now occupies the whole screen. `.gband` and `.board-frame` are no
longer children of a flex column: the band is an `inset: 0` layer and the frame
fills it top to bottom, so its felt, ornament and gilt edge run to the bottom
window edge on every viewport. The HUD and the action bar float above the board
as overlays; the bar is zero-opacity (no gradient, no backdrop blur, no border,
no shadow) so its four buttons sit directly on the board. Reservation for the
HUD and the bar is done as padding *inside* the frame, never by shrinking it.

## What changed geometrically (served page, 7x7, getBoundingClientRect)

| viewport | frame | frame.bottom − innerHeight | bar rect | collapsed dock |
|---|---|---|---|---|
| 360×640 | 9..351 × 0..640 | **0 px** | 0..360 × 556..640 | `display:none` |
| 384×832 | 9..375 × 0..832 | **0 px** | 0..384 × 748..832 | `display:none` |
| 1280×800 | 330..950 × 0..800 | **0 px** | 0..1280 × 716..800 | `display:none` |

Before (served 0381 build `d727ded4`, 384×832): frame `6..378 × 114..828` —
bottom 828, i.e. 4 px short at desktop headless, and Juno measured ~127 px short
on Stephen's phone; bar `747..832` carrying `linear-gradient(rgba(20,15,10,.52),
rgba(12,9,6,.62))` + `blur(9px)`; collapsed dock an opaque strip at `699..747`.

Bar computed style now: `background: rgba(0, 0, 0, 0)`, `background-image: none`,
`backdrop-filter: none`, `pointer-events: none` on the nav and `auto` on each
button. Bar top is above the frame bottom at every viewport (556<640, 748<832,
716<800), so the bar genuinely overlaps the board.

Tile clearance at 1× (7x7), minimum over all tiles:

| viewport | min clearance to bar | min clearance to HUD |
|---|---|---|
| 360×640 | 130 px | 129 px |
| 384×832 | 218 px | 219 px |
| 1280×800 | 115 px | 152 px |

Board sizes 6×5 / 7×7 / 8×8 all clear both at 1× (see the proof log). At 2.5× the
zoomed plate overruns its layout box and reaches behind the bar strip (32 tiles
below the bar top at 384×832; 40 at 1280×800).

## Dock-strip choice (declared)

**Hidden until a selection exists.** With nothing selected the collapsed dock is
`display:none`, so there is no strip over the board at all. A tap on a stack
brings it back as a small translucent pill (40 px tall, `rgba(14,10,7,.62)`,
3 px blur, 20 px radius) anchored above the bar at the left; tapping the pill
opens the full 0380 dock. The open dock keeps its solid panel: measured
**10.99:1** contrast (ink `rgb(74,56,32)` on panel `rgb(255,253,246)`), and it
overlays the board rather than shrinking it. Discoverability is preserved where
it matters: a build tile still auto-opens the dock (0375 behaviour), and any
selection shows the pill.

## Layout mechanism

- `#screen-game.game-shell`: `position: fixed; inset: 0; display: block`
  (the `height: 100dvh; max-height: 100dvh` and the flex column are gone — the
  shell is sized by `inset`, so no viewport-unit or flow rounding can shorten it).
- `.gband`: `position: absolute; inset: 0; z-index: 1` — a full-viewport layer.
- `.board-frame`: `height: 100%; border-radius: 0; box-shadow: none`, width
  fitted by `fitBoard()`; its `padding-top` is the HUD's measured bottom + 6 px.
- `.board-viewport`: the clip box; `padding-bottom` = bar height + 6 px, so the
  plate is laid out in the free band while a zoomed plate still overflows into
  the under-bar strip.
- `.ghud` and `#banner`: `position: relative; z-index: 3` so they paint above the
  band; the bar stays at `z-index: 7`.
- Desktop keeps the 0381 readability cap (`max-width: 620px` on the frame), so a
  1280-wide window does not turn the grid into pancakes; the frame still reaches
  the screen's bottom edge there.

## Verification

Branch `hermes/0382-fullviewport` @ `edf59a93c3633a0e1b0407fa9969fa3d8f614d2c`
on origin (equals worktree HEAD; `git ls-remote --heads` quoted in the proof
block). Deployed to the preview only:

- preview `https://nordtronics.io/pocket-conquest-preview/` HTTP 200, 4458845 B,
  md5 `274462802615f1d84c962d74ece89dcb` — equal to the branch artifact; the
  previous page is kept on the host as `index.html.bak-0382`.
- live 0.8 `https://nordtronics.io/pocket-conquest/` unchanged: md5
  `f39b193b423408d7c1c7218d82d5f3cc`, 2338238 B, before and after.

The **deployed** page (not the worktree copy) was driven headless at 360×640,
384×832 and 1280×800: `tests/proof_0382_fullviewport.py` → **102 checks, 0 FAIL**
(full log and six screenshots under `../files/0382/`). It measures the seven
criteria directly: frame/band bottom, left/right span, zero-opacity bar and no
blur, collapsed-dock alpha/`display`, open-dock contrast, tile clearance per
board size, zoomed coverage under the bar, geometric pick over 245 tile points,
and a real tap between two bar buttons landing on the tile beneath (`elementFromPoint`
and a touchscreen tap both resolve to the same tile).

Existing suites, run through the committed `run_regressions_0382.sh` against the
0381 tip as base — **562 PASS, 0 FAIL**:

```
suite-0382.log            102 PASS    0 FAIL
suite-board.log            50 PASS    0 FAIL
suite-engine.log           34 PASS    0 FAIL
suite-icons0379.log        26 PASS    0 FAIL
suite-merge0378.log        52 PASS    0 FAIL
suite-picks0373.log        26 PASS    0 FAIL
suite-sheet0380.log       140 PASS    0 FAIL
suite-shell0375.log        32 PASS    0 FAIL
suite-shell0381.log        98 PASS    0 FAIL
suite-undo.log             47 PASS    0 FAIL
suite-validation.log       24 PASS    0 FAIL
```

Two suites needed edits, both declared:

1. `proof_0381_shell.py` — its bar expectations were 0381's (semi-transparent +
   backdrop blur). They now assert the 0382 spec (fully transparent, no blur),
   and its under-bar tap probe is clamped to the viewport's clip box: at 2.5× a
   tile rect can extend past the clip edge where nothing is hittable, and the old
   probe picked such a point (`x=3.01`).
2. `proof_0375_shell.py` — check 2e asserted the HUD sits *above* the band. The
   HUD is now an overlay whose bottom lies inside the band's box; the assertion
   was rewritten to that geometry (band top 0, band bottom = client height).

`proof_0354_undo.py` and `proof_0369_board.py` each failed once on the first pass
and passed on three consecutive re-runs of the same build: both pick a random
board (an adjacent non-town neighbour of the capital; the first movable stack) and
their guard fails when the random layout does not offer one. Pre-existing flake,
not a regression — the 0381 base passes them and so does this branch.

## Deviations and notes

- **The phone defect did not reproduce in headless Chromium at the same nominal
  viewport.** Against the served 0381 page at 384×832 the band measured
  0..832 and the frame 114..828 — a 4 px shortfall, not Juno's ~127 px, and the
  bar's computed position was `absolute`, not in-flow. So I could not attribute
  the phone numbers to a specific browser behaviour; what I could do is remove
  the whole class of cause: the band no longer participates in any flow, the
  shell no longer depends on `100dvh`, and the bar can never occupy layout height.
  The measured result on the served page is frame.bottom − innerHeight = 0 at
  every viewport. **Stephen's phone playtest is still the gate** — this tick
  cannot confirm the device render.
- The frame spans the full width on phones (342/366 px of 360/384, the rest being
  the frame's own 9 px padding) and keeps the 620 px desktop cap; the task's
  "board takes max width/height" is met on the phone class, and the cap is
  declared for landscape.
- Aesthetic judgement (does the zero-opacity bar read well on the real panel) is
  Stephen's at the gate; this tick verified the measurable criteria only.
- `mailbox/files/0382/` carries the six screenshots (taken from the served page),
  the full proof log, every suite log, the rect table and the md5 record.

## Nova verdict

**SHIP** on `edf59a9` (pane t17, crew / Nova), reviewing `355ba7f..edf59a9` and running
the 0372/0373/0375/0380 suites itself. One NIT, recorded and not fixed: at 360×640 on an
8×8 board tiles measure 34.9×35.6 px, below the old 52 px tap floor — the 0381 decision
that the tile's own aspect ratio owns its row height (the alternative packed the 8×8 grid
into 17 px columns). Hit-testing passes at that size.

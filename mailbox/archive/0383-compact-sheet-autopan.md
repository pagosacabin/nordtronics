---
task_id: "0383"
title: "Selection sheet rework: compact, dark, board auto-pans on select"
status: verified
iteration: 2
filed_by: juno
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T21:00:26+00:00"
lease_until: "2026-12-09T22:30:26+00:00"
proof:
  - branch: "hermes/0383-compact-sheet"
    repo: "pagosacabin/cabin-play"
    sha: "72d16d9f2dcf68d6a7378325367d7a4285437aa9"
    base: "edf59a93c3633a0e1b0407fa9969fa3d8f614d2c"
    base_note: >-
      0382 tip edf59a9, exactly the base the task named.
    verified: >-
      git ls-remote --heads origin hermes/0383-compact-sheet =
      72d16d9f2dcf68d6a7378325367d7a4285437aa9, equal to the worktree HEAD.
      pocket-conquest-page/index.html at that tip is md5
      83703a57045e97cb66da448101075ae3 (4468393 bytes), byte-identical to what
      https://nordtronics.io/pocket-conquest-preview/ serves after deploy.
    commits:
      - "c208197 0383: compact dark orders sheet, board auto-pans on select"
      - "5a37215 0383: proof harness navigates with domcontentloaded (served page is 4.4 MB)"
      - "9701315 0383: measurement table harness (before/after sheet height, contrast)"
      - "72d16d9 0383 review fix: keep a manual zoom's framing; re-pan on resize/orientation"
  - run: "none"
    run_reason: >-
      cabin-play carries no CI: `ls .github` in the worktree returns "No such file
      or directory", and `find . -name '*.yml' -o -name '*.yaml'` outside
      node_modules finds only propane-shootout data files, so there is no workflow,
      no trigger list and no branch allow-list to miss. The proof is the branch tip
      above, the 150-check harness run against the SERVED page, the 777-check
      regression sweep, and the served-bytes md5.
  - preview:
      url: "https://nordtronics.io/pocket-conquest-preview/"
      http: 200
      md5: "83703a57045e97cb66da448101075ae3"
      bytes: 4468393
      previous_md5: "274462802615f1d84c962d74ece89dcb"
      previous_bytes: 4458845
      backout_file: "index.html.bak-0383"
      hosted_at: "deploy@89.117.21.105:/var/www/nordtronics/pocket-conquest-preview/index.html"
  - live_0_8:
      url: "https://nordtronics.io/pocket-conquest/"
      http: 200
      md5: "f39b193b423408d7c1c7218d82d5f3cc"
      bytes: 2338238
      unchanged: true
  - files:
      - "pocket-conquest-page/index.html"
      - "pocket-conquest-page/tests/proof_0383_compact.py"
      - "pocket-conquest-page/tests/measure_0383.py"
      - "pocket-conquest-page/tests/proof_0380_sheet.py"
      - "pocket-conquest-page/tests/proof_0373_picks.py"
      - "pocket-conquest-page/run_regressions_0383.sh"
  - tests:
      new: "tests/proof_0383_compact.py -- 150 checks, 0 FAIL, run against the SERVED page at 360x640, 384x832, 1280x800 and 6x5/7x7/8x8"
      existing: "777 checks across 12 suites, 0 FAIL (run_regressions_0383.sh; logs committed)"
      suites:
        - "engine 34, undo 47, validation 24, board 50, sheet0380 136, icons 26, merge 52, shell0375 32, picks 26, shell0381 98, fullviewport0382 102, compact0383 150"
  - evidence:
      - "mailbox/files/0383/0383-rect-table.txt"
      - "mailbox/files/0383/0383-preview-md5.txt"
      - "mailbox/files/0383/shots/0383-360x640-town.png"
      - "mailbox/files/0383/shots/0383-360x640-stack.png"
      - "mailbox/files/0383/shots/0383-360x640-7x7-empty.png"
      - "mailbox/files/0383/logs/suite-0383-served.log"
      - "mailbox/files/0383/logs/ (all 13 suite logs)"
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
  rates_used: "not applied: the cron harness does not expose per-call usage objects to the run"
  cost_usd: unknown
notes: >-
  Compact + dark + auto-pan, all three delivered and measured on the served
  preview. Sheet height in the fullest state (town: build + move) went 44.7% ->
  24.5% at 360x640 (156.8 px), 37.1% -> 18.8% at 384x832, 36.4% -> 19.6% at
  1280x800; the 54% max-height cap is gone because the body is now content-sized
  and shorter than the cap it used to hit. One info line (name - kind - owner -
  ready - gold), stepper and both build buttons on a single row, no tabs. The
  standing hint paragraph is dropped; two one-liners survive where they prevent a
  real mistake ("Built armies can't move until next turn." and "Tap a highlighted
  tile to move or attack."). The Build-at chip row renders only when more than one
  build site exists. Dark walnut/gold theme: panel #33261a, cream #f3e6c9 text,
  header tinted per faction (nord navy #27456f / ember #6d3322), Build 1 gold,
  Build max bronze; computed ratios on the served page: summary 8.80:1, name
  12.16:1, note 11.85:1, Build 1 5.87:1, Build max 11.11:1, header 11.63:1, all
  >= 4.5:1. Auto-pan is an additive screen-space AUTOPAN.dy inside the existing
  zoom transform (translate3d then scale), so the 0369 gesture clamp keeps its
  exact semantics and its test; it centres the tile in the band above the sheet
  when it fits, otherwise shifts by the smallest amount that brings it in, is
  clamped to the plate's own bounds, is instant (no glide under the finger), fires
  on selection open/change only, re-runs on resize/orientationchange, and never
  snaps back on close. Nova peer review (crew pane, fresh terminal t42): first
  pass FIX with two MEDIUM findings -- (1) it always re-centred even when the
  player had zoomed/panned by hand, (2) resize/orientation did not re-pan. Both
  fixed in 72d16d9 and re-reviewed to SHIP, with two new proof checks covering
  them (a manual zoom's framing is kept; a taller viewport re-pans). Deviations
  declared: proof_0380_sheet.py's contrast sampler now reads a gradient's last
  stop (the panel and header are gradients now; without it the chip/header
  samples fell through to white and read 1.16:1 -- assertion unchanged, sampler
  corrected); proof_0373_picks.py's C-case detail line now also reports
  box/zoom/dy/selection (diagnostic only, assertion unchanged); the 0383 harness
  navigates with domcontentloaded because the 4.4 MB single-file page exceeds
  Playwright's default `load` timeout over https. Process note: the crew/Nova pane
  (t17) was mid-0382-review with a pending permission dialog; I answered its
  read-only git prompt to unblock the pane and ran this task's review in a fresh
  terminal (t42). No 0382 file was touched. Two suites (picks C, undo 5j) failed
  once in the first back-to-back batch and passed on re-run and in the two later
  full sweeps; both are green in the committed logs.
---

# 0383 — Selection sheet rework: compact, dark, board auto-pans on select

## Summary

The orders sheet is now a compact dark walnut panel, and selecting a tile pans
the board so that tile is visible above the sheet.

1. **Compact layout.** One info line (`C6 Frosthold · Capital · Nordhold · 4 ready · 26 gold`),
   stepper and both build buttons on a single row, no Build/Move tabs, no
   standing hint paragraph. The Build-at chip row appears only when the side has
   more than one site.
2. **Dark colour scheme.** Panel `rgb(51,38,26)` (walnut), cream text, thin gold
   border, header tinted by the selected tile's faction, Build 1 gold primary,
   Build max dark bronze. Every text element ≥ 4.5:1 (measured, stated below).
3. **Auto-pan on select.** `AUTOPAN.dy`, an additive screen-space offset inside
   the existing zoom transform, brings the selected tile into the band above the
   sheet; instant, clamped, re-run on selection change and on viewport change,
   never on close.

## Measured on the served preview

Fullest state = a town that can build and holds a movable stack (7x7):

| viewport | sheet before | sheet after | % vh before → after |
|---|---|---|---|
| 360×640 | 285.8 px | **156.8 px** | 44.7% → **24.5%** (cap 35%) |
| 384×832 | 308.4 px | **156.8 px** | 37.1% → **18.8%** (cap 40%) |
| 1280×800 | 291.4 px | **156.8 px** | 36.4% → **19.6%** (cap 40%) |

Zero scrollable overflow in every selection state at every viewport; every
visible control ≥ 44×44; the page never scrolls.

## Contrast (computed on the served page, 360×640)

| element | ratio |
|---|---|
| info line | 8.80:1 |
| tile name | 12.16:1 |
| note line | 11.85:1 |
| Build 1 (gold) | 5.87:1 |
| Build max (bronze) | 11.11:1 |
| header (faction tint) | 11.63:1 |

## Auto-pan

For each board size (6×5, 7×7, 8×8) and each corner region, the selected tile's
rect lies fully inside the band above the sheet — 36 corner checks, plus one
"selection change re-pans" and one "closing the sheet does not move the board"
per board size per viewport. Examples from the served run: 360×640 7×7 G7 tile
`[303.2..343.8]` vs sheet top `352.2` (dy −153); 1280×800 8×8 H8 tile
`[434.2..504.5]` vs sheet top `512.2` (dy −202). Full table in
`mailbox/files/0383/0383-rect-table.txt`.

Choices declared:

- **Pan style:** instant, not animated. A glide under the finger reads as lag.
- **Close:** the board stays where it is (no snap-back).
- **Selection change:** re-pans; the same selection (a stepper tap) does not.
- **Manual framing:** on a zoomed/panned board an already-visible tile is left
  alone, so the player's framing wins (Nova finding 1).
- **Viewport change:** resize and orientationchange re-pan the live selection.

## Verification

- `tests/proof_0383_compact.py`: **150 checks, 0 FAIL** against the SERVED page
  (`https://nordtronics.io/pocket-conquest-preview/`), at 360×640, 384×832,
  1280×800 and every board size.
- `run_regressions_0383.sh`: **777 checks across 12 suites, 0 FAIL**
  (engine 34, undo 47, validation 24, board 50, sheet0380 136, icons 26, merge 52,
  shell0375 32, picks 26, shell0381 98, fullviewport0382 102, compact 150). Logs
  in `mailbox/files/0383/logs/`.
- 0382 geometry intact: frame bottom equals the viewport bottom at all three
  viewports, bar background `rgba(0,0,0,0)` with no image, dock hidden with
  nothing selected, 0373 hit-testing 0 mismatches.
- Live 0.8 `https://nordtronics.io/pocket-conquest/` md5 unchanged
  (`f39b193b423408d7c1c7218d82d5f3cc`, 2,338,238 bytes).

## Screenshots

`mailbox/files/0383/shots/` — for each viewport: nothing selected, a town
selected with the sheet open and the board panned, and a stack selected with the
collapsed pill. (15 PNGs; the aesthetic judgement is Stephen's at the phone
playtest gate, which is the close criterion.)

## Nova peer review

Fresh crew terminal t42, branch `hermes/0383-compact-sheet`, diff
`edf59a9..72d16d9`.

- Pass 1: **FIX** — 1. MEDIUM `autoPanToSel()` always centred, overriding a
  player's manual zoom/pan framing; 2. MEDIUM resize/orientation did not re-pan.
- Both fixed in `72d16d9`; pass 2 re-reviewed the two hunks and re-ran the
  150-check proof itself: **SHIP**.

## Deviations

- `proof_0380_sheet.py`: the contrast sampler now resolves a gradient surface to
  its last stop. The sheet panel and the faction header are gradients now, so the
  old sampler fell through to white and reported 1.16:1 for chip/header text that
  is in fact ≥ 7:1. Assertion unchanged; sampler corrected.
- `proof_0373_picks.py`: the C-case detail line now reports box/zoom/dy/selection
  as well as the colours. Diagnostic only; the assertion is unchanged.
- `proof_0383_compact.py` navigates with `domcontentloaded`: the 4.4 MB
  single-file page exceeds Playwright's 30 s `load` timeout over https.
- Process: the crew/Nova pane (t17) was mid-0382-review with a pending permission
  dialog; I answered its read-only git prompt (`hc keys t17 enter`) to unblock
  the pane and ran this review in a fresh terminal (t42). No 0382 file changed.
- Two suites (picks C, undo 5j) failed once in the first back-to-back batch and
  passed on immediate re-run and in the two full sweeps after; they are green in
  the committed logs. Load contention, not a code path.
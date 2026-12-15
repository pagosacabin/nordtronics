---
task_id: "0386"
title: "Bug: board cannot pan down (pan clamp collapses)"
status: verified
iteration: 3
filed_by: juno
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T23:15:37+00:00"
proof:
  - branch: "hermes/0386-pan-down"
    repo: "pagosacabin/cabin-play"
    sha: "3d5b26167d0525ffc482917685f8a1ce71c4de43"
    base: "5d9208e332652ef17f16dc887e0a71cc7d94e8d2"
    base_note: >-
      0385 tip (the preview tip at claim time), so the stack is 0383 -> 0384 -> 0385 -> 0386.
    verified: >-
      git ls-remote --heads origin hermes/0386-pan-down =
      3d5b26167d0525ffc482917685f8a1ce71c4de43, equal to the worktree HEAD.
      pocket-conquest-page/index.html in that worktree is md5
      8c149727ed43786882f06a05c05cde9e (4489334 bytes), byte-identical to what
      https://nordtronics.io/pocket-conquest-preview/index.html serves (fetched independently
      with curl after the deploy: same md5, same byte count).
  - run: "none"
    run_reason: >-
      cabin-play carries no CI: `ls -a` at the worktree root lists no .github directory, so
      there is no workflow, no trigger list and no branch allow-list to miss. The proof is the
      branch tip, the 14-check 0386 harness run against the SERVED preview, the 909-check
      13-suite regression sweep, and the served-bytes md5.
  - preview:
      url: "https://nordtronics.io/pocket-conquest-preview/index.html"
      http: 200
      md5: "8c149727ed43786882f06a05c05cde9e"
      bytes: 4489334
      previous_md5: "f6bc1d8f9bf2a4223d2fc46c0111ed39"
      previous_bytes: 4487361
      backout_file: "index.html.bak-0386"
      backout_md5: "f6bc1d8f9bf2a4223d2fc46c0111ed39"
      hosted_at: "deploy@89.117.21.105:/var/www/nordtronics/pocket-conquest-preview/index.html"
  - live_0_8:
      url: "https://nordtronics.io/pocket-conquest/"
      http: 200
      md5: "f39b193b423408d7c1c7218d82d5f3cc"
      unchanged: true
  - files:
      - "pocket-conquest-page/index.html"
      - "pocket-conquest-page/tests/proof_0386_pan.py"
  - tests:
      new: >-
        tests/proof_0386_pan.py -- 14 checks, 0 FAIL, measured IN PAGE against the served
        preview (cases R1-R3 reproduction/negative control vs the base revision, 1a-1c, 2a, 3a-3d,
        4a-4c). The 2a reachability sweep is 108 states: 4 viewports (360x640, 384x832, 390x844,
        1280x800) x 3 boards (6x5, 7x7, 8x8) x 3 zooms (1x, 1.5x, 2.5x = max) x 3 modes
        (no selection, selection open with dy active, after a manual zoom), 12 drags each at the
        four extremes; every extreme reaches the frame edge wherever content is off-screen.
      existing: >-
        909 checks across 13 suites, 0 FAIL (run_regressions_0384.sh with the 0385 tip as the
        comparison base; logs under mailbox/files/0386/).
  - preview_run:
      command: >-
        /usr/bin/python3 tests/proof_0386_pan.py
        https://nordtronics.io/pocket-conquest-preview/index.html --base <local base page>
      result: "14 checks, 0 FAIL, rc=0"
      log: "mailbox/files/0386/proof-0386-preview.log"
  - reproduction_table:
      before_page: >-
        5d9208e (0385 tip) served from a local HTTP server; its bytes are md5
        f6bc1d8f9bf2a4223d2fc46c0111ed39, byte-identical to what the preview served at
        claim time.
      before: >-
        12 states (zoom x pan position x dy). 4 of them show a 260 px drag moving the board
        0 px while content is off-screen in that direction (z1.5 dy-284 down=0; z1.5 dy+115
        down=0; z2.5 dy-284 down=0; z2.5 dy+115 down=0), and 7 of 12 diverge from the
        finger by more than 1 px. Stephen's case, before: two 300 px downward drags move the
        board 267 px and stop at ty=-129 (its window end), leaving the board's bottom 181 px
        below the frame with no way to bring the top of it back.
      after: >-
        the same 12 states all follow the finger (0 diverge by more than 1 px), both ends of
        the window are reachable at every dy, and Stephen's case moves 396 px to ty=0 (hi),
        the plate covering the frame bottom (plate bottom 1154.3 vs frame 844).
      full_table: "mailbox/files/0386/0386-reachability.json"
  - evidence:
      - "mailbox/files/0386/pre-fix-stuck-state-390.png"
      - "mailbox/files/0386/pre-fix-pan-down-stops-390.png"
      - "mailbox/files/0386/post-fix-same-state-390.png"
      - "mailbox/files/0386/post-fix-pan-down-extreme-390.png"
      - "mailbox/files/0386/proof-0386-local.log"
      - "mailbox/files/0386/proof-0386-preview.log"
      - "mailbox/files/0386/0386-reachability.json"
      - "mailbox/files/0386/suite-*.log (13 suite logs)"
      - "mailbox/files/0386/regression-summary.txt"
  - peer_review:
      reviewer: "Nova (crew pane t42, copilot)"
      verdict: "SHIP"
      findings: "none"
      scope: >-
        read the diff 5d9208e..3d5b261, read tests/proof_0386_pan.py, served the 0386 worktree
        and ran the harness itself (11 checks, 0 FAIL), checked 1x reachability, both pan
        directions with the auto-pan offset active, and the selection-clear fold.
  - ntfy: none
    ntfy_reason: >-
      No compiled artifact: the deliverable is one static HTML page deployed by scp and verified
      by served-bytes md5, so there is no build topic to publish to.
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
  rates_used: "not applicable -- the harness exposes no per-call API usage objects to this run"
  cost_usd: unknown
  note: >-
    Tool calls run through the Hermes kernel, which does not expose per-call usage, so the
    token fields are unknown rather than estimated. No cost is presented as API usage.
notes: |
  FIXED AND STAGED. Root cause is the 0383 auto-pan offset sitting outside the 0369 pan clamp.

  PLAIN WORDS. The pan clamp held ZOOM.y to [H(1-z), 0], and the transform is
  translate(ZOOM.x, ZOOM.y + AUTOPAN.dy) -- the auto-pan offset was added AFTER the clamp.
  So whenever a selection left a dy in place, the reachable window slid by dy: one
  direction's range shrank by exactly |dy| and at the extreme a drag of any length moved the
  board 0 px (the finger moves, nothing happens -- "I can't move down the screen"), while the
  other direction let the plate keep going past the frame and leave an empty band under it.
  The bug is stateful, which is why a reload cleared it: nothing was wrong with the saved
  game, only with the live transform.

  THE FIX (index.html, 34 lines added, 1 changed):
   1. zoomClampPan() clamps the EFFECTIVE offset ty = ZOOM.y + AUTOPAN.dy into the same
      [H(1-z), 0] window 0369 proved, then back-solves ZOOM.y = ty - dy. The window is now
      independent of dy, so no direction can collapse at any zoom or offset. At and below 1x
      it leaves ZOOM.y alone (no gesture pan there; a folded offset must still render).
   2. autoPanToSel() re-clamps after writing a new dy, so the auto-pan can no longer leave
      the plate outside the gesture window (which would have snapped on the next drag).
   3. syncSel() folds a leftover dy into ZOOM.y when the selection goes away: a visual no-op
      (zoomApply draws ZOOM.y + dy) that hands the offset back to the clamp. Without it a 1x
      board could keep the displacement forever, since 1x has no gesture pan to undo it.

  REPRODUCTION FIRST. Recreated in the harness before touching the page: 12 states
  (zoom 1.5x/2.5x x top/bottom of the window x dy -284/0/+115) with a 260 px drag each way.
  Before: 4 states where the downward drag moves the board 0 px with content off-screen in
  that direction, 7 of 12 states diverging from the finger. After: 12 of 12 follow the
  finger, and a hard drag reaches both ends of the window at every dy. The harness runs the
  same table against --base so the negative control is in the same log.

  STEPHEN'S EXACT CASE. 7x7, 2.5x, bottom-most tile selected (dy=-129), sheet closed: before,
  two 300 px downward drags move 267 px and stop (plate bottom 1025, board's top unreachable);
  after, the same drags move 396 px to the window end, plate bottom 1154.3 vs frame 844.
  Screenshots: pre-fix-stuck-state-390.png / pre-fix-pan-down-stops-390.png /
  post-fix-same-state-390.png / post-fix-pan-down-extreme-390.png.

  REACHABILITY. 108 states (4 viewports x 3 boards x 3 zooms x 3 selection modes), 12 drags
  each at the extremes: every extreme reaches the frame edge wherever the transformed content
  is larger than the frame, and no state leaves a gap because content is smaller. Corner/edge
  rects for every state are in 0386-reachability.json.

  REGRESSIONS. 909 checks across 13 suites, 0 FAIL (board 0369 including A2b's exact clamp
  endpoints, compact 0383 including all four auto-pan cases and "closing the sheet does not
  move the board", hit-testing 0373, full-viewport 0382, frosted 0384, engine, undo,
  validation, shell 0375/0381, merge 0378, icons 0379, sheet 0380). live 0.8 md5 unchanged
  (f39b193b...).

  DEVIATIONS, ALL DECLARED:
   1. The reproduction table's "before" half was captured from a local server serving the base
      revision's bytes rather than from the preview, because deploying the fix removes the
      buggy page from the preview. The bytes are verified identical to what the preview served
      at claim time (md5 f6bc1d8f...), and the AFTER page in that same run is the served
      preview, so the comparison is between the two real revisions.
   2. New behaviour, not in the ticket: clearing a selection folds dy into ZOOM.y. It is a
      no-op on screen (measured: plate top 111.9 -> 111.9) and exists because a stale offset
      at 1x is unrecoverable by gesture. 0383's "closing the sheet does not move the board"
      check stays green.
   3. The 0386 harness also measures 390x844 (Stephen's phone, where the bug was reported)
      beside the three viewports the ticket names.
   4. No existing test was modified.

  PROCESS. Branch off 5d9208e, one commit 3d5b261, pushed before the deploy; preview deployed
  once (backup index.html.bak-0386), served bytes re-verified by independent curl; the 0386
  harness run against the served preview after the deploy; Nova reviewed the pushed diff in
  pane t42 and returned SHIP with no findings.
---

# 0386 — board could not be panned down: the clamp ignored the auto-pan offset

## What was wrong

The board transform is `translate(ZOOM.x, ZOOM.y + AUTOPAN.dy)`, but `zoomClampPan()` clamped
only `ZOOM.y` to `[H(1-z), 0]`. The auto-pan offset was therefore outside the clamp, and it
did not just shift the board — it shifted the *window*. With a selection having left `dy` in
place, one direction's range was exactly `|dy|` short: at the end of it a drag of any length
moved the board 0 px, while board content was still off-screen in that direction. The other
direction allowed the plate to keep going past the frame, leaving an empty band. The state
lives in the live transform, not the save, which is why leaving to the menu and refreshing
cleared it — exactly what Stephen saw.

## The fix

1. `zoomClampPan()` clamps `ty = ZOOM.y + AUTOPAN.dy` into the 0369 window and back-solves
   `ZOOM.y = ty - AUTOPAN.dy`. The visible bounds are unchanged for `dy = 0` (0369's A2b
   still asserts the exact endpoints); with a `dy` the range is full in both directions.
2. `autoPanToSel()` re-clamps after writing `dy`, so an auto-pan can never park the plate
   outside the window.
3. `syncSel()` folds a leftover `dy` into `ZOOM.y` when the selection clears — a visual
   no-op that stops a 1x board keeping the offset with no gesture able to undo it.

## Reproduction table (before / after)

`tests/proof_0386_pan.py`, 260 px drags, 390x844, frame 0..844:

| z | start | dy | before: down / up | after: down / up |
|---|---|---|---|---|
| 1.5 | top | -284 | **0** / -178 | 178 / -178 |
| 1.5 | top | 0 | 178 / -178 | 178 / -178 |
| 1.5 | top | +115 | 178 / -178 | 63 / -178 |
| 1.5 | bottom | -284 | **0** / -178 | 178 / -178 |
| 1.5 | bottom | 0 | 0 / -178 | 0 / -178 |
| 1.5 | bottom | +115 | 0 / -178 | 0 / -178 |
| 2.5 | top | -284 | 300 / -300 | 300 / -300 |
| 2.5 | top | 0 | 300 / -300 | 300 / -300 |
| 2.5 | top | +115 | 300 / -300 | 300 / -300 |
| 2.5 | bottom | -284 | **0** / -300 | 284 / -300 |
| 2.5 | bottom | 0 | 0 / -300 | 0 / -300 |
| 2.5 | bottom | +115 | 0 / -300 | 0 / -300 |

The bold cells are the defect: a 260 px downward drag that moves the board 0 px. A zero in
the "after" column is a legitimate clamp end (the board is already at the top of its window
in that state). The harness's case 1a checks every cell against the finger's own travel, and
case R2 shows the same assertion failing on the base page (7 of 12 states).

## Measurements

* Reachability: 108 states green (`0386-reachability.json`); at each extreme the corresponding
  plate edge reaches the frame edge wherever the transformed content exceeds the frame.
* Stephen's scenario: pre-fix the two drags stop 267 px in (plate bottom 1025, board top
  unreachable); post-fix they run to the window end (ty 0, plate bottom 1154.3 vs frame 844).
* Regression: 909 checks / 13 suites / 0 FAIL. live 0.8 md5 `f39b193b...` unchanged.

## Peer review (Nova)

Pane t42 (copilot), read the diff and ran the harness itself: **no findings, Verdict: SHIP**.

## Deviations

Declared in the front matter: the "before" table comes from a local server serving the base
revision's exact bytes (the preview no longer carries the buggy page); the selection-clear
fold is a small new behaviour beyond the ticket's wording, measured as a no-op; the harness
also measures 390x844; no existing test was modified.

---
task_id: "0381"
title: "Pocket Conquest: full-bleed board to the bottom edge + translucent bottom bar"
status: verified
iteration: 2
filed_by: juno
filed_at: "2026-12-09T10:28:00-07:00"
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T18:45:39+00:00"
lease_until: "2026-12-09T20:15:39+00:00"
proof:
  - branch: "hermes/0381-fullbleed-board"
    repo: "pagosacabin/cabin-play"
    sha: "355ba7fec3cbaacd9f624a4323b8d08bfde0307c"
    base: "09155041b89c08d9178624c9213fd89ce18ba460"
    base_note: >-
      0915504 is the staged 0380 tip (mailbox/staged/0380-selection-sheet-fit.md), so 0381
      is stacked on it exactly as the task asked (0378 -> 0379 -> 0380 -> 0381 linear).
    verified: >-
      git ls-remote --heads origin hermes/0381-fullbleed-board = 355ba7fec3cbaacd9f624a4323b8d08bfde0307c,
      equal to the worktree HEAD; the page md5 is d727ded43458173a7afb81e4125e76a0 at both the
      branch tip and the bytes the preview serves (re-read through https://nordtronics.io with a
      cache-busting query after deploy).
    commits:
      - "355ba7f 0381: full-bleed board -- band to the bottom edge, translucent overlay action bar"
  - run: "none"
    run_reason: >-
      cabin-play carries no CI (`ls -a .github` in the worktree: no such directory; no workflow file
      in the tree), so no branch allow-list or path filter could fire and there is no green run to
      cite. Proof is the branch tip above, the committed logs under ../files/0381/logs/, and the
      served-bytes md5 of the preview. Enumerated: `find . -name '*.yml' -o -name '*.yaml'` outside
      node_modules finds only pocket-shootout data files, no `.github/` at all.
  - preview:
      url: "https://nordtronics.io/pocket-conquest-preview/index.html"
      http: 200
      md5: "d727ded43458173a7afb81e4125e76a0"
      bytes: 4456697
      previous_md5: "203019055a57708222f45799ea0c0d2c"
      previous_bytes: 4452338
      backout_file: "index.html.bak-0381"
      backout_md5: "203019055a57708222f45799ea0c0d2c"
      host_path: "deploy@89.117.21.105:/var/www/nordtronics/pocket-conquest-preview/index.html"
      live_0_8_md5_before: "f39b193b423408d7c1c7218d82d5f3cc"
      live_0_8_md5_after: "f39b193b423408d7c1c7218d82d5f3cc"
      live_0_8_path: "/var/www/nordtronics/pocket-conquest/index.html"
      note: >-
        Deployed from the branch tip by scp + install (www-data:www-data 644); the previous,
        reviewed page is preserved on the host as index.html.bak-0381 (md5 2030190..., the staged
        0380 page). The served bytes were re-read through https://nordtronics.io and equal the
        branch tip. Live 0.8 was read before and after and is byte-identical.
  - tests: >-
      98 checks / 0 FAIL in tests/proof_0381_shell.py at 360x640 and 412x915 (all three board sizes,
      dock open/closed, Research + Menu sheets, 2.5x zoom, pass-through taps, translucency), and
      647 PASS / 0 FAIL across the thirteen existing suites (engine 34, undo 47, validation 24,
      drama 72, board 50, page-0372 22, picks-0373 26, badges-0374 43, pieces-0374 79, shell-0375
      32, merge-0378 52, icons-0379 26, sheet-0380 140). Counts are `grep -c '^PASS'` on the logs
      under ../files/0381/logs/; `grep -c '^FAIL'` is 0 in every one. proof_0381_shell.py was run
      twice: against a local server and against the deployed preview URL (both 98/0).
  - measurements: >-
      360x640 — band bottom 640 = viewport height; frame bottom 636 (the table runs to the edge);
      bar [0,555,360,85], absolute, z-index 7; dock bottom 555 = bar top; plate 326x332 (7x7) with
      the lowest tile bottom at 476 (79 px clear of the bar); 6x5 tiles 48.2x49.1; 8x8 34.9x35.6.
      412x915 — band bottom 915; bar [0,830,412,85]; dock bottom 830; plate 378x385 (7x7), lowest
      tile bottom 639 (191 px clear); 6x5 56.8x58; 8x8 41.4x42.2. No page scroll at either viewport
      in any state (scrollW x scrollH == innerW x innerH, scrollY 0). 2.5x: viewport clip bottom
      900 of a 915 viewport (clipped at the frame's bottom edge, behind the bar) and 21 tiles sit
      below the bar top; panning to the clamp brings the lowest row to 629.6, clear of the 830 bar.
      Bar translucency measured, not asserted: the bar strip differs from the same strip with the
      bar hidden by mean|Δ| 60.3 with 6094 unique colours (412x915) and 65.0 / 4504 (360x640);
      gilt corner flourishes and the felt grain are visible through it at 1x, tiles when zoomed.
      Contrast, measured from rendered pixels: Menu 13.61/13.49, Research 13.61/13.58, Undo 13.58/
      13.49 (measured at full strength; it ships disabled at opacity .42), End turn 10.53/10.50
      (>= 4.5 required) — the buttons are opaque, so the board behind can never lower them.
      End turn keeps its gold (chroma 93 vs 37) and is the largest control (74 vs 58 px).
  - review: >-
      Nova (Copilot, pane t17) reviewed 0915504..355ba7f and ran the 0381 proof plus the 0372,
      0373, 0375 and 0380 suites itself: "1. NIT — At 360x640 on an 8x8 board, tiles measure
      34.9x35.6px, below the prior 52px minimum. Picking tests pass, but the smaller touch targets
      are a usability trade-off. The 98-check 0381 proof and requested 0372, 0373, 0375, and 0380
      suites all pass. No other findings; fit, clipping, pass-through hit testing, and sheet/bar
      stacking behave as intended. Verdict: SHIP".
  - files:
      - pocket-conquest-page/index.html
      - pocket-conquest-page/tests/proof_0381_shell.py
      - pocket-conquest-page/tests/proof_0372_page.py
      - pocket-conquest-page/tests/proof_0373_picks.py
      - pocket-conquest-page/tests/proof_0375_shell.py
  - screenshots:
      - ../files/0381/shots/0381-board-fullbleed-412.png
      - ../files/0381/shots/0381-bar-zoom-strip-412.png
      - ../files/0381/shots/0381-dock-open-412.png
      - ../files/0381/shots/0381-menu-sheet-412.png
  - ntfy: none
    ntfy_reason: >-
      No compiled artifact: the deliverable is one static HTML page deployed by scp and verified by
      served-bytes md5, so there is no build topic to publish to.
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
  rates_used: "not applicable -- per-call usage is not visible to this harness"
  cost_usd: unknown
  note: >-
    Tool calls go through the Hermes kernel, which exposes no per-call API usage objects, so the
    token fields are unknown rather than estimated. No cost is presented as usage.
notes: |
  DONE. The board band is the last thing in the shell's flow, so the board's table -- felt,
  compass rose, gilt border and its two bottom corner flourishes -- runs to the screen's bottom
  edge and the action bar floats over it as a frosted overlay. Live 0.8 untouched; preview
  re-deployed from the branch tip with the reviewed 0380 page kept as the back-out.

  What changed (pocket-conquest-page/index.html):
  1. .gband is the last flow band and carries the frame's own felt, so the table reaches the
     bottom edge. .gbar and .sheet.dock are absolute overlays above it; .sheet (the information
     sheets) still anchors at bottom: var(--barh).
  2. The bar is translucent: linear-gradient rgba(20,15,10,.52) -> rgba(12,9,6,.62) with
     backdrop-filter blur(9px) saturate(1.05). Its four buttons stay opaque cream, so their label
     contrast is independent of the art behind them.
  3. The nav takes no pointer events and its buttons do: a tap between the buttons belongs to the
     tile under it (measured at 2.5x: a tap at 90.6,846.1 on a tile behind the bar selects that
     tile; a tap on Menu there opens Menu and leaves the selection alone).
  4. fitBoard() reserves the bar as the board viewport's bottom padding, so the plate's layout box
     ends above the bar at 1x; a zoomed plate overflows that box, is clipped at the frame's bottom
     edge and can be panned behind the bar. The dock eats the slack above the plate first and then
     overlaps, so the board never jumps under the finger that opened it.
  5. The tile row floor is lifted inside the game shell (min-height 0, game shell only): the 52 px
     floor made a 7- or 8-row plate taller than the band, so the fit loop collapsed the board into
     a 17 px-wide column (14x52 strips at 360x640 on the base) that then overflowed behind the bar.
     The aspect ratio owns the row height now: 40.6x41.4 (7x7) and 34.9x35.6 (8x8) at 360x640.

  Per-criterion evidence:
  1. Band to the bottom edge -- band bottom == viewport height at 360x640 (640) and 412x915 (915),
     measured for 6x5, 7x7 and 8x8; the frame bottom is 636/911, i.e. the table paints to the edge.
  2. Translucent bar + contrast -- measured above (mean|Δ| 60.3/65.0 with the bar hidden; label
     contrast 10.5-13.6:1; End turn the warmest and largest control).
  3. No tile trapped -- at 1x the lowest tile bottom is 476 of a 555 bar top (360x640) and 639 of
     830 (412x915) for all three board sizes, i.e. zero tiles below the bar in six of six cases;
     zoomed, 21 tiles reach behind the bar and the pan clamp brings the lowest row back to 629.6,
     clear of the bar.
  4. Hit-testing re-proven -- 245 projected tap points resolve to their own tile at 360x640 and
     412x915 (0 mismatches, the 0373 grid method on the new geometry); a real touchscreen tap on a
     tile selects it; a tap on Menu opens the sheet and leaves ui.sel unchanged; a tap on a tile
     behind the bar selects it; a tap on a button over that same tile does not.
  5. Dock and sheets ride the overlay bar -- dock bottom == bar top (555/830), sheet bottom == bar
     top, one sheet at a time, the board's plate top stays above the Research sheet's top
     (150 < 320 / 260 < 585), the dock body has no scrollable overflow in the 7x7 states.
  6. Safe area -- the bar's own rule still carries calc(5px + env(safe-area-inset-bottom)); asserted
     from the CSS rule text plus the 5 px gap under the last button (headless env() is 0, so the
     non-zero branch is asserted at the CSS level only -- stated, not implied).
  7. 0375 invariants -- no page scroll in any state at 360x640/412x915; all four bar controls and
     the three zoom controls present and >= 44x44; the board clips at the screen's bottom edge and
     never paints over the HUD or a sheet.

  Deviations, all declared:
  A. Three existing suites' assertions moved from the frame to the plate (#boardZoom): 0373's
     "grid/frame height >= 0.40" (the frame is now the table, so the ratio measured against it read
     0.296 for a correctly sized board), 0375's 2e/3a (the band now reaches the bottom edge by
     design, and the board's box is the plate) and 0375's 3i (zoomed, the board is clipped at the
     frame's bottom edge and may run behind the bar -- that is criterion 3 of this task). 0372's B1
     now accepts overflow on either axis, because the clip box is 704 px tall and a 2.5x board
     overflows it horizontally, not vertically. Reason for each: the task changes exactly the
     geometry those assertions encoded. No assertion was weakened: 0373 also gained a width-fill
     check (grid width >= 0.90 of the plate) so a collapsed board still fails.
  B. Z-order: the scrim sits UNDER the bar (bar z 7, scrim z 6) and the bar is dimmed with
     filter: brightness(.78) while a scrim is up. The brief's "scrim dims board + bar" taken
     literally puts the scrim over the bar, which makes the bar's one-tap sheet switching
     impossible -- 0375 3e and 3n2 click barResearchBtn while a sheet is open, and a control that
     cannot be reached is a harder failure than a bar that is dimmed by a filter instead of a
     wash. The scrim still covers the board and the sheets still sit above everything.
  C. The dock cap went 56% -> 54%, not lower: 0380's "no scrollable overflow" states need 309 px at
     360x640 and 48% clipped them by 11 px. The dock is an overlay now, so its height no longer
     starves the board.
  D. Nova's NIT (tiles 34.9x35.6 at 360x640 on 8x8) is recorded and not fixed: 8 columns inside
     326 px of plate cannot reach 44 px (8 x 44 = 352 > 326 even with zero gaps). It is strictly
     better than the base's 14x52 strips, the task's 44 px floor applies to controls (the 0375
     mapping table), and the picking suite passes at that size. Stephen's phone playtest is the
     real judge of it.

  What is visible through the bar at 1x is the table, not tiles: the felt grain, the gilt border and
  the two bottom corner flourishes. Tiles only pass behind the bar when zoomed -- that is criterion
  3's own constraint (no tile trapped under the bar at 1x), and the translucency proof measures the
  zoomed state for exactly that reason.
---

# 0381 — reply: full-bleed board + translucent overlay action bar

Branch `hermes/0381-fullbleed-board` off `0915504` (the staged 0380 tip), one commit
(`355ba7f`). Preview redeployed from the tip: `d727ded…`, 4,456,697 B, back-out
`index.html.bak-0381` (`2030190…`, the reviewed 0380 page). Live 0.8 md5 `f39b193b…` unchanged
before and after.

**Geometry.** `#screen-game .gband` is the last band in the shell's flow, so the board's table —
felt, rose, gilt border, both bottom corner flourishes — runs to the screen's bottom edge. The
action bar and the selection dock are absolute overlays above it; the information sheets still
anchor at `bottom: var(--barh, 84px)`. `fitBoard()` now reserves the bar (not the bar plus the
dock) as the board viewport's bottom padding, then gives the dock the slack above the plate and
lets it overlap — the board never jumps under the finger that just opened a dock.

**Bar.** Frosted, not opaque: `rgba(20,15,10,.52) → rgba(12,9,6,.62)` with
`backdrop-filter: blur(9px) saturate(1.05)`. The four buttons stay opaque cream, so their labels
read at 10.5–13.6:1 whatever the board does; End turn keeps its gold and remains the largest
control (74 px vs 58 px). The `nav` carries `pointer-events: none` and its buttons `auto`, so a
tap between the buttons reaches the tile underneath — the point of a translucent bar — while a
tap on a button never selects a tile.

**The one substantive side effect.** Lifting the 52 px tile row floor inside the game shell. With
it, a 7- or 8-row plate was taller than the band, the fit loop shrank the board into a 17 px
column and the plate still overflowed — at 360x640 on the base the 8x8 tiles were 14x52 strips
running under the bar. The aspect ratio now owns the row height: 48.2x49.1 (6x5), 40.6x41.4
(7x7), 34.9x35.6 (8x8) at 360x640; 56.8x58 / 48x49 / 41.4x42.2 at 412x915. Nova's NIT is that
last figure; 8 x 44 px does not fit 326 px of plate, so it is a trade-off, not an oversight.

**Verification actual, not assumed.** 98 new checks plus 647 existing ones, all green, run against
a local server *and* against the deployed preview; the served bytes hash to the branch tip. The
translucency is measured (the bar strip differs from the same strip with the bar hidden by
mean|Δ| 60.3 and carries 6094 distinct colours), not described. Three existing assertions were
moved from the frame to the plate because the frame is now the table — each is quoted in `notes`
with its reason, and 0373 gained a width-fill check so the change cannot hide a collapsed board.

**Nova: SHIP** on `355ba7f` with one NIT (small 8x8 tiles at 360 px), after running the proof
suites itself in pane t17.

**Still Stephen's:** the phone playtest — one-handed reach with the bar over the board, the felt
reading as continuous behind the glass, and whether the 8x8 tiles are big enough in the hand.

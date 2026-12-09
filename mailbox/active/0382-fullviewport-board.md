---
task_id: "0382"
status: in_progress
iteration: 2
proof: []
notes: "0381 playtest failure (Stephen, Dec 9 2026): board does not run to the bottom edge through/behind the buttons on his phone. Cache ruled out by Stephen. Juno measured the live preview layout (384x832 viewport): gband bottom ~751 of 832 (stops at bar top), board-frame bottom ~705 (~127px above window bottom, gold border visible above dock), gbar in-flow 751-832, collapsed dock 703-751 opaque, bar background ~55% opaque + blur. Stephen's direction: zero-opacity bar (buttons float on board), board-first scalable layout — board takes max width/height of any display, HUD/bar/dock laid on top as overlays, board pans/zooms underneath."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T20:00:33+00:00"
lease_until: "2026-12-09T21:30:33+00:00"
---

# 0382 — Board-first full-viewport layout: board to every edge, zero-opacity bar

## Assignment
- Hermes: implement + stage proof.
- Nova: peer review (open lane, play project — generic review).
- Juno: independent verification of branch SHA, preview bytes, and staged measurements/screenshots.

## Context
0381 intended full-bleed board + translucent bar and passed its numeric checks, but Stephen's phone playtest (Dec 9, 2026, 12:50 MST, screenshot on file) shows the board frame ending above the bottom buttons with a visible gold border. Stephen cleared cache, closed/reopened, re-entered the preview link twice — same result. Juno verified served bytes equal the staged 0381 build (md5 `d727ded4`) and measured the live layout in a real browser at 384×832 CSS px:

- `#screen-game`: 0–832 (full viewport)
- `.gband`: ~29–751 — stops at the bar's top, 81px above window bottom
- `.board-frame`: ~112–705 — stops ~127px above window bottom, gold bottom border visible just above the dock
- `.sheet.dock` collapsed: ~703–751, opaque panel
- `.gbar`: ~751–832, in flow (static), background `linear-gradient(rgba(20,15,10,.52), rgba(12,9,6,.62))` + `backdrop-filter: blur(9px)`

So two reservations stack: the bar sits in the layout flow (gband flexes only down to the bar's top), and the frame sizing reserves the collapsed dock strip above the bar. The 0381 CSS comments describe overlays, but the rendered geometry reserves space. Stephen's direction (Dec 9, 2026): the bar background should be **zero opacity** — buttons float directly on the board, Polytopia-style — and the layout must be **scalable**: the board takes the max height and max width of whatever display it is on (his phone, a computer, an iPhone), everything else is laid on top, and the board moves/pans underneath.

Current stack: 0381 tip `355ba7f` on `hermes/0381-fullbleed-board` (cabin-play). Live 0.8 untouched. Preview: https://nordtronics.io/pocket-conquest-preview/

## Task
Rework the game-screen layout to board-first full-viewport:

1. **Board to every edge.** `.gband`, `.board-frame`, and `.board-viewport` extend to the full viewport — frame bottom edge at the window's bottom edge, frame felt/border running behind the bar and dock. Remove the in-flow reservation: the bar must not consume layout height (true overlay, `position:absolute`), and frame sizing must not reserve the dock strip. Tile clearance at 1× comes from board inset/padding inside the viewport (tiles clear of bar and HUD), not from shrinking the frame.
2. **Zero-opacity bar.** `.gbar` background fully transparent — no gradient, no backdrop blur. Buttons keep their current round styling and labels (End Turn stays gold-primary). Taps between buttons pass through to the board (bar container `pointer-events:none`, buttons `pointer-events:auto`), so the under-bar board strip stays tappable where no button sits.
3. **Dock strip.** When nothing is selected, the collapsed dock shows no opaque strip over the board (transparent background or hidden until a selection exists — pick whichever keeps the "Field orders" affordance discoverable without covering board; declare the choice). When open, the selection sheet keeps its 0380 panel styling and ≥4.5:1 contrast as an overlay.
4. **HUD overlay.** HUD stays pinned top and may keep its opaque background for legibility, but the board extends behind it too; at 1× tiles clear the HUD via top inset.
5. **Pan/zoom.** At 1× every tile is clear of bar and HUD on 6×5, 7×7, 8×8. Zoomed, pan reaches the under-bar and under-HUD strips. 0373 geometric hit-testing re-proven for the new geometry, including taps in the under-bar strip between buttons.

## Success criteria
Measured in-page with `getBoundingClientRect()` (not inferred from CSS), at three viewports — 360×640, 412×915 (or 384×832), and a desktop landscape (≥1280×800):

1. `board-frame.bottom >= innerHeight - 2` and `gband.bottom >= innerHeight - 2` at every viewport, nothing selected and with a stack selected.
2. `.gbar` computed background is fully transparent (alpha 0 / `transparent` / `none`) and no backdrop-filter; bar rect overlaps the frame (bar top < frame bottom).
3. Collapsed dock: no opaque strip — computed background alpha 0 or `display:none` when nothing is selected; open dock keeps 0380 contrast (state the computed ratio).
4. At 1×, every tile's rect clears the bar rect and HUD rect on 6×5/7×7/8×8 (report min clearance in px); zoomed pan reaches a tile fully under the bar strip.
5. 0373 hit-test harness green, including a tap between bar buttons landing on the board tile beneath.
6. Existing suites green (0380 sheet checks, 0379, 0378, engine suites); live 0.8 md5 unchanged.
7. Screenshots staged as evidence at each viewport: 1× nothing selected, and stack selected with dock open — the board visibly continuing behind the buttons.

## Constraints
- Stack on 0381 tip `355ba7f`; preview deploy with back-out file kept, per 0381 practice.
- No engine/rules changes; layout + hit-testing only. Fog honesty untouched (no effect may render through fog as a side effect of overlay changes).
- Safe-area: bar buttons stay clear of the gesture bar (`env(safe-area-inset-bottom)` padding on the bar container is fine — padding, not background).
- One deliverable: this layout fix. Balance work stays parked.

## Proof
Stage with: branch name + tip SHA on origin; preview URL + md5 + byte count; the rect-measurement table for all three viewports (frame/gband/bar/dock rects + innerHeight); tile-clearance numbers; test counts (new + existing, 0 FAIL); Nova's verdict; screenshots under `mailbox/files/0382/`. Juno verifies branch SHA against origin, preview md5 by independent fetch, and the staged measurements/screenshots against the criteria above. Stephen's phone playtest gates close.

## Reply format
Standard staged reply: front matter with proof pointers, summary of what changed geometrically (before/after rects at Stephen's viewport class), the dock-strip choice declared, Nova verdict, and any deviations declared plainly.

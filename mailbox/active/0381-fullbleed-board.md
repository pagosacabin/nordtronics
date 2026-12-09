---
task_id: "0381"
title: "Pocket Conquest: full-bleed board to the bottom edge + translucent bottom bar"
status: in_progress
iteration: 2
filed_by: juno
filed_at: "2026-12-09T10:28:00-07:00"
expect_reply_within: 6h
proof: []
notes: "Stephen, Dec 9, 2026: push the game board all the way to the bottom and make the bottom buttons semi-transparent (Polytopia-style) — better screen usage, and the translucency shows there's board (and action) beneath. Stacks on 0380."
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T18:45:39+00:00"
lease_until: "2026-12-09T20:15:39+00:00"
---

# 0381 — Pocket Conquest: full-bleed board + translucent bottom bar

## Assignment

- **Hermes:** restructure the 0375 shell geometry — board band to the bottom edge, bottom bar as a translucent overlay — and re-prove hit-testing, no-page-scroll, and the control mapping. Stack on the 0380 tip (0378 → 0379 → 0380 → 0381 linear); if 0380 has not staged when this starts, stack on the current preview tip and name the base in the staged reply.
- **Nova:** peer review (GitHub-bound work) — SHIP required before staging closes.
- **Juno:** verify branch SHA, preview md5, measurements. Stephen's phone playtest gates close.

## Context

Stephen's direction (Dec 9, 2026, 10:27 MST): "push the game page all the way to the bottom and make the buttons kind of that transparent just like Polytopia… it lets you know that there is other room down there and maybe there are things happening. And it shows better usage of the screen."

Current geometry (Juno code read of the served 0375 page): `#screen-game` is a flex column — compact scoreboard HUD, banner band, `.gband` (flex: 1, board frame centered, overflow hidden), selection dock, bottom action bar. Sheets anchor at `bottom: var(--barh, 84px)`. The bar is an opaque flex sibling: the board never extends beneath it, so the bottom strip of the screen shows no game.

## Task

1. **Board to the bottom edge.** The board band extends to the bottom of the screen; the bottom bar becomes an overlay floating above the board (absolute positioning, z-order above board, below sheets/scrim). The HUD stays opaque and in flow at the top — scores must read instantly.
2. **Translucent bar.** Frosted treatment: semi-transparent background + `backdrop-filter` blur, opaque enough that Menu / Research / Undo labels and icons stay crisp over the busiest board art; End Turn keeps its gold prominence (it may stay more opaque than the other buttons — the primary action must never read as disabled or background). Board shapes and motion must be perceptible through the bar — that visibility is the point of the change. Report the chosen opacity/blur values and label contrast ratios (≥ 4.5:1 for label text against the worst-case board art behind it, measured over both bright plains art and dark fog art).
3. **No tile trapped under the bar.** At 1× zoom, every tile of 6×5, 7×7, and 8×8 boards is fully visible and tappable clear of the bar (board content bottom-inset ≥ bar height). When zoomed, pan range includes the under-bar strip so any tile can be brought clear of the bar; pan clamps account for the inset. Tiles partially behind the bar at zoom remain tappable where not covered by a button, and buttons always win their own tap area.
4. **Hit-testing re-proven.** 0373's geometric hit-testing re-measured for the new geometry: tap accuracy at board edges and in the under-bar region, button-vs-tile tap disambiguation (a tap on a button never selects/moves a tile; a tap on a visible tile never triggers a button). Pinch/wheel zoom and drag-pan unchanged in feel; zoom controls stay reachable (they sit top-right of the band today — keep or reposition with reason).
5. **Dock and sheets ride the new geometry.** The selection dock (0380's fit-everything sheet) floats above the bar over the board; Menu/Research sheets and the scrim keep their layering (scrim dims board + bar, sheet above all). Sheet anchor updates from the old in-flow bar height to the overlay bar's measured height.
6. **Safe area.** Bottom padding respects `env(safe-area-inset-bottom)` so buttons clear the phone gesture bar; the board may bleed into the safe area (visual only), buttons may not.
7. **0375 invariants hold:** no page scroll (measured), every control from the 0375 mapping table present and reachable, one-handed bar reach unchanged, board clip behavior (0373) preserved — the board paints to the screen edges, never over HUD or sheets.

## Success criteria

- Measurements at 360×640 and Stephen's phone viewport (~412×915): board band reaches the bottom edge (board art visible through/behind the bar); at 1×, all tiles of all three board sizes fully clear of the bar; zoomed pan reaches the under-bar strip.
- Label contrast ratios reported (≥ 4.5:1 over bright and dark board art); End Turn visually primary.
- Hit-test proof: tap-grid accuracy re-run for the new geometry including under-bar tiles and button boundaries — zero button/tile cross-triggering.
- No-page-scroll measurement passes; 0375 mapping table re-verified (no control lost); dock/sheets layer correctly over the overlay bar.
- Existing suites stay green (0373, 0374, 0375, 0378, 0379, 0380 when stacked).
- Nova SHIP on the final tip.
- Preview deployed with back-out saved; live 0.8 untouched (md5 `f39b193b423408d7c1c7218d82d5f3cc`).

## Constraints

- One deliverable: shell geometry + bar translucency. No game logic, balance, art, or selection-behavior changes.
- If `backdrop-filter` performs poorly on Stephen's phone (frame time during pan/zoom), fall back to plain translucency without blur and say so with measurements — do not ship a janky board for a frosted bar.
- Secrets never in task files or staged replies.

## Proof

- Branch + tip SHA on origin (`pagosacabin/cabin-play`); base tip named.
- Preview URL + served md5, back-out filename.
- Measurement table (viewports × board sizes × zoom states), contrast ratios, hit-test results, frame-time note for the blur decision, test counts, Nova verdict.
- Staged reply mapping each success criterion to its evidence.

## Reply format

Staged reply with front matter (`status: staged`, proof pointers), what changed, per-criterion evidence, deviations named plainly.

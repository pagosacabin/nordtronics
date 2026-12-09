---
task_id: "0386"
status: in_progress
iteration: 3
proof: []
notes: "Stephen playtest bug Dec 9 2026 (14:56 MST, screenshot, 7x7 turn 10): board panned/zoomed with the diamond occupying the top ~55% of the screen and empty table below; Stephen cannot pan the board down ('I can't move down the screen'). Suspect: 0383's AUTOPAN.dy additive offset interacting with the 0369 gesture clamp — pan range in the downward direction collapses at this zoom/offset state. Stephen trying zoom-out as a workaround. Game state at bug: Nordhold 31 tiles/+74/117g/31 armies vs Ember 6/+15/23g/13."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T23:15:37+00:00"
lease_until: "2026-12-10T00:45:37+00:00"
---

# 0386 — Bug: board cannot pan down (pan clamp collapses)

## Assignment
- Hermes: reproduce, fix, stage proof.
- Nova: peer review (open lane, play project — generic review).
- Juno: independent verification of branch SHA, preview bytes, staged measurements/screenshots.

## Context
Stephen's Dec 9, 2026 playtest (14:56 MST screenshot): 7×7 game, turn 10, board zoomed (2.5× class) with the diamond's bottom vertex near mid-screen and empty table below it. Dragging to pan the board **down** does nothing — the view is stuck with the board in the top half.

0383 (staged, Stephen-approved) added `AUTOPAN.dy`, an additive screen-space offset inside the existing zoom transform, specifically designed so the 0369 gesture clamp keeps its semantics. Nova's 0383 review already caught one clamp-adjacent defect (auto-pan overriding a manual zoom's framing; fixed in `72d16d9`). This bug smells like the same family: with a nonzero dy and/or a manual-zoom state, the clamp's allowed pan range in one direction (down) collapses to zero or the wrong sign, trapping the board.

0382's requirement stands: pan must reach every board edge/corner under the HUD and bar strips at every zoom. A trapped pan breaks playability outright.

Current stack: base on the latest preview tip at claim time (0384/0385 if staged, else 0383 tip `72d16d9`) — declare the base. If 0385 (bot policy) is in flight on a disjoint branch, this fix stacks on the UI line and declares the merge order. Live 0.8 untouched.

## Task
1. **Reproduce first.** Recreate the stuck state in the harness: zoom ~2.5×, board offset so its bottom vertex sits mid-viewport (with and without a prior auto-pan dy from a selection), then attempt pan down/up/left/right by synthetic drags. Report which states trap which directions — the reproduction table is part of the proof. **Workaround evidence (Stephen, Dec 9, 2026, 14:59 MST): leaving to the menu, refreshing the page, and continuing the game escapes the trap** — the stuck state lives in the live transform/session state, not the saved game, and the resume path restores a sane pan. The reproduction must therefore drive the trap through in-session gestures (zoom/pan/selection sequence), and the fix must make the trap unreachable in-session, not merely recoverable by reload.
2. **Fix the clamp** so pan range is computed from the board's true transformed bounds (including dy) at every zoom: the board can always be panned until any board corner reaches the viewport center band, and no direction's range collapses while board content exists off-screen in that direction. Preserve 0369 gesture semantics (no fighting the finger, no snap-back on close) and 0383's manual-zoom-framing rule.
3. **Regression-proof the family:** pan reachability checks at 1×, 1.5×, 2.5×, max zoom × {no selection, selection open (dy active), after manual zoom} × {6×5, 7×7, 8×8}: from a centered start, pan to each of the four extremes and assert the corresponding board edge/corner rect enters the visible band; assert pan range > 0 in every direction where board content is off-screen.

## Success criteria
Measured in-page on the served preview at 360×640, 384×832, 1280×800:

1. Reproduction table staged: pre-fix trap states/directions identified (or a declared non-reproduction with the closest state found and its measurements).
2. Post-fix: every pan-reachability check green (counts stated); board corner rects at pan extremes stated per viewport/zoom.
3. Stephen's exact scenario class covered: 7×7, ~2.5×, board bottom vertex mid-viewport → pan down moves the board down until the bottom vertex reaches the lower band (rect stated), screenshot staged.
4. 0383 auto-pan checks, 0382 full-viewport checks, 0373 hit-testing, and the full regression sweep green; live 0.8 md5 unchanged.

## Constraints
- No engine/rules changes. No change to auto-pan's instant/clamped character beyond what the fix requires — declare any semantic change.
- The fix must not reintroduce page scroll or bar/HUD overlap defects (0382/0375 checks green).

## Proof
Stage with: branch name + tip SHA on origin; preview URL + md5 + byte count; reproduction table; pan-extreme rect measurements; test counts (new + existing, 0 FAIL); Nova's verdict; screenshots under `mailbox/files/0386/` (stuck-state recreation pre-fix if captured, post-fix pan-down extreme at phone viewport mandatory). Juno verifies branch SHA against origin, preview md5 by independent fetch, and staged measurements. Stephen's phone playtest gates close.

## Reply format
Standard staged reply: front matter with proof pointers, root cause in plain words, reproduction table, fix description, Nova verdict, deviations declared plainly.

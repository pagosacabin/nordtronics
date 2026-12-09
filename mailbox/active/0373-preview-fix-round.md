---
task_id: "0373"
status: in_progress
iteration: 2
proof: []
notes: "Filed Dec 8, 2026 on Stephen's word ('Lets fix everything') after Juno triaged an external (Gemini) review of the preview against the shipped 0372 build. Base: stack tip hermes/0372-playtest-fix-round-2 @ 6caf11ad. Preview serves md5 df6523e3; live 0.8 untouched."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T05:30:34+00:00"
lease_until: "2026-12-09T07:00:34+00:00"
---

# 0373 — Preview fix round: tap accuracy, contrast, label, polish

## Assignment

- Hermes: build all parts on a new branch off `hermes/0372-playtest-fix-round-2` @ `6caf11ad`; deploy to preview only; stage proof.
- Nova: peer review (GitHub-bound work) before staging — SHIP required.
- Juno: independent verification of branch SHA, preview md5, and test counts; Stephen's phone playtest gates the close.
- Stephen: playtest verdict (tap accuracy at zoom first).

## Context

An external reviewer (Gemini) playtested the preview and reported touch and
readability issues. Juno verified the preview serves the 0372 build (md5
`df6523e37ee3b515714aeda9cf43c2ed`, 3,373,815 B) — the reviewer misread the
footer's product label "POCKET CONQUEST 0.8" as the build version. Stephen's
call Dec 8, 2026: fix everything. Juno's triage is in
`~/workspace/goals/pocket-conquest/files/playtest-notes.md` (Dec 8 section);
the load-bearing facts:

- Tap dispatch today: `zoomTapAt()` uses `document.elementFromPoint` +
  `closest("#board [data-tile]")` under a real 3D board transform
  (rotateX 55° / rotateZ 45°). Reviewer: at 1.5×, tapping E7 Frosthold's
  center selected adjacent D7. Projected-quad overlap resolving by paint
  order is the suspected mechanism.
- Verified present in the 0372 build by grep: "Endpoints only" copy,
  "before this restructure" copy, footer product label 0.8 on the preview.
- 0372 already shipped: incremental rendering (fog same-frame), ready
  markers on top, board clipped to frame. This round does not redo those;
  Part F re-verifies the fog claim.

## Task

**Part A — Geometric tap hit-testing.** Replace elementFromPoint-based tile
picking for board taps with geometric picking: unproject the tap point
through the inverse of the board's current transform (zoom translate/scale
composed with the diamond rotateX/rotateZ and perspective) into board
coordinates, and compute the tile from those coordinates. elementFromPoint
may remain as a fallback for non-board UI. The picked tile must be the one
whose projected diamond contains the tap point, at every zoom stop
(1×, 1.5×, 2×, 2.5×), in both diamond and flat presentations, panned or not.

**Part B — Board vertical padding at 1×.** Reduce the empty dark bands above
and below the isometric grid inside the compass frame at 1× zoom so the
board uses the frame's height. No clipping of tiles, markers, or effects at
any zoom; 0372's clip-to-frame behavior preserved.

**Part C — Move-highlight contrast.** Valid-move borders/highlights must
read clearly against the painted terrain art at a glance, at 1× and zoomed,
in both presentations. Fog-gated exactly as today (no new information
leaks through fog).

**Part D — HUD text contrast.** The "+N/turn" income text (and any sibling
HUD figures on the player cards) must meet WCAG AA contrast (≥4.5:1) against
its card background. Same bar for helper text under toggles in #/settings
and #/play (light-gray on parchment today).

**Part E — Preview version label.** The preview build's footer/labels must
identify it as a preview build (e.g. "0.9 preview" plus the build/task
number), so playtesters and reviewers stop reading it as the shipped 0.8.
The live 0.8 build's label is untouched. Implementation choice is Hermes's
(build-time constant, query flag, or separate label string) — the deployed
preview file must show the preview label and the live file must not change.

**Part F — Cosmetic batch.**
1. Outer background seam on tall/scrollable views (#/intro, #/play,
   #/settings): the horizontal color shift where the textured background
   ends must not appear at any scroll position or viewport height.
2. Stray vertical divider on #/play between the Board size and Computer
   cards: remove or make it intentional.
3. Leftover dev copy: replace "Endpoints only — the game itself needs no
   configuration" and "unchanged from before this restructure" with
   player-facing copy in the game's voice; style the #/settings
   "Play -> vs Juno" link consistently with the rest of the UI.
4. Verify 0372's fog claim: no overlapping "?" tiles or late fog paint on
   initial load or after any tap (fog paints in the same frame as the
   board). If a residual overlap exists, fix it here and say so.
5. Resume affordance: confirm the games shelf / Continue path is visible
   and labeled clearly on the home screen (#/intro) when a parked game
   exists; if the label is the issue, fix the label only — no shelf
   behavior changes.

## Success criteria

1. Host test (new or extended): for a grid of tap points covering every
   tile center plus near-corner points of each projected diamond, at zoom
   1×/1.5×/2×/2.5×, panned and unpanned, diamond and flat — picked tile
   equals the tile whose diamond contains the point, 100%. Include the
   reviewer's case explicitly: E7 center at 1.5× picks E7. Test output in
   the staged reply.
2. Measured frame usage: board grid height as a fraction of frame height
   at 1×, before/after numbers stated; no tile/marker/effect clipped at
   2.5× (screenshot or host geometry check).
3. Contrast: measured ratios for income text and helper text, before/after,
   both ≥4.5:1 after.
4. Preview file shows the preview label; live 0.8 file md5 unchanged
   (`f39b193b...` — state the full md5 before/after).
5. Cosmetic batch: each item addressed or explicitly declared not
   reproduced with evidence (screenshot/DOM state), none silently dropped.
6. Full test suites green (engine, undo, validation, drama, board, plus
   the new picking test); counts stated. Nova SHIP on the final iteration.
7. Preview deployed from the new branch tip; preview md5 and byte size
   stated; live 0.8 untouched.

## Constraints

- Presentation only: no rules, balance, AI, or economy changes. Fog honesty
  unchanged — every effect and highlight stays fog-gated; audit Part C
  against the 0369/0372 fog rules.
- Paper-playability binds rules/state only (Stephen, Dec 8): screen
  presentation may change freely provided no game information hides in
  visuals or timing.
- Single-file build stays (embedded art); no module split.
- Base is the 0372 branch tip; do not rebase onto anything older. Live 0.8
  is never deployed to in this task.
- Cost: routine build/test work — fast tier; deep tier only if the
  unprojection math needs it. State which was used.

## Proof

- Branch name + tip SHA (must match origin).
- Preview URL md5 + byte size; live 0.8 md5 before/after.
- Test suite counts, including the new picking test with its point grid.
- Contrast measurements (before/after) and frame-usage measurements.
- Nova review transcript pointer.
- Screenshots: board at 1× (padding), board at 2.5× (no clipping), #/play
  and #/settings after the cosmetic pass, home screen label.

## Reply format

Staged reply with front matter (status, iteration, proof pointers, notes).
Body: per-part results A–F with the measurements above, anything declared
not-reproduced with its evidence, and the exact playtest ask for Stephen
(tap accuracy at 1.5×/2.5× first, then padding, contrast, label).

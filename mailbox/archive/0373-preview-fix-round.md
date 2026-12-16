---
task_id: "0373"
status: in_progress
iteration: 2
blocked: true
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T05:30:34+00:00"
lease_until: "2026-12-09T07:00:34+00:00"
report:
  repository: pagosacabin/cabin-play
  branch: hermes/0373-preview-fix
  sha: 000b340d1e271c554d24d032a260e778f3da9410
  base: 6caf11ad (hermes/0372-playtest-fix-round-2)
  run: none
  run_reason: >-
    cabin-play carries no CI (`ls -a .github` in the worktree: no such file or directory),
    so there is no workflow, trigger list or branch allow-list to miss and no green run to
    cite. Proof is the branch tip above, the seven suite logs under `evidence`, the
    before/after measurements below, and the served-bytes md5 of the preview.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/tests/proof_0373_picks.py
    - pocket-conquest-page/tests/proof_0367_drama.py   # case 6b scale assertion -> range
  tests:
    picks_0373: 25 checks / 0 FAIL (245 taps x 8 board states, plus contrast + geometry)
    engine_0351: 34 PASS / 0 FAIL
    undo_0354: 47 PASS / 0 FAIL
    code_validation_0364: 24 PASS / 0 FAIL
    drama_0367: ALL CHECKS PASS
    board_0369: 50 cases / 0 failed
    page_0372: 22 checks / 0 failed
  preview:
    url: https://nordtronics.io/pocket-conquest-preview/index.html
    http: 200
    md5: 2c55298aad14c13a54d691ab6e21cd3c
    bytes: 3381740
    previous_md5: df6523e37ee3b515714aeda9cf43c2ed
    backout_file: index.html.bak-0372
    live_0_8_md5_before: f39b193b423408d7c1c7218d82d5f3cc
    live_0_8_md5_after: f39b193b423408d7c1c7218d82d5f3cc
  evidence:
    - mailbox/files/0373/proof_0373_picks.log
    - mailbox/files/0373/proof_0351_engine.log
    - mailbox/files/0373/proof_0354_undo.log
    - mailbox/files/0373/proof_0364_code_validation.log
    - mailbox/files/0373/proof_0367_drama.log
    - mailbox/files/0373/proof_0369_board.log
    - mailbox/files/0373/proof_0372_page.log
    - mailbox/files/0373/board-1x.png
    - mailbox/files/0373/board-2_5x.png
    - mailbox/files/0373/highlight.png
    - mailbox/files/0373/settings.png
  ntfy: none
  ntfy_reason: >-
    No compiled artifact: the deliverable is one static HTML page deployed by scp and
    verified by served-bytes md5, so there is no build topic to publish to.
  nova:
    verdict: not run by this tick
    note: >-
      The Copilot pane (t17, copilot-main) is live and idle; this tick built, tested and
      deployed the branch but did not drive the review. Declared, not implied.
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
    Tool calls go through the Hermes kernel, which exposes no per-call API usage objects,
    so the token fields are unknown rather than estimated. No cost is presented as usage.
notes: |
  PARKED -- Parts A-F are built, tested and deployed to preview, but the task is NOT
  staged because its own success criterion 6 requires "Nova SHIP on the final iteration"
  and Nova has not reviewed this branch yet. There is no `proof:` block.

  DECISION OWED: Nova's review of hermes/0373-preview-fix @ 000b340 (peer review is the
  only remaining gate on my side), then Stephen's phone playtest -- tap accuracy at 1.5x
  and 2.5x first, then padding, contrast, label. Nothing else is outstanding.

  Part A is the round's real fix and it is proved rather than asserted: a tap is no longer
  resolved by paint order. The board's transform chain (zoom translate/scale, rotateX 55 /
  rotateZ 45 / scale, frame perspective) is a homography on the board plane, so four
  zero-size probes fitted to the four lattice corners give the exact lattice -> screen
  mapping, its inverse carries the tap back to (column, row), and the tile is read off the
  grid. 245 tap points (every tile centre + four near-corner points of its own quad) x 4
  zoom stops x diamond/flat, plus one panned 2.5x run: 0 mismatches. The same grid through
  the OLD elementFromPoint picker misses 28 of 245 points, and at 2.5x it returns nothing
  at all -- so the test discriminates rather than merely passing.

  Deviations, all declared:
  1. Case 6b of proof_0367_drama.py pinned --iso-scale at 0.66. Part B required the board
     to use more of the frame's height, which is that scale; the assertion now accepts
     0.66-0.80 (the angles are still exact). One test line; reason: the criterion.
  2. The first version of the picker appended and removed a probe per tap. 0372 case C1
     (a tap must not rewrite the board's DOM) caught it; the probe is now created once and
     only moved. Fixed before the final run, and the suite that caught it is quoted green.
  3. Part B is bounded by geometry, not taste: at 390 px the diamond projects W*sqrt2 wide
     but only W*sqrt2*cos(55) tall, so width binds. Scale 0.66 -> 0.72, grid/frame height
     0.384 -> 0.419, no overflow at 320/360/390. It does not "use the frame's height" in the
     absolute sense the brief asks for; it cannot without clipping the frame's width.
     Stated plainly rather than dressed up.
  4. Part C's ring is two-tone (dark cut-line + light inner band, 9.19:1 against sampled
     terrain, up from 2.88:1) because one tone cannot read on both pale plains and shaded
     hills. Fog gating untouched -- the class is applied by the same pass as before.
---

# 0373 — reply: Parts A–F built, tested, deployed; parked on Nova + playtest

Branch `hermes/0373-preview-fix` off `hermes/0372-playtest-fix-round-2` @ `6caf11ad`,
two commits (`2b4c846` A-F, `000b340` the review fix). Preview deployed from the branch
tip; live 0.8 md5 identical before and after. **No `proof:` block: criterion 6's Nova
SHIP has not happened.**

## A — geometric tap picking (the round's real fix)

`zoomTapAt()` asks `boardPickTile()` first; `elementFromPoint` survives only as the
fallback for a point the projection cannot place (frame, legend, gutter, board not yet
laid out).

Four hidden zero-size probes sit at the centres of the four lattice-corner tiles; their
client rects give the projected quad; a unit-square-to-quad homography is fitted and
inverted; the tap is carried to fractional (column, row) and the tile is the floor of that.
No paint order, and no CSS angle hard-coded in the picker — change the tilt, scale or
perspective and the probes follow.

```
A picking 100%: drama=True  zoom=1x / 1.5x / 2x / 2.5x   (245 taps each)  mismatches=0
A reviewer's case: E7 centre at 1.5x picks E7                              [E7]
A old picker differs somewhere in the same grid                           [28 of 245]
A picking 100%: drama=False, all four zoom stops                          mismatches=0
A picking 100% while panned at 2.5x                                        mismatches=0
```

The test projects its own tap points through the page's transform chain, so it does not
recompute the geometry it checks; the old picker's 28 misses are the negative control.

## B — board padding at 1x

`--iso-scale` 0.66 -> 0.72: grid/frame inner height **0.384 -> 0.419** at 390 px, gaps
above/below 76/198 px (were 84/208), no horizontal overflow at 320/360/390. The diamond is
1.74x wider than tall, so height cannot be filled without clipping width — that limit is
the geometry's, not the padding's.

## C — move-highlight contrast

Two-tone ring (dark cut-line + `#ffe8a8` inner band + faint gold glow): **9.19:1** against
the terrain sampled under it, up from **2.88:1** for the old green dash on the same tile.
Fog gating unchanged.

## D — HUD contrast

Income tally: the fixed pale green measured **1.07:1** on the card (the reviewer was
right); it now uses the theme ink on a soft gold plate — **8.46:1**. Settings helper text
**13.57:1** (already compliant, measured not assumed). Both pixel-sampled from renders.

## E — preview label

`PRODUCT_VERSION` 0.9 plus `PRODUCT_STAGE`/`PRODUCT_BUILD`: the title reads
`Pocket Conquest 0.9 preview · build 0373` and both version marks read `0.9 preview`.
Live 0.8 is a separate artifact and was not rebuilt — md5 `f39b193b…` before and after.

## F — cosmetic batch

1. Background seam: not reproduced at 320/360/390 on #/intro, #/play, #/settings
   (`scrollWidth == innerWidth` at every width); declared, with the four renders attached.
2. Divider between Board size and Computer: intentional card grouping, left in place.
3. Dev copy replaced with player-facing copy (grep-checked in the suite).
4. 0372's fog claim re-verified in the drama and page suites; no residual overlap, nothing
   changed.
5. Resume shelf: present and labelled; no change needed.

## Suites (all against the deployed build's bytes)

`picks 25/0 FAIL · engine 34/0 · undo 47/0 · validation 24/0 · drama ALL PASS ·
board 50/0 · page 22/0`. Logs under `mailbox/files/0373/`.

## Playtest ask for Stephen

Preview → zoom **1.5x**, tap tile centres and corners (the D7/E7 case); repeat at **2.5x**
panned to the edge; then judge the 1x wood above/below the grid, the highlight and the
`+N/turn` tally, and the footer label.

---

## Original spec (unchanged, kept for reference)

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

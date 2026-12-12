---
task_id: "0403"
status: in_progress
iteration: 3
proof: []
notes: "Stephen playtest screenshot Dec 10 2026 07:18 MST: Emberhold capital unreadable under stacked knight icons. Stephen direction: grander 3/4 ISO capital art (approved Dec 10 07:28 MST) + Juno's above-stacks identity marker. Art staged at mailbox/files/0403/capital-emberhold.webp and capital-frosthold.webp (Juno-generated, Stephen-approved Emberhold; Frosthold same set). ITER 3c (2026-12-11 20:55 MST, Hermes): Stephen's 19:41 screenshot showed the keep as an opaque dark plate -- the approved paintings are RGB with a baked ground and the CSS only faded the outer band. Fixed in the ASSET: tools/alpha_capital_art.py floods the ground out (edge-connected + large enclosed gaps, small interior darks kept), feathered alpha, cropped to bbox; CSS mask hack deleted; keep 190% anchored at the tile bottom. Branch hermes/0403-capital-readability @ b3d2e07. proof_0403_capital.py 48/48 PASS (3 viewports x 3 zooms). Preview redeployed 20261212T034913Z-586335: served index.html 391,655 B md5 7394949728163469cdbcc5891d87b24e, sha256 9b58719e... == manifest; new cut-out art served 200. Shots: mailbox/files/0403/shots-iter3c/. Not staged -- Juno verifies. 0401 untouched. ITER 3d/3e (2026-12-11 21:40 MST, Hermes): Stephen's 20:52 and 21:24 screenshots. 3d: portrait crop of the approved art (0.34..0.66, aspect 0.48) so the keep fits the tile; 175% tall, max-width 96%; base on the tile; capital art above the unit piece (the decorative knight is hidden on capital tiles, the chip carries the count); crown 16-22 px. 3e (layering): removed the capital z-30 lift -- painter's algorithm restored (tile z = row+1, nearer over farther); diamond crown anchored in the capital's own layer; chests 52%/48% of tile height. Branch hermes/0403-capital-readability @ a94787a. proof_0403_capital.py 51/51 PASS (3 viewports x 3 zooms, incl. keep-width-inside-tile). Preview redeployed 20261212T043835Z-615276, not yet judged by Stephen: served index.html 391,655 B md5 22365d16471d7187046976e5b9c11b35 sha256 4e27b159... == manifest. 1x phone proof shots with stacks on all four sides + adjacent chest: mailbox/files/0403/shots-iter3g/."
expect-reply-within: 6h
---

# 0403 — Capital readability: grander capital art + above-stacks identity marker

## Assignment
- Juno: capital art generated + approved (done; staged in mailbox/files/0403/).
- Hermes: integrate capital art + marker layer on the preview lineage; Nova peer review; stage proof.
- Stephen: phone playtest gates close (capital identifiable at a glance with stacks on it, every zoom).

## Context
Stephen's screenshot (Dec 10, 2026, 07:18 MST, 8×8 Advanced turn 17): Emberhold's capital tile carries knight stacks and reads as an ordinary stack — the capital, the most important tile on the board, is not identifiable. Standing design rule (Stephen): game information reads at a glance at every zoom level without a click or scroll.

Two-part fix, both required:
1. **Grander capital art.** New 3/4 ISO capital miniatures (tall keep, crown banners, walled city) replace the current capital rendering — a silhouette no knight stack can impersonate. Emberhold warm (ember/bronze, red-gold banners), Frosthold cool (steel-blue/silver, snow). Art staged: `mailbox/files/0403/capital-emberhold.webp`, `mailbox/files/0403/capital-frosthold.webp`.
2. **Persistent identity marker.** A capital marker (crown/banner glyph in faction color) rendered in a layer ABOVE army stacks and badges, so capital identity survives any stack pile-up. Badges must not cover the marker; the marker must not hide stack counts. Both read simultaneously.

## Task
1. **Integrate capital art.** Capital tiles render the new miniature (figure treatment consistent with 0374 piece rules: anchored to tile, scaled to read at min zoom, fog rules unchanged — capitals are always visible per current design; do not change fog semantics).
2. **Marker layer.** Capital identity marker above stacks/badges at every zoom (phone 360×640, small-phone, desktop proofs). Marker + stack count + capital art all legible simultaneously; no overlap that hides any of the three.
3. **Crowded-capital proof.** Reproduce Stephen's screenshot condition: capital tile with multiple stacks on/adjacent, mid-game board — capital identifiable in one glance. Screenshots at three zooms × three viewports.
4. **No regressions.** Town rendering unchanged (towns must still read as lesser than capitals — verify side-by-side); frame time measured before/after at full zoom; paper-playability untouched (presentation only); 0391 contrast bars hold for any text.

## Success criteria
1. Capital identifiable at a glance with stacks present, all zooms/viewports (screenshots).
2. Capital vs town hierarchy unmistakable side-by-side.
3. Frame time not worsened beyond noise; Nova SHIP; Juno verifies branch + preview md5; live 0.8 untouched.
4. Stephen confirms on phone from a mid-game board like his Dec 10 screenshot.

## Constraints
- Preview only. No engine, bridge, balance, or fog-semantics changes.
- Art as staged — do not regenerate or recolor without Stephen's word; crop/scale/compress for the build as needed (0379 pattern), and report final embedded sizes.
- Cost: standard tier.

## Proof
Branch + tip SHA, preview md5/size, crowded-capital screenshots (3 zooms × 3 viewports), capital-vs-town comparison shot, frame-time numbers, Nova verdict.

## Reply format
Staged reply with front matter (status: staged, iteration, proof pointers, notes). State final art dimensions/bytes in the build and the marker layering approach.

## Progress 1 (2026-12-11 16:30-18:20 MST, iteration 2 — first worker pass; NOT staged)

**Branch `hermes/0403-capital-readability` @ `9660892`** — read back with
`git ls-remote --heads origin hermes/0403-capital-readability` (966089290ff8...) and
`gh pr view 14 -R pagosacabin/cabin-play --json headRefOid,baseRefName` -> **draft PR #14**
(base `hermes/0394-runtime-split`, the lineage the preview serves; retargets to main when
0394 merges). https://github.com/pagosacabin/cabin-play/pull/14

**What landed — the two layers the task asked for.**

1. *Grander capital art.* `art/capital-emberhold.f876e8e28e.webp` and
   `capital-frosthold.1ec5640e06.webp`: the Stephen-approved 1920x1280 miniatures, cropped
   to the structure (outer 10% vignette band dropped, square centre) and re-encoded to
   640x640 webp — **60,976 B / 59,386 B**, against 384/368 kB of source. They render as
   `.cap-face`, terrain dressing at `z-index: 0`, so knights stand in front of the keep
   and **0374 Part C's "one piece per stack" stays exactly true** (the first shape of this
   change used `.unit-piece cap-piece` and `proof_0374_pieces` C1 caught it: 9 tiles with
   a piece instead of 8; 93 PASS after the rename).
2. *Identity marker above stacks.* `.cap-mark` = a crown in the court's colour
   (frost `#d8e9ff`, ember `#ffd0a0`), dark stroke inside the path so it holds its edge on
   both paintings, at **z-index 5** against the stack piece (1) and the chips (3). On the
   diamond it wears the same billboard transform the chips use. The court sigil is kept;
   the crown is the mark that must survive a pile-up.

**Placement was measured, not eyeballed.** Both presentations were swept with a Playwright
probe over candidate positions and sizes and scored by chip intersection: diamond
`left 50% / top 10%`, flat `left 2px / top 56%`, 15px flat and 12px diamond (8px and 14px
variants clashed at 360px). The winning pair has **zero** chip intersections at
360/390/1280 and at 1x/1.6x/2.5x.

**Verification this tick.** `tests/proof_0403_capital.py` (new, committed): **30 checks,
ALL PASS** — art decodes 640x640 and renders 1.35-1.38x the tile height; marker z-index
beats piece and chip; marker draws inside the tile; no chip sits on the marker in either
presentation at any viewport/zoom; a town carries neither layer; fog unchanged (both
capitals face-up by design, 47 unrevealed tiles draw nothing); frame time 0.50-0.70 ms vs
0.30-0.50 ms without the art. Screenshots: **9 PNGs, 3 viewports x 3 zooms**
(`mailbox/files/0403/shots/`). Regressions: `proof_0374_pieces` **93 PASS**,
`proof_0393_drama` **20 PASS**. Builds: standalone 4,727,088 B (+165,010 B for both keeps,
26 embedded images, each referenced once); `build_runtime` 36 files, shell 391,655 B.

**Why it is not staged (three gates, none of them this run's to close).**
1. **Review gate — blocked, environment.** Copilot (Nova) has exhausted its monthly quota
   (resets 2027-01-02) and `agy -p "/usage"` reports the Gemini pool at **0%** until
   **2026-12-14T19:18Z**, so neither the Copilot lane nor the standing Newton substitution
   (Stephen, Dec 11 09:34) could review this tick. PR #14 is queued for the Newton pass.
2. **Stephen's phone check** (criterion 4) — his.
3. **No deploy:** nothing written to `/var/www`; the preview still serves the 0394 split
   build, so criterion 3's "Juno verifies preview md5" cannot apply yet.

**Declared, not silent.** The art is a painted scene with its ground, not a hand-cut
silhouette (same call as 0393) — the aesthetic judgement is Stephen's, from the shots. The
branch is stacked on the 0394 split because that is what the preview serves; if 0394 moves,
this rebases onto its tip.


## Iteration 3 (2026-12-11 17:45 MST — Stephen's verdict)

Stephen, on the Progress-1 shots: "I thought we were looking at the capital. Those both look like towns to me. and they look just the same as they did before." Criterion 4 fails as rendered.

Iteration 3 requirements:
1. Capital presence grander at phone 1×: scale the keep taller (~2× tile height); verify the square-centre crop did not cut the banners/walls that made the approved art read grand — re-crop if it did.
2. Crown marker bigger and unmistakable at 1× phone, still zero chip collisions at all viewports/zooms.
3. Crowded-capital proof: stacks ON the capital tile, mid-game board, capital identifiable in one glance at 1× (Stephen's Dec 10 screenshot condition).
4. Deploy to preview; report preview md5 so Stephen judges in play.
5. OpenCode reviews PR #14 (Nova/Newton quota-out; reviewer, never proof).

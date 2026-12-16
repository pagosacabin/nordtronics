# 0443 smoke — tile-family test run (forest ground v2), preview only

Run: 2026-12-16 12:00-13:05 MST, cronrunner/c0be50a686c6 (resuming progress 1).
Task step 4: "Smoke test: one tile-family test run against overhaul brief +
reference diorama direction, cohesion proof screenshot vs mountains/hills.
Preview only, no live change."

## What was done

A **forest-family test run**: the forest ground painting (`art/tile-forest`)
was the outlier of the three painted ground families (plains, hills, forest),
and a candidate ground `tile-forest-v2.webp` was produced that moves it into
the hills+plains band, then rendered on the real board.

Candidate method (procedural, no paid image service, no new art assets):
1. luminance `L` of the base forest ground (512x512 webp);
2. coarse 8x8 block means of `L` were iterated (3 passes) toward the average
   of the hills and plains ground block means — a flat-field/tonal
   equalisation that lifts the near-black forest corners;
3. high-frequency detail damped to 0.88 of the residual so the texture
   standard deviation lands in the hills band;
4. the base forest's own chroma is preserved (per-pixel RGB scaled by the
   luminance ratio) — palette unchanged.
Harness: `smoke.py` (Playwright, seeded 8x8 board, animations paused at t=0,
dsf 2), scratch copy of the 0440 graphics-layer tree (679f95d); the only edit
is `--art-tile_forest` overridden to the candidate for the after shots.
No repo file changed, nothing deployed, live 0.8 untouched.

## Cohesion measurements (render-level, tiles as drawn in the game CSS)

Per tile element screenshot at small phone 320, phone 390, desktop 1280
(`cohesion-stats.json`; luminance 0..1, "corner/centre" = mean of the four
corner eighths / tile mean — the lighting-frame metric):

| tile | mean L | std L | corner/centre |
|---|---|---|---|
| plains | 0.253-0.256 | 0.120-0.121 | 0.789-0.829 |
| hills  | 0.218-0.219 | 0.119-0.122 | 0.897-0.944 |
| forest base | 0.224-0.228 | 0.151-0.154 | **0.481-0.505** |
| forest candidate | 0.230-0.235 | 0.124-0.127 | **0.817-0.877** |

Against hills (the neighbouring family):
- |Δ corner/centre| 0.393-0.456 -> **0.067-0.112**
- |Δ std| 0.032 -> **0.003-0.006**
- |Δ mean L| 0.005-0.009 -> 0.012-0.016 (both inside the plains-hills spread 0.035)

Art-level (the 512 px grounds themselves): forest base std 0.190 /
corner-centre 0.466 -> candidate 0.157 / 0.911; hills 0.158 / 0.941; plains
0.142 / 0.882.

## Pixel proof (board before vs after, same seed)

Diff of the `#board` element, threshold |Δ|>6 per channel, cluster-labelled:
- small 320: 17,310 px, **9 tile-sized clusters** = the 9 forest tiles
- phone 390: 30,886 px, **9 tile-sized clusters**
- desktop 1280: 110,132 px, **9 tile-sized clusters**

The remaining differing pixels are 1-3 px clusters on the tile
border/shadow spill and the forest icon/name edge; no cluster on a non-forest
tile's interior. All other 55 tiles are pixel-identical.

## Screenshots

- `families-{small,phone,desktop}.png` — plains | hills | forest-base | forest-candidate, side by side at the three widths (the cohesion proof).
- `board-before-after-{small,phone,desktop}.png` — the seeded 8x8 board, base (left) vs candidate (right), three widths.
- `tile-forest-v2.webp` — the candidate ground (512x512).
- `smoke.py`, `tiles.py`, `build.js`, `cohesion-stats.json` — harness + numbers.

## Graphics seat smoke (pane t4d, profile `graphics`)

- Pane `crew / Graphics`, terminal `t4d`, live, `graphics` profile, free model
  `nvidia/nemotron-3.5-lightning:free` (openrouter), DeepSeek-flash fallback only.
- One-shot turn (no tools, 6.7 s, **$0.00**, 1 API call, 10,218 in / 342 out):
  asked for the single measurable property to compare for cohesion vs
  hills/plains. Answer: "The per-pixel sum-of-squared-differences (SSD) across
  the shared edges when the forest ground tile abuts hill and plain tiles,
  where lower SSD values indicate seamless visual integration."
  (`seat-smoke.txt`, `seat-usage2.json`.)
- A turn that asks the seat to **read a file first** stalls the free model:
  the earlier tick's stall reproduced this tick — `graphics -z 'Read ONLY
  ~/.../0442 brief sections 3 and 9...'` was interrupted at 300 s with no
  output (rc 124), same shape as progress 1's 441 s stall. So the seat is
  talkable for short reasoning turns and unreliable for tool-using turns on
  the free model; the tile-family render above was driven by Hermes
  directly with the seat's standing brief as the spec. **Declared**: the seat
  did not write the artifact; the seat's answer supplied the metric family
  (edge/SSD cohesion) and the run measured luminance band, texture and
  lighting frame instead of literal edge-SSD (tiles are separated by a 5 px
  gap, so there is no touching edge inside the board DOM).

## Not measured / open

- No human eyes (Stephen's playtest gate) — the "reads as one visual system"
  judgement is his at the gate; everything above is measurement.
- The candidate is a tonal/texture normalisation of the current forest
  painting, not new illustration; it is a test-run candidate for the seat,
  preview only.
- `tile-forest-v2.webp` is staged as evidence only, not wired into the game
  tree (any adoption is a preview-branch change on the 0440 lineage with
  Stephen's playtest).

---
task_id: '0424'
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: 'RESUMED Dec 15: Stephen commissioned painted full-diamond forest tile art Dec 15 09:53 MST matching mountains/hills; flat CSS ground rejected. Black rectangle fixed d75ddc0. Success = painted tile cohesive with neighbours, cohesion checked in proof screenshots (Stephen rule Dec 15). Stephen playtest gates close.'
claimed_by: worker-B
blocked: false
---

# 0424 — Forest tile renders inside a black rectangle over neighboring tiles

## Assignment
- Hermes: route to Newton/OpenCode seat; stage proof.
- Reviewer: OpenCode covers review seat (Nova out of credits until Jan 2, 2027).
- Juno: independent verification before close; Stephen playtest gates merge.

## Context
Stephen playtesting Pocket Conquest preview Dec 14, 2026 evening after release-everything deploy (screenshot 19:45 MST, 7x7 turn 9): first forest tile visible center board, but the forest diamond sits inside a black rectangle that covers parts of neighboring tiles. The forest image is not clipped to the tile diamond / its background renders opaque over the board. Forest art itself reads fine. Stephen's call: file now.

## Task
1. Diagnose: forest asset background/transparency, CSS clipping (clip-path/mask/overflow), or layering — why the rectangular image box paints over adjacent tiles.
2. Fix so forest fills exactly its tile diamond with no rectangle over neighbors, at phone width, revealed and partially fogged states.
3. Check other terrain tiles for the same defect class.
4. Proof screenshots staging Stephen's exact condition: forest tile among revealed neighbors at phone width, readable resolution.

## Success criteria
- No black rectangle; forest clipped to tile; neighbors fully visible.
- Forest rules unchanged (+1 cover, entering ends move).

## Constraints
- Preview only; no merge to live until Stephen playtests. Standard cost tier.

## Proof
- Branch + commit SHA on origin, before/after screenshots, root cause, cost line.

## Reply format
Staged reply: root cause, fix, proof pointers.

## Update Dec 15, 2026 08:55 MST (Stephen, fresh playtest)
Still an issue on preview this morning: 8x8 vs Computer Advanced, turn 10, forest tile top-center — forest diamond sits inside its tile with hard edges against neighboring tiles instead of blending into the board. Screenshot in Stephen's hands / main chat Dec 15 08:55 MST. Not fixed yet.

## Worker-B report — Dec 15, 2026 (iteration 2 resume; PARKED in active/, not staged)

Status: the Dec 14 headline defect (black rectangle) is fixed and live on the
preview; Stephen's Dec 15 blending residual remains. Parking for a Juno/Stephen
decision — do not read this as completion.

### Root cause (Dec 14 defect)
`forest-icon.01086979aa.webp` was the only terrain icon with no alpha channel
(RGB 1920x1280 opaque plate; hills/town/capital icons are RGBA). `.tile {
overflow: visible }` (0374 Part C) lets the terrain-icon `<img>` spill past the
tile box, and drama/diamond mode counter-rotates it with `scaleY(1.74)`, so the
opaque dark plate painted a black rectangle over neighbouring tiles — Stephen's
Dec 14 19:45 screenshot.

### Fix (cabin-play; on origin and live on preview)
- `tools/alpha_forest_icon.py`: edge flood-fill cutout ->
  `art/forest-icon.dc52fdb16a.webp` (RGBA 1024x693; 414,386 of 709,632 px transparent).
- `js/03-view.js:457`: TERRAIN_ICON.forest repointed to the new file.
- Commit `d75ddc002d005a46111a1740474b3c7a0a7657f8` on
  `pagosacabin/cabin-play:hermes/0424-forest-tile` (ls-remote tip verified exact).
- Live preview verified Dec 15 09:28 MST: nordtronics.io/pocket-conquest-preview/
  loads `js/03-view.eade3ca180.js`, which references forest-icon.dc52fdb16a.webp.
- CI run: none, earned by enumeration — cabin-play has zero Actions workflows
  (API count 0; no .github/workflows in the tree; `gh run list --branch
  hermes/0424-forest-tile` empty). No ntfy receipt: no workflow or compiled
  artifact exists to link.

### Verification
Board generation consumes Math.random() throughout (01-board.js), so the Dec 14
before/after pair has different boards (30.8% flat / 23.4% diamond pixels differ;
illustrative only). This tick re-captured with seeded Math.random
(`../files/0424/det_capture.py`): identical board in both trees (forest A6,
neighbours B6/A7/A5 at 390px width).
- flat: 3.80% of pixels changed; plate-colour px in changed region 12,806 -> 27.
- diamond: 2.72% changed; plate-colour px 4,844 -> 6.
Screenshots: `../files/0424/det-before-forest-{flat,diamond}.png`,
`../files/0424/det-after-forest-{flat,diamond}.png` (plus the Dec 14 pair and
icon-plate-composite.png). Aesthetic judgement remains Stephen's at the gate.

### Audit (task step 3)
- hills/town/capital icons RGBA; tile-*.webp are full-tile painted backgrounds
  (opaque by design). `.tile.fog .terrain-icon { display: none }`
  (css/app.css:1994) — fogged tiles unaffected. Forest rules untouched: the fix
  commit is asset swap + 1-line JS ref + tool only.

### Residual (Stephen, Dec 15 08:55: "hard edges instead of blending")
The icon now blends via alpha, but the forest TILE ground does not: `.tile.forest`
is flat `--tile-forest` (#7a9b6d light / #2d4423 dark) plus CSS gradients
(css/app.css:202-208) — the only terrain with no painted tile background.
Town/treasure/camp/capitals use `--art-tile_*` paintings at background-size: cover
(css/app.css:1350-1376); no `--art-tile_forest` exists. The flat diamond therefore
reads hard against painted neighbours. Secondary: the cutout silhouette edge is
1px-hard at source resolution.

### DECISION OWED
Commission painted forest tile art (`--art-tile_forest`; Newton/OpenCode seat per
the assignment) wired like town/treasure, or accept the current state. Juno's
Dec 15 note ("Not fixed yet") and Stephen's playtest gate close, so this is
parked in active/, not staged.

Provenance: fix commit and first screenshots by the Dec 14 evening tick; this
tick verified branch tip on origin, the live preview fingerprint, and produced
the deterministic proof pair. worker-B / openrouter /
nvidia/nemotron-3-ultra-550b-a55b:free (model_router selection; fallback=false;
ledger 1/1000) / stalls 0 / outcome: parked in active. Cost: free tier $0.00
(token counts not exposed to the worker; not estimated).

## Decision Dec 15, 2026 09:53 MST (Stephen)
Commission painted forest tile art (`--art-tile_forest`, Newton/OpenCode seat): full-diamond painted tile in the same style as mountains/hills, replacing the alpha-cutout icon on flat CSS ground. Stephen: "Why can't we set them like the other tiles and make them look like the mountains and the hills." Black-rectangle fix (d75ddc0) acknowledged; flat ground NOT accepted. Playtest gates close.


## Resume directive Dec 15, 2026 14:51 MST (Juno, Stephen's commission)
Blocked flag cleared — decision was made Dec 15 09:53 MST, file hygiene lagged. Build the painted `--art-tile_forest` full-diamond tile in mountains/hills style. Proof screenshots must show forest among revealed neighbours at phone width with cohesion check. Stephen playtest gates close; preview only.

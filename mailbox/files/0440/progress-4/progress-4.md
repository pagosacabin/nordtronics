# 0440 progress 4 — map-generation layer split (iteration 2)

Branch: hermes/0440-graphics-layer, commit c41beaa (parent 679f95d).
No behavior change, no visual change: `js/01-board.js` was partitioned, not edited.

## What changed
- NEW `pocket-conquest-page/js/01b-mapgen.js` (11,563 B, 309 lines) — map generation and
  layout tables lifted verbatim out of `js/01-board.js`:
  - terrain/board constants: `HILLS`, `HILLS_8`, `TOWNS`, `CAPITALS`, `TOWN_DEFS`,
    `TOWN_DEFS_8`, `TOWN_GROWTH_TURNS`, `TOWN_GROWTH_MAX`
  - per-size counts: `townDefsFor`, `townCountFor`, `campCountFor`, `treasureBaseFor`,
    `minCapitalGapFor`
  - generation: `hillsFor`, `forestsFor`, `hasPathWithoutForest`, `fixedLayout`,
    `randomLayout`, `placeTreasures`, `placeCamps`
- `js/01-board.js` shrank 938 lines / 41,537 B -> 636 lines / 30,272 B (board rules, reach,
  fog predicates, treasures claim, state, techs, helpers all unchanged).
- `index.html`: one added script tag, `js/01b-mapgen.js` right after `js/01-board.js`.
- `tools/build_runtime.py` needed no change (it already hashes every `js/*.js` named in the
  shell); the built runtime now emits `js/01b-mapgen.28f3d93fec.js`.
- Splitter kept in `mailbox/files/0440/progress-4/split_js.py`.

## Proof (all in this directory)
- Verbatim move: `proof-js-split.txt` — five contiguous line ranges of `01-board.js` at
  679f95d (43-64, 80-200, 257-357, 493-521, 687-713), each with its own sha256; line
  multiset of base vs new 01-board + 01b: 913 base lines, **0 removed**, 5 added (only the
  new file's `"use strict";` and four header comment lines). `node --check` clean on both.
- Seeded determinism (`shot_freeze.py`, same seeded 8x8 board, animations paused, dsf2):
  base(679f95d) and after produce the **same `#board` outerHTML sha256**
  `5bcb8195679b14bc397d2f491168219cf9c47cf7f6f8e0f9455e75bff361b18d` on phone and desktop,
  and **byte-identical screenshots** (`cmp` 0 differences; sha256 base-phone == after-phone
  `5df22113…`, base-desktop == after-desktop `c6b52c11…`). The built runtime
  (`dist/runtime`, hashed URLs) also produces the same sha and 0 differing px.
- Gates (Playwright, base = 679f95d worktree / `gates-base/`, after = branch / `gates-after/`):
  - 0433 split-attack: 7 PASS / 0 FAIL -> 7 PASS / 0 FAIL (identical)
  - 0432 layering: 28 PASS / 12 FAIL -> 28 PASS / 12 FAIL; the 12 FAIL lines are identical
    by name (pre-existing crown/chip class)
  - 0403 capital: base 70 PASS / 4 FAIL vs after 71 PASS / 2 FAIL — random deal variance in
    the same pre-existing crown-vs-chip family (progress 3 recorded 2,3,2 vs 1,3,2 FAIL over
    three runs)
  - 0401 fog: 25 PASS / 0 FAIL -> 25 PASS / 0 FAIL
  - 0369 board: base 49 PASS / 2 FAIL vs after 49 PASS / 2 FAIL, same pre-existing FAIL line
    (D3a no 8x8 cell puts a seat above 65%)
  - 0404 generation audit (unseeded Monte Carlo, 200 maps/size): both base and after report
    isolated 0, walled 0, badTerrain 0 and density in 12-18% for 7x7/8x8/6x5; JSON in
    `audit-0404-base.json` / `audit-0404-after.json`.
- Preview deployed: stamp 20261216T202910Z-915962; live
  https://nordtronics.io/pocket-conquest-preview/index.html lists
  `js/01b-mapgen.28f3d93fec.js` (HTTP 200, 11,563 B, sha256 `28f3d93fec…` equal to the
  built file); https://nordtronics.io/ still 200 (live 0.8 untouched).

## Interface
`01b-mapgen.js` reads only the board primitives left in `01-board.js` (`COLS`, `tileId`,
`parseId`, `manhattan`, `V10/V11/V12_SHAPE`, `rulesV11`, `shuffleArr`, `boardShape`) and
the barbarian constants. It exposes the layout deal to `newState()` and to the UI's board-size
helpers; replacing the generator means editing this one file without touching rules/engine.

## Remaining for the task
- Further componentization candidates: unit definitions, AI (`js/05-ai.js` 1,782 lines).
- Final proof set + Stephen playtest at close.
- `css/graphics.css` still shares `:root` tokens with app.css — token split is a follow-on
  decision, not done here (zero-change bar).

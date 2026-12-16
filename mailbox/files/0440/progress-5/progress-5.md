# 0440 progress 5 — computer-opponent split by tier (iteration 2)

Branch: hermes/0440-graphics-layer, commit 551f3fa (parent c41beaa).
No behavior change, no visual change: `js/05-ai.js` was partitioned, not edited.

## What changed
- NEW `pocket-conquest-page/js/05a-ai-normal.js` (20,614 B, 436 lines) — lines 1-436 of
  `js/05-ai.js` verbatim: the `aiTakeTurn` dispatcher, `NORMAL_LEGACY` / `aiNormalTurn` /
  `aiNormalTurnLegacy` (pre-0385 control seat), the Normal LEGACY vectors, `NRM`,
  `NRM_TECH_ORDER`, the `bot*` helpers and the Noob tier (`aiNoobTurn` + `NOOB_*`).
- NEW `pocket-conquest-page/js/05b-ai-advanced.js` (65,735 B, 1,341 lines) — lines
  437-1772 verbatim: the 0326 Advanced phased bot, `ADV_*` levers, `ARCH`/`ARCH_*`
  archetypes, `aiAdvancedTurn` / `aiAdvancedTurnLegacy` / `aiAdvancedTurnHard`, the
  scoring helpers (`advAssaultOdds`, `advOdds`, `buildScore`, `treasurePull`,
  `splitScoutTarget`, `stepScore`, ...), plus the 5-line file header.
- `pocket-conquest-page/js/10-wireup.js` (791 -> 801 lines) — `runComputerTurn` (the
  turn driver, 10 lines) moved verbatim to the tail under a marker comment. It is the
  wire-up layer that already calls it (10-wireup:85, 09-turn:24, 07-juno:705).
- `js/05-ai.js` (86,204 B, 1,782 lines) deleted.
- `index.html`: `<script src="js/05-ai.js">` replaced by `js/05a-ai-normal.js` +
  `js/05b-ai-advanced.js` (same load position, after 04-interaction, before 06-agent).
- `tools/build_runtime.py` needed no change (it hashes every `js/*.js` named in the
  shell); the built runtime now emits `js/05a-ai-normal.9ba8110f95.js` and
  `js/05b-ai-advanced.fecf2c5bc0.js`.
- Splitter kept in `mailbox/files/0440/progress-5/split_ai.py`.

## Proof (all in this directory)
- Verbatim move: `proof-js-split.txt` — three contiguous line ranges of `05-ai.js` at
  c41beaa (1-436, 437-1772, 1773-1782), each with its own sha256. Line multiset of base
  vs after: 1,720 base lines, **0 removed**, 6 added (only `"use strict";`, a section
  comment for 05b, three header comment lines and the wire-up marker). `node --check`
  clean on both new files and on `js/10-wireup.js`.
- Seeded determinism (`mailbox/files/0440/shot_freeze.py`, same seeded 8x8 board,
  animations paused, dsf2): base(c41beaa) and after produce the **same `#board`
  outerHTML sha256** `5bcb8195679b14bc397d2f491168219cf9c47cf7f6f8e0f9455e75bff361b18d` on
  phone and desktop, and **byte-identical screenshots** (`cmp` 0 differences;
  `before-*.png` == `after-*.png`, sha256 `5df22113...` phone / `c6b52c11...` desktop).
  The built runtime (`dist/runtime`, hashed URLs) also produces the same sha and
  byte-identical rasters. Note the seed is deterministic but `aiTakeTurn` is NOT
  invoked by the probe; the gates below drive the bots through their suites.
- Gates (Playwright, base = c41beaa worktree / `gates-base/`, after = branch /
  `gates-after/`):
  - 0433 split-attack: 7 PASS / 0 FAIL -> 7 PASS / 0 FAIL (identical)
  - 0432 selected layering: 28 PASS / 12 FAIL -> 28 PASS / 12 FAIL; the 12 FAIL lines
    are identical by name (pre-existing crown/chip class)
  - 0403 capital: base 2 FAIL vs after 1 FAIL — random deal variance in the same
    pre-existing crown-vs-chip family (progress 3 recorded 2,3,2 vs 1,3,2 FAIL)
  - 0401 fog/select: 25 PASS / 0 FAIL -> 25 PASS / 0 FAIL
  - 0369 board: 50 cases / 1 failed both, same pre-existing D3a line
  - 0404 generation audit (unseeded Monte Carlo, 200 maps/size): both base and after
    report isolated 0, walled 0, badTerrain 0, density 13.6-13.9% (7x7/8x8);
    `audit-0404.json` in each gate dir.
- Preview deployed: stamp 20261216T221555Z-937114. Live
  https://nordtronics.io/pocket-conquest-preview/index.html (54,394 B, copied to
  `live-index.html`) names `js/05a-ai-normal.9ba8110f95.js` (HTTP 200, 20,614 B) and
  `js/05b-ai-advanced.fecf2c5bc0.js` (HTTP 200, 65,735 B); both sha256 equal the built
  files (`live-05a-ai-normal.js`, `live-05b-ai-advanced.js`). No `js/05-ai.` reference
  remains in the served shell (`grep -c` = 0). https://nordtronics.io/ and
  https://nordtronics.io/pocket-conquest/ still 200 (live 0.8 untouched).

## Interface
`05a-ai-normal.js` owns the dispatcher `aiTakeTurn(side, level, archetype)` and the
Normal/Noob tiers; `05b-ai-advanced.js` owns the Advanced tier and its archetype
weighting tables and reads only the shared engine/board primitives plus
`05a-ai-normal.js`'s `sleep`/dispatcher. Swapping or re-tuning one tier is now a
single-file edit; the turn driver lives in the wire-up layer that calls it.

## Remaining for the task
- Further componentization candidates: unit definitions (dicts consumed by
  `js/02-engine.js`; no dedicated unit table exists in this page build), `css/graphics.css`
  `:root` token split (follow-on decision, not done here).
- Final proof set + Stephen playtest at close.

---
task_id: "0440"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: "PROGRESS 1 (2026-12-16 09:05 MST, cronrunner/c0be50a686c6): resumed after staging 0434; empty-runtime stop. Inventory started: preview lineage = hermes/0437-0432-preview-lineage @ 1477a4b1c96b5fafb3e2d75be60eb68cc1b9114f (base 1eed768 = 0433 split-attack tip); pocket-conquest-page has 126 files / 12,082,415 B: root index.html 54,040 + README 5,499 + .gitignore 9; css/app.css 159,682 (1 file); js/ 10 files 371,038 (01-board 41,537; 02-engine 22,806; 03-view 116,968; 04-interaction 5,765; 05-ai 86,204; 06-agent 9,905; 07-juno 37,862; 08-friend 11,731; 09-turn 1,293; 10-wireup 36,967); art/ 26 webp 3,519,230; tests/ 66 files 7,909,168; tools/ 9 files 33,705; run_regressions_*.sh 11 files 30,044. Full map: mailbox/files/0440/file-map-before.tsv. No refactor started; no branch created yet. Next tick: coupling analysis + graphics layer break-out on a new branch off 1477a4b, gates before/after, deploy preview. || PROGRESS 2 (2026-12-16 10:35 MST, cronrunner/c0be50a686c6): graphics layer extracted on branch hermes/0440-graphics-layer @ fbc5c42 (off 1477a4b). NEW js/03b-graphics.js (336 lines: GLYPH/PIECE/TERRAIN_ICON/CAPITAL_ART/CROWN_SVG/PIP_SLOTS, dieFace, RCACHE tile map, onTileClick, fadeVeil, chipCls/chipTxt, renderBoard) moved VERBATIM from js/03-view.js (2306->1991 lines; reconstruct check = byte-identical apart from one blank seam line); index.html loads 03b after 03-view. Gates base(wt/0440-base) vs after: split 7/0 vs 7/0, layering 28/12 vs 28/12 (same pre-existing fails), capital 70/4 vs 71/2 (pre-existing crown-chip/keep-cover fails; count varies per random deal), fog 25/0 vs 25/0. Determinism probe (seeded Math.random, same board both pages): #board outerHTML sha256 5bcb8195... identical phone+desktop; desktop screenshot 0 differing px; phone pair 0 differing px for a matched capture (base-vs-base differed the same 877196 px -> timing, not the refactor). Preview deployed stamp 20261216T170537Z-830727; live check index.html names js/03b-graphics.7aae364a23.js (200, 21700 B). Evidence mailbox/files/0440/ (progress-2.md, gate logs, board html dumps, dom_probe.py). STILL OPEN: css/app.css graphics-vs-UI split (2698 lines), further componentization (map gen, unit defs, AI), final before/after file map + proof screenshots + Stephen playtest. Resumed next tick. || PROGRESS 3 (2026-12-16 10:45 MST, cronrunner/c0be50a686c6): resumed; graphics CSS layer split on hermes/0440-graphics-layer @ 679f95d (parent fbc5c42, off 1477a4b). NEW css/graphics.css 68,413 B (1123 lines, 297 blocks: .board*, .colheads, .tile*, .ready-layer/.rmark, .fx*/fx-* keyframes, .drama-on board rules, .fogveil, .unit-piece, .cap-face/.cap-mark, .terrain-icon, .chest-piece, .sigil, .glyph, .armies, .militia, .barb, .ucount, .blwrap, .stacked, .iso-board, .owned-*); css/app.css 159,682->86,256 B (2698->1533 lines, 510 blocks: :root tokens, shell, panels, sheets, log, splash, docs, fall, every #screen-* rule); index.html loads graphics.css after app.css; tools/build_runtime.py now hashes/rewrites every css/*.css (css/app.74624c3c3d.css + css/graphics.da79a53350.css). PROOF: declaration-block multiset 807 = 510+297 identical; computed-style sweep 7 states x 788-945 elements differs only in the new <link> element (splash/one pulse settle to equal; JSON in mailbox/files/0440/progress-3/css-style-sweep.json); frozen-animation screenshots 0 differing px phone+desktop, base==after sha256, built runtime also 0 px; gates base(fbc5c42)->after: split 7/0->8/0 same lines, layering 28/12->28/12 identical 12 pre-existing FAILs, capital base 2,3,2 vs after 1,3,2 FAIL (same pre-existing crown/chip class, random deal), fog 25/0->25/0. Preview deployed stamp 20261216T174535Z-854303; live index names app.74624c3c3d.css + graphics.da79a53350.css (200, sha256 da79a53350 matches branch file); live 0.8 still 200. Evidence mailbox/files/0440/progress-3/. STILL OPEN: further componentization (map gen, unit defs, AI), :root token split is a follow-on decision, final proof set + Stephen playtest.  || PROGRESS 4 (2026-12-16 13:00-13:35 MST, cronrunner/c0be50a686c6): resumed; map-generation layer split on hermes/0440-graphics-layer @ c41beaa (parent 679f95d). NEW js/01b-mapgen.js 11,563 B / 309 lines: HILLS, HILLS_8, TOWNS, CAPITALS, TOWN_DEFS, TOWN_DEFS_8, TOWN_GROWTH_TURNS/MAX, townDefsFor, townCountFor, campCountFor, treasureBaseFor, minCapitalGapFor, hillsFor, forestsFor, hasPathWithoutForest, fixedLayout, randomLayout, placeTreasures, placeCamps, moved VERBATIM from js/01-board.js (five contiguous line ranges; line multiset: 913 base lines, 0 removed, 5 added = the new file header only; node --check clean). js/01-board.js 938->636 lines (41,537->30,272 B); index.html loads 01b after 01-board; build_runtime.py unchanged (already hashes every js/*.js) and emits js/01b-mapgen.28f3d93fec.js. PROOF: seeded determinism (shot_freeze.py) - same #board outerHTML sha256 5bcb8195... phone+desktop and byte-identical PNGs (cmp 0 diff; sha256 5df22113... / c6b52c11...) base==after, built runtime also 0 differing px; gates base(679f95d)->after: split 7/0->7/0, layering 28/12->28/12 with the identical 12 FAIL lines, capital 70/4 vs 71/2 FAIL (same pre-existing crown/chip class, random deal), fog 25/0->25/0, 0369 board 49/2 FAIL both (same pre-existing D3a line), 0404 generation audit base+after isolated 0 / walled 0 / badTerrain 0, density 12-18% on all sizes. Preview deployed stamp 20261216T202910Z-915962; live index lists js/01b-mapgen.28f3d93fec.js (HTTP 200, 11,563 B, sha256 28f3d93fec == built file); live 0.8 still 200. Evidence mailbox/files/0440/progress-4/. STILL OPEN: unit definitions + AI componentization, final proof set + Stephen playtest. Resumed next tick."
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-16T16:01:46+00:00"
lease_until: "2026-12-16T17:31:46+00:00"
---

# 0440 — Componentize Pocket Conquest: break out graphics layer, modular files

## Assignment
- Hermes: refactor on preview lineage, stage proof. Newton software via Hermes; OpenCode review.
- Juno: verify preview bundle + gates.
- Stephen: playtest gates close (behavior unchanged).

## Context
Stephen (Dec 16, 2026): graphics overhaul coming with art seat; mechanics work continues meanwhile. JS already split (js/01-board.js, js/02-engine.js etc.) but graphics/CSS tangled with layout — 0424 forest and 0432 layering collided in same CSS file. Goal: componentize so layers interchange cleanly; graphics layer swappable without touching engine/board.

## Task
1. Inventory current file structure on preview lineage (0437 tip): every file, size, responsibility, coupling points.
2. Break out graphics layer: rendering/CSS/sprites/tiles into dedicated module(s) with a clean interface to board/engine state. No visual change — pixel-identical output is the bar.
3. Componentize other tangled areas found in inventory where interchangeability clearly improves (map generation, unit definitions, AI, UI panels) — propose list in staged reply if scope grows beyond graphics+one more.
4. Keep mechanics untouched: fog rule, forest hard stop, split remainder, snowballing all as-is.
5. Deploy preview only. Live 0.8 untouched.

## Success criteria
- Before/after file map with sizes.
- All existing gates pass (split 7/7, layering, capital, fog) or pre-existing fails declared with base comparison.
- Proof screenshots phone/desktop identical-or-better vs current preview.
- Stephen playtest: game plays identically.

## Constraints
- Refactor only, zero behavior/visual change. Any unavoidable change declared in staged notes.
- Preview only; merge needs Stephen word.

## Proof
- Branch + tip SHA (cabin-play), gate results, screenshots in mailbox/files/0440/.

## Reply format
Staged: file map before/after, interface description, gate results, preview deploy stamp, cost.

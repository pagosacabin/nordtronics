# 0440 progress 3 — graphics CSS layer split (iteration 2)

Branch: hermes/0440-graphics-layer, commit 679f95d (parent fbc5c42, preview lineage 1477a4b).
No behavior change, no visual change: the stylesheet was partitioned, not edited.

## What changed
- NEW `pocket-conquest-page/css/graphics.css` (68,413 B, 1123 lines) — the board graphics layer:
  every rule whose selectors target the board surface (`.board*`, `.colheads`, `.tile*`,
  `.ready-layer/.rmark`, `.fx*` drama fx, `.drama-on` board rules, `.fogveil`, `.unit-piece`,
  `.cap-face/.cap-mark`, `.terrain-icon`, `.chest-piece`, `.sigil`, `.glyph`, `.armies`,
  `.militia`, `.barb`, `.ucount`, `.blwrap`, `.stacked`, `.iso-board`, `.owned-*`), plus the
  `@keyframes fx-*` blocks. 297 declaration blocks.
- `css/app.css` shrank 159,682 B / 2698 lines -> 86,256 B / 1533 lines: `:root` tokens, shell,
  panels, sheets, log, splash, docs, fall overlay, every `#screen-*`-scoped rule. 510 blocks.
- `index.html`: second `<link rel="stylesheet" href="css/graphics.css" />` right after app.css.
- `tools/build_runtime.py`: stylesheet handling generalised to every `css/*.css`
  (hashed names `css/app.74624c3c3d.css` + `css/graphics.da79a53350.css`, per-file link
  rewrite, refuse on an unmatched link).
- Splitter kept in `mailbox/files/0440/progress-3/split_css.py` (rule classifier: a rule is
  graphics when every comma branch targets the board surface and none is scoped under
  `#screen-game`/`#screen-play`; mixed `@media` blocks split into two blocks with the same
  prelude).

## Proof (all in this directory)
- `split_css.py` run: app.css 159630 B -> 86232 B, graphics.css 68383 B; app=477, gfx=255 items.
- Content preservation: deeply-parsed (selector, declarations) pairs — original 807 blocks,
  app 510 + graphics 297 = 807, **identical multiset** (no rule lost, changed or duplicated).
- Computed-style sweep (`css_style_probe.py`, 390 px viewport, seeded random, 7 states ×
  788-945 elements, every `getComputedStyle` property): intro/docs/settings/game-flat/
  game-drama differ in **only** the new `<link>` element itself; game-sheet also had one
  `.fx-pulse-barb` opacity/transform value mid-animation (timing); play's splash sequence
  settles to the same result when read after the sequence ends (1 differing element = the
  new link). JSON: `css-style-sweep.json`.
- Pixel proof (`shot_freeze.py`, same seeded 8x8 board, animations paused at t=0, dsf2):
  base-phone vs after-phone **0 differing px**, base-desktop vs after-desktop **0 differing px**;
  repeated twice, 0 run-to-run drift (screenshots in `shots/`, sha256 equal base vs after).
  Built runtime (dist/runtime, hashed css URLs) vs branch tree: also 0 differing px.
- Gates (Playwright, base = fbc5c42 tree / `gates-base/`, after = this branch / `gates-after/`):
  - 0433 split-attack: 7 PASS / 0 FAIL -> 8 PASS / 0 FAIL, same test lines (diff empty)
  - 0432 layering: 28 PASS / 12 FAIL -> 28 PASS / 12 FAIL, 12 pre-existing FAIL lines identical by name
  - 0403 capital: pre-existing crown-vs-chip clash only; count varies per random deal —
    base runs 2,3,2 FAIL vs after 1,3,2 FAIL over three runs each
  - 0401 fog: 25 PASS / 0 FAIL -> 25 PASS / 0 FAIL
- Preview deployed: stamp 20261216T174535Z-854303; live
  https://nordtronics.io/pocket-conquest-preview/index.html names
  `css/app.74624c3c3d.css` + `css/graphics.da79a53350.css` (both HTTP 200, live graphics.css
  sha256 da79a53350… byte-equal to the branch file); https://nordtronics.io/ still 200 (live 0.8 untouched).

## Interface
graphics.css reads only the tile/board DOM classes written by js/03b-graphics.js plus the
custom properties declared in app.css `:root` (--art-*, --wood-*, court colours). It declares
no tokens of its own and never styles a shell/panel/sheet selector. Reskinning the board now
means editing/replacing one file.

## Remaining for the task
- Further componentization candidates from the inventory: map generation, unit definitions, AI.
- Final proof set (before/after file map, screenshots) and Stephen playtest at close.
- `css/graphics.css` still shares `:root` tokens with app.css — token split is a follow-on
  decision, not done here (zero-change bar).

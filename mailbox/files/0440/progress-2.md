# 0440 progress 2 — graphics layer break-out (iteration 2)

Branch: hermes/0440-graphics-layer, commit fbc5c42 (off 1477a4b, preview lineage).

## What changed
- NEW `pocket-conquest-page/js/03b-graphics.js` (336 lines) — the board graphics layer:
  art tables (GLYPH, PIECE, TERRAIN_ICON, CAPITAL_ART, CROWN_SVG, PIP_SLOTS), dieFace(),
  RCACHE tile map (resetBoardCache, setCachedHtml stays in view), onTileClick, fadeVeil,
  chipCls/chipTxt, renderBoard().
- `js/03-view.js` shrank 2306 -> 1991 lines; the moved text is byte-identical (reconstructing
  the original from after + new file differs only by one blank line at the seam).
- `index.html`: one new `<script src="js/03b-graphics.js">` immediately after 03-view.js.

## Interface (documented in the module header)
Graphics reads: S, ui, isHumanTurn/humanSide/boardShape/tileId/label, isRevealed/isMapped,
movable/moveDestinationsHuman, dramaEnabled/capitalPressureTarget, SIDE_NAME/FACTION/COLS/$.
It never writes S or ui; its only outputs are #board DOM + the column header row.
Entry point remains renderBoard() (called from render() in 03-view.js).

## Gates (Playwright, local, base = 1477a4b worktree at wt/0440-base)
                 base pass/fail   after pass/fail
split 0433           7 / 0            7 / 0
layering 0432       28 / 12          28 / 12   (same 12 pre-existing FAIL lines)
capital 0403        70 / 4           71 / 2    (pre-existing crown/chip + keep-cover fails; count varies run to run)
fog 0401            25 / 0           25 / 0
Pre-existing fails are identical by test name on both sides (capital set varies because that
suite's board deal is random per load).

## Pixel / DOM identity (deterministic probe, dom_probe.py)
Math.random seeded before page scripts; same board built on both pages:
- #board outerHTML sha256 5bcb8195679b14bc397d2f491168219cf9c47cf7f6f8e0f9455e75bff361b18d on BOTH (phone + desktop)
- desktop screenshot: 0 differing pixels (2560x1600)
- phone screenshot: base-vs-base pair differed by the same 877196 px as base-vs-after; the
  identical capture pair (base2 vs after) was 0 differing pixels -> the phone diff is capture timing, not the refactor.

## Preview
Built runtime (SOURCE_SHA fbc5c42) and deployed: stamp 20261216T170537Z-830727.
Live check: https://nordtronics.io/pocket-conquest-preview/index.html names js/03b-graphics.7aae364a23.js,
HTTP 200, 21700 B, header carries the 0440 module banner. Live 0.8 untouched.

## Remaining for the task
- CSS layer: css/app.css (2698 lines) still mixes board/graphics surfaces with panel/UI rules.
- Further componentization candidates from the inventory: map generation, unit definitions, AI.
- Final proof set (before/after file map, screenshots) and Stephen playtest at close.

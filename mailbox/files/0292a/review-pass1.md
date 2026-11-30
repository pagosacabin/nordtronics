# 0292a review pass 1 — substitute reviewer

Reviewer: NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` (Copilot pane t17 was in `status: error`, monthly quota
exceeded — the same refusal 0283 and 0292 recorded). Not a Copilot review.

Input: the full `pocket-conquest-page/index.html` (84597 bytes) plus the v1.1
engine constants and the task's success criteria.

Usage: 27955 in / 1581 out.

---

Verdict: FIX

Here are the findings from reviewing the page source against the v1.1 rules and compatibility requirements:

**BLOCKER** — Town militia growth does not apply to v1.1 games.  
The function `growTownsIfDue()` checks `boardShape().cols !== 7` and returns early, so it never runs on the 7x7 board. The engine's `_grow_towns()` applies on turns 3, 6, 9 with cap at 4, but the page's version only runs on 6x5 boards (the early return prevents growth on 7x7). This means v1.1 games never gain militia, breaking the core new rule. The function must remove the `boardShape().cols !== 7` guard and apply growth to all 7x7 boards regardless of how the layout was generated.

**MAJOR** — `newState()` silently falls back to `fixedLayout()` when layout validation fails, potentially erasing treasure placement and town militia data.  
The function has this block:
```js
if (!useLayout.capitals || !useLayout.capitals.nord || !useLayout.capitals.ember || !useLayout.towns) {
  useLayout = fixedLayout(useLayout.shape);
}
```
If a layout object is missing any of those keys (e.g., a partially constructed state), it gets replaced with the fixed v1.1 layout, which overwrites towns, capitals, and any treasures that were already placed. This breaks share-code compatibility and could strip town militia values. The validation should be more granular — only fall back if essential keys are truly absent, not on every missing key.

**MAJOR** — `newState()` does not restore town militia from the layout when creating a new game.  
The function calls `randomLayout(V11_SHAPE)` or `fixedLayout(shape)`, then builds tiles with:
```js
if (useLayout.towns[id]) { t.terrain = "town"; t.name = useLayout.towns[id].name; t.owner = "neutral"; t.militia = useLayout.towns[id].militia; t.armies = t.militia; }
```
This correctly initializes town militia from the layout. However, `placeTreasures()` is called after tile creation, and it may overwrite treasure data that was already set. More critically, when `newState()` is called from `resetGame()` without arguments, it generates a fresh random layout — the town militia values are correct for that random layout, but the function has no mechanism to preserve militia from a previously loaded state. This is less of a bug and more of a design concern, but it means `newState()` always starts fresh.

**MINOR** — `placeTreasures()` uses `layout.shape.cols === 7` to decide treasure count (3 vs 2), but the check is fragile.  
The function has:
```js
var base = (layout && layout.shape && layout.shape.cols === 7) ? 3 : 2;
```
This assumes that any layout with 7 columns is v1.1 and gets 3 treasures, otherwise 2. However, `shapeFromTiles()` and `boardShape()` can return different column counts depending on the tiles present. If a v1.0 6x5 board's tiles somehow produce a shape with 7 columns (impossible with the fixed layout but theoretically possible with malformed data), the treasure count would be wrong. The check should use the explicitly stored shape from the layout object rather than deriving it from tiles.

**MINOR** — `renderBoard()` sets `--cols` as a CSS custom property but the column header grid may not respect it correctly on initial render.  
The code does:
```js
var boardEl = $("board");
if (boardEl) boardEl.style.setProperty("--cols", shape.cols);
var headEl = $("colheads");
if (headEl) {
  headEl.style.setProperty("--cols", shape.cols);
  if (headEl.getAttribute("data-cols") !== String(shape.cols)) {
    var hh = "";
    for (var hc = 0; hc < shape.cols; hc++) hh += "<span>" + COLS[hc] + "</span>";
    headEl.innerHTML = hh;
    headEl.setAttribute("data-cols", String(shape.cols));
  }
}
```
If `render()` is called before `S` is initialized (which it isn't in the current flow, but could happen in testing), `shape` could be `undefined` and `shape.cols` would throw. The code should default to `V11_SHAPE` if `shape` is not yet set. Additionally, the column headers are generated with `COLS[hc]` which assumes A-G, but if `shape.cols` is something other than 7, the headers would be wrong — though the shape check above should prevent that.

**NIT** — The version line says "v1.1" but the `<p class="verline">` text says "v1.1 — 7×7 field · four towns with militia growth · 3–4 treasures" which is accurate, but the `<title>` tag just says "Pocket Conquest" without the version. This is cosmetic only and not a rule violation, but it's inconsistent with the task requirement that "the page displays v1.1".

**NIT** — `encodeState()` produces "PC3." codes for v1.1 games, but the friend mode load function `decodeState()` only handles "PC1." (v1.0), "PC2." (unspecified), and "PC3." (v1.1+). There is no "PC2." handler, so if an old v1.0 share code starting with "PC2." were somehow generated, it would throw. The code should either add a PC2 handler or ensure only PC1/PC3 are produced. Since the task requires old 6x5 games to still load, and v1.0 codes use PC1., this is low risk but worth noting.

**NIT** — The `growTownsIfDue()` function returns `grown` array but the return value is never used by callers.  
The function returns `grown` with militia info, but `endPly()` calls it without using the return:
```js
function endPly() {
  // ...
  growTownsIfDue();
  // ...
}
```
This is not a bug (the growth still happens), but dead code should be cleaned up. The engine's reference has the function returning the grown list for potential logging, but the page doesn't use it.

**NIT** — `doBuild()` allows building 99 armies at once via `buildMaxBtn`.  
```js
var bm = $("buildMaxBtn");
if (bm) bm.addEventListener("click", function () { doBuild(side, ui.sel, 99); render(); });
```
`doBuild()` caps at `Math.floor(S.gold[side] / ARMY_COST)`, so 99 is just a high number that gets clamped. This is fine gameplay-wise but could be capped at a more reasonable max (e.g., `Math.floor(S.gold[side] / ARMY_COST)` directly) to avoid the magic number. Not a rule violation.

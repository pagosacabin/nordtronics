#!/usr/bin/env python3
"""0292a transform: live v1.0 Pocket Conquest page -> v1.1 page (7x7 + town growth).

Every replacement is anchored and asserted to occur exactly once, so a silent
no-match (which would leave the old behaviour in place) fails loudly.
"""
import sys, pathlib

SRC = pathlib.Path("/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0292a/live-page.html")
OUT = pathlib.Path("/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0292a/page-v11.html")

text = SRC.read_text(encoding="utf-8")
edits = []

def rep(old, new, label):
    global text
    n = text.count(old)
    if n != 1:
        print(f"FAIL [{label}]: anchor found {n} times")
        sys.exit(1)
    text = text.replace(old, new)
    edits.append(label)

# ---------------------------------------------------------------- CSS
rep('      .colheads, .board { display: grid; grid-template-columns: repeat(6, 1fr); gap: 5px; }',
    '      .colheads, .board { display: grid; grid-template-columns: repeat(var(--cols, 7), 1fr); gap: 5px; }',
    'css-grid')

rep('      .tile .armies.neutral { background: var(--neutral); }\n',
    '      .tile .armies.neutral { background: var(--neutral); }\n'
    '      .tile .militia { position: absolute; top: 3px; right: 3px; padding: 0 4px; border-radius: 999px; font-size: .66rem; font-weight: 700; color: var(--ink); background: var(--panel); border: 1px solid var(--line); }\n'
    '      .tile .armies.stacked { top: 27px; }\n'
    '      .tile.town .glyph { margin-top: 18px; }\n'
    '      .verline { margin: -4px 0 12px; font-size: .84rem; color: var(--ink-soft); letter-spacing: .02em; }\n'
    '      .verline b { color: var(--ink); font-size: .95rem; }\n',
    'css-militia-verline')

# ---------------------------------------------------------------- title
rep('    <title>Pocket Conquest</title>',
    '    <title>Pocket Conquest v1.1</title>',
    'title-version')

# ---------------------------------------------------------------- header
rep('      <p class="sub">Nordhold vs the Ember Court on a 6×5 field. Take Emberhold to win — lose Nordhold and it\'s over.</p>',
    '      <p class="sub">Nordhold vs the Ember Court on a 7×7 field. Take Emberhold to win — lose Nordhold and it\'s over.</p>\n'
    '      <p class="verline" id="verLine"><b>v1.1</b> — 7×7 field · four towns with militia growth · 3–4 treasures</p>',
    'header-sub-version')

rep('        <div class="colheads"><span>A</span><span>B</span><span>C</span><span>D</span><span>E</span><span>F</span></div>',
    '        <div class="colheads" id="colheads"></div>',
    'colheads-dynamic')

# ---------------------------------------------------------------- board constants
rep('''var COLS = ["A","B","C","D","E","F"];
var HILLS = { B1:1, C2:1, D4:1, F1:1, A5:1 };
var TOWNS = {
  D1: { name: "Northford", militia: 1 },
  B3: { name: "Crossroads", militia: 2 },
  E5: { name: "Southmere", militia: 1 }
};
var CAPITALS = {
  B5: { side: "nord", name: "Nordhold" },
  E1: { side: "ember", name: "Emberhold" }
};
var TOWN_DEFS = [
  { name: "Northford", militia: 1 },
  { name: "Crossroads", militia: 2 },
  { name: "Southmere", militia: 1 }
];
var CAPITAL_NAMES = { nord: "Nordhold", ember: "Emberhold" };''',
'''// v1.1 (task 0292a): 7 columns (A-G) x 7 rows (1-7), seven fixed hills, four
// towns, and town militia growth. A v1.0 game (6x5, three towns) still loads
// from its own share code and is rendered at its own size.
var COLS = ["A","B","C","D","E","F","G"];
var VERSION = "v1.1";
var V11_SHAPE = { cols: 7, rows: 7 };
var V10_SHAPE = { cols: 6, rows: 5 };
var HILLS = { B1:1, C2:1, D4:1, F1:1, A5:1, D6:1, G3:1 };
var TOWNS = {
  D1: { name: "Northford", militia: 1 },
  G5: { name: "Crossroads", militia: 2 },
  C5: { name: "Southmere", militia: 1 },
  E3: { name: "Millbrook", militia: 1 }
};
var CAPITALS = {
  B2: { side: "nord", name: "Nordhold" },
  F6: { side: "ember", name: "Emberhold" }
};
var TOWN_DEFS = [
  { name: "Northford", militia: 1 },
  { name: "Crossroads", militia: 2 },
  { name: "Southmere", militia: 1 },
  { name: "Millbrook", militia: 1 }
];
var TOWN_GROWTH_TURNS = 3; // every third turn...
var TOWN_GROWTH_MAX = 4;   // ...each town gains 1 militia, capped here
var CAPITAL_NAMES = { nord: "Nordhold", ember: "Emberhold" };''',
    'board-constants')

# ---------------------------------------------------------------- fixed layout
rep('''function fixedLayout() {
  return {
    capitals: { nord: "B5", ember: "E1" },
    towns: {
      D1: { name: "Northford", militia: 1 },
      B3: { name: "Crossroads", militia: 2 },
      E5: { name: "Southmere", militia: 1 }
    }
  };
}''',
'''function fixedLayout(shape) {
  var sh = shape || V11_SHAPE;
  if (sh.cols === 6) {
    return {
      shape: { cols: 6, rows: 5 },
      capitals: { nord: "B5", ember: "E1" },
      towns: {
        D1: { name: "Northford", militia: 1 },
        B3: { name: "Crossroads", militia: 2 },
        E5: { name: "Southmere", militia: 1 }
      }
    };
  }
  return {
    shape: { cols: 7, rows: 7 },
    capitals: { nord: "B2", ember: "F6" },
    towns: {
      D1: { name: "Northford", militia: 1 },
      G5: { name: "Crossroads", militia: 2 },
      C5: { name: "Southmere", militia: 1 },
      E3: { name: "Millbrook", militia: 1 }
    }
  };
}''',
    'fixed-layout')

# ---------------------------------------------------------------- random layout
rep('''function randomLayout() {
  var top = [], bottom = [], all = [];
  for (var r = 1; r <= 5; r++) {
    for (var c = 0; c < 6; c++) {
      var id = tileId(c, r);
      all.push(id);
      if (HILLS[id]) continue;
      if (r <= 2) top.push(id);
      if (r >= 4) bottom.push(id);
    }
  }''',
'''function randomLayout(shape) {
  var sh = shape || V11_SHAPE;
  var width = sh.cols, height = sh.rows;
  var minGap = width === 7 ? 5 : 4;      // capitals never closer than this
  var townCount = width === 7 ? 4 : 3;
  var top = [], bottom = [], all = [];
  for (var r = 1; r <= height; r++) {
    for (var c = 0; c < width; c++) {
      var id = tileId(c, r);
      all.push(id);
      if (HILLS[id]) continue;
      if (r <= 2) top.push(id);
      if (r >= height - 1) bottom.push(id);
    }
  }''',
    'random-layout-head')

rep('''    if (manhattan(tp, bp) >= 4) {''', '''    if (manhattan(tp, bp) >= minGap) {''', 'random-layout-gap1')
rep('''        if (manhattan(tops[ti], bots[bi]) >= 4) {''', '''        if (manhattan(tops[ti], bots[bi]) >= minGap) {''', 'random-layout-gap2')
rep('''  if (!capitals) capitals = fixedLayout().capitals;''',
    '''  if (!capitals) capitals = fixedLayout(sh).capitals;''', 'random-layout-fallback')
rep('''  for (var k = 0; k < 3 && k < plains.length; k++) {
    towns[plains[k]] = { name: townDefs[k].name, militia: townDefs[k].militia };
  }
  return { capitals: capitals, towns: towns };''',
'''  for (var k = 0; k < townCount && k < plains.length; k++) {
    towns[plains[k]] = { name: townDefs[k].name, militia: townDefs[k].militia };
  }
  return { shape: { cols: width, rows: height }, capitals: capitals, towns: towns };''',
    'random-layout-towns')

# ---------------------------------------------------------------- board geometry
rep('''function neighbors(id) {
  var p = parseId(id), out = [];
  var dc = [[1,0],[-1,0],[0,1],[0,-1]];
  for (var i = 0; i < dc.length; i++) {
    var c = p.col + dc[i][0], r = p.row + dc[i][1];
    if (c >= 0 && c < 6 && r >= 1 && r <= 5) out.push(tileId(c, r));
  }
  return out;
}''',
'''// The board in play is whichever shape its own tiles form: 7x7 for v1.1,
// 6x5 for a v1.0 game loaded from an old share code.
function shapeFromTiles(tiles) {
  var cols = 0, rows = 0;
  for (var id in tiles) {
    var p = parseId(id);
    if (p.col + 1 > cols) cols = p.col + 1;
    if (p.row > rows) rows = p.row;
  }
  return { cols: cols, rows: rows };
}
function boardShape() {
  if (S && S.tiles && Object.keys(S.tiles).length) return shapeFromTiles(S.tiles);
  if (S && S.layout && S.layout.shape) return S.layout.shape;
  return V11_SHAPE;
}
function neighbors(id) {
  var p = parseId(id), out = [];
  var sh = boardShape();
  var dc = [[1,0],[-1,0],[0,1],[0,-1]];
  for (var i = 0; i < dc.length; i++) {
    var c = p.col + dc[i][0], r = p.row + dc[i][1];
    if (c >= 0 && c < sh.cols && r >= 1 && r <= sh.rows) out.push(tileId(c, r));
  }
  return out;
}''',
    'neighbors')

# ---------------------------------------------------------------- treasures
rep('''  var count = Math.min(eligible.length, 2 + (Math.random() < 0.5 ? 1 : 0));''',
    '''  var base = (layout && layout.shape && layout.shape.cols === 7) ? 3 : 2;
  var count = Math.min(eligible.length, base + (Math.random() < 0.5 ? 1 : 0));''',
    'treasure-count')

# ---------------------------------------------------------------- newState
rep('''  var useLayout = layout ? cloneLayout(layout) : randomLayout();''',
    '''  var useLayout = layout ? cloneLayout(layout) : randomLayout(V11_SHAPE);
  if (!useLayout.shape) useLayout.shape = { cols: 6, rows: 5 }; // v1.0 layout''',
    'newstate-layout')

rep('''    useLayout = fixedLayout();''', '''    useLayout = fixedLayout(useLayout.shape);''', 'newstate-fallback')

rep('''  for (var r = 1; r <= 5; r++) {
    for (var c = 0; c < 6; c++) {
      var id = tileId(c, r);
      var t = { id: id, terrain: "plains", name: "", owner: null, armies: 0, immobile: 0, acquiredPly: 0, capitalSide: null, treasure: null };''',
'''  var shape = useLayout.shape;
  for (var r = 1; r <= shape.rows; r++) {
    for (var c = 0; c < shape.cols; c++) {
      var id = tileId(c, r);
      var t = { id: id, terrain: "plains", name: "", owner: null, armies: 0, immobile: 0, acquiredPly: 0, capitalSide: null, militia: 0, treasure: null };''',
    'newstate-loops')

rep('''      if (useLayout.towns[id]) { t.terrain = "town"; t.name = useLayout.towns[id].name; t.owner = "neutral"; t.armies = useLayout.towns[id].militia; }''',
    '''      if (useLayout.towns[id]) { t.terrain = "town"; t.name = useLayout.towns[id].name; t.owner = "neutral"; t.militia = useLayout.towns[id].militia; t.armies = t.militia; }''',
    'newstate-towns')

# ---------------------------------------------------------------- militia helpers
rep('''function movable(t) { return Math.max(0, t.armies - t.immobile); }''',
'''function movable(t) { return Math.max(0, t.armies - t.immobile); }
// A town's militia is its own garrison: while any is left it fights instead
// of the owner's stack (v1.1 town growth, and the engine's rule).
function defenseOf(t) {
  if (t && t.terrain === "town" && t.militia > 0) return t.militia;
  return t ? t.armies : 0;
}
function applyDefenseLoss(t, n) {
  if (t.terrain === "town" && t.militia > 0) {
    t.militia = Math.max(0, t.militia - n);
    if (t.owner === "neutral") t.armies = t.militia;
    return;
  }
  t.armies -= n;
}
// v1.1 town growth: at the start of every third turn (ply 3, 6, 9 ...), every
// town on the board adds one militia, capped at TOWN_GROWTH_MAX. A v1.0 6x5
// game keeps its old rules, so growth applies to 7x7 boards only.
function growTownsIfDue() {
  if (boardShape().cols !== 7) return [];
  if (S.ply % TOWN_GROWTH_TURNS) return [];
  var grown = [];
  for (var id in S.tiles) {
    var t = S.tiles[id];
    if (t.terrain !== "town") continue;
    if (t.militia >= TOWN_GROWTH_MAX) continue;
    t.militia += 1;
    if (t.owner === "neutral") t.armies = t.militia;
    grown.push((t.name || id) + " " + t.militia);
  }
  if (grown.length) {
    logLine("note", "Town growth — every third turn: " + grown.join(", ") + " militia.");
  }
  return grown;
}''',
    'militia-helpers')

# ---------------------------------------------------------------- combat
rep('''  var atkArmies = assaultAtk(a);
  var defArmies = to.armies;''',
    '''  var atkArmies = assaultAtk(a);
  var defArmies = defenseOf(to);''', 'combat-def')

rep('''    var defLoss = Math.min(defArmies, assaultLoss(margin));
    to.armies -= defLoss;
    if (to.armies <= 0) {''',
    '''    var defLoss = Math.min(defArmies, assaultLoss(margin));
    applyDefenseLoss(to, defLoss);
    var defLeft = defenseOf(to);
    if (defLeft <= 0) {''', 'combat-loss')

rep('''    logLine("battle", head + " Won by " + margin + " — " + defName + " loses " + defLoss + " but holds " + a.to + " with " + to.armies + " left.");''',
    '''    logLine("battle", head + " Won by " + margin + " — " + defName + " loses " + defLoss + " but holds " + a.to + " with " + defLeft + " left.");''',
    'combat-log')

rep('''    to.owner = a.side; to.armies = adv; to.immobile = adv; to.acquiredPly = S.ply;''',
    '''    to.owner = a.side; to.armies = adv; to.immobile = adv; to.acquiredPly = S.ply; to.militia = 0;''',
    'combat-capture')

rep('''    if (assaultAtk(a) <= S.tiles[toId].armies) {
      logLine("battle", SIDE_NAME[side] + " breaks off the assault on " + label(toId) + " — " + S.tiles[toId].armies + " defenders still hold it.");''',
    '''    if (assaultAtk(a) <= defenseOf(S.tiles[toId])) {
      logLine("battle", SIDE_NAME[side] + " breaks off the assault on " + label(toId) + " — " + defenseOf(S.tiles[toId]) + " defenders still hold it.");''',
    'combat-breakoff')

rep('''  var isAttack = to.armies > 0 && to.owner !== side;''',
    '''  var isAttack = defenseOf(to) > 0 && to.owner !== side;''', 'doMove-isAttack')

# ---------------------------------------------------------------- turn flow
rep('''  S.turn = other(side);
  S.ply += 1;
  // The incoming side's armies are all fresh.''',
    '''  S.turn = other(side);
  S.ply += 1;
  growTownsIfDue();
  // The incoming side's armies are all fresh.''', 'endply-growth')

# ---------------------------------------------------------------- AI strength
rep('''      if (nt.armies > 0 && nt.owner !== side) {
        var help = 0, helpId = null;''',
    '''      if (defenseOf(nt) > 0 && nt.owner !== side) {
        var help = 0, helpId = null;''', 'ai-target1')
rep('''        if (myCount + help > nt.armies && (!target || nt.armies < S.tiles[target].armies)) { target = n; supportId = helpId; }''',
    '''        if (myCount + help > defenseOf(nt) && (!target || defenseOf(nt) < defenseOf(S.tiles[target]))) { target = n; supportId = helpId; }''',
    'ai-target2')
rep('''      if (nt.armies > 0 && nt.owner !== side) return; // don't suicide into defenders''',
    '''      if (defenseOf(nt) > 0 && nt.owner !== side) return; // don't suicide into defenders''',
    'ai-target3')

# ---------------------------------------------------------------- render
rep('''  for (var r = 1; r <= 5; r++) {
    for (var c = 0; c < 6; c++) {
      var id = tileId(c, r), t = S.tiles[id];''',
'''  var shape = boardShape();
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
  for (var r = 1; r <= shape.rows; r++) {
    for (var c = 0; c < shape.cols; c++) {
      var id = tileId(c, r), t = S.tiles[id];''',
    'render-loops')

rep('''      var armies = t.armies > 0 ? '<span class="armies ' + t.owner + '">' + t.armies + "</span>" : "";''',
    '''      // A town always shows its militia: it is the town's own garrison and the
      // number the growth rule moves. The army badge is only drawn when it says
      // something different (a stack held at the town).
      var militia = (t.terrain === "town" && t.militia > 0)
        ? '<span class="militia" title="town militia: it defends before the stack">⚔' + t.militia + "</span>" : "";
      var armies = (t.armies > 0 && !(t.terrain === "town" && t.militia === t.armies))
        ? '<span class="armies ' + t.owner + (militia ? " stacked" : "") + '">' + t.armies + "</span>" : "";''',
    'render-militia-badge')

rep('''        '<span class="tname">' + (t.name || treasureLabel(t)) + "</span>" + ready + armies + "</button>";''',
    '''        '<span class="tname">' + (t.name || treasureLabel(t)) + "</span>" + ready + armies + militia + "</button>";''',
    'render-militia-html')

# ---------------------------------------------------------------- legal / payload
rep('''      moves.push({ from: id, to: n, maxArmies: movable(t), attack: S.tiles[n].armies > 0 && S.tiles[n].owner !== side });''',
    '''      moves.push({ from: id, to: n, maxArmies: movable(t), attack: defenseOf(S.tiles[n]) > 0 && S.tiles[n].owner !== side });''',
    'legal-attack')

rep('''    tiles[id] = { terrain: t.terrain, name: t.name, owner: t.owner, armies: t.armies, ready: movable(t), treasure: t.treasure ? { kind: t.treasure.kind, bonus: t.treasure.bonus } : null };''',
    '''    tiles[id] = { terrain: t.terrain, name: t.name, owner: t.owner, armies: t.armies, militia: t.militia || 0, defenders: defenseOf(t), ready: movable(t), treasure: t.treasure ? { kind: t.treasure.kind, bonus: t.treasure.bonus } : null };''',
    'payload-tiles')

rep('''    game: "pocket-conquest",''', '''    game: "pocket-conquest",
    version: VERSION,''', 'payload-version')

# ---------------------------------------------------------------- share codes
rep('''function encodeState() {
  var slim = { v: 2, layout: S.layout ? cloneLayout(S.layout) : fixedLayout(), gold: S.gold, turn: S.turn, ply: S.ply, winner: S.winner, tiles: {}, treasure: {} };
  Object.keys(S.tiles).forEach(function (id) {
    var t = S.tiles[id];
    slim.tiles[id] = [t.owner, t.armies, t.acquiredPly];
    if (t.treasure) slim.treasure[id] = { kind: t.treasure.kind, bonus: t.treasure.bonus };
  });
  var json = JSON.stringify(slim);
  var b64 = btoa(unescape(encodeURIComponent(json))).replace(/\\+/g, "-").replace(/\\//g, "_").replace(/=+$/, "");
  return "PC1." + b64;
}
function decodeState(code) {
  code = code.trim();
  if (code.indexOf("PC1.") !== 0 && code.indexOf("PC2.") !== 0) throw new Error("That doesn't look like a Pocket Conquest code (it should start with PC1.).");
  var b64 = code.slice(4).replace(/-/g, "+").replace(/_/g, "/");
  while (b64.length % 4) b64 += "=";
  var slim = JSON.parse(decodeURIComponent(escape(atob(b64))));
  if (!slim.tiles || !slim.gold) throw new Error("Code is incomplete.");
  var layoutForGame = (slim.v >= 2 && slim.layout) ? slim.layout : fixedLayout();
  var fresh = newState(layoutForGame);''',
'''function encodeState() {
  var shape = boardShape();
  var legacy = shape.cols === 6 && shape.rows === 5; // a v1.0 game keeps the old format
  var slim = legacy
    ? { v: 2, layout: S.layout ? cloneLayout(S.layout) : fixedLayout(V10_SHAPE), gold: S.gold, turn: S.turn, ply: S.ply, winner: S.winner, tiles: {}, treasure: {} }
    : { v: 3, shape: { cols: shape.cols, rows: shape.rows }, layout: S.layout ? cloneLayout(S.layout) : fixedLayout(shape), gold: S.gold, turn: S.turn, ply: S.ply, winner: S.winner, tiles: {}, treasure: {} };
  Object.keys(S.tiles).forEach(function (id) {
    var t = S.tiles[id];
    slim.tiles[id] = legacy ? [t.owner, t.armies, t.acquiredPly] : [t.owner, t.armies, t.acquiredPly, t.militia || 0];
    if (t.treasure) slim.treasure[id] = { kind: t.treasure.kind, bonus: t.treasure.bonus };
  });
  var json = JSON.stringify(slim);
  var b64 = btoa(unescape(encodeURIComponent(json))).replace(/\\+/g, "-").replace(/\\//g, "_").replace(/=+$/, "");
  return (legacy ? "PC1." : "PC3.") + b64;
}
function decodeState(code) {
  code = code.trim();
  if (code.indexOf("PC1.") !== 0 && code.indexOf("PC2.") !== 0 && code.indexOf("PC3.") !== 0) throw new Error("That doesn't look like a Pocket Conquest code (it should start with PC1. or PC3.).");
  var b64 = code.slice(4).replace(/-/g, "+").replace(/_/g, "/");
  while (b64.length % 4) b64 += "=";
  var slim = JSON.parse(decodeURIComponent(escape(atob(b64))));
  if (!slim.tiles || !slim.gold) throw new Error("Code is incomplete.");
  // Shape: named in a PC3 code; otherwise inferred from the code's own tiles,
  // and an old code with no tiles at all is the v1.0 fixed board.
  var shape = slim.shape;
  if (!shape || !shape.cols || !shape.rows) {
    var probe = {};
    Object.keys(slim.tiles).forEach(function (id) { probe[id] = 1; });
    shape = shapeFromTiles(probe);
    if (!shape.cols || !shape.rows) shape = { cols: 6, rows: 5 };
  }
  var layoutForGame = (slim.v >= 2 && slim.layout) ? slim.layout : fixedLayout(shape);
  layoutForGame.shape = { cols: shape.cols, rows: shape.rows };
  var fresh = newState(layoutForGame);''',
    'share-encode-decode')

rep('''      fresh.tiles[id].immobile = 0; // incoming side is fresh''',
    '''      fresh.tiles[id].immobile = 0; // incoming side is fresh
      fresh.tiles[id].militia = a[3] !== undefined
        ? (a[3] | 0)
        : (fresh.tiles[id].terrain === "town" && a[0] === "neutral" ? (a[1] | 0) : 0);''',
    'share-decode-militia')

rep('''  fresh.log = [{ ply: fresh.ply, side: fresh.turn, kind: "note", text: "Game loaded from a share code. " + SIDE_NAME[fresh.turn] + " to move." }];''',
    '''  fresh.log = [{ ply: fresh.ply, side: fresh.turn, kind: "note", text: "Game loaded from a share code (" + VERSION + ", " + shape.cols + "x" + shape.rows + "). " + SIDE_NAME[fresh.turn] + " to move." }];''',
    'share-decode-log')

rep('''          <textarea id="friendIn" placeholder="PC1.…"></textarea>''',
    '''          <textarea id="friendIn" placeholder="PC1.… or PC3.…"></textarea>''', 'friend-placeholder')

# ---------------------------------------------------------------- rules prose
rep('''            <li><b>Setup:</b> the capitals and towns are placed randomly each new game — the hills stay where they are (B1, C2, D4, F1, A5).</li>''',
    '''            <li><b>Board:</b> 7 columns (A–G) by 7 rows (1–7) — 49 tiles. A v1.0 share code still loads its 6×5 board unchanged.</li>
            <li><b>Setup:</b> the capitals and towns are placed randomly each new game — the hills stay where they are (B1, C2, D4, F1, A5, D6, G3). One capital starts in rows 1–2 and the other in rows 6–7, never closer than 5 tiles apart and never on a hill. Four towns: Northford, Crossroads, Southmere and Millbrook, starting with 1, 2, 1 and 1 militia.</li>''',
    'rules-setup')

rep('''            <li><b>Treasures:</b> 2 or 3 plains tiles per board hold a treasure''',
    '''            <li><b>Treasures:</b> 3 or 4 plains tiles per board hold a treasure (2 or 3 in a v1.0 6×5 game)''',
    'rules-treasures')

rep('''            <li><b>Income</b> lands at the end of your turn: capital 5, each town 4, every other tile you hold 2 — including tiles you've left empty. Held territory pays until someone takes it from you.</li>
            <li>Neutral town militia never rebuilds — a determined assault can wear Crossroads down in a single turn.</li>''',
'''            <li><b>Town growth:</b> at the start of every third turn (turns 3, 6, 9 …) every town on the board adds 1 militia, up to 4. Paper-playable: put one more token on each town. A town's militia fights before the owner's stack, so a grown town is a real obstacle — and a town you take keeps growing its militia back.</li>
            <li><b>Income</b> lands at the end of your turn: capital 5, each town 4, every other tile you hold 2 — including tiles you've left empty. Held territory pays until someone takes it from you.</li>''',
    'rules-growth')

OUT.write_text(text, encoding="utf-8")
print(f"OK: {len(edits)} edits applied")
print("size:", len(text), "bytes")

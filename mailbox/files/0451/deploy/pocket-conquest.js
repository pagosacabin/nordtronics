/* Pocket Conquest 0.9-alpha — Game Logic Module */
/* Modern isometric board: painterly tiles, neon edges, cloud fog, pinch zoom/pan */

// ===== CONSTANTS =====
const VERSION = "0.9-alpha";
const COLS = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T"];
const SIDE_NAME = { nord: "Nordhold", ember: "Ember Court" };
const FACTION = {
  nord: { capital: "Nordkeep", color: "#00ffff" },
  ember: { capital: "Emberhold", color: "#ff6600" }
};
const TERRAINS = ["plains","hills","forest","town","capital","water"];
const ARMY_COST = 5;
const TECH_ORDER = ["smithing","fortification","logistics","banking","siege","cartography"];
const TECHS = {
  smithing: { name: "Smithing", cost: 10, blurb: "+1 to your assault rolls" },
  fortification: { name: "Fortification", cost: 10, blurb: "+1 to your defense rolls" },
  logistics: { name: "Logistics", cost: 15, blurb: "Stacks move 2 tiles (cannot attack on 2-tile move)" },
  banking: { name: "Banking", cost: 15, blurb: "Each town you own pays 5 gold instead of 4" },
  siege: { name: "Siege", cost: 10, blurb: "+2 assault vs towns and capitals" },
  cartography: { name: "Cartography", cost: 10, blurb: "Reveal enemy capital and all fixed terrain" }
};

// Fog states
const FOG_UNEXPLORED = 0;
const FOG_DISCOVERED = 1;
const FOG_VISIBLE = 2;

// Tile image map (uses existing art assets)
const TILE_IMAGES = {
  plains: "art/tile-plains.webp",
  hills: "art/tile-hills.webp",
  forest: "art/forest-tile.webp",
  town: "art/tile-town.webp",
  capital: "art/tile-capital-nord.webp",  // default, overridden per faction
  water: "art/tile-plains.webp"  // fallback
};

// ===== STATE =====
let S = null;
let ui = {
  sel: null, busy: false, locked: false, assault: false,
  drama: [], dramaEnabled: true, researchConfirm: null,
  undoStack: [], junoGameId: null, agentUrl: "", junoUrl: "",
  fogOn: true, animOn: true, soundOn: false,
  // Pan/zoom state
  scale: 1, panX: 0, panY: 0,
  isPanning: false, lastTouchDist: 0, lastPanX: 0, lastPanY: 0
};

// ===== UTILITIES =====
const $ = (id) => document.getElementById(id);
const clamp = (v, min, max) => Math.max(min, Math.min(max, v));
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
const rand = (n) => Math.floor(Math.random() * n);
const randRange = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;

// ===== BOARD GEOMETRY =====
function tileId(col, row) { return COLS[col] + row; }
function parseId(id) { return { c: COLS.indexOf(id[0]), r: parseInt(id.slice(1)) - 1 }; }
function neighbors(id) {
  const {c,r} = parseId(id);
  const out = [];
  if (c > 0) out.push(tileId(c-1, r+1));
  if (c < boardShape().cols-1) out.push(tileId(c+1, r+1));
  if (r > 0) out.push(tileId(c, r));
  if (r < boardShape().rows-1) out.push(tileId(c, r+2));
  return out;
}
function manhattan(a, b) {
  const A = parseId(a), B = parseId(b);
  const dx = B.c - A.c, dy = B.r - A.r;
  return Math.abs(dx) + Math.abs(dy) + Math.abs(dx + dy);
}
function boardShape() {
  const size = parseInt(localStorage.getItem("pc_boardSize") || "7");
  return { cols: size, rows: size };
}

// ===== FOG SYSTEM =====
function initFog(shape) {
  const total = shape.cols * shape.rows;
  return { nord: new Array(total).fill(FOG_UNEXPLORED), ember: new Array(total).fill(FOG_UNEXPLORED) };
}
function fogIndex(id, shape) {
  const {c,r} = parseId(id);
  return r * shape.cols + c;
}
function getFog(side, id) {
  if (!S.fog) return FOG_VISIBLE;
  const idx = fogIndex(id, boardShape());
  return S.fog[side][idx] || FOG_UNEXPLORED;
}
function setFog(side, id, state) {
  if (!S.fog) return;
  const idx = fogIndex(id, boardShape());
  if (state > S.fog[side][idx]) S.fog[side][idx] = state;
}
function revealArea(side, centerId, range) {
  const shape = boardShape();
  const center = parseId(centerId);
  for (let r = 0; r < shape.rows; r++) {
    for (let c = 0; c < shape.cols; c++) {
      const id = tileId(c, r+1);
      const dist = manhattan(centerId, id);
      if (dist <= range) setFog(side, id, FOG_VISIBLE);
      else if (dist <= range + 1 && getFog(side, id) === FOG_UNEXPLORED) setFog(side, id, FOG_DISCOVERED);
    }
  }
}

// ===== GAME INIT =====
function newGame() {
  const shape = boardShape();
  const tiles = {};

  for (let r = 0; r < shape.rows; r++) {
    for (let c = 0; c < shape.cols; c++) {
      const id = tileId(c, r+1);
      let terrain = "plains";
      const randVal = Math.random();

      if (c === 0 && r === 0) { terrain = "capital"; }
      else if (c === shape.cols-1 && r === shape.rows-1) { terrain = "capital"; }
      else if ((c === 2 && r === 2) || (c === shape.cols-3 && r === shape.rows-3)) { terrain = "town"; }
      else if (randVal < 0.08) { terrain = "mountain"; }
      else if (randVal < 0.14) { terrain = "water"; }
      else if (randVal < 0.28) { terrain = "forest"; }
      else if (randVal < 0.45) { terrain = "hills"; }
      else { terrain = "plains"; }

      tiles[id] = { terrain, name: "", owner: null, armies: 0, militia: 0, immobile: 0, spent: 0, treasure: null, camp: false, barbarians: 0, mapped: {} };
    }
  }

  const nordCap = tileId(0, 1);
  const emberCap = tileId(shape.cols-1, shape.rows);
  tiles[nordCap] = { ...tiles[nordCap], terrain: "capital", name: FACTION.nord.capital, owner: "nord", armies: 3, capitalSide: "nord" };
  tiles[emberCap] = { ...tiles[emberCap], terrain: "capital", name: FACTION.ember.capital, owner: "ember", armies: 3, capitalSide: "ember" };

  tiles[tileId(1, 1)] = { ...tiles[tileId(1, 1)], owner: "nord", armies: 2 };
  tiles[tileId(shape.cols-2, shape.rows-1)] = { ...tiles[tileId(shape.cols-2, shape.rows-1)], owner: "ember", armies: 2 };

  let treasureCount = shape.cols >= 8 ? 4 : 3;
  const plainTiles = Object.keys(tiles).filter(id => tiles[id].terrain === "plains" && manhattan(id, nordCap) > 3 && manhattan(id, emberCap) > 3);
  for (let i = 0; i < treasureCount && plainTiles.length; i++) {
    const idx = rand(plainTiles.length);
    const id = plainTiles.splice(idx, 1)[0];
    const kinds = ["gold","armies","relic"];
    const kind = kinds[rand(kinds.length)];
    tiles[id].treasure = { kind, bonus: kind === "relic" ? (rand(2) ? "attack" : "defense") : null };
  }

  if (shape.cols >= 7) {
    const campTiles = [tileId(2, shape.rows-2), tileId(shape.cols-3, 1)];
    campTiles.forEach(id => { if (tiles[id] && tiles[id].terrain === "plains") { tiles[id].camp = true; tiles[id].barbarians = randRange(2,4); } });
  }

  S = {
    tiles, turn: "nord", ply: 1,
    gold: { nord: 5, ember: 5 },
    techs: { nord: [], ember: [] },
    fog: ui.fogOn ? initFog(shape) : null,
    fogOn: ui.fogOn,
    winner: null
  };

  if (ui.fogOn) {
    revealArea("nord", nordCap, 2);
    revealArea("ember", emberCap, 2);
  }

  ui.sel = null; ui.busy = false; ui.locked = false; ui.assault = false; ui.drama = []; ui.undoStack = [];
  ui.scale = 1; ui.panX = 0; ui.panY = 0;
  render();
  showScreen("screenPlay");
}

function resetGame() { newGame(); }

// ===== RENDER =====
function render() {
  renderBoard();
  renderHeraldicPanels();
  renderContextPanel();
  renderControls();
  updateVersionStamp();
}

function renderBoard() {
  const shape = boardShape();
  const human = "nord";
  const grid = $("#tileGrid");
  const stage = $("#boardStage");
  const base = $("#boardBase");
  const fogLayer = $("#fogLayer");

  base.style.width = `calc(var(--tile-w) * ${shape.cols})`;
  base.style.height = `calc(var(--tile-h) * ${shape.rows})`;

  let html = "";
  for (let r = 0; r < shape.rows; r++) {
    html += '<div class="tile-row">';
    for (let c = 0; c < shape.cols; c++) {
      const id = tileId(c, r+1);
      const t = S.tiles[id];
      const fog = getFog(human, id);
      const isFogUnexplored = fog === FOG_UNEXPLORED;
      const isFogDiscovered = fog === FOG_DISCOVERED;

      let classes = "tile";
      classes += " " + t.terrain;
      if (t.owner) classes += " " + t.owner;
      if (t.treasure) classes += " treasure";
      if (t.camp) classes += " camp";
      if (isFogUnexplored) classes += " fog-unexplored";
      else if (isFogDiscovered) classes += " fog-discovered";
      if (id === ui.sel) classes += " selected";

      // Get tile image
      let imgSrc = TILE_IMAGES[t.terrain] || TILE_IMAGES.plains;
      if (t.terrain === "capital") {
        imgSrc = t.capitalSide === "nord" ? "art/tile-capital-nord.webp" : "art/tile-capital-ember.webp";
      }

      html += `<div class="${classes}" data-tile="${id}" tabindex="0" role="button" aria-label="${id}, ${t.terrain}${t.owner ? ", " + SIDE_NAME[t.owner] : ""}${t.armies ? ", " + t.armies + " armies" : ""}" style="--tile-img: url('${imgSrc}')">
        <div class="tile-top" style="background-image: var(--tile-img)"></div>
        <div class="tile-side"></div>
        <div class="tile-entities" id="entities-${id}"></div>
      </div>`;
    }
    html += '</div>';
  }
  grid.innerHTML = html;

  // Attach handlers
  grid.querySelectorAll(".tile").forEach(el => {
    el.addEventListener("click", () => onTileTap(el.dataset.tile));
    el.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); onTileTap(el.dataset.tile); } });
  });

  renderEntities();
  renderFogBanks();
  updateBoardTransform();
}

function renderEntities() {
  const shape = boardShape();
  const human = "nord";
  Object.keys(S.tiles).forEach(id => {
    const t = S.tiles[id];
    const fog = getFog(human, id);
    const container = $("#entities-" + id);
    if (!container) return;
    if (fog === FOG_UNEXPLORED) { container.innerHTML = ""; return; }

    let html = "";
    const isDiscovered = fog === FOG_DISCOVERED;
    const entityStyle = isDiscovered ? 'style="opacity:0.25; filter:grayscale(1) brightness(1.5);"' : "";

    if (t.armies > 0 && (fog === FOG_VISIBLE || t.owner === human)) {
      const side = t.owner || "neutral";
      const count = t.armies > 999 ? "999" : t.armies;
      html += `<div class="tile-entity army-marker ${side}" data-count="${count}" ${entityStyle}></div>`;
    }
    if (t.militia > 0 && (fog === FOG_VISIBLE || t.owner === human)) {
      html += `<div class="tile-entity army-marker neutral" data-count="${t.militia}" ${entityStyle} style="width:22px;height:22px;font-size:0.55rem;"></div>`;
    }
    if (t.treasure && fog === FOG_VISIBLE) {
      html += `<div class="tile-entity treasure-marker" ${entityStyle} title="${t.treasure.kind}${t.treasure.bonus ? ' ('+t.treasure.bonus+')' : ''}"></div>`;
    }
    container.innerHTML = html;
  });
}

function renderFogBanks() {
  const fogLayer = $("#fogLayer");
  if (!ui.fogOn || !S.fog) { fogLayer.innerHTML = ""; return; }

  const shape = boardShape();
  const human = "nord";
  const tileW = parseInt(getComputedStyle(document.documentElement).getPropertyValue("--tile-w")) || 96;
  const tileH = parseInt(getComputedStyle(document.documentElement).getPropertyValue("--tile-h")) || 48;

  let html = "";
  for (let r = 0; r < shape.rows; r += 2) {
    for (let c = 0; c < shape.cols; c += 2) {
      const id = tileId(c, r+1);
      if (getFog(human, id) === FOG_UNEXPLORED) {
        const x = c * tileW + tileW/2 + randRange(-12,12);
        const y = r * tileH + tileH/2 + randRange(-10,10);
        const size = randRange(120, 220);
        const type = rand(5);
        if (type === 0) {
          html += `<div class="fog-bank" style="left:${x}px; top:${y}px; width:${size}px; height:${size*0.6}px; animation-delay:${rand(10)}s;"></div>`;
        } else if (type === 1) {
          html += `<div class="fog-bank heavy" style="left:${x}px; top:${y}px; width:${size*1.3}px; height:${size*0.9}px; animation-delay:${rand(15)}s;"></div>`;
        } else if (type === 2) {
          html += `<div class="fog-cloud-bank" style="left:${x}px; top:${y}px; width:${size*1.6}px; height:${size}px; animation-delay:${rand(10)}s;"></div>`;
        } else if (type === 3) {
          html += `<div class="fog-bank heavy" style="left:${x}px; top:${y}px; width:${size*1.5}px; height:${size}px; animation-delay:${rand(20)}s;"></div>`;
        } else {
          html += `<div class="fog-cloud-bank" style="left:${x}px; top:${y}px; width:${size*2}px; height:${size*1.3}px; animation-delay:${rand(20)}s;"></div>`;
        }
      }
    }
  }
  fogLayer.innerHTML = html;
}

function updateBoardTransform() {
  const stage = $("#boardStage");
  const viewport = $("#boardViewport");
  const vRect = viewport.getBoundingClientRect();
  const shape = boardShape();
  const tileW = parseInt(getComputedStyle(document.documentElement).getPropertyValue("--tile-w")) || 96;
  const tileH = parseInt(getComputedStyle(document.documentElement).getPropertyValue("--tile-h")) || 48;
  const boardW = shape.cols * tileW;
  const boardH = shape.rows * tileH;

  // Fit board to viewport with padding
  const fitScale = Math.min(vRect.width / (boardW * 1.15), vRect.height / (boardH * 1.25));
  const totalScale = fitScale * ui.scale;

  stage.style.transform = `rotateX(58deg) rotateZ(-45deg) scale(${totalScale}) translate(${ui.panX}px, ${ui.panY}px)`;
}

function renderHeraldicPanels() {
  const n = sideStats("nord"), e = sideStats("ember");
  const human = "nord";

  const nordActive = S.turn === "nord" && !S.winner;
  const nordHtml = `
    <div class="panel-header">
      <div class="panel-crest nord" aria-hidden="true">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2 L2 7 L12 12 L22 7 L12 2 Z"/><path d="M2 17 L12 22 L22 17"/><path d="M2 12 L12 17 L22 12"/></svg>
      </div>
      <div class="panel-title">
        <div class="panel-name">${FACTION.nord.capital}</div>
        <div class="panel-turn" id="nordTurn">${nordActive ? "Your Turn" : "Waiting"}</div>
      </div>
    </div>
    <div class="panel-stats">
      <div class="stat"><div class="stat-value">${S.gold.nord}</div><div class="stat-label">Gold</div></div>
      <div class="stat"><div class="stat-value">${n.tiles}</div><div class="stat-label">Tiles</div></div>
      <div class="stat"><div class="stat-value">${n.armies}</div><div class="stat-label">Armies</div></div>
    </div>
  `;
  $("#nordPanel").innerHTML = nordHtml;
  $("#nordPanel").classList.toggle("active-turn", nordActive);

  const emberActive = S.turn === "ember" && !S.winner;
  const emberHtml = `
    <div class="panel-header">
      <div class="panel-title">
        <div class="panel-name">${FACTION.ember.capital}</div>
        <div class="panel-turn" id="emberTurn">${emberActive ? "Opponent Turn" : "Waiting"}</div>
      </div>
      <div class="panel-crest ember" aria-hidden="true">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8.5 14.5 A2.5 2.5 0 0 0 11 12 A2.5 2.5 0 0 1 13.5 14.5"/><path d="M15.5 14.5 A2.5 2.5 0 0 0 18 12 A2.5 2.5 0 0 1 20.5 14.5"/><path d="M12 17.5 A4.5 4.5 0 0 1 7.5 13 A4.5 4.5 0 0 0 16.5 13 A4.5 4.5 0 0 1 12 17.5"/></svg>
      </div>
    </div>
    <div class="panel-stats">
      <div class="stat"><div class="stat-value">${S.gold.ember}</div><div class="stat-label">Gold</div></div>
      <div class="stat"><div class="stat-value">${e.tiles}</div><div class="stat-label">Tiles</div></div>
      <div class="stat"><div class="stat-value">${e.armies}</div><div class="stat-label">Armies</div></div>
    </div>
  `;
  $("#emberPanel").innerHTML = emberHtml;
  $("#emberPanel").classList.toggle("active-turn", emberActive);
}

function sideStats(side) {
  let tiles = 0, armies = 0;
  Object.values(S.tiles).forEach(t => {
    if (t.owner === side) { tiles++; armies += t.armies + (t.militia || 0); }
  });
  return { tiles, armies };
}

function renderContextPanel() {
  if (!ui.sel) { hideContextPanel(); return; }
  const t = S.tiles[ui.sel];
  if (!t) { hideContextPanel(); return; }

  const human = "nord";
  const fog = getFog(human, ui.sel);
  if (fog === FOG_UNEXPLORED) { hideContextPanel(); return; }

  const panel = $("#contextPanel");
  const icon = $("#contextIcon");
  const nameEl = $("#contextName");
  const terrainEl = $("#contextTerrain");
  const actions = $("#contextActions");

  let iconHtml = "", iconBg = "";
  if (t.terrain === "capital") { iconHtml = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2 L2 7 L12 12 L22 7 L12 2 Z"/><path d="M2 17 L12 22 L22 17"/></svg>'; iconBg = t.capitalSide === "nord" ? "linear-gradient(135deg, var(--nord-blue), var(--nord-cyan))" : "linear-gradient(135deg, var(--ember-red), var(--ember-orange))"; }
  else if (t.terrain === "town") { iconHtml = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="9" width="18" height="12" rx="2"/><path d="M12 9v-4"/></svg>'; iconBg = "linear-gradient(135deg, #ffaa00, #ff8800)"; }
  else if (t.terrain === "forest") { iconHtml = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 3 L7 10 L10 10 L5.5 16 L18.5 16 L14 10 L17 10 Z"/></svg>'; iconBg = "linear-gradient(135deg, #00aa44, #006622)"; }
  else if (t.terrain === "hills") { iconHtml = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M4 18 Q12 6 20 18"/></svg>'; iconBg = "linear-gradient(135deg, #66aa44, #448822)"; }
  else if (t.terrain === "water") { iconHtml = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M4 12 Q12 8 20 12 Q12 16 4 12"/></svg>'; iconBg = "linear-gradient(135deg, var(--nord-blue), var(--nord-cyan))"; }
  else { iconHtml = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="2" width="20" height="20" rx="2"/></svg>'; iconBg = "linear-gradient(135deg, #44aa33, #228811)"; }

  icon.innerHTML = iconHtml;
  icon.style.background = iconBg;
  nameEl.textContent = t.name || ui.sel;
  terrainEl.textContent = t.terrain.charAt(0).toUpperCase() + t.terrain.slice(1) + (t.owner ? ` · ${SIDE_NAME[t.owner]}` : "");

  let actionHtml = "";
  const isHumanTurn = S.turn === human && !S.winner && !ui.busy && !ui.assault;
  const movableArmies = t.owner === human ? Math.max(0, t.armies - (t.immobile || 0)) : 0;
  const reachable = isHumanTurn && movableArmies > 0 ? moveDestinations(ui.sel, human) : {};

  if (isHumanTurn) {
    if ((t.terrain === "capital" || t.terrain === "town") && t.owner === human && S.gold[human] >= ARMY_COST) {
      actionHtml += `<button class="action-btn primary" onclick="doBuild('${human}', '${ui.sel}', 1)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"/></svg>Build Army (${ARMY_COST}g)</button>`;
    }
    TECH_ORDER.forEach(tech => {
      if (!hasTech(human, tech) && canResearch(human, tech) && S.gold[human] >= TECHS[tech].cost) {
        actionHtml += `<button class="action-btn" onclick="doResearch('${human}', '${tech}')"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>${TECHS[tech].name} (${TECHS[tech].cost}g)</button>`;
      }
    });
  }

  if (t.armies > 0) {
    actionHtml += `<div class="action-btn" style="background:transparent; border:none; color:var(--text-muted); cursor:default; justify-content:flex-start;"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/></svg>Armies: ${t.armies}${t.militia ? " + " + t.militia + " militia" : ""}</div>`;
  }
  if (t.treasure) {
    actionHtml += `<div class="action-btn" style="background:transparent; border:none; color:var(--neon-gold); cursor:default; justify-content:flex-start;"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="8"/></svg>Treasure: ${t.treasure.kind}${t.treasure.bonus ? " (" + t.treasure.bonus + ")" : ""}</div>`;
  }
  if (t.camp) {
    actionHtml += `<div class="action-btn" style="background:transparent; border:none; color:var(--ember-orange); cursor:default; justify-content:flex-start;"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2L2 7l10 5 10-5-10-5z"/></svg>Barbarian Camp: ${t.barbarians} units</div>`;
  }

  actions.innerHTML = actionHtml || '<div style="padding:1rem; text-align:center; color:var(--text-muted);">No actions available</div>';
  panel.classList.add("active");
  panel.setAttribute("aria-hidden", "false");
}

function hideContextPanel() {
  const panel = $("#contextPanel");
  panel.classList.remove("active");
  panel.setAttribute("aria-hidden", "true");
}

function renderControls() {
  const isHumanTurn = S.turn === "nord" && !S.winner && !ui.busy && !ui.assault;
  const canUndo = ui.undoStack.length > 0;

  $("#btnMove").disabled = !isHumanTurn || !ui.sel;
  $("#btnAttack").disabled = !isHumanTurn || !ui.sel;
  $("#btnBuild").disabled = !isHumanTurn || !ui.sel;
  $("#btnResearch").disabled = !isHumanTurn;
  $("#btnUndo").disabled = !canUndo;
  $("#btnEndTurn").disabled = !isHumanTurn;

  $("#btnEndTurn").textContent = S.winner ? "Game Over" : ui.busy ? "Opponent Playing…" : "End Turn";
}

function updateVersionStamp() {
  const stamp = $(".version-stamp");
  if (stamp) stamp.textContent = "Pocket Conquest " + VERSION;
}

// ===== TILE INTERACTION =====
function onTileTap(id) {
  if (ui.busy || ui.locked || ui.assault) return;
  const t = S.tiles[id];
  if (!t) return;

  const human = "nord";
  const fog = getFog(human, id);

  if (fog === FOG_UNEXPLORED) return;

  if (ui.sel === id) {
    ui.sel = null;
    render();
    return;
  }

  if (ui.sel && S.turn === human && !S.winner) {
    const reachable = moveDestinations(ui.sel, human);
    if (reachable[id]) {
      const count = S.tiles[ui.sel].armies;
      doMove(human, ui.sel, id, count);
      return;
    }
  }

  ui.sel = id;
  render();
}

// ===== MOVEMENT & COMBAT =====
function moveDestinations(from, side) {
  const t = S.tiles[from];
  if (!t || t.owner !== side) return {};
  const movable = Math.max(0, t.armies - (t.immobile || 0));
  if (movable === 0) return {};

  const hasLogistics = hasTech(side, "logistics");
  const maxDist = hasLogistics ? 2 : 1;
  const visited = {};
  const queue = [{ id: from, dist: 0, path: [] }];

  while (queue.length) {
    const {id, dist, path} = queue.shift();
    if (dist > 0) visited[id] = dist;
    if (dist >= maxDist) continue;

    neighbors(id).forEach(nid => {
      if (visited[nid]) return;
      const nt = S.tiles[nid];
      if (!nt) return;
      if (nt.terrain === "mountain") return;
      if (nt.terrain === "water") return;
      if (nt.owner === side) {
        queue.push({ id: nid, dist: dist + 1, path: [...path, nid] });
      } else if (dist === 0) {
        visited[nid] = 1;
      } else if (dist === 1 && hasLogistics && nt.owner !== side) {
        visited[nid] = 2;
      }
    });
  }
  return visited;
}

function defenseOf(t) {
  let def = t.armies + (t.militia || 0);
  if (t.terrain === "hills") def += 1;
  if (hasTech(t.owner, "fortification")) def += 1;
  return def;
}

function attackOf(side, targetTile) {
  let atk = 0;
  const hasSmithing = hasTech(side, "smithing");
  const hasSiege = hasTech(side, "siege");
  if (hasSmithing) atk += 1;
  if (hasSiege && (targetTile.terrain === "town" || targetTile.terrain === "capital")) atk += 2;
  return atk;
}

function rollDice(n) { let sum = 0; for (let i=0;i<n;i++) sum += randRange(1,6); return sum; }

async function doMove(side, from, to, count) {
  const tFrom = S.tiles[from], tTo = S.tiles[to];
  if (!tFrom || tFrom.owner !== side || tFrom.armies < count) return false;

  saveUndo();

  const isAttack = tTo.owner && tTo.owner !== side;
  const reachable = moveDestinations(from, side);
  if (!reachable[to]) return false;

  tFrom.armies -= count;
  tFrom.spent = (tFrom.spent || 0) + count;
  if (tFrom.armies === 0) { tFrom.owner = null; tFrom.militia = 0; }

  if (isAttack) {
    ui.assault = true; ui.busy = true; render();
    await resolveAssault(side, from, to, count);
    ui.assault = false; ui.busy = false;
  } else {
    tTo.armies = (tTo.armies || 0) + count;
    tTo.owner = side;
    if (tTo.treasure) { claimTreasure(side, to); tTo.treasure = null; }
    if (tTo.terrain === "town" && tTo.owner !== side) { tTo.owner = side; }
  }

  render();
  checkVictory();
  return true;
}

async function resolveAssault(attacker, from, to, count) {
  const target = S.tiles[to];
  const defender = target.owner;
  let attArmies = count;
  let defArmies = target.armies + (target.militia || 0);
  const attBonus = attackOf(attacker, target);
  const defBonus = (target.terrain === "hills" ? 1 : 0) + (hasTech(defender, "fortification") ? 1 : 0);

  while (attArmies > 0 && defArmies > 0) {
    const attRoll = rollDice(attArmies) + attBonus;
    const defRoll = rollDice(defArmies) + defBonus;

    if (attRoll > defRoll) {
      const margin = attRoll - defRoll;
      const losses = 1 + Math.floor(margin / 3);
      defArmies = Math.max(0, defArmies - losses);
    } else {
      const margin = defRoll - attRoll;
      const losses = 1 + Math.floor(margin / 3);
      attArmies = Math.max(0, attArmies - losses);
    }
    await sleep(300);
    render();
  }

  if (defArmies === 0) {
    target.armies = attArmies;
    target.owner = attacker;
    target.militia = 0;
    target.spent = 0;
    if (target.treasure) { claimTreasure(attacker, to); target.treasure = null; }
  } else {
    target.armies = defArmies;
  }

  const src = S.tiles[from];
  src.armies -= count;
  src.spent = (src.spent || 0) + count;
  if (src.armies === 0) { src.owner = null; src.militia = 0; }
}

function claimTreasure(side, id) {
  const t = S.tiles[id].treasure;
  if (!t) return;
  if (t.kind === "gold") { S.gold[side] += 10; }
  else if (t.kind === "armies") { S.tiles[id].armies += 3; }
  else if (t.kind === "relic") { /* permanent bonus on tile */ }
}

function doBuild(side, atTile, count) {
  if (S.gold[side] < ARMY_COST * count) return false;
  const t = S.tiles[atTile];
  if (!t || (t.terrain !== "capital" && t.terrain !== "town") || t.owner !== side) return false;

  saveUndo();
  S.gold[side] -= ARMY_COST * count;
  t.armies = (t.armies || 0) + count;
  t.spent = (t.spent || 0) + count;
  render();
  return true;
}

function hasTech(side, tech) { return S.techs[side].includes(tech); }
function canResearch(side, tech) {
  if (hasTech(side, tech)) return false;
  if (tech === "cartography" && !capsFogInPlay()) return false;
  return true;
}
function doResearch(side, tech) {
  if (!canResearch(side, tech)) return false;
  if (S.gold[side] < TECHS[tech].cost) return false;

  saveUndo();
  S.gold[side] -= TECHS[tech].cost;
  S.techs[side].push(tech);
  ui.researchConfirm = null;
  render();
  return true;
}

function capsFogInPlay() { return ui.fogOn && S.tiles[FACTION.nord.capital] && getFog("nord", FACTION.nord.capital) !== FOG_VISIBLE; }

function incomeFor(side) {
  let inc = 0;
  Object.values(S.tiles).forEach(t => {
    if (t.owner !== side) return;
    if (t.terrain === "capital") inc += 5;
    else if (t.terrain === "town") inc += hasTech(side, "banking") ? 5 : 4;
    else inc += 2;
  });
  return inc;
}

function endPly() {
  const side = S.turn;
  S.gold[side] += incomeFor(side);
  Object.values(S.tiles).forEach(t => { t.spent = 0; t.immobile = 0; });
  Object.values(S.tiles).forEach(t => {
    if (t.terrain === "town" && t.owner === side && t.militia < 3) t.militia++;
  });
  Object.values(S.tiles).forEach(t => {
    if (t.camp && t.barbarians < 6 && rand(3) === 0) t.barbarians++;
  });

  S.turn = side === "nord" ? "ember" : "nord";
  S.ply++;
  ui.sel = null;

  render();

  if (S.turn === "ember" && !S.winner) {
    ui.busy = true; render();
    setTimeout(() => { aiTakeTurn("ember"); ui.busy = false; render(); }, 400);
  }
}

function checkVictory() {
  const nordCap = Object.keys(S.tiles).find(id => S.tiles[id].terrain === "capital" && S.tiles[id].capitalSide === "nord");
  const emberCap = Object.keys(S.tiles).find(id => S.tiles[id].terrain === "capital" && S.tiles[id].capitalSide === "ember");
  if (nordCap && S.tiles[nordCap].owner === "ember") { S.winner = "ember"; showVictory("ember"); }
  else if (emberCap && S.tiles[emberCap].owner === "nord") { S.winner = "nord"; showVictory("nord"); }
  const nordArmies = Object.values(S.tiles).filter(t => t.owner === "nord").reduce((s,t)=>s+t.armies,0);
  const emberArmies = Object.values(S.tiles).filter(t => t.owner === "ember").reduce((s,t)=>s+t.armies,0);
  if (nordArmies === 0) { S.winner = "ember"; showVictory("ember"); }
  else if (emberArmies === 0) { S.winner = "nord"; showVictory("nord"); }
}

function showVictory(winner) {
  const human = "nord";
  const won = winner === human;
  setTimeout(() => {
    alert(`${won ? "Victory! " : "Defeat. "}${SIDE_NAME[winner]} wins!`);
    newGame();
  }, 500);
}

function aiTakeTurn(side) {
  const myTiles = Object.keys(S.tiles).filter(id => S.tiles[id].owner === side);
  const buildSites = myTiles.filter(id => (S.tiles[id].terrain === "capital" || S.tiles[id].terrain === "town") && S.gold[side] >= ARMY_COST);
  if (buildSites.length && rand(3) < 2) {
    const site = buildSites[rand(buildSites.length)];
    doBuild(side, site, 1);
    if (S.gold[side] < ARMY_COST) { endPly(); return; }
  }

  for (const from of myTiles) {
    const t = S.tiles[from];
    if (t.armies < 2) continue;
    const targets = neighbors(from).filter(nid => S.tiles[nid]?.owner && S.tiles[nid].owner !== side);
    if (targets.length) {
      const to = targets[rand(targets.length)];
      doMove(side, from, to, t.armies);
      if (S.winner) return;
      endPly(); return;
    }
  }

  const movable = myTiles.filter(id => S.tiles[id].armies > (S.tiles[id].immobile || 0));
  if (movable.length) {
    const from = movable[rand(movable.length)];
    const reachable = moveDestinations(from, side);
    const targets = Object.keys(reachable).filter(id => !S.tiles[id].owner || S.tiles[id].owner === side);
    if (targets.length) {
      const to = targets[rand(targets.length)];
      doMove(side, from, to, S.tiles[from].armies);
      if (S.winner) return;
    }
  }

  endPly();
}

function saveUndo() {
  ui.undoStack.push(JSON.stringify({ tiles: S.tiles, gold: S.gold, turn: S.turn, ply: S.ply, techs: S.techs }));
  if (ui.undoStack.length > 20) ui.undoStack.shift();
}
function doUndo() {
  if (!ui.undoStack.length) return;
  const state = JSON.parse(ui.undoStack.pop());
  S.tiles = state.tiles; S.gold = state.gold; S.turn = state.turn; S.ply = state.ply; S.techs = state.techs;
  ui.sel = null; render();
}

// ===== SCREEN NAVIGATION =====
function showScreen(id) {
  document.querySelectorAll(".screen").forEach(s => s.classList.remove("active"));
  const screen = $("#" + id);
  if (screen) screen.classList.add("active");
  window.location.hash = id.replace("screen", "");
}

document.addEventListener("click", e => {
  const btn = e.target.closest("[data-screen]");
  if (btn) {
    const target = btn.dataset.screen;
    const load = btn.dataset.load;
    if (target === "screenPlay" && load) { loadGame(); }
    else { showScreen(target); }
  }
});

// ===== SETTINGS =====
$("#fogToggle").addEventListener("change", e => { ui.fogOn = e.target.checked; S.fogOn = ui.fogOn; if (ui.fogOn && !S.fog) S.fog = initFog(boardShape()); else if (!ui.fogOn) S.fog = null; render(); });
$("#animToggle").addEventListener("change", e => { ui.animOn = e.target.checked; });
$("#soundToggle").addEventListener("change", e => { ui.soundOn = e.target.checked; });
$("#boardSize").addEventListener("change", e => { localStorage.setItem("pc_boardSize", e.target.value.replace("x","")); newGame(); });
$("#opponent").addEventListener("change", e => { });

// ===== CONTROLS =====
$("#btnBuild").addEventListener("click", () => { if (ui.sel && S.turn === "nord") doBuild("nord", ui.sel, 1); });
$("#btnUndo").addEventListener("click", doUndo);
$("#btnEndTurn").addEventListener("click", endPly);

// ===== KEYBOARD =====
document.addEventListener("keydown", e => {
  if (e.key === "Escape") { ui.sel = null; hideContextPanel(); render(); }
  if (e.key === " ") { e.preventDefault(); if (S.turn === "nord" && !S.winner) endPly(); }
  if (e.key === "z" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); doUndo(); }
  if (e.key === "=" || e.key === "+") { ui.scale = clamp(ui.scale * 1.15, 0.4, 3); updateBoardTransform(); }
  if (e.key === "-" || e.key === "_") { ui.scale = clamp(ui.scale / 1.15, 0.4, 3); updateBoardTransform(); }
  if (e.key === "0") { ui.scale = 1; ui.panX = 0; ui.panY = 0; updateBoardTransform(); }
});

// ===== PINCH ZOOM & PAN =====
const viewport = document.getElementById("boardViewport");
const stage = document.getElementById("boardStage");

function getTouchCenter(touches) {
  let x = 0, y = 0;
  for (let i = 0; i < touches.length; i++) { x += touches[i].clientX; y += touches[i].clientY; }
  return { x: x / touches.length, y: y / touches.length };
}

function getTouchDistance(touches) {
  if (touches.length < 2) return 0;
  const dx = touches[0].clientX - touches[1].clientX;
  const dy = touches[0].clientY - touches[1].clientY;
  return Math.hypot(dx, dy);
}

viewport.addEventListener("touchstart", e => {
  if (e.touches.length === 1) {
    ui.isPanning = true;
    ui.lastPanX = e.touches[0].clientX;
    ui.lastPanY = e.touches[0].clientY;
  } else if (e.touches.length === 2) {
    ui.isPanning = false;
    ui.lastTouchDist = getTouchDistance(e.touches);
  }
}, { passive: true });

viewport.addEventListener("touchmove", e => {
  e.preventDefault();
  if (e.touches.length === 1 && ui.isPanning) {
    const dx = e.touches[0].clientX - ui.lastPanX;
    const dy = e.touches[0].clientY - ui.lastPanY;
    ui.panX += dx / ui.scale;
    ui.panY += dy / ui.scale;
    ui.lastPanX = e.touches[0].clientX;
    ui.lastPanY = e.touches[0].clientY;
    updateBoardTransform();
  } else if (e.touches.length === 2) {
    const dist = getTouchDistance(e.touches);
    const scaleFactor = dist / ui.lastTouchDist;
    ui.scale = clamp(ui.scale * scaleFactor, 0.4, 3);
    ui.lastTouchDist = dist;
    updateBoardTransform();
  }
}, { passive: false });

viewport.addEventListener("touchend", e => {
  if (e.touches.length < 2) ui.lastTouchDist = 0;
  if (e.touches.length === 0) ui.isPanning = false;
});

// Mouse wheel zoom
viewport.addEventListener("wheel", e => {
  e.preventDefault();
  const zoom = e.deltaY > 0 ? 0.88 : 1.14;
  ui.scale = clamp(ui.scale * zoom, 0.4, 3);
  updateBoardTransform();
}, { passive: false });

// Mouse drag pan
let mouseDown = false, mouseX = 0, mouseY = 0;
viewport.addEventListener("mousedown", e => {
  if (e.button === 0 || e.button === 1) {
    mouseDown = true;
    mouseX = e.clientX; mouseY = e.clientY;
    stage.classList.add("panning");
  }
});
window.addEventListener("mousemove", e => {
  if (mouseDown) {
    const dx = e.clientX - mouseX;
    const dy = e.clientY - mouseY;
    ui.panX += dx / ui.scale;
    ui.panY += dy / ui.scale;
    mouseX = e.clientX; mouseY = e.clientY;
    updateBoardTransform();
  }
});
window.addEventListener("mouseup", () => { mouseDown = false; stage.classList.remove("panning"); });

// ===== INIT =====
newGame();
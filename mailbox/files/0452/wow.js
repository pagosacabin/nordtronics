/* Pocket Conquest Wow Board — layered gold composite with board-only pinch/pan, tap info, fog toggle */

// ===== CONFIG =====
const IMG_W = 960;
const IMG_H = 1027;
const GRID = 8;

// Board quadrant corners in image space (from grid-t.png alpha bounds)
const UNIT_CORNERS = [[0, 0], [1, 0], [1, 1], [0, 1]];
const IMG_CORNERS = [[463, 216], [942, 466], [537, 845], [18, 454]];

// Named places from the Juno layer stack (image-space coordinates)
const NAMED_PLACES = [
  { name: 'Nordhold Castle', x: 306, y: 462, label: 'Armies 107 · +87/turn' },
  { name: 'Nordhold Cavalry', x: 496, y: 349, label: '1 army' },
  { name: 'Ember Court Town', x: 727, y: 483, label: 'Armies 0 · +40/turn' },
  { name: 'Ember Vanguard', x: 768, y: 575, label: '1 army' },
  { name: 'Treasure', x: 650, y: 318, label: 'Gold & relic' }
];

const TERRAINS = [
  ['Plains', 'Open grass · clear movement'],
  ['Forest', 'Dense woods · cover from archers'],
  ['Farmlands', '+3 gold per turn'],
  ['River', 'Crossing · slow advance'],
  ['Mountains', 'High ground · impassable to cavalry'],
  ['Village', 'Town · +1 recruit per turn']
];

// Unexplored tiles hidden under per-tile Fog of War [row, col] in the 8x8 iso grid.
// North-west frontier block; named places (castle/cavalry/Ember) stay clear.
const FOGGED_CELLS = [
  [0, 0], [0, 1], [0, 2], [0, 3],
  [1, 0], [1, 1], [1, 2], [1, 3],
  [2, 0], [2, 1], [2, 3],
  [3, 0], [3, 1]
];
const FOGGED_SET = new Set(FOGGED_CELLS.map(([r, c]) => `${r},${c}`));

// ===== HOMOGRAPHY HELPERS =====
function solveLinear(A, b) {
  const n = b.length;
  const M = A.map((row, i) => [...row, b[i]]);
  for (let i = 0; i < n; i++) {
    let piv = i;
    for (let r = i + 1; r < n; r++) {
      if (Math.abs(M[r][i]) > Math.abs(M[piv][i])) piv = r;
    }
    [M[i], M[piv]] = [M[piv], M[i]];
    const div = M[i][i];
    for (let c = i; c <= n; c++) M[i][c] /= div;
    for (let r = 0; r < n; r++) {
      if (r === i) continue;
      const f = M[r][i];
      if (f !== 0) for (let c = i; c <= n; c++) M[r][c] -= f * M[i][c];
    }
  }
  return M.map(row => row[n]);
}

function computeHomography(src, dst) {
  const A = [], b = [];
  for (let i = 0; i < 4; i++) {
    const [x, y] = src[i];
    const [u, v] = dst[i];
    A.push([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.push(u);
    A.push([0, 0, 0, x, y, 1, -v * x, -v * y]); b.push(v);
  }
  return solveLinear(A, b);
}

function applyH(H, u, v) {
  const x = H[0] * u + H[1] * v + H[2];
  const y = H[3] * u + H[4] * v + H[5];
  const w = H[6] * u + H[7] * v + 1;
  return { x: x / w, y: y / w };
}

const H_UV_TO_IMG = computeHomography(UNIT_CORNERS, IMG_CORNERS);
const H_IMG_TO_UV = computeHomography(IMG_CORNERS, UNIT_CORNERS);

// ===== DOM =====
const stage = document.getElementById('stage');
const world = document.getElementById('world');
const fogTiles = document.getElementById('fogTiles');
const fogPolygons = document.getElementById('fogClip');
const fogToggle = document.getElementById('fogToggle');
const tileInfo = document.getElementById('tileInfo');
const tilePolygon = document.getElementById('tilePolygon');
const turnLive = document.getElementById('turnLive');
const gameTurnLive = document.getElementById('gameTurnLive');
const HIDE_UNDER_FOG = ['layer-units', 'layer-buildings'].map(id => document.getElementById(id));

// ===== STATE =====
let scale = 1, tx = 0, ty = 0;
let baseScale = 1, minScale = 0.3, maxScale = 5;
let layoutMode = 'portrait';
let pointerMoved = 0;
let downTime = 0;
const activePointers = new Map();
let lastPinchDist = 0;
let selectedCell = null;
let fogOn = true;
let turnCount = 18;

function clamp(v, min, max) { return Math.max(min, Math.min(max, v)); }

// ===== FIT / CONSTRAIN =====
function metrics() {
  const vw = window.innerWidth;
  const vh = window.innerHeight;
  // Wide viewports show the full gold composition; narrow phones fill the
  // screen between the fixed HUD crops (cover-style).
  const wide = (vw / IMG_W) >= (vh / IMG_H);
  const frameW = wide ? Math.min(vw, vh * IMG_W / IMG_H) : vw;
  const topH = frameW * 300 / 960;   // hud-top.png is 960x300
  const botH = frameW * 192 / 960;   // hud-bottom.png is 960x192
  return { vw, vh, wide, frameW, topH, botH };
}

function fitInitial() {
  const m = metrics();
  document.documentElement.style.setProperty('--frame-w', `${m.frameW}px`);

  if (m.wide) {
    layoutMode = 'wide';
    const fit = Math.min(m.vw / IMG_W, m.vh / IMG_H);
    const s = fit * 1.04;
    baseScale = s;
    minScale = fit * 0.78;
    maxScale = s * 6;
    scale = s;
    tx = (m.vw - IMG_W * scale) / 2;
    ty = (m.vh - IMG_H * scale) / 2;
  } else {
    layoutMode = 'portrait';
    const availTop = m.topH;
    const availBottom = m.vh - m.botH;
    const availH = Math.max(120, availBottom - availTop);
    // Fill the available screen area between the HUD crops (cover-style) with a
    // small overscan so drag-pan works in BOTH axes on phones.
    baseScale = Math.max(m.vw / IMG_W, availH / IMG_H) * 1.12;
    minScale = Math.min(m.vw / IMG_W, availH / IMG_H) * 0.85;
    maxScale = baseScale * 6;
    scale = baseScale;
    tx = (m.vw - IMG_W * scale) / 2;
    ty = availTop + (availH - IMG_H * scale) / 2;
  }
  constrain();
  applyTransform();
}

function constrain() {
  const m = metrics();
  const w = IMG_W * scale;
  const h = IMG_H * scale;

  if (w >= m.vw) {
    tx = clamp(tx, m.vw - w, 0);
  } else {
    // Board fits horizontally: keep it fully visible but allow panning within
    // the side slack so drag still responds at the initial wide fit.
    tx = clamp(tx, 0, m.vw - w);
  }

  if (layoutMode === 'wide') {
    if (h >= m.vh) {
      ty = clamp(ty, m.vh - h, 0);
    } else {
      ty = clamp(ty, 0, m.vh - h);
    }
  } else {
    const availTop = m.topH;
    const availBottom = m.vh - m.botH;
    const availH = Math.max(120, availBottom - availTop);
    if (h >= availH) {
      ty = clamp(ty, availBottom - h, availTop);
    } else {
      ty = clamp(ty, availTop, availBottom - h);
    }
  }
}

function applyTransform() {
  world.style.transform = `translate(${tx}px, ${ty}px) scale(${scale})`;
}

// ===== POINTER / TOUCH INTERACTION =====
function pointerDistance() {
  const pts = [...activePointers.values()];
  if (pts.length < 2) return 0;
  return Math.hypot(pts[0].x - pts[1].x, pts[0].y - pts[1].y);
}

function pointerCenter() {
  const pts = [...activePointers.values()];
  const x = pts.reduce((a, p) => a + p.x, 0) / pts.length;
  const y = pts.reduce((a, p) => a + p.y, 0) / pts.length;
  return { x, y };
}

function onPointerDown(e) {
  if (e.button !== undefined && e.button !== 0 && e.pointerType === 'mouse') return;
  if (e.target.closest('.fog-toggle, .end-turn-wrap, .turn-live')) return;
  e.preventDefault();
  activePointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
  if (activePointers.size === 1) {
    pointerMoved = 0;
    downTime = performance.now();
  } else if (activePointers.size === 2) {
    lastPinchDist = pointerDistance();
  }
  try { stage.setPointerCapture(e.pointerId); } catch (err) {}
}

function onPointerMove(e) {
  const prev = activePointers.get(e.pointerId);
  if (!prev) return;
  e.preventDefault();

  const dx = e.clientX - prev.x;
  const dy = e.clientY - prev.y;
  activePointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
  pointerMoved += Math.abs(dx) + Math.abs(dy);

  if (activePointers.size === 1) {
    tx += dx;
    ty += dy;
    constrain();
    applyTransform();
  } else if (activePointers.size >= 2) {
    const dist = pointerDistance();
    const center = pointerCenter();
    if (lastPinchDist > 0 && dist > 0) {
      const factor = dist / lastPinchDist;
      const ns = clamp(scale * factor, minScale, maxScale);
      const wx = (center.x - tx) / scale;
      const wy = (center.y - ty) / scale;
      tx = center.x - wx * ns;
      ty = center.y - wy * ns;
      scale = ns;
      constrain();
      applyTransform();
    }
    lastPinchDist = dist;
  }
}

function finishPointer(e) {
  if (!activePointers.has(e.pointerId)) return;
  const wasSingle = activePointers.size === 1;
  activePointers.delete(e.pointerId);
  if (activePointers.size < 2) lastPinchDist = 0;

  if (wasSingle && activePointers.size === 0) {
    const dt = performance.now() - downTime;
    if (pointerMoved < 12 && dt < 500) {
      selectAtScreen(e.clientX, e.clientY);
    }
  }
}

// ===== TILE SELECTION + INFO =====
function selectAtScreen(clientX, clientY) {
  const wx = (clientX - tx) / scale;
  const wy = (clientY - ty) / scale;
  const uv = applyH(H_IMG_TO_UV, wx, wy);

  if (uv.x < 0 || uv.x > 1 || uv.y < 0 || uv.y > 1) {
    hideTile();
    return;
  }

  const col = Math.floor(uv.x * GRID);
  const row = Math.floor(uv.y * GRID);
  const id = String.fromCharCode(65 + col) + (row + 1);
  selectedCell = { col, row, id };

  // Highlight polygon in image space
  const pts = [
    [col / GRID, row / GRID],
    [(col + 1) / GRID, row / GRID],
    [(col + 1) / GRID, (row + 1) / GRID],
    [col / GRID, (row + 1) / GRID]
  ].map(([u, v]) => applyH(H_UV_TO_IMG, u, v));
  tilePolygon.setAttribute('points', pts.map(p => `${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(' '));
  tilePolygon.style.display = 'block';

  if (fogOn && FOGGED_SET.has(`${row},${col}`)) {
    tileInfo.innerHTML = `<b>Fog of War</b><small>Unexplored tile ${id} — turn Fog off to reveal</small>`;
    tileInfo.classList.add('active');
    return;
  }

  // Named place by distance in image space
  let best = null, bestDist = Infinity;
  for (const p of NAMED_PLACES) {
    const d = Math.hypot(wx - p.x, wy - p.y);
    if (d < bestDist) { bestDist = d; best = p; }
  }

  if (best && bestDist < 110) {
    tileInfo.innerHTML = `<b>${best.name}</b><small>${best.label}</small>`;
  } else {
    const t = TERRAINS[(col * 7 + row * 13) % TERRAINS.length];
    tileInfo.innerHTML = `<b>Tile ${id}</b> — ${t[0]}<small>${t[1]}</small>`;
  }
  tileInfo.classList.add('active');
}

function hideTile() {
  selectedCell = null;
  tilePolygon.style.display = 'none';
  tileInfo.classList.remove('active');
}

// ===== FOG TOGGLE =====
function buildFogTiles() {
  if (!fogPolygons) return;
  fogPolygons.innerHTML = '';
  for (const [row, col] of FOGGED_CELLS) {
    const pts = [
      [col / GRID, row / GRID],
      [(col + 1) / GRID, row / GRID],
      [(col + 1) / GRID, (row + 1) / GRID],
      [col / GRID, (row + 1) / GRID]
    ].map(([u, v]) => applyH(H_UV_TO_IMG, u, v));
    const poly = document.createElementNS('http://www.w3.org/2000/svg', 'polygon');
    poly.setAttribute('points', pts.map(p => `${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(' '));
    poly.dataset.tile = String.fromCharCode(65 + col) + (row + 1);
    fogPolygons.appendChild(poly);
  }
}

function setFog(on) {
  fogOn = !!on;
  fogTiles.classList.toggle('off', !fogOn);
  fogToggle.textContent = fogOn ? 'Fog: On' : 'Fog: Off';
  fogToggle.setAttribute('aria-pressed', fogOn ? 'true' : 'false');
  for (const el of HIDE_UNDER_FOG) el.classList.toggle('fogmask', fogOn);
}

// ===== WHEEL / KEYBOARD =====
function onWheel(e) {
  e.preventDefault();
  const factor = e.deltaY > 0 ? 0.88 : 1.14;
  const ns = clamp(scale * factor, minScale, maxScale);
  const wx = (e.clientX - tx) / scale;
  const wy = (e.clientY - ty) / scale;
  tx = e.clientX - wx * ns;
  ty = e.clientY - wy * ns;
  scale = ns;
  constrain();
  applyTransform();
}

function onKeyDown(e) {
  if (e.key === 'f' || e.key === 'F') {
    setFog(!fogOn);
  }
  if (e.key === '0') fitInitial();
}

// ===== INIT =====
function init() {
  buildFogTiles();
  fitInitial();
  setFog(true);

  stage.addEventListener('pointerdown', onPointerDown);
  window.addEventListener('pointermove', onPointerMove, { passive: false });
  window.addEventListener('pointerup', finishPointer);
  window.addEventListener('pointercancel', finishPointer);
  stage.addEventListener('wheel', onWheel, { passive: false });
  stage.addEventListener('contextmenu', e => e.preventDefault());
  window.addEventListener('keydown', onKeyDown);

  fogToggle.addEventListener('click', () => {
    setFog(!fogOn);
  });

  const legendBtn = document.getElementById('legendToggle');
  const legendImg = document.getElementById('hudLegend');
  legendBtn.addEventListener('click', () => {
    const open = legendImg.classList.toggle('legend-hidden') === false;
    legendBtn.textContent = open ? 'Legend ▾' : 'Legend ▸';
    legendBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  document.addEventListener('endturnconfirm', () => {
    turnCount += 1;
    if (turnLive) {
      turnLive.textContent = String(turnCount);
      turnLive.setAttribute('aria-label', `Turn ${turnCount}`);
      turnLive.classList.add('pulse');
      setTimeout(() => turnLive.classList.remove('pulse'), 450);
    }
    if (gameTurnLive) {
      gameTurnLive.textContent = String(turnCount);
      gameTurnLive.setAttribute('aria-label', `Turn ${turnCount}`);
    }
  });

  let resizeTimer = 0;
  window.addEventListener('resize', () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(fitInitial, 80);
  });
  window.addEventListener('load', fitInitial);

  window.__wow = {
    getState: () => ({
      scale: +scale.toFixed(4), tx: +tx.toFixed(1), ty: +ty.toFixed(1),
      fogOn, turn: turnCount, fogTiles: FOGGED_CELLS.length,
      selected: selectedCell
    }),
    setFog,
    fitInitial
  };
}

document.addEventListener('DOMContentLoaded', init);

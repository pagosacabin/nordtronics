/* Pocket Conquest Wow Board — Isometric Tile Grid, 50% Fog Overlay, Board-Only Pinch Zoom + Drag Pan + Tap Select */

// ===== CONFIG =====
const BOARD_SIZE = 8;
const TILE_TYPES = [
  "farm-blue", "farm-red", "forest", "mountain",
  "river", "village", "castle-blue", "castle-red", "fog"
];
const MIN_SCALE = 0.4;
const MAX_SCALE = 5;
const ANIMATION_DURATION = 150;

const TILE_WEIGHTS = {
  "farm-blue": 15, "farm-red": 15, "forest": 15, "mountain": 10,
  "river": 8, "village": 5, "castle-blue": 2, "castle-red": 2, "fog": 8
};

// ===== ISOMETRIC GEOMETRY =====
// Tile visual: width=96px, height=48px (diamond)
// Grid stagger: even rows offset by half tile width
function getTilePosition(col, row) {
  const tileW = 96;  // CSS var --tile-size
  const tileH = 48;  // CSS var --tile-height
  const staggerX = (row % 2 === 0) ? 0 : tileW / 2;
  const x = col * tileW + staggerX;
  const y = row * tileH / 2;  // vertical stagger for isometric
  return { x, y };
}

function getTileCenter(col, row) {
  const tileW = 96;
  const tileH = 48;
  const staggerX = (row % 2 === 0) ? 0 : tileW / 2;
  const x = col * tileW + staggerX + tileW / 2;
  const y = row * tileH / 2 + tileH / 2;
  return { x, y };
}

// ===== STATE =====
let scale = 1;
let tx = 0;
let ty = 0;

let isPanning = false;
let isPinching = false;
let lastTouchX = 0, lastTouchY = 0;
let lastPinchDist = 0;
let lastPinchCenter = { x: 0, y: 0 };

let lastTap = 0;
let lastTapX = 0, lastTapY = 0;

let selectedTile = null;
let fogEnabled = true;
let fogMode = 'per-tile'; // 'global' | 'per-tile' | 'off'

// DOM elements
const viewport = document.getElementById('boardViewport');
const stage = document.getElementById('boardStage');
const grid = document.getElementById('boardGrid');
const fogOverlay = document.getElementById('fogOverlay');
const tileHighlight = document.getElementById('tileHighlight');
const tileLabel = document.getElementById('tileLabel');
const nordTurn = document.getElementById('nordTurn');
const emberTurn = document.getElementById('emberTurn');
const turnCounter = document.getElementById('turnCounter');
const btnEndTurn = document.getElementById('btnEndTurn');
const btnUndo = document.getElementById('btnUndo');

// ===== UTILITIES =====
function clamp(v, min, max) { return Math.max(min, Math.min(max, v)); }
function weightedRandom(weights) {
  const total = Object.values(weights).reduce((a,b)=>a+b,0);
  let r = Math.random() * total;
  for (const [k,v] of Object.entries(weights)) { r -= v; if (r <= 0) return k; }
  return Object.keys(weights)[0];
}

function getTileSize() {
  const cs = getComputedStyle(document.documentElement);
  const w = parseFloat(cs.getPropertyValue('--tile-size')) || 96;
  const h = parseFloat(cs.getPropertyValue('--tile-height')) || 48;
  return { w, h };
}

function getTilePosition(col, row) {
  // Standard isometric tessellation: (col-row)*w/2, (col+row)*h/2
  const { w: tileW, h: tileH } = getTileSize();
  const halfW = tileW / 2;
  const halfH = tileH / 2;
  const maxShift = (BOARD_SIZE - 1) * halfW;
  const x = maxShift + (col - row) * halfW;
  const y = (col + row) * halfH;
  return { x, y };
}

function getTileCenter(col, row) {
  const { w, h } = getTileSize();
  const p = getTilePosition(col, row);
  return { x: p.x + w / 2, y: p.y + h / 2 };
}

function getGridDimensions() {
  // 8x8 isometric grid dimensions
  const tileW = 96;
  const tileH = 48;
  const w = BOARD_SIZE * tileW + tileW / 2;  // max stagger adds half tile
  const h = BOARD_SIZE * tileH / 2 + tileH;
  return { w, h };
}

// ===== BOARD GENERATION =====
function generateBoard() {
  grid.innerHTML = "";
  // Set grid container dimensions for absolute-positioned isometric tiles
  const { w: tileW, h: tileH } = getTileSize();
  grid.style.width = `${BOARD_SIZE * tileW}px`;
  grid.style.height = `${BOARD_SIZE * tileH}px`;

  // Per-tile fog: fog bands on left/right edges based on col index
  const fogCols = new Set();
  const fogRows = new Set();
  const fogProbability = 0.3;
  for (let col = 0; col < BOARD_SIZE; col++) {
    for (let row = 0; row < BOARD_SIZE; row++) {
      if (Math.random() < fogProbability) fogCols.add(col);
      if (Math.random() < fogProbability) fogRows.add(row);
    }
  }

  for (let row = 0; row < BOARD_SIZE; row++) {
    for (let col = 0; col < BOARD_SIZE; col++) {
      const tile = document.createElement('div');
      const terrain = weightedRandom(TILE_WEIGHTS);
      const id = String.fromCharCode(65 + col) + (row + 1);
      const pos = getTilePosition(col, row);

      tile.className = 'tile';
      // Per-tile fog: mark tiles on edge columns/rows as fog-covered
      if (fogCols.has(col) || fogRows.has(row) || Math.random() < fogProbability) {
        tile.classList.add('fog-covered');
      }
      tile.dataset.terrain = terrain;
      tile.dataset.col = col;
      tile.dataset.row = row;
      tile.dataset.id = id;
      tile.style.left = `${pos.x}px`;
      tile.style.top = `${pos.y}px`;
      tile.setAttribute('role', 'button');
      tile.setAttribute('tabindex', '0');
      tile.setAttribute('aria-label', `${id}, ${terrain}`);

      tile.addEventListener('click', () => onTileTap(col, row, id, terrain));
      tile.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onTileTap(col, row, id, terrain); }
      });

      grid.appendChild(tile);
    }
  }
}

// ===== TRANSFORM (applied to board-stage ONLY) =====
function applyTransform(animate = false) {
  const t = `translate(${tx}px, ${ty}px) scale(${scale})`;
  stage.style.transform = t;
  stage.style.transition = animate ? `transform ${ANIMATION_DURATION}ms ease-out` : 'none';
}

function constrainTransform() {
  const vRect = viewport.getBoundingClientRect();
  const grid = document.getElementById('boardGrid');
  const gRect = grid.getBoundingClientRect();

  // Board dimensions are the grid size * scale
  const boardW = gRect.width * scale;
  const boardH = gRect.height * scale;

  // Allow panning if board is larger than viewport in either dimension
  const canPanX = boardW > vRect.width;
  const canPanY = boardH > vRect.height;

  if (canPanX) {
    const maxTx = (boardW - vRect.width) / 2;
    tx = clamp(tx, -maxTx, maxTx);
  } else {
    const maxTx = (vRect.width - boardW) / 2;
    tx = clamp(tx, maxTx, -maxTx);
  }

  if (canPanY) {
    const maxTy = (boardH - vRect.height) / 2;
    ty = clamp(ty, -maxTy, maxTy);
  } else {
    const maxTy = (vRect.height - boardH) / 2;
    ty = clamp(ty, maxTy, -maxTy);
  }
}

// ===== TILE HIGHLIGHT =====
function showTileHighlight(col, row, id) {
  if (selectedTile && selectedTile.col === col && selectedTile.row === row) {
    selectedTile = null;
    tileHighlight.classList.remove('active');
    tileLabel.classList.remove('active');
    return;
  }
  selectedTile = { col, row, id };

  const center = getTileCenter(col, row);

  const { w: hlW, h: hlH } = getTileSize();
  tileHighlight.style.left = `${center.x - hlW / 2}px`;
  tileHighlight.style.top = `${center.y - hlH / 2}px`;
  tileHighlight.style.width = `${hlW}px`;
  tileHighlight.style.height = `${hlH}px`;
  tileHighlight.classList.add('active');

  const { h: lblH } = getTileSize();
  tileLabel.textContent = id;
  tileLabel.style.left = `${center.x}px`;
  tileLabel.style.top = `${center.y + lblH / 2 + 4}px`;
  tileLabel.classList.add('active');
}

function onTileTap(col, row, id, terrain) {
  showTileHighlight(col, row, id);
  console.log(`Tile tapped: ${id} (${terrain})`);
}

// ===== ZOOM =====
function zoomTo(targetScale, focalX, focalY, animate = true) {
  targetScale = clamp(targetScale, MIN_SCALE, MAX_SCALE);
  if (targetScale === scale) return;

  const vRect = viewport.getBoundingClientRect();
  const sRect = stage.getBoundingClientRect();

  const fx = (focalX - vRect.left - sRect.left - tx) / scale;
  const fy = (focalY - vRect.top - sRect.top - ty) / scale;

  scale = targetScale;
  tx = focalX - vRect.left - sRect.left - fx * scale;
  ty = focalY - vRect.top - sRect.top - fy * scale;

  constrainTransform();
  applyTransform(animate);
}

function zoomIn(focalX, focalY) { zoomTo(scale * 1.5, focalX, focalY); }
function zoomOut(focalX, focalY) { zoomTo(scale / 1.5, focalX, focalY); }
function resetZoom() {
  scale = 1; tx = 0; ty = 0;
  applyTransform(true);
}

// ===== PAN =====
function panBy(dx, dy, animate = false) {
  tx += dx; ty += dy;
  constrainTransform();
  applyTransform(animate);
}

// ===== TOUCH HANDLERS (Android-compatible) =====
function getTouchCenter(touches) {
  let x = 0, y = 0;
  for (let i = 0; i < touches.length; i++) { x += touches[i].clientX; y += touches[i].clientY; }
  return { x: x / touches.length, y: y / touches.length };
}
function getTouchDist(touches) {
  if (touches.length < 2) return 0;
  const dx = touches[0].clientX - touches[1].clientX;
  const dy = touches[0].clientY - touches[1].clientY;
  return Math.hypot(dx, dy);
}

// Touch handling state for tap detection
let touchStartX = 0, touchStartY = 0;
let touchMoved = false;
let touchStartTime = 0;

function onTouchStart(e) {
  if (e.target.closest('.hud-btn, header, footer, .version-stamp')) return;
  e.preventDefault();

  const touches = e.touches;
  if (touches.length === 1) {
    touchStartX = touches[0].clientX;
    touchStartY = touches[0].clientY;
    touchMoved = false;
    touchStartTime = Date.now();
    isPanning = false;
    isPinching = false;

    const now = Date.now();
    const dx = Math.abs(touches[0].clientX - lastTapX);
    const dy = Math.abs(touches[0].clientY - lastTapY);
    if (now - lastTap < 300 && dx < 20 && dy < 20) {
      if (scale < 2) { zoomIn(touches[0].clientX, touches[0].clientY); }
      else { resetZoom(); }
      lastTap = 0;
      return;
    }
    lastTap = now;
    lastTapX = touches[0].clientX;
    lastTapY = touches[0].clientY;

  } else if (touches.length === 2) {
    isPanning = false;
    isPinching = true;
    touchMoved = true;
    lastPinchDist = getTouchDist(touches);
    lastPinchCenter = getTouchCenter(touches);
  }
}

function onTouchMove(e) {
  const touches = e.touches;

  // If not yet panning, check movement threshold
  if (!isPanning && !isPinching && touches.length === 1) {
    const dx = touches[0].clientX - touchStartX;
    const dy = touches[0].clientY - touchStartY;
    if (Math.abs(dx) > 8 || Math.abs(dy) > 8) {
      isPanning = true;
      touchMoved = true;
      lastTouchX = touches[0].clientX;
      lastTouchY = touches[0].clientY;
    } else {
      return;
    }
  }

  if (!isPanning && !isPinching) return;
  e.preventDefault();

  if (touches.length === 1 && isPanning && !isPinching) {
    const dx = touches[0].clientX - lastTouchX;
    const dy = touches[0].clientY - lastTouchY;
    panBy(dx, dy);
    lastTouchX = touches[0].clientX;
    lastTouchY = touches[0].clientY;
  } else if (touches.length >= 2 && isPinching) {
    const dist = getTouchDist(touches);
    const center = getTouchCenter(touches);
    const scaleFactor = dist / lastPinchDist;
    zoomTo(scale * scaleFactor, center.x, center.y);
    lastPinchDist = dist;
    lastPinchCenter = center;
  }
}

function onTouchEnd(e) {
  const remainingTouches = e.touches.length;

  if (remainingTouches === 0) {
    // Tap detection: single touch, no movement, quick release (< 400ms)
    if (!touchMoved && !isPinching && Date.now() - touchStartTime < 400) {
      // Find the tile whose center is closest to the touch point
      let bestMatch = null;
      let bestDist = Infinity;
      for (let row = 0; row < BOARD_SIZE; row++) {
        for (let col = 0; col < BOARD_SIZE; col++) {
          const id = String.fromCharCode(65 + col) + (row + 1);
          const center = getTileCenter(col, row);
          const dist = Math.hypot(touchStartX - center.x, touchStartY - center.y);
          if (dist < bestDist) {
            bestDist = dist;
            bestMatch = { col, row, id };
          }
        }
      }
      if (bestMatch) {
        onTileTap(bestMatch.col, bestMatch.row, bestMatch.id, bestMatch.dataset.terrain);
      }
    }
    isPanning = false;
    isPinching = false;
    lastPinchDist = 0;
  } else if (remainingTouches === 1 && isPinching) {
    isPinching = false;
    isPanning = true;
    touchMoved = true;
    lastTouchX = e.touches[0].clientX;
    lastTouchY = e.touches[0].clientY;
  }
}

// ===== MOUSE HANDLERS (Desktop) =====
let mouseDown = false, mouseX = 0, mouseY = 0;
let wheelTimeout = 0;

function onMouseDown(e) {
  if (e.target.closest('.hud-btn, header, footer, .version-stamp')) return;
  if (e.button !== 0) return;
  mouseDown = true;
  mouseX = e.clientX; mouseY = e.clientY;
  stage.style.cursor = 'grabbing';
}

function onMouseMove(e) {
  if (!mouseDown) return;
  const dx = e.clientX - mouseX;
  const dy = e.clientY - mouseY;
  panBy(dx, dy);
  mouseX = e.clientX; mouseY = e.clientY;
}

function onMouseUp(e) { mouseDown = false; stage.style.cursor = 'grab'; }

function onWheel(e) {
  e.preventDefault();
  clearTimeout(wheelTimeout);
  const zoomFactor = e.deltaY > 0 ? 0.85 : 1.18;
  zoomTo(scale * zoomFactor, e.clientX, e.clientY);
  wheelTimeout = setTimeout(() => {}, 100);
}

// ===== KEYBOARD =====
function onKeyDown(e) {
  if (e.target.tagName === 'INPUT' || e.target.tagName === 'BUTTON') return;
  switch (e.key) {
    case '+': case '=': zoomIn(window.innerWidth/2, window.innerHeight/2); break;
    case '-': case '_': zoomOut(window.innerWidth/2, window.innerHeight/2); break;
    case '0': resetZoom(); break;
    case 'ArrowUp': panBy(0, 40/scale); break;
    case 'ArrowDown': panBy(0, -40/scale); break;
    case 'ArrowLeft': panBy(40/scale, 0); break;
    case 'ArrowRight': panBy(-40/scale, 0); break;
    case 'Escape': showTileHighlight(-1, -1, ''); break;
    case 'f': case 'F': toggleFog(); break;
    case ' ': case 'Enter': e.preventDefault(); break;
  }
}

function toggleFog() {
  fogEnabled = !fogEnabled;
  fogOverlay.classList.toggle('active', fogEnabled);
  console.log(`Fog ${fogEnabled ? 'enabled' : 'disabled'}`);
}

// ===== BUTTONS =====
btnEndTurn.addEventListener('click', () => {
  const turn = parseInt(turnCounter.textContent.match(/\d+/)[0]) + 1;
  turnCounter.textContent = `Turn ${turn}`;
  nordTurn.textContent = nordTurn.textContent === 'Your Turn' ? 'Waiting' : 'Your Turn';
  emberTurn.textContent = emberTurn.textContent === 'Waiting' ? 'Opponent Turn' : 'Waiting';
  showTileHighlight(-1, -1, '');
});

btnUndo.addEventListener('click', () => { /* future */ });

// ===== INIT =====
function fitBoard() {
  // Fit board to viewport initially
  const vRect = viewport.getBoundingClientRect();
  const gRect = grid.getBoundingClientRect();
  if (!gRect.width || !gRect.height) return;
  const fit = Math.min(vRect.width / gRect.width, vRect.height / gRect.height) * 0.92;
  scale = clamp(fit, MIN_SCALE, 1);
  tx = 0; ty = 0;
}

function init() {
  stage.style.cursor = 'grab';
  generateBoard();
  fitBoard();

  fogOverlay.classList.add('active');

  applyTransform(false);

  viewport.addEventListener('touchstart', onTouchStart, { passive: false });
  viewport.addEventListener('touchmove', onTouchMove, { passive: false });
  viewport.addEventListener('touchend', onTouchEnd, { passive: false });
  viewport.addEventListener('touchcancel', onTouchEnd, { passive: false });

  viewport.addEventListener('mousedown', onMouseDown);
  window.addEventListener('mousemove', onMouseMove);
  window.addEventListener('mouseup', onMouseUp);
  window.addEventListener('wheel', onWheel, { passive: false });
  window.addEventListener('keydown', onKeyDown);

  viewport.addEventListener('contextmenu', e => e.preventDefault());

  let resizeTimeout;
  window.addEventListener('resize', () => {
    clearTimeout(resizeTimeout);
    resizeTimeout = setTimeout(() => {
      constrainTransform();
      applyTransform(false);
      if (selectedTile) showTileHighlight(selectedTile.col, selectedTile.row, selectedTile.id);
    }, 50);
  });
}

document.addEventListener('DOMContentLoaded', init);
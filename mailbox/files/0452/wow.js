/* Pocket Conquest Wow Board — Tile Grid, 50% Fog Overlay, Board-Only Pinch Zoom + Drag Pan + Tap Select */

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

// ===== BOARD GENERATION =====
function generateBoard() {
  grid.innerHTML = "";
  grid.style.gridTemplateColumns = `repeat(${BOARD_SIZE}, var(--tile-size))`;
  grid.style.gridTemplateRows = `repeat(${BOARD_SIZE}, var(--tile-size))`;

  for (let row = 0; row < BOARD_SIZE; row++) {
    for (let col = 0; col < BOARD_SIZE; col++) {
      const tile = document.createElement('div');
      const terrain = weightedRandom(TILE_WEIGHTS);
      const id = String.fromCharCode(65 + col) + (row + 1);

      tile.className = 'tile';
      tile.dataset.terrain = terrain;
      tile.dataset.col = col;
      tile.dataset.row = row;
      tile.dataset.id = id;
      tile.setAttribute('role', 'button');
      tile.setAttribute('tabindex', '0');
      tile.setAttribute('aria-label', `${id}, ${terrain}`);

      // Add fog hint span for honest hiding (no silhouettes through fog)
      const fogHint = document.createElement('span');
      fogHint.className = 'fog-hint';
      tile.appendChild(fogHint);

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
  const sRect = stage.getBoundingClientRect();

  const boardW = sRect.width * scale;
  const boardH = sRect.height * scale;

  if (scale <= 1) {
    const maxTx = (vRect.width - boardW) / 2;
    const maxTy = (vRect.height - boardH) / 2;
    tx = clamp(tx, maxTx, -maxTx);
    ty = clamp(ty, maxTy, -maxTy);
  } else {
    const maxTx = (boardW - vRect.width) / 2;
    const maxTy = (boardH - vRect.height) / 2;
    tx = clamp(tx, -maxTx, maxTx);
    ty = clamp(ty, -maxTy, maxTy);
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

  const sRect = stage.getBoundingClientRect();
  const tileW = sRect.width / BOARD_SIZE;
  const tileH = sRect.height / BOARD_SIZE;

  const centerX = (col + 0.5) * tileW - sRect.width / 2;
  const centerY = (row + 0.5) * tileH - sRect.height / 2;

  tileHighlight.style.left = `${centerX - tileW / 2}px`;
  tileHighlight.style.top = `${centerY - tileH / 2}px`;
  tileHighlight.style.width = `${tileW}px`;
  tileHighlight.style.height = `${tileH}px`;
  tileHighlight.classList.add('active');

  tileLabel.textContent = id;
  tileLabel.style.left = `${centerX}px`;
  tileLabel.style.top = `${centerY + tileH / 2 + 4}px`;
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
let tapTimeout = null;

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

function onTouchStart(e) {
  if (e.target.closest('.hud-btn, header, footer, .version-stamp')) return;
  e.preventDefault();

  const touches = e.touches;
  if (touches.length === 1) {
    // Single-finger: start panning after a short delay to allow tap detection
    isPanning = false;
    isPinching = false;
    lastTouchX = touches[0].clientX;
    lastTouchY = touches[0].clientY;
    lastTap = Date.now();
    lastTapX = touches[0].clientX;
    lastTapY = touches[0].clientY;

    // 300ms tap window — if the user lifts within this time with minimal movement, it's a tap
    tapTimeout = setTimeout(() => {
      // After 300ms, check if we're still panning (user dragged) or tapped (user lifted quickly)
      if (isPanning) {
        // User dragged — tile detection happens during drag if needed
      } else {
        // User likely tapped — find the tile under the touch point
        const tile = document.elementFromPoint(lastTouchX, lastTouchY);
        if (tile && tile.classList.contains('tile')) {
          onTileTap(
            parseInt(tile.dataset.col),
            parseInt(tile.dataset.row),
            tile.dataset.id,
            tile.dataset.terrain
          );
        }
      }
    }, 300);
  } else if (touches.length >= 2) {
    // Two-finger: start pinch zoom immediately
    isPanning = false;
    isPinching = true;
    lastPinchDist = getTouchDist(touches);
    lastPinchCenter = getTouchCenter(touches);
    // Clear any pending tap timeout
    if (tapTimeout) { clearTimeout(tapTimeout); tapTimeout = null; }
  }
}

function onTouchMove(e) {
  e.preventDefault();

  if (isPinching && touches.length >= 2) {
    // Handle pinch zoom
    const dist = getTouchDist(e.touches);
    const center = getTouchCenter(e.touches);
    const scaleFactor = dist / lastPinchDist;
    zoomTo(scale * scaleFactor, center.x, center.y);
    lastPinchDist = dist;
    lastPinchCenter = center;
  } else if (isPanning && touches.length === 1) {
    // Handle pan
    const dx = e.touches[0].clientX - lastTouchX;
    const dy = e.touches[0].clientY - lastTouchY;
    panBy(dx, dy);
    lastTouchX = e.touches[0].clientX;
    lastTouchY = e.touches[0].clientY;
  }
}

function onTouchEnd(e) {
  // Clean up tap timeout if touches ended before 300ms
  if (tapTimeout) { clearTimeout(tapTimeout); tapTimeout = null; }

  const remainingTouches = e.touches.length;
  if (remainingTouches === 0) {
    // All touches ended — reset states
    isPanning = false;
    isPinching = false;
  } else if (remainingTouches === 1 && isPinching) {
    // One touch left from a pinch — switch to panning
    isPanning = true;
    isPinching = false;
    const touch = e.touches[0];
    lastTouchX = touch.clientX;
    lastTouchY = touch.clientY;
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
function init() {
  stage.style.cursor = 'grab';
  generateBoard();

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
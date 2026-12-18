# Pocket Conquest 0451 — Target Diorama Asset Manifest
**Source:** `mailbox/files/0442/target-look-dec17.png` (1212×1297 JPEG)
**Analysis Date:** Dec 17, 2026
**Status:** Production reconciliation — items marked for creation, zip-archived, or already in preview

---

## Asset Manifest

### 1. ATMOSPHERIC BACKGROUND LAYER
| Asset ID | File | Type | Status | Notes |
|----------|------|------|--------|-------|
| `bg-void-gradient` | CSS gradient | procedural | ✅ In preview | Deep void → charcoal → slate radial gradients |
| `bg-midnight-radial` | CSS gradient | procedural | ✅ In preview | Nord/ember corner glows |
| `bg-atmosphere-noise` | CSS noise | procedural | ✅ In preview | Repeating linear gradients for paper texture |

### 2. VOLUMETRIC FOG / CLOUD BANKS (3-State System)
| Asset ID | File | Type | Status | Notes |
|----------|------|------|--------|-------|
| `fog-bank-near` | `.fog-bank.near` | CSS animated | ✅ In preview | Opacity 0.9, blur 4px, drift animation |
| `fog-bank-mid` | `.fog-bank.mid` | CSS animated | ✅ In preview | Opacity 0.65, blur 12px |
| `fog-bank-far` | `.fog-bank.far` | CSS animated | ✅ In preview | Opacity 0.4, blur 20px |
| `fog-cloud-bank` | `.fog-cloud-bank` | CSS animated | ✅ In preview | Irregular organic shapes, swell animation |
| `fog-tile-unexplored` | `.tile-3d.fog-unexplored` | CSS filter | ✅ In preview | Brightness 0.15, saturate 0, cloud overlay |
| `fog-tile-discovered` | `.tile-3d.fog-discovered` | CSS filter | ✅ In preview | Brightness 0.5, saturate 0.3, veil overlay |
| `fog-tile-visible` | (default) | — | ✅ In preview | Full color, no filter |

**Reconciliation:** All 3 fog states implemented per Juno Dec 16 spec. No zip assets.

### 3. 3D ISOMETRIC TERRAIN TILES (Per-Terrain Height)
| Asset ID | File | Type | Status | Target Height | Notes |
|----------|------|------|--------|---------------|-------|
| `terrain-plains` | `.tile-3d.plains` | CSS 3D | ✅ In preview | 16px | Base grassland, subtle radial highlights |
| `terrain-hills` | `.tile-3d.hills` | CSS 3D | ✅ In preview | 28px | Repeating radial gradient for hillocks |
| `terrain-forest` | `.tile-3d.forest` | CSS 3D | ✅ In preview | 32px | Dark canopy, textured sides |
| `terrain-mountain` | `.tile-3d.mountain` | CSS 3D | ✅ In preview | 48px | Steep sides, stone texture |
| `terrain-water` | `.tile-3d.water` | CSS 3D | ✅ In preview | 8px | Shallow, animated shimmer |
| `terrain-town` | `.tile-3d.town` | CSS 3D | ✅ In preview | 20px | Copper-roofed settlement |
| `terrain-capital-nord` | `.tile-3d.capital.nord` | CSS 3D | ✅ In preview | 36px | Nord blue accent, keep structure |
| `terrain-capital-ember` | `.tile-3d.capital.ember` | CSS 3D | ✅ In preview | 36px | Ember red accent, keep structure |

**Reconciliation:** All 8 terrain types implemented with per-terrain `--tile-height` CSS custom property. No image assets needed — pure CSS 3D. Target shows stronger height differentiation; current preview has it but could exaggerate mountain/forest heights further.

### 4. 3D STRUCTURES ON TILES
| Asset ID | File | Type | Status | Notes |
|----------|------|------|--------|-------|
| `struct-keep-base` | `.keep-structure` | CSS 3D | ✅ In preview | Stone keep with golden roof peak |
| `struct-keep-towers` | `.keep-towers` + `.keep-tower` | CSS 3D | ✅ In preview | 4 corner towers with golden caps |
| `struct-keep-nord` | `.keep-structure.nord` | CSS variant | ✅ In preview | Nord blue left border |
| `struct-keep-ember` | `.keep-structure.ember` | CSS variant | ✅ In preview | Ember red left border |
| `struct-town-marker` | `.town-marker` | CSS 3D | ✅ In preview | Copper building icon |
| `struct-army-marker` | `.army-marker` | CSS 3D | ✅ In preview | Heraldic chits (nord/ember/neutral) |
| `struct-army-stacked` | `.army-marker.stacked` | CSS transform | ✅ In preview | Offset upward for garrison display |
| `struct-treasure` | `.treasure-marker` | CSS animated | ✅ In preview | Pulsing gold, dashed border |

**Reconciliation:** All structures pure CSS 3D. Target diorama shows more dramatic keep silhouettes — consider adding battlements, flags, more tower detail.

### 5. HERALDIC UI PANELS
| Asset ID | File | Type | Status | Notes |
|----------|------|------|--------|-------|
| `ui-heraldic-bar` | `.heraldic-bar` | CSS layout | ✅ In preview | Top flex container |
| `ui-panel-nord` | `.heraldic-panel.nord` | CSS panel | ✅ In preview | Nord crest, stats, gold border accent |
| `ui-panel-ember` | `.heraldic-panel.ember` | CSS panel | ✅ In preview | Ember crest, stats, red border accent |
| `ui-panel-crest-nord` | `.panel-crest.nord` + SVG | CSS + inline SVG | ✅ In preview | Phoenix emblem, glow |
| `ui-panel-crest-ember` | `.panel-crest.ember` + SVG | CSS + inline SVG | ✅ In preview | Wolf emblem, glow |
| `ui-alpha-badge` | `.alpha-badge` | CSS animated | ✅ In preview | "Pocket Conquest 0.9-alpha", pulsing gold |
| `ui-context-panel` | `.context-panel` | CSS panel | ✅ In preview | Slide-in from right, terrain-icon header |
| `ui-controls-dock` | `.controls-dock` | CSS layout | ✅ In preview | Bottom floating, glassmorphism |
| `ui-control-btn` | `.control-btn` | CSS button | ✅ In preview | Move, Attack, Build, Research, Undo |
| `ui-btn-end-turn` | `.control-btn.end-turn` | CSS button | ✅ In preview | Prominent gold, glow, larger |

**Reconciliation:** All UI panels implemented. Target shows more ornate heraldic frames — consider adding corner flourishes, inner keylines.

### 6. SCREEN STATES
| Asset ID | File | Type | Status | Notes |
|----------|------|------|--------|-------|
| `screen-lid` | `#screenLid` | HTML/CSS | ✅ In preview | Title, New Game, Continue, Settings, Rules |
| `screen-play` | `#screenPlay` | HTML/CSS | ✅ In preview | Full board viewport |
| `screen-settings` | `#screenSettings` | HTML/CSS | ✅ In preview | Fog toggle, board size, opponent select |
| `screen-docs` | `#screenDocs` | HTML/CSS | ✅ In preview | Tiered rules reference |

### 7. COLOR PALETTE (Dark Medieval Fantasy)
| Token | Hex | Usage | Status |
|-------|-----|-------|--------|
| `--void` | `#0a0806` | Deep background | ✅ |
| `--charcoal` | `#12100e` | Board base | ✅ |
| `--slate` | `#1a1815` | Mid surfaces | ✅ |
| `--midnight` | `#0d1420` | Sky/atmosphere | ✅ |
| `--gold` | `#c9a227` | Primary accent | ✅ |
| `--gold-bright` | `#e8c547` | Highlights/glow | ✅ |
| `--copper` | `#b87333` | Towns/warmth | ✅ |
| `--nord-blue` | `#2d5aa0` | Nord faction | ✅ |
| `--nord-blue-bright` | `#4a8de8` | Nord highlights | ✅ |
| `--ember-red` | `#b83a2a` | Ember faction | ✅ |
| `--ember-red-bright` | `#e85a4a` | Ember highlights | ✅ |
| `--fog-near` | `rgba(20,18,15,0.85)` | Close fog | ✅ |
| `--fog-mid` | `rgba(15,14,12,0.65)` | Mid fog | ✅ |
| `--fog-far` | `rgba(10,9,8,0.45)` | Distant fog | ✅ |
| `--fog-cloud` | `rgba(40,38,35,0.75)` | Cloud banks | ✅ |

**Reconciliation:** Palette matches brief §3.4 (deep charcoal, slate, midnight-blue, restrained gold/copper, clear blue/red faction colors). Target diorama uses slightly more saturated gold highlights on terrain edges — consider increasing `--gold-bright` usage on tile top edges.

### 8. ANIMATIONS & EFFECTS
| Asset ID | File | Type | Status | Notes |
|----------|------|------|--------|-------|
| `anim-fog-drift` | `@keyframes fog-drift` | CSS | ✅ In preview | 20s organic drift |
| `anim-cloud-swell` | `@keyframes cloud-swell` | CSS | ✅ In preview | 15s organic swell |
| `anim-treasure-pulse` | `@keyframes treasure-pulse` | CSS | ✅ In preview | 3s glow pulse |
| `anim-alpha-pulse` | `@keyframes alpha-pulse` | CSS | ✅ In preview | 4s badge pulse |
| `anim-panel-slide` | `@keyframes panel-slide` | CSS | ✅ In preview | 0.3s context panel |
| `anim-tile-hover` | `.tile-3d:hover` | CSS transition | ✅ In preview | translateZ(4px) |
| `anim-board-zoom` | `.board-stage.zoomed` | CSS transition | ✅ In preview | 0.6s cubic-bezier |

**Reconciliation:** All animations procedural CSS. No zip assets.

### 9. ZIP-ARCHIVED / NOT IN PRODUCTION
| Asset | Source | Status | Action |
|-------|--------|--------|--------|
| `fall-emberhold.webp` | `/art/fall-emberhold.webp` | 📦 Zip-archived | Capital fall cinematic — not used in 0451 preview |
| `fall-frosthold.webp` | `/art/fall-frosthold.webp` | 📦 Zip-archived | Capital fall cinematic — not used |
| `splash.webp` | `/art/splash.webp` | 📦 Zip-archived | Old lid art — replaced by procedural lid |
| `splash-alt.webp` | `/art/splash-alt.webp` | 📦 Zip-archived | Old lid art — replaced |
| `board-backdrop.webp` | `/art/board-backdrop.webp` | 📦 Zip-archived | Old board background — replaced by CSS gradients |
| `forest-tile.webp` | `/art/forest-tile.webp` | 📦 Zip-archived | Old tile art — replaced by CSS 3D terrain |
| `hills-icon.webp` | `/art/hills-icon.webp` | 📦 Zip-archived | Old icon — replaced |
| `tile-*.webp` (all) | `/art/tile-*.webp` | 📦 Zip-archived | Legacy tile images — fully replaced by procedural CSS 3D |
| `unit-nord.webp` | `/art/unit-nord.webp` | 📦 Zip-archived | Legacy unit art — replaced by heraldic CSS markers |
| `unit-ember.webp` | `/art/unit-ember.webp` | 📦 Zip-archived | Legacy unit art — replaced |
| `capital-icon.webp` | `/art/capital-icon.webp` | 📦 Zip-archived | Replaced by 3D keep structures |
| `town-icon.webp` | `/art/town-icon.webp` | 📦 Zip-archived | Replaced by 3D town marker |
| `treasure-chest.webp` | `/art/treasure-chest.webp` | 📦 Zip-archived | Replaced by CSS treasure marker |
| `tile-fog.webp` | `/art/tile-fog.webp` | 📦 Zip-archived | Replaced by 3-state CSS fog system |
| `emblem-phoenix.webp` | `/art/emblem-phoenix.webp` | 📦 Zip-archived | Replaced by inline SVG crest |
| `emblem-wolf.webp` | `/art/emblem-wolf.webp` | 📦 Zip-archived | Replaced by inline SVG crest |

**Reconciliation:** 17 legacy image assets zip-archived and fully replaced by procedural CSS 3D system. Zero external image dependencies in 0451 preview. This satisfies "no paid API art generation" and "preview only" rules.

### 10. PRODUCTION GAPS vs TARGET DIORAMA
| Gap | Target Shows | Current Preview | Fix Required |
|-----|--------------|-----------------|--------------|
| Terrain height drama | Strong silhouette at y=650-700 band | Present but subtle | Increase mountain/forest `--tile-height`, add rim lighting on tile top edges |
| Castle silhouette | Dramatic keep with 4+ towers, flags | Basic keep + 4 towers | Add battlements, faction banners on towers, more tower height |
| Fog density | Thick cloud banks obscuring distance | Present but thin | Increase `--fog-cloud` opacity, add more cloud bank layers |
| Gold highlights | Bright gold on terrain edges, roof peaks | Only on UI/keep roof | Add `--gold-bright` edge highlights to tile-top CSS for all terrain |
| Atmospheric perspective | Far tiles fade to midnight blue | Uniform tile rendering | Add distance-based filter (blur/desaturate) for far board edges |
| Rim lighting | Strong directional light from top-left | Ambient only | Add `linear-gradient` lighting overlay on tile-tops |

---

## Production Checklist
- [x] All 8 terrain types with 3D height
- [x] 3-state fog system (unexplored/discovered/visible)
- [x] Castle/keep structures with faction heraldry
- [x] Town, army, treasure markers
- [x] Heraldic UI panels (top) + contextual panel (right) + controls dock (bottom)
- [x] Alpha badge visible
- [x] 17 legacy images zip-archived, zero external dependencies
- [x] Desktop/phone/small screenshots committed
- [ ] **NEXT:** Apply production gaps fixes (rim lighting, atmospheric perspective, enhanced fog, castle details)

---

**Manifest Version:** 1.0
**Branch:** `hermes/0451-visual-overhaul`
**Commit:** `905a688442d9d27d6990b90f2d390bd5991ff267`
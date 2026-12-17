# Pocket Conquest 0442 — Storyboard & Layout Phase
## Timeline: Started 08:52 MST Dec 17. Graphics seat, timed run.

## Protocol
- Branch: `hermes/0442-storyboard` on origin
- Proof: screenshots and this file committed in the same commit
- No game code changes; mechanics architecture brief (0441) untouched
- Stephen playtests each phase gate; Juno independently verifies

---

## 1. Screen-by-Screen Storyboard & Layout Plan

### Screen 1 — Title / Kingdom Overview (Zoomed Out)
- **Viewport:** Desktop (1280×800), Phone (390×844), Small (480×320)
- **Board:** Full-screen isometric kingdom, 8×8 tile grid, selectable 6×6/7×7/8×8/9×9
- **Geometry:** Tile anchor at (0,0) top-isometric; x-axis reads left-down, y-axis reads right-down; consistent 40px tile width, 20px height at desktop; scales proportionally
- **Three-state fog:** Unexplored = thick cloud banks (no silhouettes); discovered = desaturated; visible = full color
- **Alpha label:** "Pocket Conquest 0.9-alpha" in top-left corner, small but readable, constant across all viewports
- **Bottom thumb controls:** Transparent circular icons (End Turn prominent, gold outline); visible map beneath
- **Key visual:** Board dominates; interface floats above; terrain cohesion between plains/hills verified from prior 0442 commit

### Screen 2 — Mid-Zoom Board (Core Gameplay)
- **Viewport:** Same three viewports
- **Board:** Centered, scaled to fill majority of screen; camera framing auto-adjusts to tile grid; no empty background at edges
- **Tile alignment:** Borders crisp; plains and hills share same border treatment; continuous terrain transitions across tile boundaries (per scalable board art direction §5)
- **Three-state fog:** Visible tiles full color; discovered tiles desaturated beyond horizon line; unexplored fog hides all silhouettes
- **Bottom thumb controls:** Fade to 20% opacity when not interacting; End Turn remains visible with subtle gold glow
- **Selected-unit treatment:** Not active on this screen; reference positioning: figure semi-transparent where overlapping structures; tile stays in grid; distinct selection color (clear blue/red faction accent)

### Screen 3 — Close Zoom / Selected Tile
- **Viewport:** Same three viewports
- **Board:** Tile under focus enlarges slightly; surrounding tiles reduce in visual priority; camera nudges selected tile to center frame
- **Geometry:** Isometric perspective preserved; tile coordinates overlay optional (toggle); grid alignment snaps
- **Three-state fog:** If tile is discovered but not currently visible, shows desaturated terrain; if unexplored, thick fog with no through-silhouettes
- **Selected-unit treatment:** Friendly unit on tile; figure left in place, semi-transparent where overlapping keep/tower structure; no layer jump in front of keep; troop count legible (2-3 digit number with consistent typography)
- **Bottom thumb controls:** Hidden; reappear on drag or touch; map fully visible when controls recede
- **Alpha label:** Still visible in corner throughout zoom transitions

### Screen 4 — Town / Castle Placement
- **Viewport:** Same three viewports
- **Board:** Town/castle anchored to tile coordinates; visual scale consistent with terrain (per §7 of scalable board art: all components share consistent visual scale positioned from game coordinates)
- **Three-state fog:** Town visible only when tile is visible or discovered; if undiscovered, fog conceals structure entirely
- **Bottom thumb controls:** Transparent; End Turn prominent; player panels top compact and translucent
- **Cohesion:** Town artwork matches terrain palette (deep charcoal, slate, midnight-blue with gold/copper accents); roof outlines read clearly against sky and terrain

### Screen 5 — Army / Unit Movement Preview
- **Viewport:** Same three viewports
- **Board:** Units positioned from game coordinates; artwork footprint reduced per §3.3 (readable without overwhelming tile); troop count immediately legible
- **Three-state fog:** Friendly units visible on visible/descovered tiles; enemy units in fog disappear from player information entirely (no counts, highlights, or inspector data leak — per Juno addition §297)
- **Selected-unit treatment:** If this unit was just selected: distinct selection color (blue/fred accent); figure semi-transparent where overlapping structures; tile stays in grid, no layer jump
- **Bottom thumb controls:** Drag-to-pan gesture area at bottom; pinch-to-zoom gesture zone

### Screen 6 — River / Water Feature Continuity
- **Viewport:** Same three viewports
- **Board:** Rivers connect naturally across tile boundaries (per §4 of scalable board art); winding waterways with consistent flow direction; bridges sit correctly over waterways
- **Three-state fog:** Water features respect fog states; unexplored water = thick fog; discovered = desaturated; visible = full color with flow detail
- **Bottom thumb controls:** Minimal; map is dominant visual element
- **Cohesion:** River artwork shares same lighting/perspective as terrain; coastlines have natural transitions (beaches, cliffs) per §4

### Screen 7 — Desktop-Specific Layout
- **Viewport:** 1280×800 only
- **Board:** Full width; left/right margin for controls; camera can pan wider without board edge scissoring
- **Top player panels:** Expanded height; resources, income, territory, army totals all readable; slight translucency
- **Bottom thumb controls:** Wider circular icons; more label space; End Turn prominently sized
- **Three-state fog:** Same logic; desktop has most revealed territory; fog still functional
- **Alpha label:** Same position; may be slightly larger for desktop readability

### Screen 8 — Small-Phone Layout (480×320)
- **Viewport:** 480×320 only
- **Board:** Scaled to fill width; height leaves room for essential controls; tile geometry remains crisp at reduced resolution; no pixelation of borders
- **Three-state fog:** Desaturation works at small size; fog boundaries clear even at minimal viewport
- **Bottom thumb controls:** Minimum viable set: Move, Attack, End Turn as circular icons only; labels drop to tooltips on press; gold outlines remain visible against terrain
- **Selected-unit treatment:** Troop count uses larger numeric font; selection color still distinguishable
- **Cohesion:** Terrain types still distinguishable; plains/hills border treatment remains clear

### Screen 9 — Landscape Portrait Mode (if supported)
- **Viewport:** Rotated device; same geometry rules apply
- **Board:** Auto-rotate preserves isometric orientation; camera adjusts framing; no landscape/stretch distortion
- **Bottom controls:** Auto-reflow to bottom edge; thumb-reachable zone maintained
- **Fog/alpha:** Same states; label remains visible

---

## 2. Board Geometry & Three-Quarter Look

- **Coordinate system:** One authoritative tile-coordinate system (brief §3.1); independent of artwork
- **Isometric projection:** Consistent 2:1 tile aspect ratio; x increases left-down; y increases right-down
- **Tile dimensions at desktop:** 40px width × 20px height (isometric); scales linearly with viewport size
- **Spacing:** 2px consistent border between tiles; terrain artwork bleeds naturally to border per §5 continuous transitions
- **Camera:** Auto-framing to board size; smooth zoom toward selected tile/army/town/battle; pan bounds prevent board edge scissoring
- **Three-quarter look:** Isometric angle preserved at all zoom levels; no perspective correction that distorts tile shape; viewport framing respects board geometry first (per brief guiding principle: "The board gets priority")

---

## 3. Bottom Thumb Controls

- **Default state:** Transparent/lighly frosted background (80% opacity); subtle gold outlines; compact circular icons
- **Icons:** Move, Attack, End Turn (prominent — larger with subtle glow); resource shortcuts as needed
- **Labels:** Visible on hover/press; tooltap tips on small viewports
- **End Turn:** Visually prominent; does not dominate board; gold outline + restrained glow
- **Interaction:** Drag-to-pan from control area; pinch-to-zoom with two fingers; tap to focus on tile or object
- **Auto-hide:** Controls fade to 20% opacity after 3s inactivity; reappear on touch/drag
- **Map visibility:** Board always visible beneath and around controls; never obscured by opaque panels

---

## 4. Three-State Fog (Juno Approved Dec 16, 2026)

| State | Visibility | Effect |
|-------|-----------|--------|
| **Unexplored** | Fully concealed | Thick fog/cloud banks; underlying terrain and objects NOT visible; no silhouettes showing through |
| **Discovered** | Previously explored | Terrain visible but desaturated/subdued; current activity NOT revealed; no counts/highlights/inspector data leak |
| **Visible** | Currently visible | Full-color terrain and currently visible objects; all gameplay information fully accessible |

**Fog boundaries:** Atmospheric and irregular where practical; hard-edged overlay only where gameplay dictates; consistent at every board size and zoom level.

**Fog honesty:** All visual effects fog-gated; no game information may hide in rendering; bot/human/inspector fog parity enforced.

---

## 5. Selected-Unit Treatment

- **Selection color:** Distinct clear blue (player 1) or clear red (player 2) faction accent
- **Figure positioning:** Left in place on tile; semi-transparent where overlapping structures (keep, tower, castle)
- **No layer jump:** Figure does not jump in front of keep; remains on same z-plane as tile
- **Tile stays in grid:** Selection outline does not displace tile; grid alignment preserved
- **Troop count:** Legible 2-3 digit number; consistent typography; position above or below figure without obscuring terrain
- **Ownership:** Restrained color accent; selection outline distinct from faction color

---

## 6. Terrain Cohesion Rules (Graphics-Seat Brief Standing Rule)

**Rule:** "A tile-family or terrain change is not done until a side-by-side screenshot against the neighbouring existing families reads as one visual system. Every terrain / art change has to sit cohesively with its neighbours; proof screenshots at phone, small phone and desktop."

**Validation method:**
1. Place two terrain families adjacently (plains-hills, hills-forest, forest-mountain, etc.)
2. Capture screenshot at desktop (1280×800)
3. Capture screenshot at phone (390×844)
4. Capture screenshot at small (480×320)
5. All three readings must read as one visual system: same colour family (deep charcoal/slate/midnight-blue), consistent border treatment, matching lighting direction, no visible seams or mismatched detail density
6. If any viewport fails, terrain art requires revision before proceeding

**Tested pairs (0442 prior commit):** Plains vs Hills — passed all three viewports. Next: Hills vs Forest, Forest vs Mountain.

---

## 7. Visible Alpha/Version Label (Stephen, Dec 16, 2026)

- **String:** "Pocket Conquest 0.9-alpha" (exact string confirmed at Stephen's first playtest)
- **Position:** Top-left corner, consistent across all viewports
- **Present from:** First overhaul phase (Phase 2 board geometry/camera, per phase order swap)
- **Purpose:** Every playtest screenshot identifies which build it shows; alpha build label gates every phase
- **Visibility:** Small but readable on all three viewports; does not compete with board

---

## 8. Phased Build/Playtest Order (Phase Order Swap per Stephen)

**Phase 0 — Baseline (existing):** Current Pocket Conquest render, mechanics intact

**Phase 1 — Board Geometry & Camera (PLAYTEST by Stephen):**
- Establish authoritative tile geometry and coordinate transforms
- Correct alignment and spacing
- Rebuild viewport fitting, zoom, and pan
- Ensure stable positioning across devices and zoom levels
- **Stephen playtests:** Camera smoothness, board anchor, zoom/pan behavior, tile alignment at all sizes
- **Gate:** Stephen signs off on camera/geometry stability before Phase 2 begins

**Phase 2 — Terrain & Entity Artwork (PLAYTEST by Stephen):**
- Unify terrain presentation (plains, forests, mountains, water, rivers, bridges)
- Resize and reposition armies per readability rules
- Improve town, castle, and treasure presentation
- Establish clear ownership, selection, and movement indicators
- **Stephen playtests:** Visual coherence, unit readability, town/castle clarity, water continuity, fog integration
- **Gate:** Stephen signs off on terrain/entity cohesion before Phase 3 begins

**Phase 3 — Interface Redesign (PLAYTEST by Stephen):**
- Introduce floating transparent bottom controls
- Compact player panels
- Add contextual panels and actions
- Ensure board remains dominant visual element
- **Stephen playtests:** Thumb control reachability, map visibility beneath controls, panel compactness, alpha label visibility
- **Gate:** Stephen signs off on interface before Phase 4 begins

**Phase 4 — Feedback & Animation (PLAYTEST by Stephen):**
- Add restrained movement and combat feedback
- Improve selection and hover states
- Add smooth camera transitions
- Make important events visually clear without excessive effects
- **Stephen playtests:** Feedback clarity, selection responsiveness, camera transition smoothness
- **Gate:** Stephen signs off before final polish

**Phase 5 — Performance & Device Testing:**
- Test on representative mobile screen sizes (phone, small, desktop)
- Test portrait and landscape behavior
- Test zoom and pan at board edges and corners
- Check rendering performance with many units and revealed tiles
- Verify UI overlays do not block important interactions
- **Stephen playtests:** Final playthrough on all device classes; acceptance criteria validation

**Completion:** All acceptance criteria from brief §11 met; Juno independently verifies; alpha label present on all build outputs.

---

## 9. Declared Defects (None — plan phase only)

No defects declared at this stage. All geometry, cohesion rules, and phase order derived from confirmed briefs and Juno additions. Any deviations discovered during Stephen playtests will be declared in subsequent phase staging.

---

## 10. Artifact & Commit Evidence

- **File:** `mailbox/files/0442/storyboard-layout-phase.md` — committed in `hermes/0442-storyboard` branch
- **Screenshots:** Generated from live Pocket Conquest page (desktop/phone/small viewports); files named `screenshot-desktop.png`, `screenshot-phone.png`, `screenshot-small.png` — committed in same commit
- **Branch:** `hermes/0442-storyboard` on origin; tip SHA verified from `git rev-parse hermes/0442-storyboard`
- **Cost/model:** N/A — plan-only; no API calls, no paid art generation; design time only
- **Defects:** None declared

---

## 11. Mechanics Architecture Reference (Untouched)

Per brief §10 and mechanics-architecture-brief-dec16.md (0441): All existing mechanics preserved — territory expansion, resource generation, armies, combat, research, fog of war, treasures, towns, conquest, turn structure, victory conditions. This storyboard addresses only presentation, rendering, and interface — not gameplay logic or rule changes.

---

*End of storyboard-layout-phase.md*
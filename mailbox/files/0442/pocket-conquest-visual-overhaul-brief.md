# Pocket Conquest — Visual and Interface Overhaul
## Design Direction and Implementation Brief

**Status:** Proposed direction  
**Product:** Pocket Conquest  
**Priority:** Mobile-first, responsive strategy-game experience

---

## 1. Vision

Rebuild Pocket Conquest's presentation so it feels like looking down at a living miniature kingdom—not operating a collection of menus.

The game board should be the star of the experience. The interface should float above it, provide clear information, and get out of the way whenever possible.

This is more than a graphics polish. It is a deliberate overhaul of the visual language, board rendering, camera behavior, entity presentation, and interface.

The existing strategic identity should remain intact: territory expansion, resource generation, armies, research, fog of war, treasures, towns, and conquest.

**Guiding principle: The board gets priority. The interface floats above it.**

## 2. What Needs to Improve

The current presentation has several issues that interrupt play:

1. **The board does not feel anchored.** Its scale and position can change dramatically, leaving too much unused background or making the board feel cramped.
2. **Tile alignment is inconsistent.** Tile borders, terrain artwork, and the isometric perspective do not always appear to share one geometry.
3. **Units are oversized.** Character artwork can overwhelm the board and compete with towns and castles.
4. **The visual language is fragmented.** Terrain, units, structures, borders, and interface elements can look like separate visual systems.
5. **The interface competes with the map.** Large opaque controls and persistent panels consume space that should be available to the game.

The redesign should address the underlying layout and rendering rules—not simply replace individual images.

## 3. Visual Design Principles

### 3.1 A Consistent Board

- Use one authoritative tile-coordinate system.
- Keep tile dimensions, spacing, perspective, and alignment consistent at every zoom level.
- Anchor all terrain and game entities to board coordinates.
- Keep the board centered and scaled intelligently within the available viewport.
- Avoid camera jumps and unexplained changes in board scale.

### 3.2 Unified Terrain and Structures

Create a cohesive art direction for:
- Plains and grassland
- Forests
- Mountains
- Rivers and water
- Towns and villages
- Castles and strongholds
- Ruins and points of interest
- Treasures
- Fog of war and undiscovered territory

Terrain should communicate useful gameplay information without making the board visually noisy.

### 3.3 Readable Armies

- Reduce the footprint of unit illustrations.
- Make troop counts immediately legible.
- Use consistent visual scale and placement for friendly and enemy units.
- Distinguish ownership through restrained color accents and selection outlines.
- Ensure units do not obscure important terrain or neighboring tiles.

### 3.4 Medieval Fantasy Identity

Preserve the dark medieval fantasy atmosphere, with a disciplined visual system:
- Deep charcoal, slate, and midnight-blue surfaces
- Restrained gold and copper accents
- Clear blue and red faction colors
- Consistent typography, iconography, borders, and lighting
- Rich terrain artwork balanced with readable tactical information

The goal is atmosphere and clarity—not decoration for its own sake.

## 4. Transparent, Floating Interface

The interface should use the screen as efficiently as possible.

### Bottom Controls

Replace the large opaque button tray with floating controls:
- Transparent or lightly frosted backgrounds
- Subtle gold outlines and restrained glow
- Compact circular icons
- Clear labels where space allows
- A visually prominent End Turn control that does not dominate the board

The map should remain visible beneath and around the controls.

### Top Player Panels

- Keep player identity, resources, income, territory, and army totals readable.
- Use compact, slightly translucent panels.
- Avoid unnecessary height and decoration.
- Preserve strong faction-color recognition.

### Contextual Panels

Information panels should appear when useful and collapse when not needed. Persistent interface elements should not unnecessarily cover playable territory.

## 5. Context-Aware Interface

The interface should respond to the player's current focus rather than permanently displaying every possible control.

| Player focus | Interface response |
|---|---|
| Kingdom overview | Show compact player status and essential controls |
| Selected army | Show movement, attack, and relevant unit information |
| Selected town | Show production, defenses, upgrades, and ownership |
| Selected treasure | Show treasure details and available interaction |
| Selected enemy or contested tile | Show relevant tactical information and available actions |

The player should not have to navigate a large menu to discover the actions relevant to the selected object.

## 6. Camera and Navigation

The board should occupy virtually all available game space.

### Core interactions

- Pinch to zoom on mobile.
- Drag to pan.
- Double-tap to focus on a tile or object.
- Smooth zoom toward the selected tile, army, town, or battle.
- Keep the selected object visible and comfortably framed.
- Preserve consistent tile geometry at every zoom level.
- Prevent controls and panels from unexpectedly shifting the board.

### Adaptive presentation

**Zoomed out:** Show the whole kingdom and keep controls minimal.

**Mid-level zoom:** Make terrain, borders, armies, and towns easy to distinguish.

**Close zoom:** Reveal useful detail and show contextual actions for the selected object.

Controls can become more compact or fade while the player navigates the map, then return when needed. Important status and turn controls must remain discoverable.

## 7. Rendering Architecture

Separate game state and coordinate logic from the artwork used to display it.

### Layer 1 — Board Engine

Responsible for:
- Tile coordinates
- Board dimensions
- Isometric projection
- Tile spacing and geometry
- Camera position
- Zoom and pan
- Viewport sizing

This layer defines where everything belongs.

### Layer 2 — Terrain Renderer

Responsible for:
- Terrain artwork
- Tile surfaces and borders
- Forests, mountains, plains, and water
- Fog of war
- Discovered and undiscovered territory
- Ownership and territory highlighting

### Layer 3 — Entity Renderer

Responsible for:
- Armies and troop markers
- Towns and castles
- Treasures
- Ruins and other map objects
- Selection indicators
- Movement, combat, and other animations

All entities must be positioned from game coordinates. Artwork must never determine the underlying position of a game object.

### Layer 4 — Interface

Responsible for:
- Player statistics
- Resources and income
- Turn information
- Orders
- Research
- Contextual actions
- Menu, Undo, and End Turn controls

The interface should be responsive and layered over the board without taking unnecessary space away from it.

**Critical architectural rule:** Game coordinates determine object placement. The artwork is rendered at those coordinates; it does not define them.

This separation should eliminate many of the current alignment and scaling problems and make future visual changes safer.

## 8. Mobile-First, Responsive Layout

Mobile should be treated as a primary experience, not a reduced desktop layout.

Requirements:
- Use the available viewport efficiently.
- Keep the board visible behind transparent controls.
- Avoid unnecessary scrolling.
- Support touch-friendly targets without oversized button backgrounds.
- Keep player information readable.
- Prevent interface overlap with important map interactions.
- Support portrait and landscape layouts where practical.

Desktop should use the same visual system while taking advantage of its larger screen.

## 9. Proposed Implementation Sequence

### Phase 1 — Visual Identity and Design System
- Establish colors, typography, iconography, borders, and lighting.
- Define consistent scales for tiles, units, towns, and other entities.
- Create interface rules for transparency and compact controls.

### Phase 2 — Board Rendering and Camera
- Establish authoritative tile geometry and coordinate transforms.
- Correct alignment and spacing.
- Rebuild viewport fitting, zoom, and pan.
- Ensure stable positioning across devices and zoom levels.

### Phase 3 — Terrain and Entity Artwork
- Unify terrain presentation.
- Resize and reposition armies.
- Improve town, castle, and treasure presentation.
- Establish clear ownership, selection, and movement indicators.

### Phase 4 — Interface Redesign
- Introduce floating transparent bottom controls.
- Compact the player panels.
- Add contextual panels and actions.
- Ensure the board remains the dominant visual element.

### Phase 5 — Feedback and Animation
- Add restrained movement and combat feedback.
- Improve selection and hover states.
- Add smooth camera transitions.
- Make important events visually clear without excessive effects.

### Phase 6 — Performance and Device Testing
- Test on representative mobile screen sizes.
- Test portrait and landscape behavior.
- Test zoom and pan at board edges and corners.
- Check rendering performance with many units and revealed tiles.
- Verify that UI overlays do not block important interactions.

## 10. What Should Stay the Same

This is a presentation and rendering overhaul, not an automatic redesign of the game rules.

Preserve the existing mechanics wherever they are sound:
- Territory expansion
- Resource generation and economy
- Armies and combat
- Research and technology
- Fog of war
- Treasures
- Towns and conquest
- Turn structure and victory conditions

Review the existing game logic before changing it. Keep working systems intact and isolate visual changes from gameplay behavior wherever possible.

## 11. Acceptance Criteria

The overhaul should not be considered complete until:

- Tiles align consistently at every zoom level.
- The board remains anchored and sensibly framed.
- Terrain, units, towns, and treasures share a coherent visual language.
- Units are readable without overwhelming their tiles.
- Transparent bottom controls allow the map to remain visible.
- Player status remains legible without consuming excessive space.
- Contextual controls appear for the selected object.
- Pinch-to-zoom, pan, and focus interactions feel smooth and predictable.
- Mobile and desktop layouts both work without clipping or unnecessary scrolling.
- Existing gameplay mechanics continue to work correctly.

## 12. Final Design Commitment

Pocket Conquest should feel like a living miniature kingdom viewed from above.

The map is the experience. The interface is a transparent layer of tools that supports it.

Use the full screen. Keep controls light and contextual. Make the board geometrically reliable. Preserve the strategic depth and medieval fantasy atmosphere.

**Do not just make the existing screen prettier. Rebuild the presentation so the game is clearer, more immersive, and more enjoyable to play.**

## Juno additions (Stephen approved Dec 16, 2026)
- Fog honesty: all visual effects fog-gated; no game information may hide in rendering. Bot/human/inspector fog parity.
- Selected unit: distinct selection color, figure left in place and semi-transparent where it overlaps structures; no layer jump in front of keep. Tile stays in grid.
- Phase order swap: board geometry/camera (Phase 2) before visual identity (Phase 1); art decisions depend on settled tile geometry.
- Reference image: Stephen's Dec 16 diorama render (turn 18 state) is the visual target.
- Three-state fog (Stephen, Dec 16, 2026): currently visible tiles full-color; discovered-but-not-visible tiles desaturated; unexplored tiles under thick fog/cloud banks with no silhouettes showing through. An enemy in fog disappears from player information entirely, not just visually — no counts, highlights, or inspector data leak through the fog.
- Alpha build label (Stephen, Dec 16, 2026): the overhaul preview carries a visible in-game alpha/version label (e.g. "0.9-alpha"; exact string confirmed at Stephen's first playtest) from the first overhaul phase, so every playtest screenshot identifies which build it shows.

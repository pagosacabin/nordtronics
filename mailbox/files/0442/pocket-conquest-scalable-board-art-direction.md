# Reference for 0442 — scalable board art direction (Stephen, Dec 16, 2026)

Stephen's governing direction, Dec 16: map size is **selectable** (6x6 / 7x7 / 8x8 / 9x9), not a replacement of 8x8 with 9x9. Where the document below says "expanding from 8x8 to 9x9," read it as: the visual system must support every selectable size without redesign. Mechanics first; graphics overhaul is the Graphics seat's proving work, cohesion-checked, Stephen's eyes gate it.

---

# Pocket Conquest — Scalable Board Art Direction

**Purpose:** Visual design and rendering direction for the Pocket Conquest board overhaul  
**Scope:** Board presentation, terrain artwork, water features, camera, and extensibility  
**Out of scope:** Gameplay mechanics, combat rules, recruitment rules, and economy design

---

## 1. Core Direction

Treat the board as a scalable visual world, not a fixed 8×8 illustration.

The board is expanding from 8×8 to 9×9, and the visual system should support future board dimensions without requiring a redesign each time.

**Guiding principle: One unified world, expandable in every direction.**

The game board should remain the dominant visual element. Interface controls should float above it with transparent or lightly frosted backgrounds so the player can continue seeing the map beneath them.

## 2. Scalable Board and Camera

The rendering system should support:

- Consistent tile geometry regardless of board dimensions.
- A coordinate system independent of the artwork.
- Terrain, structures, and units anchored to tile coordinates.
- Camera framing that adjusts automatically to the board size.
- Smooth zooming and panning.
- Crisp, readable artwork at different zoom levels.
- No stretching, distortion, or alignment drift when board dimensions change.
- Responsive layouts for mobile and desktop.

The board renderer should not assume that the board is always 8×8 or 9×9.

## 3. Terrain Artwork

Develop a cohesive visual language for all terrain types. Terrain should connect naturally across neighboring tiles rather than looking like a collection of unrelated square images.

Core terrain should include:

- Plains and grassland
- Forests
- Mountains and rocky terrain
- Rivers and water
- Lakes
- Coastlines and shorelines
- Marshes and wetlands
- Roads and paths

Terrain should remain visually rich while preserving clear tile boundaries and tactical readability.

## 4. Water Features

Water should become a major part of the visual identity of the world. It should feel like a continuous landscape feature, not disconnected blue patches on individual tiles.

### Rivers

- Winding waterways that connect naturally across neighboring tiles.
- Consistent flow direction and width where segments meet.
- Natural bends and variations.
- Banks and shoreline details that blend into surrounding terrain.

### Lakes

- Larger bodies of water that can span multiple tiles.
- Natural shorelines rather than hard square edges.
- Varied surrounding terrain, including forests, grassland, and rocky banks.

### Coastlines

- Natural transitions between land and water.
- Beaches, rocky shores, cliffs, and coves.
- Water and land edges that align cleanly across tile boundaries.

### Bridges

- Visually distinctive structures that sit naturally over rivers.
- Bridge artwork aligned to the underlying board geometry.
- Consistent scale relative to units, towns, and terrain.

### Future water details

Consider adding:
- Waterfalls
- Rapids
- Small streams
- Marshes
- Islands
- Harbors and docks
- Boats and ships as future visual components

These are visual accommodation goals, not a commitment to specific gameplay mechanics.

## 5. Continuous Terrain and Tile Transitions

A key rendering requirement is that connected landscape features must look continuous across tile boundaries.

This applies to:

- Rivers and streams
- Lakes and coastlines
- Forest boundaries
- Mountain ranges
- Roads and paths
- Bridges
- Fog-of-war transitions

Avoid the appearance of isolated square patches where a feature should flow naturally through the landscape.

The renderer should determine how neighboring tiles connect and select or compose appropriate visual transitions.

## 6. Fog of War

Fog of war should be integrated into the board's visual language.

Use three distinct visual states:

1. **Unexplored:** Concealed by atmospheric fog. The underlying terrain and objects should not be visible.
2. **Discovered:** Previously explored terrain remains visible but desaturated or subdued. Current activity should not be revealed merely because the tile was explored in the past.
3. **Visible:** Full-color terrain and currently visible objects.

Fog boundaries should feel atmospheric and irregular where practical, rather than appearing as an arbitrary hard-edged overlay.

The fog system must work consistently at every supported board size and zoom level.

## 7. Units, Structures, and Future Components

The visual system should accommodate additional components without requiring a board redesign.

Examples include:

- Infantry
- Archers
- Knights
- Siege equipment
- Ships
- Towns and villages
- Castles and strongholds
- Treasures
- Ruins and landmarks

All components should share a consistent visual scale and be positioned using board coordinates. Their artwork must not determine their underlying game position.

This document addresses only their visual presentation and compatibility with the board renderer—not their mechanics or statistics.

## 8. Interface and Screen Usage

The board should use as much of the available screen as practical.

- Bottom controls should have transparent or lightly frosted backgrounds.
- Use compact floating controls with subtle outlines and clear icons.
- Keep player information readable but compact.
- Avoid large opaque control bars that hide the map.
- Let contextual interface elements appear when useful and recede when not needed.
- Preserve map visibility during zooming and navigation.

The interface should support the board, not compete with it.

## 9. Visual Consistency

Preserve the dark medieval fantasy identity while bringing every visual element into one coherent system.

Suggested visual language:

- Deep charcoal, slate, and midnight-blue surfaces.
- Restrained gold and copper accents.
- Clear blue and red faction colors.
- Rich but controlled terrain detail.
- Consistent lighting, scale, perspective, borders, and iconography.
- Readable selection indicators and ownership highlights.

Atmosphere should enhance clarity rather than obscure it.

## 10. Implementation Priorities

1. Make the board renderer independent of fixed board dimensions.
2. Establish authoritative tile geometry and coordinate transforms.
3. Make camera framing, zoom, and pan responsive to board size.
4. Unify terrain artwork and tile transitions.
5. Add continuous rivers, lakes, coastlines, and bridges.
6. Integrate the three fog-of-war visual states.
7. Ensure units, structures, and future components anchor to tile coordinates.
8. Apply the transparent floating interface.
9. Test alignment and readability across board sizes, zoom levels, and device sizes.

## 11. Acceptance Criteria

The visual overhaul should satisfy the following:

- The same rendering system supports 8×8, 9×9, and future board dimensions.
- Tile geometry remains consistent at every zoom level.
- The board is framed sensibly on mobile and desktop.
- Terrain and entities remain anchored to their correct coordinates.
- Rivers and other connected landscape features align naturally across tiles.
- Lakes and coastlines have convincing natural transitions.
- Bridges sit correctly over waterways.
- Fog of war supports unexplored, discovered, and visible states.
- Additional unit and structure artwork can be introduced without redesigning the board.
- Transparent interface controls preserve visibility of the map.
- The world remains visually coherent, readable, and recognizably Pocket Conquest.

---

## Final Design Commitment

Pocket Conquest should feel like a living miniature kingdom viewed from above.

Build the board as a scalable world with consistent geometry, connected terrain, richer water features, integrated fog of war, and room for future visual components.

Keep the map front and center. Let the interface float above it. Make the renderer independent of board size.

**One unified world, expandable in every direction.**

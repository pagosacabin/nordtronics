# Fog fix brief Dec 19, 2026

Stephen verdict: End Turn + Fog buttons great, everything else needs work. Keep buttons untouched.

Diagnosis (external review, Stephen approved feeding):
- Fog renders in headless Chromium phone size, fog-on/off differ, but too faint (~55% opacity, blurred edge = light haze).
- Fogged block is north quadrant, mostly behind top HUD/off-screen when panned east. Phone browser mask/filter chain may still fail - verify on phone-size rendering, not just desktop.
- Fog leaks: units/buildings/treasure in separate layers under fog show through. Treasure at D1 in fogged cell plainly visible. Breaks fog-honesty.
- Skip clipPath swap suggested in handoff. Fix: cut fogged cells out of units+buildings layers (clip-path excluding those cells), make fog much more opaque.
- Tile info fake: terrain label from formula (col*7+row*13), not art. Will call grass "River".
- Painted buttons: Menu/Research/Undo/top-right icons are HUD pixels, not buttons.
- Blurry HUD: 960px scaled up on phone.
- Legend floats over board, blocks tiles.
- Baked-in cloud in base image competes with game fog.
- Layered-image fine for look prototype. Before rules engine, move to tile-data model (terrain/owner/unit/visibility per cell, board drawn from it) - fixes fog leak + fake tile info together.

Also: board-alignment-review-dec19.md in mailbox/files/0452/ - one master geometry, audit layers (board 960x1027 aligned, fog-tile 1024 mismatch), verify IMG_CORNERS vs grid art, fog+selection same polygons, no CSS offsets.

Deliverable: fog fix built, before/after screenshots at phone size, fog-on vs fog-off visibly differ, no unit/building/treasure visible in fogged cells. Juno validates screenshots + live URL before Stephen playtest. Preview only.

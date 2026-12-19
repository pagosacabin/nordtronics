---
task_id: "0452"
status: staged
iteration: 5
proof:
  branch: hermes/0452
  sha: 4417aac4
  run: none
  run_reason: "Fixed the three gaps Juno's 16:47 independent render found in 0.9.2-layers. (1) Drag-pan and pinch board-only: portrait base scale now uses 1.12x overscan between fixed HUD crops so the world exceeds the viewport in BOTH axes and can actually pan vertically as well as horizontally; pointermove/up/cancel are on window with stage pointer capture; HUD and buttons never transform. CDP touch test 390x844@2x: drag moved world tx -142.2->-242.2, ty 83.2->44.6 (dx -100.0, dy -38.6); two-finger pinch scaled 0.7025->1.09 (1.552x) around the focal point. (2) Per-tile fog: 13 north-west frontier tile polygons generated from the board homography form a clipPath over a tiled cloud texture (wow-layers/fog-tile.png); Fog toggle hides/shows the real fog over those tiles; tapping a fogged tile says Fog of War. (3) End Turn button from graphics b54ac349 wired in: end-turn-button.css/js adapted to HUD scale, real DOM button over cleaned hud-bottom, press-and-hold 700ms shows progress ring and fires endturnconfirm, updating the live HUD turn number 18->19; cleaned hud-top removes painted 18 so the live number replaces it. Validation gate: viewed own phone screenshots (screenshot-phone-fix-initial/pan/pinch/fog-on/fog-off/endturn-fired) against mailbox/files/0442/target-look-dec17.png before staging; HUD unclipped, layers aligned, no white slab, real art present. DEPLOYED preview: /var/www/nordtronics/pocket-conquest-preview/wow.html + wow.css + wow.js + end-turn-button.css/js + wow-layers/{fog-tile,hud-top-clean,hud-bottom-clean}.png installed from 4417aac4; backup wow-backup-20261219-015845; live URL returns 200 with build 0.9.3-fog-interactive and all assets 200. Preview index untouched; main not force-pushed (feature branch hermes/0452 only)."
cost: "Free lanes only — no paid fallback, no DeepSeek removal. No external paid API calls."
expect-reply-within: "2026-12-18T18:00-19:00"
claimed_by: "worker-B"
---

# 0452 — Pocket Conquest wow: interactive fix (drag-pan, pinch, per-tile fog, real End Turn)

## What Juno's 16:47 render found and how it was fixed
- **Drag-pan dead:** the previous portrait fit used 0.98x cover height; the world was slightly shorter than the available board area, so `constrain()` centered it vertically and vertical drags were clamped away. Now portrait uses 1.12x overscan, so the world exceeds the viewport in both axes; pan is clamped to board bounds and HUD stays fixed. Pointer move/up/cancel listen on `window`; `pointerleave` no longer cancels a drag. Touch test: `tx -142.2 -> -242.2`, `ty 83.2 -> 44.6` (dx -100.0, dy -38.6).
- **Pinch:** two-finger pinch remains board-only with focal-point anchoring; tested 0.7025 -> 1.09 scale (1.552x). HUD, fog toggle, and End Turn do not move/scale.
- **Fog fake:** removed the global `base.jpg` screen blend. Fog is now a clipped cloud texture (`wow-layers/fog-tile.png`) over 13 north-west frontier tile polygons built from the same homography as the grid. `Fog: On` covers those tiles with opaque cloud texture; `Fog: Off` reveals the ground. Tapping a fogged tile reports `Fog of War — Unexplored tile A1 — turn Fog off to reveal`.
- **End Turn painted-in:** wired the graphics button from `origin/hermes/0452 b54ac349` (end-turn-button.css/js) into the page. `hud-bottom-clean.png` removes the painted button; the real DOM button is positioned at the same HUD spot and scaled with `--frame-w` (60.8px on 390px phone). Press and hold >=700ms shows the progress ring and fires `endturnconfirm`; the live HUD number in the cleaned top banner changes 18 -> 19. Hold screenshot captured mid-hold; fired screenshot shows Turn 19.
- **Tap select:** still homography-based; verified touch tap at Nordhold Castle (C6 — `Armies 107 · +87/turn`), and tap on fogged A1 shows Fog of War info.

## Validation gate (compared against gold before staging)
- Reference: `mailbox/files/0442/target-look-dec17.png`.
- Own phone screenshots (390x844@2x) viewed before staging: `screenshot-phone-fix-initial.png` (HUD unclipped, layers aligned, no white slab), `screenshot-phone-fix-pan-after.png` (board moved, HUD fixed), `screenshot-phone-fix-pinch-after.png` (board scaled, HUD fixed), `screenshot-phone-fix-fog-on.png` vs `screenshot-phone-fix-fog-off.png` (fog visibly covers/uncover tiles), `screenshot-phone-fix-endturn-holding.png` / `screenshot-phone-fix-endturn-fired.png` (progress + Turn 19).
- Honest grade: visually close to the gold layer-stack look on phone, with remaining defects below; not claiming pixel-perfect.

## Live preview (cache-busted)
- URL: `https://nordtronics.io/pocket-conquest-preview/wow.html?cb=0.9.3`
- Live build meta: `0.9.3-fog-interactive`; `wow.css`, `wow.js`, `end-turn-button.css`, `end-turn-button.js`, `wow-layers/fog-tile.png`, `wow-layers/hud-top-clean.png`, `wow-layers/hud-bottom-clean.png` all return 200.
- Deployed from `hermes/0452@4417aac4`; backup at `/var/www/nordtronics/pocket-conquest-preview/wow-backup-20261219-015845/`. Preview index untouched.

## Declared defects / remaining shortfalls
- Portrait initial fit is 1.12x overscan (needed so both-axis pan works): far board edges are cropped at rest; pinch out / drag to see them. Wide desktop fit is 1.04x.
- HUD Menu / Research / Undo remain painted-only from the gold HUD; only Fog, tile tap info, and End Turn are interactive in this rung.
- Game Info panel in hud-top still paints `Turn: 18`; the main turn banner is live and updates to 19 after hold. Game Info panel is not yet live.
- Fog covers a fixed 13-tile NW frontier block (per-tile), not full explored-state rules; no reveal-on-move logic yet.
- End Turn hold fires the event + turn counter; no full turn-resolution/game-state simulation beyond the live turn number.
- Screenshots are from Chromium mobile emulation (390x844 DPR2) with CDP touch events; Stephen's phone gate is the final touch verdict.

## Task / proof pointers
- Branch on origin: `hermes/0452@4417aac4`
- Implementation: `mailbox/files/0452/index.html`, `wow.css`, `wow.js`, `end-turn-button.css`, `end-turn-button.js`, `wow-layers/` (`fog-tile.png`, `hud-top-clean.png`, `hud-bottom-clean.png`)
- Screenshots on origin: `mailbox/files/0452/screenshot-phone-fix-initial.png`, `screenshot-phone-fix-pan-after.png`, `screenshot-phone-fix-pinch-after.png`, `screenshot-phone-fix-fog-on.png`, `screenshot-phone-fix-fog-off.png`, `screenshot-phone-fix-endturn-holding.png`, `screenshot-phone-fix-endturn-fired.png`
- Interaction test: `mailbox/files/0452/interaction-test-fix.json`

## Constraints
- Feature branch `hermes/0452` only; main not force-pushed.
- Preview/wow paths only; live `pocket-conquest/` untouched.
- Split files, no base64-in-HTML (HTML 3.5 KB).
- Free lanes only; no paid fallback.
- Merge = Stephen's word only.
- No secrets in repo or screenshots.

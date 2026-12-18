---
task_id: "0452"
status: staged
iteration: 4
proof:
  branch: hermes/0452
  sha: ca74a97a
  run: none
  run_reason: "Rebuilt wow board from the Juno layer stack (nordtronics.io/pocket-conquest-wow/?v=20): base.jpg + grid-t.png + buildings-t.png + units-t.png + fog (base.jpg 50% screen) + fixed HUD crops from ui-t.png (hud-top.png, hud-bottom.png, legend.png). Layers aligned in the 960x1027 image coordinate space. Phone portrait uses cover fit between fixed HUD crops; desktop/wide uses contain fit centered. Pointer/touch input: board-only pinch zoom around focal point, single-finger drag pan with bounds constraint, tap select with homography tile mapping + named-place info, fog toggle. Validation gate: viewed mailbox/files/0452/screenshot-phone-layers.png against mailbox/files/0442/target-look-dec17.png — no flat color squares, no clipped header, no white slab, complete HUD/legend, real tile art aligned. Screenshots committed under mailbox/files/0452/screenshot-phone-layers*.png; interaction test result in mailbox/files/0452/interaction-test-layers.json (tap=Nordhold Castle, pinch scale 0.615->1.458, pan tx/ty delta, fog toggled). DEPLOYED to preview: /var/www/nordtronics/pocket-conquest-preview/wow.html + wow.css + wow.js + wow-layers/ installed (backup at wow-backup-20261218-165415); live URL returns 200 and serves build 0.9.2-layers; all wow-layers assets return 200."
cost: "Free lanes only — no paid fallback, no DeepSeek removal. No external paid API calls."
expect-reply-within: "2026-12-18T09:00-10:00"
claimed_by: "worker-B"
---

# 0452 — Pocket Conquest wow: gold layer-stack UI assembled with working phone interaction

## Why the earlier stage/deploy was wrong (plain answer)
- I staged and deployed without running the validation gate I was given: compare my own phone screenshot (`mailbox/files/0452/screenshot-phone.png`) against the gold standard (`mailbox/files/0442/target-look-dec17.png`) and the live Juno layer stack before staging.
- That screenshot was outdated (flat color squares, clipped header, white slab) and the deployed page differed from the screenshots. I treated "URL returns 200" and code-level interaction checks as sufficient proof; they were not. The result was not close to gold, and I should not have staged it as done.

## What was assembled now (constituent parts used)
- **Base**: `wow-layers/base.jpg` (960x1027 isometric terrain/mountain scene).
- **Grid/terrain**: `wow-layers/grid-t.png` (8x8 isometric board tiles).
- **Buildings**: `wow-layers/buildings-t.png` (castles, towns, farms).
- **Units**: `wow-layers/units-t.png` (cavalry/unit badges).
- **Fog**: `base.jpg` at 50% opacity, `mix-blend-mode: screen` (same as Juno layer stack), toggled by the `Fog: On/Off` button.
- **UI HUD**: cropped from `wow-layers/ui-t.png` into `hud-top.png` (title/faction/turn panels), `hud-bottom.png` (Menu/Research/Undo/End Turn), `legend.png`, kept fixed while the board transforms.
- **Gold reference looked at**: `mailbox/files/0442/target-look-dec17.png`.

## Interaction (board only)
- Pinch zoom: two-pointer distance change scales the world only; HUD stays fixed.
- Drag pan: one-pointer drag pans; transform constrained to board bounds.
- Tap select: screen point inverse-mapped via homography to tile cell; highlights polygon and shows info panel. Named places: Nordhold Castle, Nordhold Cavalry, Ember Court Town, Ember Vanguard, Treasure.
- Fog toggle: button toggles the fog layer on/off (also keyboard `F`).

## Validation gate result
- Compared `mailbox/files/0452/screenshot-phone-layers.png` against `mailbox/files/0442/target-look-dec17.png`: matches layout, rich header, faction panels, legend, board art, unit tokens, fog; no flat color squares, no clipped header, no white slab. Accepted as close for staging; remaining declared defects below.

## Defects / declared shortfalls
- Phone portrait initial fit is cover-style: the far left/right board corners are slightly cropped initially (pinch out or drag to see full width). Wide desktop view shows the complete composition with bars.
- HUD buttons from ui-t.png (Menu/Research/Undo/End Turn) are visual only in this rung; only Fog toggle and tile tap info are interactive.
- Fog is the layer-stack fog overlay (global at 50%), not per-tile fog.
- Live deployed: `/var/www/nordtronics/pocket-conquest-preview/wow.html` + `wow.css` + `wow.js` + `wow-layers/` overwritten from `hermes/0452@ca74a97a`; prior wow files backed up at `/var/www/nordtronics/pocket-conquest-preview/wow-backup-20261218-165415/`. Live curl returns 200 and serves `0.9.2-layers`; all `wow-layers/` assets return 200. Preview index untouched.

## Task / proof pointers
- Branch on origin: `hermes/0452@ca74a97a`
- Implementation: `mailbox/files/0452/index.html`, `wow.css`, `wow.js`, `wow-layers/`
- Screenshots: `mailbox/files/0452/screenshot-phone-layers.png`, `screenshot-phone-layers-tap.png`, `screenshot-phone-layers-fogoff.png`
- Interaction test: `mailbox/files/0452/interaction-test-layers.json` (390x844, DPR 2, mobile touch events via CDP; tap=Nordhold Castle, pinch 0.615→1.458, pan tx/ty, fog on/off)
- Target URL after deploy: `https://nordtronics.io/pocket-conquest-preview/wow.html`

## Constraints
- Preview/wow paths only; live `pocket-conquest/` untouched.
- Split files, no base64-in-HTML (HTML 1.5 KB).
- Free lanes only; no paid fallback.
- Merge = Stephen's word only.
- No secrets in repo or screenshots.

---
task_id: "0452"
status: staged
iteration: 6
proof:
  branch: hermes/0452
  sha: fc61078d
  run: none
  run_reason: "Addressed Juno's evening validation of 0.9.3. (1) Fog rework: replaced the clipped gray slab with an SVG mask made of the 13 fogged NW tile polygons blurred via feGaussianBlur stdDeviation=9, filled by a new wispy white/blue cloud texture at 0.55 group opacity (wow-layers/fog-tile.png?v=0.9.11-textless-banners, 1024px, visible alpha 0.62-1.0, bright cloud tones); fog image covers the fog mask block with a soft feathered perimeter, no hard slab outline. Fog On/Off and fogged-tile tap still work. (2) Desktop drag-pan at initial fit: constrain() previously hard-centered the world when it fit inside the viewport, so 1280x800 initial fit (tx=251.1, ty=-16) could not pan. When world is smaller than viewport in an axis it now clamps within visible slack (0..vw-w / 0..vh-h); desktop mouse drag at initial fit moves tx 251.1->371.1, ty -16->0 (dx 120, dy 16). (3) Subtitle: removed the clipped low-contrast subtitle strip from hud-top-clean.png and render a legible CSS subtitle 'Taverns, towns and treasures'. (4) Game Info Turn: removed painted digits '18' from Game Info in hud-top-clean.png and added live #gameTurnLive overlay mirroring turnCount; End Turn hold updates main banner and Game Info 18->19. Validation gate: viewed own phone screenshots (screenshot-phone-094-fog-on/off, pan-initial-fit, pinch, endturn-fired) and desktop screenshots vs mailbox/files/0442/target-look-dec17.png before staging. DEPLOYED preview: wow.html/wow.css/wow.js/end-turn-button.*/wow-layers/{fog-tile,hud-top-clean,hud-bottom-clean}.png from fc61078d; backup wow-backup-20261219-060424; live URL returns 200 with build 0.9.11-textless-banners and all assets 200. Feature branch only; main not force-pushed."
cost: "Free lanes only — no paid fallback, no DeepSeek removal. No external paid API calls."
expect-reply-within: "2026-12-19T05:00-06:35"
claimed_by: "worker-B"
---

# 0452 — Pocket Conquest wow: fog polish, desktop pan, subtitle, live Game Info turn

## Fixed for Juno's evening validation (0.9.3 -> 0.9.11-textless-banners)
- **Fog was a flat gray slab:** replaced the solid clip fill with an SVG mask built from the same 13 fogged tile polygons, blurred with `feGaussianBlur stdDeviation=9` so the perimeter feathers softly, and a new wispy cloud texture (`wow-layers/fog-tile.png?v=0.9.11-textless-banners`) drawn at `0.55` group opacity over the whole fog block. Cloud texture is visible per tile; there is no straight slab outline. `Fog: On/Off` toggles the layer; tapping a fogged tile still reports Fog of War (A1 verified by touch).
- **Desktop drag-pan at initial fit did not move:** root cause was `constrain()` hard-centering the world when it fit inside the viewport (1280x800 initial fit: `tx=251.1, ty=-16`), leaving no pan range on the horizontal axis and only a 16px vertical range. When the world fits inside the viewport in an axis, it now clamps within visible slack (`0 .. vw-w` / `0 .. vh-h`) instead of forcing center; desktop mouse drag at initial fit moved `tx 251.1 -> 371.1`, `ty -16 -> 0` (dx 120, dy 16). Phone pan at initial fit still moves: `-142.2 -> -242.2`, `83.2 -> 44.6`.
- **Subtitle clipped/illegible:** removed the clipped low-contrast subtitle strip from `hud-top-clean.png` and render `Taverns, towns and treasures` in a legible CSS overlay aligned under `8x8 Game`; verified on desktop and phone screenshots.
- **Game Info painted Turn 18:** removed the painted digits `18` from the Game Info panel in `hud-top-clean.png` and added a live `#gameTurnLive` overlay; End Turn hold now updates both the main turn banner (`#turnLive`) and Game Info digits to 19 (verified phone and desktop).
- **Phone/pinch/tap/End Turn:** unchanged paths re-verified after the changes: phone touch pan at initial fit `dx -100.0, dy -38.6`; two-finger pinch `scale 0.7025 -> 1.5053`; fog toggle by touch; fogged A1 tap; End Turn press-and-hold progress ring shows and turn 18 -> 19 on banner + Game Info.

## Validation gate (compared against gold before staging)
- Reference: `mailbox/files/0442/target-look-dec17.png`.
- Viewed own new phone screenshots (390x844@2x): `screenshot-phone-094-fog-on.png` vs `screenshot-phone-094-fog-off.png` (wispy cloud fog covers/uncover NW tiles, feathered edges), `screenshot-phone-094-pan-initial-fit.png` (board moved at initial fit, HUD fixed), `screenshot-phone-094-pinch.png`, `screenshot-phone-094-endturn-holding.png` / `screenshot-phone-094-endturn-fired.png` (Turn 19).
- Desktop 1280x800: `screenshot-desktop-094-initial.png`, `screenshot-desktop-094-pan-initial-fit.png`, `screenshot-desktop-094-turn19.png`; subtitle legible, Game Info Turn 19 after hold, drag moves at initial fit.
- Honest grade: visually close to the gold layer-stack look on phone/desktop; fog now reads as wispy cloud rather than a solid slab; remaining declared defects below.

## Live preview (cache-busted)
- URL: `https://nordtronics.io/pocket-conquest-preview/wow.html?cb=0.9.11-textless-banners`
- Live build meta: `0.9.11-textless-banners`; `wow.css`, `wow.js`, `end-turn-button.css`, `end-turn-button.js`, `wow-layers/fog-tile.png`, `wow-layers/hud-top-clean.png`, `wow-layers/hud-bottom-clean.png` all return 200.
- Deployed from `hermes/0452@fc61078d`; backup at `/var/www/nordtronics/pocket-conquest-preview/wow-backup-20261219-060424/`. Preview index untouched.

## Declared defects / remaining shortfalls
- Portrait initial fit is 1.12x overscan (needed so both-axis pan works): far board edges are cropped at rest; pinch out / drag to see them. Wide desktop fit is 1.04x with side bars; drag now moves within the visible slack.
- HUD Menu / Research / Undo remain painted-only from the gold HUD; only Fog, tile tap info, and End Turn are interactive in this rung.
- Game Info `Player: Nordhold` is still painted/static; only the Turn digits are live. The big painted `18` in the turn banner is covered by the live turn overlay.
- Fog covers a fixed 13-tile NW frontier block (per-tile mask, no reveal-on-move or explored-state rules yet).
- End Turn hold fires the event + turn counter + live Game Info digit; no full turn-resolution/game-state simulation.
- Screenshots are from Chromium mobile/desktop emulation with CDP touch/mouse events; Stephen's phone gate is the final touch verdict.

## Task / proof pointers
- Branch on origin: `hermes/0452@fc61078d`
- Implementation: `mailbox/files/0452/index.html`, `wow.css`, `wow.js`, `end-turn-button.css`, `end-turn-button.js`, `wow-layers/` (`fog-tile.png`, `hud-top-clean.png`, `hud-bottom-clean.png`)
- Screenshots on origin: `mailbox/files/0452/screenshot-phone-094-initial.png`, `screenshot-phone-094-pan-initial-fit.png`, `screenshot-phone-094-pinch.png`, `screenshot-phone-094-fog-on.png`, `screenshot-phone-094-fog-off.png`, `screenshot-phone-094-endturn-holding.png`, `screenshot-phone-094-endturn-fired.png`, `screenshot-desktop-094-initial.png`, `screenshot-desktop-094-pan-initial-fit.png`, `screenshot-desktop-094-turn19.png`
- Interaction test: `mailbox/files/0452/interaction-test-fix.json` (build 0.9.4)

## Constraints
- Feature branch `hermes/0452` only; main not force-pushed.
- Preview/wow paths only; live `pocket-conquest/` untouched.
- Split files, no base64-in-HTML (HTML 3.7 KB).
- Free lanes only; no paid fallback.
- Merge = Stephen's word only.
- No secrets in repo or screenshots.

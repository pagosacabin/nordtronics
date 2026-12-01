---
task_id: "0308"
status: in_progress
iteration: 4
proof: []
notes: "Filed 2026-12-01 on Stephen's word (\"File the personality pass now\"). Iteration 2 (14:11): Stephen added the title-screen key art from his ChatGPT session — faction emblems (Nordhold wolf, Ember Court phoenix), crown centerpiece above the title, gold joins Ember's palette. Iteration 3 (14:13): artwork/interface separation made explicit — the splash scene is a background layer optimized for mobile screens; NEW GAME / CONTINUE / SETTINGS / HOW TO PLAY are real interactive controls above it, never baked into the artwork; existing mechanics and navigation preserved. Base: hermes/0306-page-moved-flag @ 713a783d80038a871de033ff161dc23d8905ef7a — the integration has not run yet; this pass is page-only, so the 0307 engine branch merges separately at integration with no file overlap. Stack the branch on the 0306 tip. Do NOT merge to hermes/v11-integration or main, no deploy, no preview refresh — Stephen peer-reviews, then his word."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T21:15:30+00:00"
lease_until: "2026-12-01T22:45:30+00:00"
---

# 0308 — Pocket Conquest personality pass: modern board look, faction identity, the capital-fall moment

## Assignment
- Hermes: presentation-layer build (page only), tap-sequence + screenshot proof, stage proof.
- Newton: code support if Hermes routes it via Herdr.
- Copilot: peer review. If quota blocks again, NVIDIA nemotron substitute as on 0298–0307 — say which ran.
- Juno: independent verification of the branch SHA and proof before close.

## Context
Stephen's direction (Dec 1): "board game feel but nice modern," and two named goals —
- **B. Give the game personality.** Lean into the Nordhold vs Ember Court conflict. Nordhold: steel, ice, blue, silver. Ember Court: fire, crimson, orange, black. Barbarians: neutral, weathered brown. Make the player feel like they're commanding a kingdom.
- **C. Make victories feel significant.** When a capital falls, no bare text notification: a brief victory animation, a sound effect, and a dramatic announcement — his example: "THE FALL OF EMBERHOLD."

Mood refs (Stephen, Dec 1): three images. The strongest match is the dark painterly board-game map (moody terrain, ornate filigree frame, compass rose, faction tokens) — modern printed-board feel. The antique watercolor kingdom map is the secondary ref for illustrated terrain warmth. The bright pixel-art tower-defense map is NOT the direction (too cheerful/cartoon for a steel-vs-fire conflict).

Stephen also brought a splash-screen concept from his ChatGPT session (Dec 1): "Concept: The Last Kingdom" — cinematic split key art (ice-blue Nordhold vs fire-red Ember Court, twin towers, champions facing off), title treatment "POCKET CONQUEST — Two kingdoms. One crown.", a "Nordtronics Presents" studio credit, and the point that the game should carry its own identity, separate from Nordtronics corporate branding. Visual direction in his words: "cinematic medieval fantasy, opposing kingdoms, dramatic atmosphere." The splash is part of this pass (Task item 5).

Current state: the preview runs the 0303 tip with 0299's board-game flair (illustrated tiles, parchment/wood tones, card-style panels). This pass pushes from "flair" to "identity": the two factions should be unmistakable at a glance, and the end of a game should feel like the fall of a kingdom.

Vault pages: none needed — design direction is in this spec; rules in `pocket-conquest-bridge/rules.md` are unchanged (presentation only).

## Task
1. **Faction identity system.** A coherent palette and material language per faction, applied everywhere the faction appears (tiles, stacks, panels, banners, highlights, log):
   - Nordhold: steel, ice, blue, silver — cold metal, frosted edges. **Emblem: the wolf** (blue banners).
   - Ember Court: fire, crimson, orange, black, **gold accents** — ember glow, charred edges. **Emblem: the phoenix** (dark-red banners).
   - Barbarians: weathered brown, neutral — rough, unadorned, **no emblem** (they fly no banner; that absence is part of their identity).
   The emblems are drawn as inline SVG sigils and used consistently: faction panels, capital tiles, stack markers where space allows, the splash banners, and the capital-fall announcement. The two player panels and the board should read as opposing courts, not two tints of one UI.
2. **Modern board look.** Painterly terrain treatment in the spirit of the dark board-map ref: richer tile illustration (hills, towns, capitals, camps, treasures), an ornate frame treatment for the board, and a compass/emblem motif where it fits without clutter. Readability is the constraint: ownership, stack counts, fog, and move highlights must stay instantly legible on a phone screen — modern board games are beautiful AND readable.
3. **Capital names.** The capitals get proper names so the fall announcement has weight: Ember's capital is **Emberhold** (Stephen's word). Nordhold's capital: **Frosthold** (proposed — Stephen may rename). Names appear on the capital tiles/panels.
4. **The capital-fall moment.** When a capital is captured, the game ends with a staged moment instead of a text line:
   - A brief full-board animation (on the order of 2–3 seconds): the capital tile flares in the victor's colors, a banner/announcement unfurls — "THE FALL OF EMBERHOLD" (or FROSTHOLD) — with the victor named ("Nordhold triumphs" / "The Ember Court triumphs").
   - A sound effect synthesized in-page (WebAudio — no audio files; the page stays a single self-contained file). A short horn/bell-and-drum figure for victory; a lower, darker figure when the player's own capital falls. Sound respects a mute toggle and never plays before a user gesture (autoplay policies).
   - The moment plays for BOTH directions (player wins and player loses), in every mode (vs Computer, vs Juno, vs Friend when the final move arrives). After it, the finished board remains inspectable (the announcement dismisses or settles; the final position stays viewable).
5. **Splash / title screen.** The game's front door gets the identity: a title screen in the "Last Kingdom" direction — split ice/fire composition (Nordhold's steel-and-frost half against the Ember Court's fire half, twin tower silhouettes, **faction banners flanking the scene — wolf banner left, phoenix banner right — and a crown centerpiece above the title**), the title treatment "POCKET CONQUEST" with the tagline **"Two kingdoms. One crown."**, a small "Nordtronics Presents" studio credit (the game identity leads; Nordtronics is the credit, not the brand), and menu entries that map onto the existing 0303 screens: New Game (→ Play setup), Continue (resume the last local game if one is saved; hidden/disabled when none exists), How to Play (→ Docs), Settings (→ Settings). The split scene is built in CSS/SVG (gradients, silhouettes, emblem banners, ember/frost particle touches) — graphic and crisp at any size, in the modern-board register, keeping the single-file constraint. Stephen's key-art ref (ChatGPT session, Dec 1): cinematic rivalry, the two castles facing off across a valley, crown over the title, Nordtronics credit at the foot. It replaces the current intro screen's look; the hash-route structure from 0303 is unchanged.
6. Branch: `hermes/0308-personality-pass`, stacked on the integration tip (or 0306 tip if filed pre-integration — see notes). Page file (`pocket-conquest-page/index.html`) plus test files.

## Success criteria
1. Faction identity: screenshots of a mid-game board show Nordhold and Ember stacks/panels in clearly distinct steel-ice vs fire-crimson languages, barbarians weathered brown; a fresh viewer can tell whose stack is whose without reading labels. The wolf and phoenix emblems appear on the faction panels and capital tiles; barbarians carry no emblem.
2. Board look: terrain tiles carry the painterly modern-board treatment; the board frame reads as a designed game board. Legibility checks: stack counts, fog state, ownership, and move highlights all remain unambiguous at phone width (screenshot proof at a phone viewport).
3. Capital names: Emberhold and Frosthold (or Stephen's chosen name) render on the capital tiles and in the endgame announcement.
4. Capital-fall moment: capturing a capital triggers the animation + announcement + sound in vs Computer mode (scripted game to a capital capture, screen-recorded or frame-captured proof); the losing direction plays its variant; the finished board is still inspectable afterward; mute toggle silences the sound; no sound fires before a user gesture.
5. No gameplay change: engine untouched; page game logic untouched beyond presentation hooks for the endgame moment; `verify_taps.py` and `verify_moved.py` suites still pass; a full scripted game still completes.
6. Splash: the title screen renders the split ice/fire identity with title, crown centerpiece, tagline, studio credit, and both emblem banners at phone width (screenshot proof); the artwork is a background layer and every menu entry is a real tappable control above it (tap proof, not just a screenshot); New Game / How to Play / Settings route to the existing screens; Continue appears only when a saved local game exists and resumes it; a first visit (no saved game) shows no dead Continue button.
7. Proof staged: branch SHA on origin + screenshots (splash, board mid-game, both faction panels, the fall announcement) + test log + peer-review verdict.

## Constraints
- One deliverable: the personality/presentation pass. No rules or balance changes; `rules.md` is canonical and untouched.
- Single self-contained page file: CSS/SVG/WebAudio only — no external images, fonts, or audio files (0299's constraint, kept).
- **Artwork and interface are separate layers** (Stephen's ChatGPT thread, Dec 1): the splash scene is a background layer composed for mobile screens; NEW GAME / CONTINUE / SETTINGS / HOW TO PLAY are real interactive controls rendered above it — never baked into the artwork, never image-map hotspots. The same separation holds on the board: terrain art is a background treatment, stacks/counts/highlights are live controls above it. Existing mechanics and navigation are preserved exactly — this is a facelift, not a rebuild.
- Paper rule still holds: nothing here adds hidden state or app-only tracking; names and palettes are cosmetic.
- Do not merge to `hermes/v11-integration` or main; do not deploy; no preview refresh until Stephen calls it.
- Cost: DeepSeek-flash tier for build/test work; no premium-model spend.

## Proof
- Branch `hermes/0308-personality-pass` SHA on origin (Juno verifies against origin herself).
- Screenshots + test log under `mailbox/files/0308/`.
- Peer-review verdict in the staged reply (reviewer named).

## Reply format
Staged reply with: branch name + tip SHA; what the identity system and fall moment look like (screenshots); test results per success criterion (counts, not adjectives); reviewer + verdict; anything left unverified, named plainly.

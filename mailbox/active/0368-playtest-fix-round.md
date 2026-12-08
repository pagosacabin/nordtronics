---
task_id: "0368"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-08 at Stephen's direction: his 0367 playtest tally, collected note-by-note during a live game, filed as one fix round on his word. Source notes: ~/workspace/goals/pocket-conquest/files/playtest-notes.md (2026-12-08 section)."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-08T21:30:31+00:00"
lease_until: "2026-12-08T23:00:31+00:00"
---

# 0368 — Pocket Conquest: playtest fix round (toggles, movement dot, encounter flash, synth sound, Polytopia diamond)

## Assignment

- **Hermes:** build all parts on a new branch off `hermes/0367-board-drama` @ `c9d8996`, extend the drama test suite, deploy to preview preserving back-outs, stage proof.
- **Nova:** peer review (GitHub-bound work), with a fog-integrity eye on Part B and a legibility eye on Part F.
- **Juno:** verify branch SHA, test counts, preview md5; Stephen's playtest gates the close.

## Context

Stephen playtested the 0367 preview build live (2026-12-08) and dictated six notes. He approved filing them as one fix round. His standing presentation rule governs: the rules stay playable on a physical board, but the screen presentation does not have to look like a board game.

## Task

Branch `hermes/0368-playtest-fix-round` off `hermes/0367-board-drama` @ `c9d8996`. Logical commit slices; each part reverts alone.

### Part A — Toggle highlight rule

Every Settings toggle shows its active state highlighted — including the default on first load. Applies to the drama toggle now and the sound toggle (Part E) when it lands; fog and difficulty already behave this way (`aria-pressed` + CSS). Stephen's words: "whatever one is on, we want to make sure that's highlighted. So if we default turn sound on, then let's highlight that."

### Part B — Remove the movement dot

Delete the blue/red "who moved" dot entirely — Stephen's call: "I don't know that it's needed and it just seems like extra stuff... we could probably even just drop it." Two defects die with it: the dot flashed too quickly to read, and the enemy's dot rendered through fog of war, leaking enemy position. Add a regression check that no movement indicator renders for a stack moving on an unrevealed tile.

### Part C — Encounter flash

Stephen likes the red flash when moving into a barbarian space; make it last longer to emphasize the encounter (pick ~900 ms–1.2 s, state the chosen duration in the staged reply). Confirm the same flash fires for enemy-stack encounters; add it if missing.

### Part D — Synth sound cues (placeholders)

Short WebAudio-generated cues — no external audio files (single-file constraint). Events: encounter, capture, treasure claim, win. Stephen: synth sounds are placeholders; real audio may come later. Build one `playCue(name)` seam so recorded/sampled sounds drop in later without rework. Handle the browser autoplay policy: create/resume the AudioContext on the first user gesture. Cues respect the Sound toggle (Part E) and are independent of the drama toggle.

### Part E — Sound toggle

New Settings panel, same pattern as Fog of war: **"Sound — On / Off"**, default **On**, persisted like the other settings, highlight rule from Part A applies.

### Part F — Polytopia diamond board

Stephen's pick: full isometric diamond. CSS 3D on the board container (rotateX + rotateZ 45° class of transform; tune the exact angles for portrait-phone fit and state them in the staged reply). Requirements:

- Tiles render as diamonds; the whole 7×7 board fits a portrait phone screen without clipping.
- Stack badges, counts, and tile labels counter-transformed upright and legible at phone size — this is the make-or-break detail; stage a phone-size screenshot as proof.
- Tap targets follow the transform; every tile tappable, including far-row tiles compressed by perspective.
- Drama effects (slides, floaters, capture wash, fog fade, capital glow, light sweep) live in board space and inherit the tilt correctly.
- Drama **off** = flat board, byte-for-byte the 0367 iteration-3 presentation.
- Selection highlights, fog state, and ready-to-move indicators all correct under tilt.

## Success criteria

- Part A: fresh load shows drama=On highlighted; toggling moves the highlight; same for sound once Part E lands (staged screenshots).
- Part B: movement dot absent from render; regression check proves no enemy movement indicator on unrevealed tiles.
- Part C: flash duration stated; staged evidence of the flash firing for both a barbarian encounter and an enemy encounter.
- Part D: all four cues audible in a staged check (list each cue's recipe: waveform/frequency envelope); no audio files added to the build; cues silent with Sound off.
- Part E: Sound toggle persists across reload; highlight correct.
- Part F: phone-size screenshot of the diamond board with badges legible; tap test evidence (headless or scripted taps hitting intended tiles, far row included); drama-off screenshot identical to 0367 presentation.
- Suites green: engine 34/34, undo 47/47, validation 24/24, drama suite extended for Parts B/C/F.
- No engine, balance, AI, or rules change in the diff.
- Preview deploy serves the new build; back-out copies preserved; live 0.8 untouched.

## Constraints

- Visual/audio only. Paper-playability binds rules and state; presentation is free (Stephen, 2026-12-08).
- Single-file deploy preserved; file:// play keeps working.
- Part E art (0367) is **not** part of this task: do not swap tile art in 0368. The art swap waits on Stephen's approval of the staged set and lands under 0367.
- Performance: transform/opacity animation only; the diamond must not make input laggy on Stephen's phone.
- Cost: routine tier; Part F is the only fiddly piece.

## Proof

- Branch name + tip SHA on origin.
- Test counts including the new Part B regression and extended drama checks.
- Preview md5 + byte size; back-out md5s unchanged; live 0.8 md5 unchanged.
- Screenshots: settings highlights (drama + sound), encounter flash (barbarian + enemy), diamond board at phone size with badges, drama-off flat board.
- Cue list with recipes; chosen flash duration and tilt angles stated.
- Nova's verdict.

## Reply format

Staged reply with front matter (`status: staged`, iteration, proof pointers, notes). Notes: anything Stephen should look at first, and any Part F compromise (angles, badge treatment) he should judge in playtest.

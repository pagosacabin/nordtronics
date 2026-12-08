---
task_id: "0369"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-08 at Stephen's direction after his 0368 playtest: board zoom, coordinate labels, floater fog-gating, and an 8x8 board size (his pick, included over a no-bigger-boards option). Source notes: playtest-notes.md 2026-12-08 sections."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-08T23:00:43+00:00"
lease_until: "2026-12-09T00:30:43+00:00"
---

# 0369 — Pocket Conquest: board zoom, label cleanup, floater fog-gate, 8×8 board

## Assignment

- **Hermes:** build all parts on a new branch off `hermes/0368-playtest-fix-round` @ `84b7026`, extend the drama/fog test suites, deploy to preview preserving back-outs, stage proof.
- **Nova:** peer review, fog-integrity eye on Part C, balance eye on Part D sims.
- **Juno:** verify branch SHA, test counts, preview md5; Stephen's playtest gates the close.

## Context

Stephen playtested the 0368 diamond build (2026-12-08): settings perfect, difficulty good, diamond plays well. Four items came out of it:

1. Browser pinch-zoom zooms the whole screen and loses board orientation — cumbersome in play.
2. The diamond makes the top column letters meaningless, and per-tile coordinate labels are screen clutter.
3. Hermes declared in 0368: dice/damage floaters (0367 code) are not fog-gated — a battle on an unrevealed tile can flash numbers through fog. Stephen held it for this round.
4. The diamond's distant feel makes room for a bigger board — Stephen picked 8×8 included.

## Task

Branch `hermes/0369-zoom-labels-8x8` off `hermes/0368-playtest-fix-round` @ `84b7026`. Logical commit slices; each part reverts alone.

### Part A — Board-only zoom

Zoom and pan apply to the board only; the rest of the screen stays put.

- **Phone:** two-finger pinch zooms the board; one-finger drag pans when zoomed in. Single tap still selects — panning engages only past a small movement threshold so taps never turn into drags.
- **Computer:** scroll wheel over the board zooms toward the cursor.
- **Buttons:** + / − / reset controls on the board frame for discoverability.
- Range 1×–2.5×; pan clamped so the board can't be lost off-screen; zoom resets on new game.
- Works in both presentations (diamond and flat). Zoom is usability, not drama: available with drama off too.
- Browser pinch on the board must not fight the gesture (touch-action / preventDefault scoped to the board element only; page scroll elsewhere unaffected). Stephen's 0368 glitches were likely browser-zoom refresh artifacts — this part should retire them.

### Part B — Coordinate labels

Diamond presentation: hide the header column letters and the per-tile coordinate labels (A1, B2...). Flat presentation keeps its labels. Coordinates remain in the game log, the rulebook, and internally (barbarian tie-breaks use tile names — unchanged).

### Part C — Fog-gate the floaters

No dice or damage floater renders for an event on a tile unrevealed to the viewing side. Extend the same gate Nova's 0368 catch produced for the encounter flash. Audit the other 0367 effects for the same class (capture wash, treasure burst, stack slides, barbarian pulse) and gate anything that can fire on an unrevealed tile; income tick and capital glow are own-knowledge and stay. Regression test: a battle on an unrevealed tile produces no floater in the viewing side's render.

### Part D — 8×8 board

Third board size, presented to players as **8×8** beside 6×5 and 7×7.

- Map generation scales from the 7×7 recipe: capitals in opposite corners as now; towns, barbarian camps, and treasures scaled to board area. State the chosen counts and the reasoning in the staged reply (7×7 baseline: 3 camps, 3–4 treasures).
- Emberhold second-player compensation re-checked by sims: mirror both seats on 8×8, fog on and off, report win rates per archetype. No fixed bar — but flag any seat above 65% or any archetype collapse, with a proposed compensation adjustment if one appears. Do not silently rebalance: report first.
- AI move time measured on 8×8 (state ms per move, phone-class budget); the bigger search space must stay snappy.
- Fog, Cartography, relics, militia growth, turn flow: unchanged rules, scaled counts only.
- Both presentations render 8×8; Part A zoom makes it playable on a portrait phone.
- Paper-playable: an 8×8 paper board with the same tokens/dice — no new state.
- 9×9 is explicitly deferred until 8×8 proves out in Stephen's playtest.

## Success criteria

- Part A: staged evidence (scripted or recorded) of pinch zoom to ~2×, pan, tap-select still working at 1× and zoomed, wheel zoom on desktop, reset returning to 1×; browser page-zoom no longer triggers from board pinches.
- Part B: diamond screenshot with no header letters and no tile coordinates; flat screenshot unchanged; a log excerpt still naming tiles.
- Part C: regression test green (unrevealed-tile battle → no floater); audit list of every effect and its fog treatment in the staged reply.
- Part D: 8×8 game starts and plays end-to-end (headless game to a winner); sim table (both seats, fog on/off, per archetype); AI ms/move stated; phone-size screenshot of the 8×8 diamond.
- Suites green: engine, undo, validation, drama/fog suites extended for Parts A/C/D.
- No rules or balance change beyond Part D's scaled counts (declared).
- Preview deploy; back-outs preserved; live 0.8 untouched.

## Constraints

- Visual/interaction only except Part D's declared map scaling. Paper-playability binds rules and state; presentation is free (Stephen, 2026-12-08).
- Single-file deploy; file:// play keeps working.
- Part E art swap (0367) remains gated on Stephen's approval — do not swap art here. New 8×8 tiles reuse existing art.
- Cost: routine tier; Part D sims are the long pole.

## Proof

- Branch name + tip SHA on origin.
- Test counts including new Part C regression and 8×8 headless-game result.
- Sim table for 8×8 (seats × fog × archetype) and AI ms/move.
- Preview md5 + byte size; back-outs and live 0.8 unchanged.
- Screenshots: zoomed board mid-pan, diamond without labels, 8×8 diamond at phone size.
- Nova's verdict.

## Reply format

Staged reply with front matter (`status: staged`, iteration, proof pointers, notes). Notes: chosen 8×8 counts with reasoning, any balance flag from the sims, and what Stephen should look at first.

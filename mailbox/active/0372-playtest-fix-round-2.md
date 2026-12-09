---
task_id: "0372"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-08 at Stephen's direction after his 0369 playtest (8x8, zoomed play). Five presentation/render items from his playtest notes, plus Part F added same day: Stephen approved the full 9-piece 0367 art set (his words: 'I like all the art that you had put up there'), so the swap rides in this round and discharges 0367 Part E."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T00:31:21+00:00"
lease_until: "2026-12-09T02:01:21+00:00"
---

# 0372 — Pocket Conquest: playtest fix round 2 (layering, clipping, render, readability, art swap)

## Assignment

- **Hermes:** build all parts, extend tests, measure render performance before/after, deploy to preview, stage proof.
- **Nova:** peer review, fog-integrity eye on Parts D/E.
- **Juno:** verify branch SHA, test counts, frame-time measurements; Stephen's playtest gates the close.

## Context

Stephen playtested the 0369 build (8×8, board zoom) on 2026-12-08 and reported five items:

1. The green ready-to-move markers get covered by other elements — they must be on top of everything.
2. At zoom, the board paints over the legend text below it (scaled board overflows its frame; legend lines render across fog tiles).
3. Every tap re-renders the whole page — tech picks included — producing a visibly slow refresh at zoom; during the repaint the fogged/masked tile briefly stands out (fog paints a beat after the tiles).
4. At zoom a stack reads as a bare blue circle with a number — the units don't read as units.
5. Treasure doesn't stand out — Stephen didn't know a tile was a treasure until he clicked it.

## Task

Branch `hermes/0372-playtest-fix-round-2` off the current preview stack tip at build time (0371's branch if landed, else `hermes/0370-advanced-nova-fixes` @ `d72ddb2`). State the base in the staged reply. Logical commit slices; each part reverts alone.

### Part A — Ready markers on top

Ready-to-move indicators render above badges, effects, and tile art at all times — both presentations, any zoom, during and after animations. Layering rule, not timing.

### Part B — Board clipped to its frame

The board viewport clips its contents: a zoomed/panned board never paints over the legend or any following content. The legend stays fully readable at 1×–2.5× in both presentations.

### Part C — Incremental rendering

Interactions update only the DOM portions that changed — changed tiles, changed panels — instead of rebuilding the whole page. Scope is page-wide: board taps, stack splits, technology picks, builds, selections, end-turn.

- Fog overlays paint in the same frame as the tiles beneath them; no repaint beat where a masked tile stands out.
- Measure tap-to-paint frame time at 2.5× zoom on a phone-class viewport before and after; state both numbers in the staged reply. Target: no visible refresh lag on a tap.
- Behavior identical otherwise: same states, same effects, same fog gating (0369's FX gate and counted drops preserved).

### Part D — Stacks read as units

A stack communicates "units" at a glance, at 1× and at 2.5×, in both presentations: a unit representation (figures/pips or equivalent) with the count legible on it — not a bare numbered circle. Enemy stacks on revealed tiles get the same treatment; nothing renders for unrevealed tiles (fog rules unchanged). Paper-playability: the screen marker maps to the paper token stack + count, no new state.

### Part E — Treasure announces itself

A revealed treasure tile is identifiable as treasure at a glance at any zoom, without clicking — a distinct marker (chest icon, glow, or equivalent) visually separate from town, camp, and capital markers. Fog-safe: the marker exists only on revealed tiles, same as today.


### Part F — Art swap (0367 Part E, approved)

Stephen approved the full 9-piece painted set staged at `https://nordtronics.io/art-staging-0367/` (plains, hills, town, camp, treasure, fog, capital-nord, capital-ember, backdrop) on 2026-12-08. Swap all nine into the preview build, replacing the current tile art:

- Every tile kind renders its approved piece in both presentations and at 1×–2.5×; fog tiles use the approved fog piece; capitals use their side-specific pieces.
- The swap is art-only: no layout, rules, or state change. Parts D/E markers (unit representation, treasure marker) must read clearly over the new art — coordinate the two so markers and art land as one readable whole.
- State the single-file byte size before and after; keep embedded-art format consistent with the current build.
- This discharges 0367 Part E; note that in the staged reply so 0367 can close on this deploy.

## Success criteria

- Part A: screenshot at 2.5× with a ready marker visibly above a badge/effect; DOM/z-order assertion in tests.
- Part B: screenshot at 2.5× panned to a corner — legend fully readable, no board paint over it.
- Part C: before/after frame-time numbers at 2.5×; a scripted interaction sequence (select, split, move, tech pick) with no full-page rebuild (assert changed-node count or equivalent); fog same-frame asserted.
- Part D: screenshots at 1× and 2.5×, stacks of 1, 3, and 10+ readable as units with counts.
- Part E: screenshot of a revealed treasure at 1× identifiable without the info panel; fog test: unrevealed treasure renders no marker.
- Part F: screenshots of all nine pieces in play (both presentations); file size before/after stated; 0367 Part E noted as discharged.
- Suites green: engine, undo, validation, drama/fog, board.
- No rules, balance, or bot-behavior change.
- Preview deploy; back-outs preserved; live 0.8 untouched.

## Constraints

- Presentation/render only. Paper-playability binds rules and state; presentation is free (Stephen, 2026-12-08).
- Single-file deploy; file:// play keeps working.
- Part F art is Stephen-approved (2026-12-08); swap exactly the staged nine pieces, no substitutions or re-rolls.
- Cost: routine tier; Part C measurement is the long pole.

## Proof

- Branch name + tip SHA on origin, base stated.
- Test counts; frame-time before/after at 2.5×.
- Preview md5; back-outs and live 0.8 unchanged.
- Screenshots per success criteria.
- Nova's verdict.

## Reply format

Staged reply with front matter (`status: staged`, iteration, proof pointers, notes). Notes: the frame-time numbers in plain words and anything Stephen should feel for in his playtest (tap responsiveness at full zoom first).

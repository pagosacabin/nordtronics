# Pocket Conquest mechanics — architecture brief (Dec 16, 2026)

Prepared for Stephen / the Architecture seat. Not filed as a mailbox task.

## Stephen's direction (Dec 16, 2026)

- Ignore graphics for now; keep working on game mechanics. The graphics layer
  pops in later with the art seat (whole overhaul, test runs first).
- Selected-unit treatment is deferred to that overhaul: different selected
  color, figure left in place / semi-transparent rather than lifted in front
  of the keep. Do not quick-fix now.
- Explore two mechanics:
  1. **Unit styles, both ways in:** create a unit of a different style, and
     upgrade an existing unit to a different style. Both mechanisms, not one.
  2. **Selectable map size:** explore 9×9 (larger, longer game, different
     style of play) while keeping the ability to go back to 6×6 / 7×7 / 8×8.
     A size option, not a replacement for the current board.
- Run this through the Architecture seat once it is live (0435 vetting staged,
  0438 Pocock vetting in progress Dec 16; nothing installed without
  Stephen's approval).
- Componentize first: 0440 filed Dec 16 at Stephen's word — inventory, break
  the graphics layer out behind a clean interface, componentize other tangled
  areas where it clearly helps, zero behavior/visual change, preview only,
  Stephen's playtest gates it. Mechanics work should land on the
  componentized structure, not the tangled one.

## Standing rules the design must respect

- Paper-playable rules; no information hidden in visuals.
- Fog: move only as far as you can see, even with Logistics; no highlight on
  a two-tile move whose path crosses fog. Fog honesty for bot, humans, and
  inspectors alike.
- Forest: entering ends the move (confirmed hard stop, no pass-through in one
  move); cover +1, cover verdict still pending Stephen's playtest.
- Split attack: the remainder keeps its move (0433, on preview).
- Snowballing is intended — never nerf it; make Advanced fight it. No
  handicaps. Noob easy, Normal fair, Advanced hard, no fourth tier.
- Stephen's playtest verdict gates every close; preview only until he says
  merge. Bethany's phone join-link test gates public PvP.

## Juno's opening proposal (to be grilled, not settled)

- Three unit styles as the smallest useful set: infantry (holds ground,
  benefits most from forest cover), cavalry (extra move, weak in forest —
  forest hard stop already taxes it), siege (bonus vs towns/capital, slow).
- Create-at-style at muster for composition choices; upgrade-in-place so a
  positioned stack keeps its place instead of disbanding to rebuild.
- Upgrade cost = price difference plus a stationary turn, so it cannot be
  done mid-assault. (Proposal only — cost shape is an open question below.)
- Map sizes as a pre-game option: 6×6 quick, 7×7, 8×8 current, 9×9 long
  campaign. Engine board size is already parameterized for 8×8; the real
  work is map generation, town/resource count scaling, and balance per size.

## Open questions for the architecture grill

1. Unit roster: three styles enough, or does a fourth earn its complexity?
   What counters what, in paper-playable terms?
2. Stacks: can styles mix in one stack, and if so how do move/attack/cover
   resolve for a mixed stack? If not, what does upgrade do to a stack?
3. Upgrade: where allowed (capital only, any town, anywhere), cost shape
   (difference, flat, difference + fee), and does it consume the turn?
4. Create: where each style can be mustered, and any tech/research gating?
5. Map scaling: towns, resources, starting distance, and game length at
   6/7/8/9 — what scales linearly, what stays fixed, and how is each size
   balance-checked (Kaggle sims, as with the 0404 forest audit)?
6. AI: how do Noob/Normal/Advanced use unit styles and larger maps without
   fog dishonesty or a snowball nerf?
7. Phone playability at 9×9: tile size and tap targets, without reopening
   the deferred graphics overhaul.
8. Compatibility: saved games and PvP join links across map sizes and unit
   styles — versioning, and what an older client sees.

## Suggested sequence

1. 0440 componentize lands on preview; Stephen playtests (no visual change).
2. Architecture seat grills this brief with Stephen (grill-with-docs if
   installed via 0438, so decisions land as ADRs/glossary, not chat memory).
3. One mechanics rung at a time, start small: map-size option first (engine
   already parameterizes size; balance sims per size), then unit styles
   (create, then upgrade), each preview-only with Stephen's playtest gating.
4. Overnight queue: balance sims / number-crunching on free seats per
   Stephen's Dec 16 scheduling rule (architecture decisions while awake,
   crunch overnight; 0439 covers the routing audit).

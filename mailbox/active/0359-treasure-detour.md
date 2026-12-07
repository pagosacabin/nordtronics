---
task_id: "0359"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-07T04:30:46+00:00"
---

# 0359 — Advanced bot treasure detour: claim off-path treasures

## Assignment

- Hermes: build, test, deploy to preview, stage proof with metric numbers.
- Nova: peer review (GitHub-bound work; Open lane — play project, generic review).
- Juno: independent verification (reruns the suites) before close.

## Context

Stephen played an open-face (fog-off) game Dec 6 evening to watch the
computer. Ember Court (Advanced) marched past two gold treasures two tiles
east of its own capital (E1/E3 class position) and never claimed either,
despite full visibility. He flagged the same treasure-blind bot on Dec 1;
tonight's game plus a Juno code read pin the mechanism.

Verified code facts (preview page at 0354, md5 e6157b804e1a3d44dd6166fc5dc98921;
Juno read `page-0354-full.js` in the audit dir):

- `aiAdvancedTurn` movement phases per stack: (a) defend, (b) attack,
  (c) claim an adjacent revealed treasure, (d) two-tile Logistics march
  (accepts only destinations that close Manhattan distance to the foe
  capital), (e) weighted step via `stepScore`, (f) anti-stall.
- `stepScore` terms: funnel `-W.funnel * manhattan(n, goal)` (funnel 12,
  conqueror 14); reveal `revealW * unseen`; treasure `if (t.treasure)
  s += W.treasure` only when the tile is `seen` — weights: balanced 0,
  economist 0, explorer 3, conqueror 0. There is NO distance-decayed pull
  toward a treasure, unlike the town pull (`W.town * (5-d)`, d<=4).
- `foeCapitalKnown` returns the foe capital whenever `!capsFogInPlay()`
  (capitals are visible), so `goal` is never null in standard games and
  exploration pressure never drives a detour.
- Fog-off (`S.fogOn === false`): `isRevealed` is true everywhere, so
  treasures are seen — and still ignored off the funnel line, because a
  step east costs 12–14 funnel points and earns 0–3 treasure points.
- Phase (d) pre-empts (e) for Logistics owners, so even a fixed
  `stepScore` would never fire for a marching stack unless the detour is
  considered before or inside (d).
- `aiNormalTurn` carries the 0320 comment "the regression baseline, and
  no change may reach this function" — Normal stays untouched by this task.

Baseline metrics (Juno headless, bot-vs-bot, nord=balanced, 40 seeded games
per archetype, 24-ply cap; off-path treasure = manhattan(t,emberCap) +
manhattan(t,nordCap) > capitalLine + 2; seeds 1000+g*17+arch.length):

- Fog OFF, off-path claimed: conqueror 0/58 (0%), explorer 0/54 (0%),
  economist 1/58 (2%), balanced 0/54 (0%). On-path: 22–29%.
- Fog ON, off-path claimed: conqueror 11/58 (19%), explorer 1/54 (2%),
  economist 13/58 (22%), balanced 1/54 (2%).
- Fog ON, all treasures: ember claims 0.85–1.18/game, reveals 1.43–1.98/game.

## Task

Give the Advanced bot a treasure detour. One page change, based on the 0354
tip. Preview deploy only; live 0.8 untouched.

1. **Treasure pull in `stepScore`.** For a treasure the side may legally
   know about — `isRevealed(side, id)` true, or Cartography-mapped
   (`isMapped`) — add a distance-decayed pull like the town pull:
   `W.treasurePull * (range + 1 - d)` for `d <= range` (range ~4; tune).
   Archetype weights: explorer strongest, economist strong, balanced
   moderate, conqueror small but nonzero. Replace or subsume the flat
   `W.treasure` seen-tile bonus; keep phase (c)'s adjacent claim.
2. **Detour survives the Logistics march.** Either evaluate the treasure
   detour before phase (d), or let (d) accept a two-tile destination that
   lands on or adjacent to a pulled treasure when the pull outweighs the
   distance cost. A Logistics owner must be able to detour.
3. **Fog-on scouting.** When a stack has no attack and no funnel step
   improves its score, prefer the step that flips the most unseen tiles
   (geometry only — hidden contents are never read). At minimum, the
   smallest movable stack scouts toward `nearestUnseen` instead of
   funneling with the pack.
4. **Fog honesty is a hard rule.** No phase may read a hidden tile's
   contents. Detour targets are revealed/mapped treasures or unseen
   geometry only — the same gates the code already uses.
5. **Normal bot unchanged.** Noob may inherit the detour only if it falls
   out of shared code for free; not required.

Weights and range are your tuning call, inside the acceptance bars below.
If a premise above contradicts the shipped code, build to the code and
declare the correction in the staged reply.

## Success criteria

All suites headless on the new build, numbers staged in the reply:

1. **Fog-off suite** (same harness as the baseline: 40 seeded games per
   archetype, nord=balanced, 24-ply cap): off-path claim rate **>= 40%
   pooled** across archetypes, **no archetype below 25%**. (Baseline: 0–2%.)
2. **Fog-on suite** (same harness): off-path claim rate **>= 35% pooled**.
   (Baseline: 2–22%.)
3. **No strength regression:** paired-seed mirror, new Advanced vs old
   Advanced, both seats, >= 200 games: new bot's win rate within **±3pp
   of 50%**, and median first-contact ply shifts by **<= 1**.
4. **Fog-honesty scripted test:** an unrevealed, unmapped treasure two
   tiles east of a stack must NOT attract it — the bot's chosen step is
   identical with that treasure removed from the state. The same treasure
   revealed MUST attract a detour that claims it within 2 turns.
5. **Dec 6 position test:** scripted fog-off position — ember capital with
   gold treasures two tiles east, nord capital far west, no contact yet:
   ember claims >= 1 eastern treasure by ply 10.
6. **Existing suites still pass:** the 0326/0332/0335/0336 bot regression
   drivers and the engine checks pass unchanged; stage their output.

## Constraints

- Cost: DeepSeek Flash route for routine work; deep route only if a
  tuning loop genuinely needs it. State what you spent.
- Preview deploy only (`/pocket-conquest-preview/`); live 0.8 untouched.
- One deliverable: the detour. No balance changes to techs, militia, or
  combat; no rulebook edits (the bot is not a rule).

## Proof

- Branch `hermes/0359-treasure-detour` on origin (cabin-play), SHA staged.
- Suite logs: fog-off, fog-on, mirror, fog-honesty script, Dec 6 position
  script, regression drivers — numbers in the staged reply, full logs as
  artifacts or repo files.
- Preview page md5 after deploy.

## Reply format

Staged reply with: status, branch + SHA, preview md5, a metric table
(baseline vs new for criteria 1–3), pass/fail per criterion, declared
corrections (if any premise contradicted the code), and cost spent.

---
task_id: "0359"
status: in_progress
iteration: 2
blocked: true
proof: []
expect-reply-within: 6h
notes: |
  PARKED 2026-12-07 — DECISION OWED. Nothing staged, no proof block. Work is built,
  measured and preview-deployed; two acceptance bars cannot be met together on this
  engine, so the bar conflict is the decision, not an unbuilt deliverable.

  Branch: hermes/0359-treasure-detour @ 7ef4b2d8c6470a24744ace9e624345cac3645faa
  (cabin-play; `git ls-remote --heads origin hermes/0359-treasure-detour` = 7ef4b2d…,
  worktree clean). No GitHub Actions run exists for cabin-play (no workflow touches
  this path); all verification below is headless local suite output committed on the
  branch under pocket-conquest-page/proof-logs/.

  Preview: https://nordtronics.io/pocket-conquest-preview/ returns 200, md5
  8de5bdabbdb2ce74dd82c399ea994fcc — byte-identical to the branch's
  pocket-conquest-page/index.html, re-fetched this tick. Live 0.8 untouched:
  https://nordtronics.io/pocket-conquest/ md5 f39b193b423408d7c1c7218d82d5f3cc.

  What changed (one page, Advanced only): stepScore itself untouched; a new
  treasurePull() scores only PROGRESS toward a treasure the side has scouted or
  Cartography-mapped (owner-held relics ignored, so nothing loiters); the two-tile
  Logistics march is now scored like any other step so a Logistics owner can detour;
  under fog the smallest movable stack scouts toward unseen tiles, but only while no
  known treasure is in reach. Normal/noob untouched; ADV_DETOUR_OFF gives a control
  that is trace-identical to 0354 (12/12 traces).

  Results (proof_0359_bot.log, 40 seeded games/archetype, baseline 0354 -> new):
    c1 fog-off off-path pooled: 0.8% -> 30.4%   FAIL (bar 40%)
       per archetype: conqueror 15.1 (bar 25) FAIL, explorer 41.8, economist 35.8,
       balanced 26.9
    c2 fog-on off-path pooled: 27.1% -> 50.4%   PASS (bar 35%)
    c3 mirror new-vs-old Advanced, both seats: 46.7% over 2000 games
       (44.6% over 800)  FAIL/borderline (bar 50 +/- 3); first-contact ply 3 vs 3 PASS
    c4 fog honesty: PASS both halves (unrevealed/unmapped treasure changes no
       decision; revealed one claimed on ember turn 1); disabling the detour drops the
       fog-off rate to 1.2%, so the mechanism is the cause
    c5 Dec 6 scripted position: all four archetypes claim an eastern treasure at ply 2  PASS
    c6 existing suites: engine 34/34 and 0354 undo 47/47 PASS; 0335 unchanged;
       0336 P6 fails identically on base (pre-existing); 0326 gains two failures vs
       base (economist 48.3%, conqueror 41.7% vs Normal; pooled 58.5% vs base 56.5%)
       and 0332 E pooled 50.5% (conqueror 45%) — criterion 6 FAIL, same root cause.

  The blocker: rate bars and strength bars are in direct tension here. Measured
  frontier (fog-off pooled / mirror): 5%/49%, 15%/47.7%, 30%/46.7%, ~40%/≈37%. A
  detour that claims off-path gold pays for it in the capital race, because the win
  condition is decided by rushing the enemy capital. Explorer/economist/balanced now
  clear the intent of c1 (0-2% -> 27-42%); conqueror's small weight is what drags the
  pool under 40%.

  DECISION OWED — pick one:
    (a) relax c1 to >=30% pooled and >=15% worst archetype, keep strength at 46.7%
        (the shipped weights) — recommended: it fixes the reported bug (0-2% -> 30%)
        for ~3pp of mirror strength, preview is ready to play;
    (b) hold c1 at 40% and accept ~37% mirror strength (a real strength regression);
    (c) take the cheaper "claim only what the army passes within two tiles" variant
        (~15% rate, strength-neutral) and drop the off-path ambition.
  No further tuning was attempted after the frontier was measured; a 5th redesign
  would be a new spec, not a fix.

  Cost: unknown — this cron harness cannot see per-call DeepSeek usage objects, so
  token/cost fields are deliberately not estimated.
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

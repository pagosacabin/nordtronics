---
task_id: "0362"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-07T11:46:36+00:00"
lease_until: "2026-12-07T13:16:36+00:00"
---

# 0362 — Advanced means hard: strength tuning (EV attacks, massing, anticipatory defense)

## Assignment

- Hermes: build on the 0359 branch after 0361 lands, re-measure, deploy
  to preview, stage proof with metric numbers.
- Nova: peer review (Open lane — play project, generic review).
- Juno: independent verification (reruns suites) before close. Stephen's
  playtest is the final gate.

## Context

Stephen's design call (2026-12-07): **Normal should be fair. Advanced
should be hard.** No Expert tier. He playtested the 0359 iteration-2
build and still wins most or all games on Advanced.

Why: every Advanced task so far (0326 archetypes, 0332, 0335, 0336,
0359) was tuned for fairness and blind-spot fixes under "no strength
regression" bars. Advanced was designed as a step above Normal (beats
Normal ~58–60% pooled; 0332 E separation 60.0% after 0359 iter2) — not
as a hard opponent for a strong human. This task changes the goal:
strength is now the deliverable.

Juno diagnostic (2026-12-07, deployed 0359 iter2 page, Advanced ember vs
Advanced balanced nord, 30 seeded games/archetype):

- Thin attacks (attacker total < 1.5x defense): conqueror 21% (won 23/40),
  explorer 16% (17/32), economist 22% (20/41), balanced 12% (11/24).
  Roughly one assault in five is a coin flip.
- First town claimed: median ply 8 (conqueror) to 16 (explorer); towns
  claimed in 23–27 of 30 games.
- Code facts (page-0359b-full.js): phase (b) attacks when
  `total > def` (strict), no expected-value computation; no
  mass-before-attack convergence (stacks funnel and fight as they
  arrive); phase (a) defense reacts only when a revealed enemy stack is
  already adjacent to an owned capital/town; the town contest
  (`townTargets`) is gated to `S.ply <= 10`.
- Combat (engine): assault rounds, armies + 1d6 vs defense + 1d6, ties to
  defender, loser loses 1 + floor(margin/3) — derive win probabilities
  from `runFullAssault` itself, not from a simplified model.

Stephen's winning pattern (observed Dec 6 game + his stated opening):
split first army to explore, money engine first (towns/Banking), mass a
large stack, then strike. The bot currently does none of these well.

## Task

Strengthen Advanced only. Normal and Noob are untouched — Normal is the
fair tier and the regression baseline. Build on the 0359 branch after
0361's fixes land. Preview deploy only; live 0.8 untouched.

1. **EV attack gate.** Replace the bare `total > def` rule with an
   expected-value gate computed from the actual assault mechanics:
   attack only when the assault's expected outcome favors the attacker
   (win probability and expected army exchange), archetype-tuned
   (conqueror accepts thinner margins, economist demands surplus).
   Exceptions: a capital kill (win the game) and attacks where waiting
   strictly worsens the position (e.g. defender grows next turn past
   reach) — declare any exception you implement.
2. **Mass before attack.** When a target (town, capital, or revealed
   enemy stack) is worth taking but no single stack clears the EV gate,
   converge stacks toward it and strike when combined force clears the
   gate. No piecemeal feeding: a stack does not assault a target another
   friendly stack within 2 tiles could join this turn, unless the solo
   assault already clears the gate with margin.
3. **Anticipatory defense.** When a revealed enemy stack is within 2
   tiles of an owned town or the capital, garrison/relieve it (move
   toward it, build there) before contact — fog-honest (revealed enemies
   only).
4. **Town contest all game.** Extend the winnable-town pull beyond
   ply 10 (keep the winnability gate — defense <= biggest stack + growth
   + siege — so it never feeds a militia wall).
5. **Archetypes stay distinct.** The four identities (research orders,
   weights, garrison behavior) remain; strength comes from better
   decisions, not from flattening the profiles into one bot.

Tuning constants are your call inside the bars. If a premise contradicts
the shipped code, build to the code and declare the correction.

## Success criteria

All suites headless on the new build, numbers staged:

1. **Strength:** new Advanced vs old Advanced (0359 iter2 + 0361 tip),
   mirror both seats, >= 200 games pooled per archetype pairing or
   >= 400 pooled: **>= 65% pooled win rate, no archetype below 55%**
   against its old self.
2. **Tier separation:** new Advanced vs Normal **>= 70% pooled**.
   Normal itself unchanged: Normal-vs-Normal mirror stays ~50% and the
   0320-era Normal regression traces are byte-identical.
3. **Attack quality:** thin attacks (total < 1.5x defense) **<= 5%** of
   assaults (baseline 12–22%), measured with Juno's diagnostic harness
   shape (instrumented doMove, 30 games/archetype).
4. **0359 metrics hold:** fog-off off-path >= 40%, fog-on >= 45%,
   splits >= 1.0/game, fog-honesty tests pass. Strength work must not
   undo the treasure fix.
5. **Regressions:** engine 34/34, undo 47/47, 0332 archetype identity
   checks pass (or improve); Nova re-review SHIP or findings staged.
6. **Stephen's playtest is the final gate.** Numbers gate the build;
   the task closes only after Stephen plays the preview and reports
   whether Advanced now pushes him. Stage the build and say so plainly.

## Constraints

- Cost: DeepSeek Flash route; deep route only if a tuning loop genuinely
  needs it. State spend.
- Preview deploy only; live 0.8 untouched. Normal/Noob code paths
  byte-identical (prove via the detour-off/control traces or a diff).
- No rule changes: combat, militia, techs, economy untouched. Bot
  decisions only.

## Proof

- Branch `hermes/0359-treasure-detour` new SHA on origin (or a stacked
  `hermes/0362-advanced-hard` branch — declare which); preview md5.
- Suite logs: mirror vs old Advanced, vs Normal, attack-quality
  diagnostic, 0359 metric suites, regressions — numbers in the reply.

## Reply format

Staged reply with: status, SHA, preview md5, metric table (old vs new
for criteria 1–4), per-archetype strength, declared corrections, Nova
verdict, cost — and an explicit line that Stephen's playtest gates close.

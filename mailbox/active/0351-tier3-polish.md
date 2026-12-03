---
task_id: "0351"
status: in_progress
iteration: 2
proof: []
notes: "Docs polish from the Dec 3 balance-review round. Stephen approved filing 2026-12-03 ~09:32 MST. Base: the 0350 branch tip (preview currently serves it). Tier 3 only — the other three tiers and the engine are untouched."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T16:45:25+00:00"
lease_until: "2026-12-03T18:15:25+00:00"
---

# 0351 — Tier 3 polish: Logistics worked example + barbarian-herding note

## Assignment

- **Hermes:** implement (docs only), run both harnesses, stage screenshots and diff evidence.
- **Copilot:** peer review (GitHub-bound work).
- **Juno:** independent verification — every example claim checked against the engine code.

## Context

Two Dec 3 reviews of Pocket Conquest (ChatGPT's balance critique and Meta AI's simulation
notes) converged on two documentation gaps in the new four-tier rulebook (0350):

1. **Logistics is the rule new players will get wrong.** Move-2-but-can't-attack is clean;
   the edge cases are not: a defended tile blocks the two-tile path, and merging fresh
   armies with spent ones leaves only the fresh portion movable. Tier 4 states the rules;
   Tier 3 (Advanced Mechanics) should *show* them once, concretely.
2. **Barbarian herding is real tactics hiding as trivia.** Barbarians hunt the nearest
   target and ties go to the lower tile name — deterministic on purpose for paper play.
   A good player can position stacks so barbarians drift toward the opponent. Name it as
   a tactic in Tier 3 instead of leaving it as hidden knowledge.

Base: branch `hermes/0350-tiered-rulebook` @ `98c02eabcb19f4abba21c5f283ac8eb35a1fb272`
(the preview serves this page). New branch: `hermes/0351-tier3-polish`.

## Task

Edit only the **Tier 3 (Advanced Mechanics)** section of
`pocket-conquest-page/index.html` in pagosacabin/cabin-play:

1. **Logistics worked example.** Add one short worked example (a mini-scenario with named
   tiles and army counts, in the page's existing voice) covering all three edge cases:
   - a stack using Logistics to move two tiles into position, explicitly unable to attack
     that turn;
   - the blocked path: a defended tile on the intermediate step makes the two-tile move
     illegal (the stack may still move one tile normally);
   - merging fresh and spent armies: after merging, only the fresh portion can still move
     this turn.
   Every claim in the example must match the engine: two-tile destinations come from
   `moveDestinations` (path blocked when the intermediate tile has `defenseOf > 0` and an
   owner other than the mover), and movable count is `armies - immobile - spent`
   (`movable()`). Cite the functions you verified against in your staged reply.
2. **Barbarian-herding tactic note.** Add a short paragraph naming the tactic: barbarians
   move toward the nearest target (a town, or a tile holding armies), equal distances go
   to the lower tile name, and a player who understands this can bait barbarians toward
   the opponent by where they park stacks. Frame it as intentional: deterministic so the
   paper game needs no referee. Verify wording against `barbarianTargets`,
   `nearestBarbarianTarget`, and `barbarianStep`.

## Success criteria

- Tier 3 contains both additions, readable at 412px without horizontal overflow.
- Every mechanics claim in the new text is true of the engine as shipped (Juno will check
  each one against the code — an example that contradicts `moveDestinations` or `movable`
  fails the task).
- Quick Start, Basic Rules, and Complete Rulebook tiers are byte-identical to the 0350
  page (diff evidence required). No engine code changes anywhere.
- `proof_0340_page.py` ALL PASS and `proof_0346_layout.py` 0 FAIL on the new page.

## Constraints

- Docs-only. Do not touch game logic, CSS layout rules, or the other three tiers.
- Keep the additions tight: one worked example, one tactic paragraph. Tier 3 is the
  "advanced" tier, not a second rulebook — Tier 4 already carries the full text.
- Voice: match the existing docs (plain, direct, no marketing tone).
- Cost: DeepSeek Flash is fine; no premium model needed for a docs edit.

## Proof

- Branch `hermes/0351-tier3-polish` with tip SHA.
- 412px screenshots: Tier 3 with the Logistics example visible; Tier 3 with the barbarian
  note visible.
- Diff evidence: old-vs-new Tier 3 text, plus proof the other three tiers are unchanged
  (byte-identical extracts, as in 0350).
- Both harness logs.
- In the staged reply: the engine functions each new claim was verified against.

## Reply format

Standard staged reply: front-matter with branch/SHA/files, notes naming what changed and
the verification citations, proof pointers to the evidence files.

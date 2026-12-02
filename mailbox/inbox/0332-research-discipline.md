---
task_id: "0332"
status: filed
iteration: 1
proof: []
notes: "Filed 2026-12-02 12:15 MST from Stephen's playtest: he beat Advanced-Economist (turn 21, 154 vs 0 armies) and asked \"How do you play Economist and not go for banking first?\" Diagnosis from page-0326.js: the economist profile lists banking first, but (a) buildOrder \"one\" spends 5g before research every turn, keeping early gold under Banking's 15g cost, and (b) researchOne buys the first AFFORDABLE tech in the list, so at 10–14g Fortification/Smithing leapfrog Banking. Ember did get Banking eventually — late, after cheaper techs, with its income already strangled. Also: economist town weight 2 vs funnel 12 still loses the town race to a human money-engine player."
expect-reply-within: 6h
---

# 0332 — Archetype research discipline: the identity tech goes first, no leapfrogging

## Assignment
- Hermes: implement, prove (incl. separation re-measure), stage with proof.
- Copilot (via Hermes/Herdr): peer review of the diff (GitHub-bound work).
- Juno: independent verification (incl. her own separation run), preview page swap, report to Stephen.

## Context
Stephen's playtest (Dec 2, 12:14): Advanced drew Economist and lost 154 armies to 0 by turn 21. His question: "How do you play Economist and not go for banking first?" The profile's research order is banking-first, but the mechanics betray it: buildOne spends 5g before research, and `researchOne` buys the first affordable tech in the list — so at 10–14g a 10g tech (Fortification, Smithing) is bought instead of saving one more turn for Banking (15g). Each archetype has an identity tech (Economist→Banking, Explorer→Logistics, Conqueror→Smithing); the bot should play like it means it. Separately, the Economist's town weight (2) against its funnel weight (12) still loses the early town race to a money-engine player, which is the whole point of the archetype.

## Task
1. Branch `hermes/0332-research-discipline` off the `hermes/0331-fog-toggle` tip if it exists at pickup, else off `hermes/0327-version-0-8` @ 515ebb34 (declare the base).
2. Research discipline in `aiAdvancedTurn`: the archetype's first unowned tech in its research order is the priority tech. Cheaper later techs may not leapfrog it:
   - If the priority tech is affordable at the research step, buy it (as today).
   - If it is not affordable but the shortfall is ≤ this side's current per-turn income, hold the gold: skip `buildRest` spending that would drop gold below the priority tech's cost (buildOne still happens — an army on the board still comes first). Buy the priority tech next turn.
   - If the shortfall is larger than one turn's income, behave as today (build; research any affordable tech in order) — no multi-turn hoarding.
   This is a targeted save-for-priority rule, not the flat reserve knob 0326 measured and rejected; if measurement says otherwise, stage the numbers.
3. Economist town contest: raise the economist profile's town-seeking so it races a money-engine opening — tune the town weight (and garrison behavior if needed) by paired measurement, not by taste. Target behavior: on layouts where a town is revealable early, Economist claims or contests a town by turn 5 at a rate clearly above the other archetypes'.
4. Keep everything else from 0326: phased structure, anti-stall, fog gates, draw, banner. Normal/Noob untouched.

## Success criteria
- Banking-first proof: on scripted openings (fixed layouts, 20 samples), Economist's first researched tech is Banking in ≥ 90% of games where it researches at all; same check for Explorer→Logistics and Conqueror→Smithing first-tech identity.
- No-leapfrog proof: a scripted position with 12g and Banking unowned — Economist does not buy Fortification/Smithing that turn; it buys Banking the following turn.
- Town-race proof: Economist town-claimed-or-contested by turn 5 rate exceeds Balanced's on the same 40 layouts.
- Separation re-measure (paired, shipped order): pooled Advanced ≥ 60% vs Normal over ≥ 200 layouts; each archetype ≥ 50%; Economist ≥ its 0326 mark (56.7% on Juno's 60-game sample; report both harnesses' numbers).
- Fog honesty probes still pass; Normal byte-identical; page suites green.
- Copilot SHIP or quota block staged plainly.

## Constraints
- Task branch only; never main. Merge sequencing (0.9 patch train) is Juno's.
- No stat cheats: decision changes only (0320 rule).
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Branch SHA on origin + base; first-tech identity logs; leapfrog scripted-position log; town-race comparison; separation raw results + summary; suite logs under mailbox/files/0332/; Copilot verdict or quota note.

## Reply format
Staged reply: branch + tip SHA + base used, per-criterion pass/fail with evidence pointers, separation numbers per archetype and pooled, Copilot verdict, anything that surprised you.

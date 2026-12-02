---
task_id: "0326"
status: in_progress
iteration: 2
blocked: true
proof: []
notes: |
  BLOCKED on its own success criterion — the phased bot is built and on the branch,
  but the separation re-measure does NOT clear the bar, so there is no proof block and
  nothing staged. NOT a decision for Stephen; this is work to finish.

  BRANCH (pushed): hermes/0326-advanced-archetypes @ 57cb879, based on the 0325 tip
  10e28a6 (the spec's preferred base). One file: pocket-conquest-page/index.html,
  +126/-32. Phased aiAdvancedTurn, ARCH weighting profiles (economist / explorer /
  conqueror / balanced), per-game draw stored on S and carried through encode/decode,
  aiTakeTurn's optional `archetype` proof hook, banner naming the archetype, Settings
  blurb and a Docs sentence.

  WHAT PASSES (harness mailbox-evidence version is in scratch; numbers below are from
  the run at 10:52 MST against the branch tip):
    - draw uniform over 100 starts: 29 / 23 / 26 / 22.
    - the draw survives encode -> decode; a fresh game draws nothing.
    - the game-over banner reads "Ember played Economist."
    - anti-stall: a capital stack ringed by revealed stronger enemy stacks no longer
      freezes (it built and kept playing; the boxed probe moves).
    - no page errors.

  WHAT FAILS, with the exact numbers:
    - Separation, paired layouts, advanced vs normal, move order shipped:
        economist 56.7% (34/60), explorer 55.0% (33/60), conqueror 50.0% (30/60),
        balanced 38.3% (23/60), POOLED 56.0% (112/200).
      Criteria are pooled >= 60% and each archetype >= 50%. Balanced is the outlier and
      is worse than the 55% the 0320 bot measured — the weighted step is diluting the
      funnel for that profile.
    - Opening: builds on turn 1 in most samples but "claimed or contesting a town by
      turn 5" missed in 2 of 4 archetypes over 10 plies (economist, balanced) — the
      town-seeking weight is not strong enough to beat the funnel term.
    - Fog honesty: the poisoned-hidden-tiles probe changes the move log in all four
      profiles. Two known leaks: moveDestinations() blocks a two-tile path through a
      HIDDEN tile whose defense is > 0 (engine rule, but the bot's use of it reads
      hidden contents), and stepScore's `t.owner === side` regroup bonus is not gated
      by isRevealed.

  NEXT (a fresh tick, iteration 3): raise the town/claim weight and lower the reveal
  term for balanced/economist, gate the regroup bonus and avoid 2-tile destinations
  whose intermediate tile is unrevealed, then re-run the same harness. Do not stage
  until pooled >= 60% and every archetype >= 50%.

  TIME: this run spent its window on 0325 first (staged) and had ~20 min left when the
  measurement landed; parking rather than half-fixing is deliberate.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T17:11:57+00:00"
lease_until: "2026-12-02T18:41:57+00:00"
---
# 0326 — Advanced archetypes: phased bot + per-game archetype draw

## Assignment
- Hermes: implement, prove (incl. separation re-measure), stage with proof.
- Copilot (via Hermes/Herdr): peer review of the diff (GitHub-bound work).
- Juno: independent verification (incl. her own paired separation run), preview page swap, report to Stephen.

## Context
Stephen's playtest (Dec 2) exposed Advanced's three gaps, confirmed in `aiAdvancedTurn`: (1) research-first opening spends turn-1's 10g on Smithing and builds nothing; (2) movement has no town-seeking — the funnel only closes distance to the enemy capital, so towns off the funnel line are never claimed; (3) the funnel stalls when boxed — every closing neighbor is a revealed attack target or farther away, so the stack freezes (Stephen watched Ember make no moves while encircled). ChatGPT's tourney archetypes (Conqueror / Economist / Explorer) frame the fix; Stephen plays Economist himself and chose: phased archetype play plus per-game variety.

## Task
1. Branch `hermes/0326-advanced-archetypes` off the `hermes/0325-mode-badge` tip if it exists when picked up, else off `hermes/0323-difficulty-highlight` @ 10c0229d (note which in the staged reply).
2. Rebuild `aiAdvancedTurn` as a phased bot. All behaviors fog-gated under the 0319 rules (revealed-only targets; heading into fog by geometry is legal, using hidden contents is not):
   - **Opening (Explorer + Economist):** build before researching — on any turn, if an army can be built, build at least one before any research purchase. Move to reveal: value steps that reveal unrevealed tiles and claim revealed unowned towns (attack town militia when the assault wins under existing attack rules). Contest the nearest revealed town early rather than funneling past it.
   - **Build-up (Economist):** Banking early once income supports it; garrison owned towns (a stack leaving a town leaves a garrison behind when armies allow); keep building at town-weighted sites as now.
   - **Finish (Conqueror):** existing strengths stay — parity attacks with support, town-target bonus, defend threatened capital/towns, revealed-treasure claims, two-tile Logistics marches, funnel pressure once mass exists.
   - **Anti-stall:** if no funnel/attack/claim move exists for a stack, reposition toward the nearest owned town or capital, or toward the nearest unrevealed tile — a stack with movable armies never simply freezes while a legal non-attack move exists.
3. Per-game archetype draw (Advanced only):
   - At vs Computer game start with difficulty Advanced, draw one archetype: **Economist** (heavier town/income weighting, later aggression), **Explorer** (heavier reveal/treasure weighting, Logistics earlier), **Conqueror** (Smithing earlier, funnel sooner, attacks readier), or **Balanced** (the phased default). Archetype = weighting profile over the phased behaviors, not separate bots.
   - Persist the draw for the life of the game (survives reload/resume; cleared on new game). Hidden during play; the game-over banner names it ("Ember played Economist").
   - Normal and Noob are untouched: Normal stays byte-identical to its pre-0320 baseline (0320 contract), Noob keeps its random/wander behavior. The draw applies only when the bot plays at Advanced.
   - Proof hook: `aiTakeTurn` gains an optional archetype parameter (like the existing level parameter) so proofs can force each profile.
4. Rules/docs text: the Settings difficulty descriptions and Docs mention archetype variety at Advanced in one plain sentence (e.g. Advanced "draws a strategy each game — Economist, Explorer, Conqueror, or Balanced"). Page rules string (bridge prompt) unchanged — archetypes are bot behavior, not game rules; do not spend prompt budget on it.

## Success criteria
- Opening proof: on a fixed layout, Advanced builds ≥1 army on turn 1 and by turn 5 has claimed or is contesting a town.
- Anti-stall proof: Stephen's boxed-capital scenario (capital stack ringed by revealed stronger enemy stacks) — the bot repositions instead of freezing.
- Separation re-measure (paired layouts, move order shipped): pooled Advanced vs Normal ≥ 60% over ≥200 layouts; each archetype ≥ 50% vs Normal. Report per-archetype and pooled numbers with counts.
- Fog honesty: no archetype behavior reads hidden contents (0319 gates intact; town-seeking uses revealed towns or fog geometry only).
- Normal regression: deterministic fixtures byte-identical vs the 0323 page; Noob behavior unchanged.
- Archetype draw: roughly uniform over 100 game starts; persists across reload; game-over banner names the archetype; Normal/Noob games draw nothing.
- Page suites green; Copilot SHIP or quota block staged plainly.

## Constraints
- Task branch only; never main. Merge sequencing after the 0324 release is Juno's.
- No stat cheats: archetypes change decisions only — same gold, armies, and fog as every level (0320 rule stands).
- Paper rule untouched: this is bot behavior, not game rules.
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Branch SHA on origin; scenario logs (opening, anti-stall) under mailbox/files/0326/; separation raw results + summary; Normal fixture regression output; archetype distribution check; Copilot verdict or quota note.

## Reply format
Staged reply: branch + tip SHA + base used, per-criterion pass/fail with evidence pointers, separation numbers per archetype and pooled, Copilot verdict, anything that surprised you.

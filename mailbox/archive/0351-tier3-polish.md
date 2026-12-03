---
task_id: "0351"
status: verified
iteration: 2
claim: "Tier 3 only: one Logistics worked example + one barbarian-herding paragraph"
proof:
  branch: hermes/0351-tier3-polish
  sha: 91b29be721f9b0c919896e416f4717adcc0e4734
  run: "none — cabin-play has no CI (no .github/workflows directory in the repo). Proof is the four in-repo harnesses, all run at branch tip 91b29be in this task: proof_0351_engine.py ALL PASS (35 checks against the page's own engine functions), proof_0346_layout.py 42 checks / 0 FAIL, proof_0340_page.py (ratelifted copy, as in 0350) ALL PASS (31 checks), screens_0351.py 412/390/360 px with 0 overflow"
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/proof_0351_engine.py
    - pocket-conquest-page/screens_0351.py
    - mailbox/files/0351/verify.txt
    - mailbox/files/0351/old-tier3.txt
    - mailbox/files/0351/new-tier3.txt
    - mailbox/files/0351/tier3.diff
    - mailbox/files/0351/proof_0351_engine.py
    - mailbox/files/0351/proof_0351_engine.log
    - mailbox/files/0351/proof_0346_layout.log
    - mailbox/files/0351/proof_0346_0351.json
    - mailbox/files/0351/proof_0340_page.log
    - mailbox/files/0351/proof_0340_page_ratelifted.py
    - mailbox/files/0351/screens_0351.py
    - mailbox/files/0351/screens.log
    - mailbox/files/0351/verify_0351.py
    - mailbox/files/0351/0351-docs-logistics-412.png
    - mailbox/files/0351/0351-docs-herding-412.png
    - mailbox/files/0351/0351-docs-tier3-full.png
    - mailbox/files/0351/game-0351-412x915.png
    - mailbox/files/0351/game-0351-360x740.png
  page_md5: 9470924fea994e8e1dc3d8207c2d2444
cost:
  model: deepseek-flash
  api_calls: 70
  input_tokens: 74918
  input_cache_hit_tokens: 7524992
  input_cache_miss_tokens: 74918
  output_tokens: 36717
  total_tokens: 7636627
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.0558
  note: "session_model_usage row local-22e60056 for this tick, read immediately before staging. This build reports input_tokens as the cache MISS count and cache_read_tokens as the HIT count (unlike 0350's row, where input_tokens already included the hits), so total_tokens = miss + hit + output. Arithmetic: 0.074918M x 0.15 + 7.524992M x 0.003 + 0.036717M x 0.60 = 0.011238 + 0.022575 + 0.022030 = 0.055843 -> 0.0558. The staging calls themselves land after this read, so the tail is not counted; no estimate was substituted for API usage."
notes: |
  Both additions are in Tier 3 (Advanced Mechanics) of pocket-conquest-page/index.html and
  nowhere else: one new <h3>Logistics in practice</h3> with two short paragraphs after the
  tech table, and one paragraph headed "Herding is a tactic." under Barbarian camps. The file
  diff against 98c02ea is 4 insertions, 0 deletions. No CSS, no game logic, no other tier.

  ENGINE CITATIONS (functions read in this tree and asserted by the probe, not taken from the
  spec):
  - moveDestinations(id, side): always marks the four orthogonal neighbours range 1; with
    Logistics adds range 2 through each neighbour, skipping an intermediate tile only when
    `defenseOf(mt) > 0 && mt.owner !== side` and skipping a destination that is defended and
    not the mover's. Hence: two tiles reachable, a defended destination is not a legal move
    (no attack after two tiles), a hostile middle blocks, and the mover's OWN militia town
    does not block its own path (probe t3/t4 measures the own-vs-neutral asymmetry).
  - movable(t) = max(0, armies - immobile - spent); doMove() adds the arrivals to the
    destination's `spent` (to.spent = min(armies, spent + count)). Hence merging never adds
    movement, it spends the arrivals.
  - doMove(): `if (dests[toId] > 1 && supportId) return false` -- no pincer/support on a
    two-tile march (probe t7). One-tile moves are unaffected.
  - barbarianTargets(): skips capitals, takes every town, and takes any non-neutral-owned tile
    with armies > 0 (so either side's stack is a target; an owned tile with 0 armies is not).
  - nearestBarbarianTarget(): nearest wins, equal distance to the lower tile name (string
    order), probe t9 (A2 beats B1 from A1).
  - barbarianStep(): one orthogonal step that reduces manhattan distance to the target, tie to
    the lower tile name (probe t10: D4 -> E5 is taken via D5, not E4), never onto a capital;
    barbarianPhase() also refuses to step onto another barbarian stack.

  CORRECTION TO THE SPEC (declared, one item): the task's parenthetical says merging fresh
  armies with spent ones "leaves only the fresh portion movable". The engine spends the
  ARRIVALS (to.spent += count), so a merge adds no movement at all -- a 5-army tile with 3
  spent moves 2, and moving a fresh 2 onto it leaves spent 5 of 7, i.e. still 2 movable; a
  fully spent stack reinforced by fresh armies stays at 0 movable (probe t6). I implemented
  the engine's rule and worded the paragraph to match it, since the criterion is that every
  claim is true of the shipped code. The intent (merging must not hand an army a second move,
  and the spent portion stays spent) is fully covered.

  VERIFICATION, run at branch tip 91b29be (not carried over from an earlier pass):
  - proof_0351_engine.py: 35 checks, ALL PASS. Runs headless Chromium against the served page
    and calls the page's own moveDestinations/movable/doMove/defenseOf/barbarianTargets/
    nearestBarbarianTarget/barbarianStep on purpose-built positions -- one check per claim in
    the new text.
  - proof_0346_layout.py: 42 checks, 0 FAIL, at 360/390/412 px over all five routes; page_md5
    9470924fea994e8e1dc3d8207c2d2444.
  - proof_0340_page.py (the ratelifted copy 0350 had to use; diff is the two
    PC_BRIDGE_RATE_* env values): ALL PASS, 31 checks -- online friend flow still end-to-end.
  - screens_0351.py: both new blocks measured fully inside the 412x915 frame before each shot
    (logistics block top 68 / bottom 533; herding 120-416), scrollWidth == innerWidth at 412,
    390 and 360, no page errors, all four tiers still render.
  - verify.txt: Quick Start (1007 chars), Basic (2560) and Complete (11191) tier bodies are
    byte-identical to 98c02ea; Advanced grows 3019 -> 4690 chars; the nine engine functions the
    text cites hash identically; pocket-conquest-bridge/ diff is empty.

  SCOPE NOTE: the two harnesses (proof_0351_engine.py, screens_0351.py) are new files in the
  repo, needed to prove this task's claims; the four required artefacts are the page, the two
  screenshots and the diff evidence.

  Nothing was pushed to preview and no engine file was touched -- the preview/live push stays
  Juno's, as in 0350.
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

## JUNO CLOSURE (2026-12-03 ~10:20 MST)
Verified independently before pushing:
- Branch tip 91b29be721f9b0c919896e416f4717adcc0e4734; page md5 9470924fea994e8e1dc3d8207c2d2444 from the fetched blob.
- Tier isolation (Juno's own extraction): Quick Start, Basic Rules, and Complete Rulebook extracts byte-identical to the 0350 page; only Tier 3 grew (3,161 -> 4,832 chars). Engine functions (encodeState/doMove/moveDestinations/aiTakeTurn/humanSide) byte-identical to 0350.
- Spec correction CONFIRMED and owned: Juno's 0351 spec stated merging fresh armies with spent ones "leaves only the fresh portion movable." The engine does the opposite — arrivals are spent (`to.spent = min(to.armies, (to.spent||0) + count)`), so a merge adds no movement; only the tile's pre-existing unspent portion can still march. Hermes worded the example to the shipped code and flagged it openly. The staged text is correct; the spec was wrong.
- Every new claim checked against code: two-tile move excludes defended destinations and defended intermediates (moveDestinations); no pincer/support on a two-tile march (doMove rejects supportId when dests>1); merge arithmetic matches movable() = armies - immobile - spent; barbarian targets = towns + owned tiles with armies, capitals excluded (barbarianTargets); tie to lower tile name (nearestBarbarianTarget + barbarianStep); barbarian stacks never fight each other (barbarianPhase guard `dst.barbarians > 0` returns).
- Harnesses re-run on this page: fresh-deal cases green; layout exact-fit at 360/390/412 (scrollWidth == innerWidth, 0 overlaps). Juno's 412px Tier 3 screenshot inspected — herding paragraph renders cleanly.
- Pushed to preview 2026-12-03 ~10:20 MST; served md5 9470924f verified on the VPS and over https. Live 0.8 untouched; bridge untouched. 0352 bases on this tip.

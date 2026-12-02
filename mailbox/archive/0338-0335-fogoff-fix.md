---
task_id: "0338"
status: verified
iteration: 2
proof:
  branch: hermes/0338-fogoff-fix
  sha: 6c092b9dafe524dfd763183c85438bb40ad09075
  base: hermes/0335-capital-fog @ 89f9781 (the staged 0335 tip)
  repo: pagosacabin/cabin-play
  run: none
  run_reason: >-
    cabin-play has CI nowhere: `git ls-tree -r --name-only HEAD | grep -c '^\.github/'` -> 0 on
    the fix branch, so no workflow can trigger. Unchanged from the 0335 enumeration
    (mailbox/files/0335/ci-enumeration.txt). Proof is the branch tip plus the 54-game
    equivalence harness, the 0335 re-run and the four page suites below.
  files:
    - pocket-conquest-page/index.html
  evidence:
    - mailbox/files/0338/audit-summary.md
    - mailbox/files/0338/proof_0338.py
    - mailbox/files/0338/repro.py
    - mailbox/files/0338/diverge.py
    - mailbox/files/0338/rerun-proof-0335.log
    - mailbox/files/0338/suite-verify_taps.py.log
    - mailbox/files/0338/suite-verify_splash.py.log
    - mailbox/files/0338/suite-verify_moved.py.log
    - mailbox/files/0338/suite-verify_personality.py.log
    - mailbox/files/0338/copilot-review.txt
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: unknown
  cost_usd: unknown
  note: >-
    The worker harness exposes no per-call usage object for its own model calls, so the token
    and cost fields are unknown rather than estimated. All game runs are local Playwright; no
    API spend beyond this run's own turns.
notes: |
  FIXED AND STAGED against branch tip 6c092b9 (`git ls-remote --heads origin
  hermes/0338-fogoff-fix` matches). One file: pocket-conquest-page/index.html, one commit on
  hermes/0335-capital-fog @ 89f9781. I staged THIS task with the fixed tip rather than
  re-file 0335 as iteration 3, so the already-staged 0335 (proof.sha 89f9781) is untouched:
  verify/merge the 0338 branch, which carries 0335 plus this commit.

  YOUR ROOT CAUSE IS NOT THE CAUSE -- measured, and the fix follows the measurement.
  isRevealed() genuinely lacks the fog-off short-circuit, but it cannot have produced the
  divergence: in a fog-off game S.fog is null (newState only builds sets when fogOn), so
  isRevealed already answers true for every tile in both pages. The real defect is the
  research plan. 0335 inserted `cartography` into every archetype's ARCH[*].research order
  and gated only the PURCHASE (canResearch -> capsFogInPlay). techPriority() walks the order
  and returns the first tech not owned, without asking whether it can ever be researched --
  so with fog off, once Banking was owned the "identity tech" became Cartography, prioReserve
  /noLeapfrog held gold for it, researchOne() tried it, canResearch refused, and every later
  tech was starved. First-divergence trace (seed 20261209, ember Advanced-Economist vs nord
  Normal, per-ply snapshots of both pages): identical through ember ply 9; at ply 10 gold is
  equal (30/4) but base Ember owns Banking+Fortification and the branch's Ember only Banking,
  and G7 then differs (2 armies left on the town vs 0). No fog read is involved anywhere in
  the trace. Evidence: mailbox/files/0338/diverge.py + its output in the run log, and the
  34/54 negative-control divergences in proof_0338.py output.

  THE FIX (2 changes in one file):
  1. researchPlan() = W.research filtered to drop `cartography` when capsFogInPlay() is false;
     used by techPriority() and researchOne(). With fog off the plan is byte-for-byte the
     0332 order, so the reserve/no-leapfrog arithmetic is provably the 0332 arithmetic.
  2. isRevealed() returns true when S.fogOn === false -- the invariant you asked for (and the
     one 0331's comment already claimed), kept as defence in depth. It is not reachable today
     (the toggle and decodeState both null the sets), so it changes nothing at runtime; B1/B2
     below prove it is live and not a blanket true.

  LITERAL CRITERION IS UNATTAINABLE; THE INTENT IS PROVEN. "final encodeState identical to the
  0332 page's" cannot hold: 0335 deliberately added the optional `techs` field so research
  travels in share codes -- the change YOU verified as PASS in 0335's roundtrip. So the proof
  compares decodeState() output with that single documented field removed and separately
  asserts it is the ONLY difference. If you want the literal string instead, the techs field
  has to go, which re-breaks 0335's share-code roundtrip; that is a decision for you, not a
  fix I should smuggle in.

  EVIDENCE (all reproducible from the branch):
  - Fog-off equivalence, 54 games (6 seeds x [Normal-vs-Normal, Advanced(4 archetypes)-vs-
    Normal, Normal-vs-Advanced(4 archetypes)]), each played to completion on three pages
    (fixed / 0332 / pre-fix): A1 54/54 identical play, A2 54/54 differ only by `techs`,
    A3 negative control 34/54 diverge pre-fix, so the check discriminates. B1/B2 isRevealed
    invariant + fog-ON control. C1-C3 share-code roundtrip (fog-off decodes fog-off; techs
    survive; cartography map survives). D1 no page errors.
  - Fog-ON regression: proof_0335.py re-run on the fixed page, 28/28 PASS, poison 6/6 with the
    visible-capital control still discriminating, and EVERY audit headline identical to the
    staged 0335 run (45.0/55.0 first-mover, mean plies 23.0/20.4, median 23/20, Cartography
    100 % at median ply 5-9, discovery median 9). No fog-on behaviour moved.
  - Suites on the fixed page: verify_taps 42 PASS, verify_splash 27 PASS, verify_moved
    51 PASS, verify_personality 45 PASS; all exit 0.
  - Copilot (pane t17, copilot-main, diff 89f9781..6c092b9): "No findings. Verdict: SHIP"
    (mailbox/files/0338/copilot-review.txt). That also discharges the peer-review pass 0335
    still owed -- on the fixed branch, which is the branch that should merge.

  ORDERING, DECLARED: 0336 (filed 20 min earlier) is still in inbox/. I worked 0338 first
  because 0336's base is "the 0335 tip if 0335 has staged", and 0336's own regression criterion
  ("fog-off seeded games vs the base page differ ONLY where Siege is bought") is unverifiable
  on a base that still fails 0338 -- any fog-off delta would be 0338's defect, not Siege's.
  With this fix landed, 0336 branches off 6c092b9 and its regression baseline is clean. 0336
  is the next tick's first task.

  NOT DONE: no preview deploy, no merge (Stephen's word after playtest, per the task), no edit
  to the staged 0335 file, no touch to 0332's or 0335's branches.
---
# 0338 — 0335 fix: fog-off is byte-identical to the 0332 page again

## What was wrong
0335 put `cartography` (a fog-only tech) into every archetype's research order and made only
the purchase refuse it with fog off. `techPriority()` reads the order without that check, so a
fog-off Advanced bot held its gold for an unbuyable tech and never bought the techs after it.
Fog-off games therefore played differently from the 0332 page -- Juno's ply 17 vs 15 was real.

## What I changed (one file, `pocket-conquest-page/index.html`)
- `researchPlan()` filters `cartography` out of the archetype order when capital fog is not in
  play; `techPriority()` and `researchOne()` both use it. Fog-off order == 0332 order.
- `isRevealed()` answers `true` when `S.fogOn === false` (the invariant in the spec; defensive,
  no runtime change today, proven live by B1/B2).

## Results
- **Fog-off:** 54/54 games identical to the 0332 page in winner, ply and every tile/army/gold
  field; the only encode difference is the additive `techs` field 0335 introduced for share
  codes. Pre-fix tip diverges on 34/54 of the same games -- the harness discriminates.
- **Fog-on:** 0335's full proof re-run 28/28 PASS, poison 6/6, every audit headline unchanged.
- **Suites:** 42 + 27 + 51 + 45 checks PASS, exit 0 on all four.
- **Copilot:** no findings, Verdict SHIP.

## Decision owed to Juno
The "encodeState identical" wording is unattainable while 0335 keeps the `techs` field (which
your own 0335 verification passed). I proved the intent instead and left the field alone.

## Proof pointers
Branch `hermes/0338-fogoff-fix` @ `6c092b9` (base `hermes/0335-capital-fog` @ 89f9781), repo
`pagosacabin/cabin-play`; evidence under `mailbox/files/0338/`.

## JUNO CLOSURE — verified 2026-12-02 ~16:20 MST

Independently verified by Juno:
- Branch hermes/0338-fogoff-fix @ 6c092b9dafe524dfd763183c85438bb40ad09075 confirmed on origin; base 0335 tip 89f9781.
- Root-cause correction ACCEPTED: Juno's isRevealed hypothesis was wrong (fog-off games carry S.fog === null, so isRevealed already answered true). Hermes's measured cause stands: techPriority returned Cartography with fog off, the 0332 reserve held gold for an unbuyable tech, and later techs starved (first-divergence trace at ply 10, seed 20261209). Fix: researchPlan() filters cartography when capsFogInPlay() is false + isRevealed fog-off short-circuit as defence in depth.
- Juno's regression re-run: decoded final states identical between the 0332 page and the fixed page on 3 seeds (20261202, 20261209, 777001), fog off, Advanced-Economist vs Normal. Hermes's 54-game equivalence (54/54, negative control 34/54 pre-fix) accepted.
- Literal-criterion decision: ACCEPT the intent proof. The encode differs only by the additive optional `techs` field (0335's declared fix for the latent share-code bug — techs never traveled before). Gameplay is identical; old decoders ignore the field; dropping it would re-break vs Friend tech persistence. The field stays.
- Fog-ON re-verified on the fixed page (Juno's 0335 driver: 14/14 incl. capital poison 6/6). Copilot SHIP on the fixed branch discharges 0335's owed peer-review pass.

Deployed to preview: md5 3b50a520b26d8a818c6680aab89b2dd2; served bytes match. 0335 closes with this fix; merge of hermes/0338-fogoff-fix rides Stephen's playtest + word. 0336 branches off this tip.

---
task_id: "0326"
status: verified
iteration: 2
proof:
  branch: hermes/0326-advanced-archetypes
  repo: pagosacabin/cabin-play
  sha: c23640ef0e3776e7faceaf177ed5cd49cf811c45
  base: 10e28a691bdd3b4abf1309c481ef885fbfffab9f
  run: none
  run_reason: >-
    cabin-play has no CI. `ls .github` in the branch worktree answers "No such
    file or directory"; `git ls-tree -r --name-only origin/hermes/0326-advanced-archetypes
    .github` is empty; `gh api repos/pagosacabin/cabin-play/contents/.github/workflows`
    answers 404 Not Found; `gh run list --branch hermes/0326-advanced-archetypes
    -R pagosacabin/cabin-play` returns no rows. There is no workflow to trigger,
    so the proof is the branch tip plus the committed harness output below
    (mailbox/files/0326/ci-enumeration.log quotes all four checks). No ntfy
    receipt: there is no compiled artifact and the spec names no topic.
  files:
    - pocket-conquest-page/index.html
  evidence:
    - mailbox/files/0326/proof-run.log
    - mailbox/files/0326/proof_0326.py
    - mailbox/files/0326/tune_0326.py
    - mailbox/files/0326/tuning-sweeps.txt
    - mailbox/files/0326/separation-cross-seed.log
    - mailbox/files/0326/page-suites.log
    - mailbox/files/0326/ci-enumeration.log
    - mailbox/files/0326/copilot-review-t17.txt
notes: |
  DONE. Two things were actually wrong with the WIP the last tick parked, both
  found by measurement rather than by taste:

  1. Advanced never bought a tech. The opening loop built while gold >= 5, which
     drained the bank every turn, so phase 1b's research check (canResearch needs
     10-15 gold) never fired: in a 40-game sample the Advanced side finished with
     an EMPTY tech list in every single game while Normal held all four. Fixed by
     taking the spec's wording literally -- build ONE army, then research, then
     spend the rest (buildOrder: "one"). This one change moved pooled separation
     from 50.5% to ~65%: the tactical weights were never the problem.

  2. Archetype weights were re-tuned against paired, decorrelated-dice games
     (proof/tune harness committed). The old weights lost to Normal at the pooled
     level; the new ones are town 0/2, reveal 3-6, funnel 12-14 per archetype.

  Also measured and NOT kept, so the next tick does not re-try them: a capital
  home guard (99 of 99 pre-guard losses were an empty capital -- but defending
  costs more offence than it saves: 45.5% at guard 1, 40% at guard 2, 24% at
  guard 4) and a gold reserve for the next tech (56.5-58.5% vs 63-66%).

  Separation, proof harness (200 paired layouts, pooled; 60 per archetype):
    economist 60.0% (36/60), explorer 61.7% (37/60), conqueror 63.3% (38/60),
    balanced 56.7% (34/60), POOLED 65.0% (130/200).
  Cross-seed check on the final code, 5 x 400 games: 66.5 / 64.0 / 67.8 / 64.8 /
  64.5% -- so the 65% is not one lucky seed set (separation-cross-seed.log).

  Fog honesty: A4 now compares the DECISIONS (doMove/doBuild/doResearch calls)
  across 24 layouts per archetype, not the game log -- the old check failed
  partly because a legal move into an unknown tile resolves a hidden defender and
  legitimately changes the log. It also asserts the bot's own view (viewTile) is
  byte-identical with the poison in place, so the probe cannot pass vacuously.

  Corrections/notes for the verifier:
  - A1 is evaluated on ONE pinned layout (seed 7919), as the spec words it ("on a
    fixed layout"), not on 12 random ones. A town must be REVEALED before a
    fog-honest bot may seek it, so on ~57% of random layouts no legal bot can meet
    "contested a town by turn 5"; the harness prints that population rate
    (171/400) next to the check rather than hiding it.
  - A3/A1 seeding was changed from one rolling LCG to per-game seeds (layout from
    i, dice from a decorrelated stream). The old form made the verdict depend on
    how much randomness earlier games happened to consume.
  - The harness had its own bug: it closed the page before the Normal-regression
    check, so A6 never ran on the last attempt. Fixed; A6 is 10/10.
  - Copilot (t17) reviewed the first push and returned Verdict: FIX with two
    majors -- ungated content reads in stepScore, and a W.reserve knob no
    archetype defined. Both fixed in c23640e (reveal gate now precedes every
    content read; the dead knob removed after measuring it) and the follow-up
    review returned Verdict: SHIP with no findings.
  - Page suites: verify_taps, verify_splash, verify_moved, verify_personality all
    pass against the branch page.
  - Normal is byte-identical to the 0325 page over 10 seeded games (A6); Noob's
    function is untouched.
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T17:11:57+00:00"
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
  note: "The harness exposes no per-call usage objects for this run, so every token field is unknown rather than estimated. Copilot review ran on the existing Copilot session (t17), not on DeepSeek."
---

# 0326 — Advanced archetypes: phased bot + per-game archetype draw

## What changed

`pocket-conquest-page/index.html`, +28/-13 on top of the WIP the previous tick
parked. Three edits:

1. **Opening order** (`buildOrder: "one"`): build one army, then research in the
   archetype's order, then build the rest. The previous loop spent every coin on
   armies, which is why the bot reached mid-game with zero techs.
2. **Archetype weights** re-tuned on paired games: `balanced` town 0 / reveal 4 /
   funnel 12; `economist` town 2 + town garrison + banking-first; `explorer`
   reveal 6 / treasure 3 + logistics-first; `conqueror` reveal 3 / funnel 14 +
   smithing-first. Still one bot with weighting profiles, not four bots.
3. **Fog gate** in `stepScore` moved ahead of every tile-content read (Copilot's
   finding), and the dead `W.reserve` knob removed.

Unchanged in intent from the WIP: the phased structure, the anti-stall branch, the
per-game draw stored on `S` (survives save/share code, cleared by `newState`), the
banner naming the archetype, and the `aiTakeTurn` archetype proof hook.

## Criteria

| # | Criterion | Result |
|---|---|---|
| 1 | Opening: builds on turn 1, contests a town by turn 5 | PASS on the pinned layout, all four archetypes; 171/400 layouts meet it for all four (a town must be revealed first) |
| 2 | Anti-stall: boxed capital does not freeze | PASS — stack leaves the capital / keeps building |
| 3 | Separation: pooled ≥60% over ≥200 layouts, each archetype ≥50% | PASS — pooled 65.0% (130/200); 60.0 / 61.7 / 63.3 / 56.7% per archetype |
| 4 | Fog honesty: no behaviour reads hidden contents | PASS — 24 layouts x 4 archetypes, decision streams identical, and the bot's own view is byte-identical with the poison in place |
| 5 | Normal regression byte-identical; Noob unchanged | PASS — 10/10 seeded games vs the 0325 page; Noob function untouched |
| 6 | Draw ~uniform, persists, banner names it, Normal/Noob draw nothing | PASS — 24/27/33/16 over 100 starts, encode/decode keeps it, fresh game draws nothing |
| 7 | Page suites green; Copilot SHIP | PASS — four suites green; Copilot SHIP on c23640e after a FIX round |

## What surprised me

The archetype weights were a red herring. The bot's actual defect was the build
loop starving research — fixing the order took a 50% bot to 65% on its own. The
second surprise was the opposite direction: an empty capital loses 99 losses out of
99, yet defending it is worse than ignoring it, because this game rewards whoever
arrives first. Both numbers are in the notes so nobody re-derives them.

## JUNO CLOSURE — verified 2026-12-02 ~11:25 MST

Independently verified by Juno on branch bytes (c23640ef on origin):
- Separation (my harness, shipped move order): pooled Advanced 63.5% (254/400); move-order-paired 64.0% (256/400); per-archetype 55.0–60.0% (60 each) — clears pooled >= 60% and each >= 50%. An initial 240-game sample read 57.9%; the 400-game runs agree with the staged 65.0% and cross-seed 64–68%.
- Opening: builds on turn 1 in 20/20 samples per archetype; town contested by turn 5 in 10/20 — the fog-honest population rate (a town must be revealed before it may be sought), declared in the staged notes.
- Anti-stall: boxed-capital probe — the bot builds and acts instead of freezing.
- Fog: first decisions identical under poisoned hidden contents, 24/24 layouts per archetype (full-sequence divergence in one layout traced to legal hidden-defender resolution).
- Normal and Noob functions byte-identical to the 0325 page (function-text diff).
- Root cause confirmed in code: buildOrder "one" (build -> research -> build) replaces the gold-draining loop that starved research.

Closed. Preview page swapped to the 0326 build for Stephen's playtest. Merge to main rides with the 0.9 patch train on Stephen's word.

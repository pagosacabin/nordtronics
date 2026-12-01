---
task_id: "0300"
status: verified
iteration: 3
proof:
  branch: hermes/0300-barbarian-town-wedge
  sha: c1914aa9c4b9058b1dbe73ed917473cab6f43592
  run: none
  run_reason: >-
    pagosacabin/cabin-play has no .github/workflows directory at all, so a push to any
    branch starts no run; `gh run list -R pagosacabin/cabin-play --branch
    hermes/0300-barbarian-town-wedge` returns empty. The proof of this branch is the engine
    test output at the tip, committed in mailbox/files/0300/.
  files:
    - pocket-conquest-bridge/pocket_conquest.py
    - pocket-conquest-bridge/rules.md
    - pocket-conquest-bridge/proof_roundtrip.py
    - pocket-conquest-bridge/proof_wedge.py
  evidence:
    - mailbox/files/0300/roundtrip-after.log
    - mailbox/files/0300/roundtrip-before.log
    - mailbox/files/0300/wedge-after.log
    - mailbox/files/0300/wedge-before.log
    - mailbox/files/0300/selftests-after.log
    - mailbox/files/0300/selftests-base.log
    - mailbox/files/0300/page-harness.log
    - mailbox/files/0300/proof_roundtrip.py
    - mailbox/files/0300/proof_wedge.py
    - mailbox/files/0300/0300.diff
    - mailbox/files/0300/review-pass1.txt
    - mailbox/files/0300/review-pass2.txt
notes: |
  DONE — staged. Branch hermes/0300-barbarian-town-wedge @ c1914aa (ls-remote matches),
  two commits off hermes/v11-integration 9a59ed9 in pagosacabin/cabin-play. Nothing merged
  or deployed; main and the live v1.0 page/bridge untouched.

  THE THREE SPEC'D DEFECTS, each fixed at its cause in pocket_conquest.py:
  (a) The assault on a town holding militia AND barbarians used to pick ONE defender
      (`is_militia` won, `is_barbs` lost), so a capture zeroed the militia, skipped the
      barbarian clear and set `owner`, leaving "Tile carries barbarians and cannot have an
      owner". Defenders are now an ordered list of groups: militia first (or the tile's
      stack when there is no militia), then the barbarian stack. The tile changes hands
      only when every group reaches 0; if a later group holds, `captured` stays False and
      the attacker keeps its surviving armies on the source tile. The militia-still-
      defends-before-the-stack rule is unchanged.
  (b) `_grow_towns` grew militia on every town including barbarian-occupied ones. It now
      skips any tile carrying barbarians, which is how a town had reached militia 3 while
      occupied.
  (c) `_barbarians_attack` wrote the surviving militia into tile["armies"] for an
      ownerless/neutral defender ("Neutral militia town ... cannot have armies"). The
      militia now stays in town["militia"] only.

  A FOURTH, SAME-CLASS DEFECT the round-trip test found, declared as a scope extension with
  the criterion as its reason: a captured tile kept the old owner's `built_armies`, which
  could exceed the incoming stack ("built_armies must be an int between 0 and armies"), and
  a non-capturing assault did not clamp a defending tile's counter either. Capture now
  zeroes `built_armies` and the surviving counter is clamped to the new army count, which
  is what `src` and `sup` already did. Without it the invariant this task asks for cannot
  hold; no rule or balance value changed.

  ROUND-TRIP TEST (the task's own criterion). New `proof_roundtrip.py`: random-move games;
  after EVERY `apply_move` the returned state is re-validated with `normalise_position`, and
  the barbarian phase is also run and re-validated on a copy each ply, so both paths the
  spec names are covered. 120 games x 400 plies, seed 1:
    - base 9a59ed9 engine: 46 of 120 games wedge = 38.3% (classes seen: "has armies without
      an owner" after barbarian_turn, "built_armies must be an int between 0 and armies",
      and the owned-tile-carrying-barbarians case from the traced scenario).
    - branch tip c1914aa: 0 of 120 games wedge = 0.0% (RESULT: CLEAN).
  The base rate is measured with a RANDOM-move policy, so it is higher than the 10-14% the
  external rush-bot simulation saw; both numbers describe the same defect, they are not the
  same policy. Logs: roundtrip-before.log / roundtrip-after.log.
  `proof_wedge.py` adds the traced scenario and the two other defects as targeted cases,
  plus a 40-seed sweep that must reach the militia-cleared/barbarians-holding branch (36/40
  did, so it is not vacuous). On the base engine it fails 4 checks with the exact reported
  messages; on the branch it passes all 12 (wedge-before.log / wedge-after.log).

  SELFTESTS ON THE BRANCH TIP, and the pre-existing failures declared as the criterion asks:
    proof_treasures 0, proof_assault 0, proof_v11_board 0, proof_v11_fog 0.
    proof_techs: 1 failure — `prompt_carries_the_rules -- 4096`, identical on the base tree
      (selftests-base.log), so pre-existing.
    proof.py: aborts with `ValueError: Illegal move: 'B B5 2'`, identical on the base tree,
      so pre-existing.
    proof_assault differed between runs: 1 failure on the base-tree run ("Juno answered on
      the big-stack board") and 0 on the branch run. That assertion drives a local bridge
      and an agent, so I record the difference and do NOT attribute it to this fix.
    Page harness (0297 harness.js, unchanged page): ALL ASSERTIONS PASSED on the branch tip
      (page-harness.log).

  RULES. rules.md gained the two wordings the new behaviour needs: an occupied town does not
  grow and regrows only after the barbarians are destroyed; attacking an occupied town means
  fighting the barbarians that hold it and taking the town only if they are destroyed.

  REVIEW. Copilot unavailable — Herdr pane t17 `status: error` (monthly quota, the 0283
  refusal); substitute reviewer Newton (agy, Gemini), pool read first. Pass 1: SHIP with 2
  MINOR (unclamped built_armies on a non-capturing assault; the partial-clear branch not
  exercised) + 2 NIT. Both MINORs fixed in c1914aa; pass 2 on the delta: SHIP, one NIT left
  (an unused `total_plies = 0` in the test script), declared and not patched so the reviewed
  SHA stays the shipped SHA.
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
  note: "The harness exposes no per-call usage objects for this run, so every token and cost field is unknown instead of estimated. Reviewer usage is Newton/Gemini quota, not DeepSeek billing."
---

# 0300 — Pocket Conquest: fix the barbarian-occupied-town wedge

## Verdict per success criterion

- **One branch pushed to origin; SHA reported — PASS.** `hermes/0300-barbarian-town-wedge`,
  tip `c1914aa9c4b9058b1dbe73ed917473cab6f43592` (ls-remote matches). Commits: `2f293a8`
  (the three fixes + rules + tests), `c1914aa` (review pass 1). Files: `pocket_conquest.py`,
  `rules.md`, `proof_roundtrip.py`, `proof_wedge.py`. No workflows exist in this repo, so
  `run: none` is earned by enumeration, not assumed.

- **The traced scenario no longer wedges — PASS.** `proof_wedge.py` builds Southmere's tile
  as ownerless with militia 3 and a 2-army barbarian stack, then assaults with 6:
  the result validates, the militia is fought (0 afterwards), and the barbarians too. The
  weak-attacker case (1 army vs 4 barbarians) leaves the town ownerless with its barbarians —
  it does not take the tile — and validates. On the base engine the same scenario fails with
  `Tile C5 carries barbarians and cannot have an owner`.

- **Occupied towns do not grow militia — PASS.** `_grow_towns` skips tiles carrying
  barbarians; the targeted check shows an occupied town staying at 0 while a free town goes
  1 -> 2 on turn 3. The base engine grows the occupied one (0 -> 1).

- **A barbarian attack on a neutral town never leaves armies on the tile — PASS.** The
  surviving militia is written to `town["militia"]` only. 60 seeded attacks: 0 invalid
  states, against 56/60 invalid on the base engine (`Tile C5 has armies without an owner`).

- **Round-trip test over long random games, 0 wedges, both paths — PASS.** 120 games x 400
  plies: 38.3% of games wedged on the base engine, 0.0% on the branch tip. Every
  `apply_move` output is re-validated, and `barbarian_turn` is run and re-validated on a
  copy every ply. Engine self-tests, proof_techs and the page harness: the two failures that
  remain (`proof.py`, `proof_techs`) reproduce identically on the base tree and are declared
  above; `proof_assault`'s one base-run failure is a bridge/agent-dependent assertion and is
  recorded without attribution.

- **No rule or balance change beyond the fixes — PASS.** The assault's stop rule, loss
  accounting, relic/tech/hill bonuses, income, build, research, treasures and barbarian
  movement are untouched. `rules.md` only gained wording for the behaviour the fixes
  implement.

- **Copilot review done or substitute named — PASS (substitute).** Copilot pane t17 is
  `status: error` (monthly quota). Newton reviewed twice: SHIP (2 MINOR, both fixed) then
  SHIP on the delta with one NIT declared.

## What changed in the assault and growth code

`apply_move`, cross-tile attack branch: the single `is_militia` / `is_barbs` choice is
replaced by an ordered group list — `("militia", n)` when the town has militia (a town with
militia is still defended by its militia, not by the stack standing on it), otherwise
`("armies", n)` when no barbarians are present, plus `("barbs", n)` when barbarians hold the
tile. Each group is fought with the existing round loop and stop rule; `captured` becomes
False as soon as a group survives, and the surviving counts are written back per group
(militia to `town["militia"]`, barbarians to `barbarians`, a cleared camp to `camp=False`).
`_grow_towns` skips tiles carrying barbarians. `_barbarians_attack` no longer mirrors the
militia into `armies`.

## Deviations

- The stale-`built_armies` fix on capture and the clamp on a non-capturing assault are
  beyond the three spec'd defects and are declared as a scope extension: they are the same
  invalid-state class ("a state the engine produces and then refuses"), the round-trip
  criterion cannot pass without them, and no rule or balance value changed.


---

## Juno verification — 2026-12-01 04:56 MST (close-with-note)

Verified independently by Juno (read-only subagent): branch hermes/0300-barbarian-town-wedge @ c1914aa9c4b9058b1dbe73ed917473cab6f43592 exact on cabin-play origin; base is the v1.1 integration tip 9a59ed9 (compare API: merge-base 9a59ed9, ahead 2 / behind 0; 4 files, pocket_conquest.py +83/-51). All three spec'd defects fixed at their cause: the assault now resolves defender groups in order (militia first, then barbarians) and transfers ownership only when every group reaches 0; _grow_towns skips barbarian-occupied towns; _barbarians_attack no longer writes militia into the armies field of an ownerless tile; rules.md updated to match. The fourth fix (built_armies zeroed/clamped on capture) is a justified scope extension — same invalid-state class, the base round-trip log shows it wedging, and the task's 0-wedge criterion cannot pass without it; it changes no rule or balance value in reachable play. Round-trip test exists as specified (every apply_move output AND every barbarian_turn step re-validated with normalise_position): base 46/120 wedged (38.3%, random-move policy — declared, higher than the spec's 10–14% rush-bot figure) → tip 0/120, CLEAN. Wedge tests 12/12 pass (partial-clear sweep 0/40 invalid, non-vacuous; barbarian-attack 0/60 vs 56/60 on base); page harness ALL ASSERTIONS PASSED; proof_techs' single failure is pre-existing and identical on the base tree. Juno re-ran the tip engine's proof_wedge.py (0 failures), proof_roundtrip.py (CLEAN), and proof.py (aborts with the identical Illegal move: 'B B5 2' as the base tree). Review: Copilot quota-blocked, substitute Newton pass 2 SHIP. Gaps (paperwork): selftests-after.log omits the proof.py run (Juno's own re-run covers it); proof_assault differed between runs on an agent-dependent assertion, correctly not attributed to the fix; declared NITs left in place (unused variable in proof_roundtrip.py; the group loop fights one round against a second defender group before the stop rule bites, matching the engine's established behavior). Main untouched; nothing merged or deployed. Status: verified.

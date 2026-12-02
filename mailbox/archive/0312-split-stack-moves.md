---
task_id: "0312"
status: verified
iteration: 3
proof:
  branch: hermes/0312-split-stack-moves
  sha: 271f657179f5ee930903573c50df1dc866aa0587
  base: hermes/0310-painted-art @ ad7ecefc
  run: none
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/verify_moved.py
    - pocket-conquest-bridge/pocket_conquest.py
    - pocket-conquest-bridge/game_state.py
    - pocket-conquest-bridge/agent_core.py
    - pocket-conquest-bridge/rules.md
    - pocket-conquest-bridge/proof_split_stacks.py
    - pocket-conquest-bridge/proof_own_town_reinforce.py
  logs: mailbox/files/0312/
  reviewer: nvidia/nemotron-3.5-bolt-e4b (NVIDIA API substitute; Copilot was not run this tick)
  verdict: SHIP (follow-up pass, after findings 1-5 were answered with measurements)
notes: |
  Movement-spent is now a COUNT per tile: movable = armies - immobile (raised this turn) - spent
  (moved or fought). Plain move spends only the movers, a merge spends only the arrivals, an assault
  spends every army that fought, END zeroes both counters. Stephen's two playtest cases are proved
  green on the page at tap level and at engine level.

  Reviewer: Copilot was not run this tick. The NVIDIA substitute (nvidia/nemotron-3.5-bolt-e4b via
  the NVIDIA API, the 0298-0310 substitute) returned Verdict: FIX on a first pass whose findings
  1-5 described correct behaviour and whose 6-12 were confirmations. I answered 1-5 with measured
  probes (review-probe-legacy.py / .txt: a legacy tile with only `moved: true` normalises to
  spent = armies with no exception; an old page payload with `ready: 0` and no spent/immobile maps
  to engine spent = 3 and back to page spent = 3) and asked for a corrected verdict: SHIP.

  Scope notes, declared rather than silent:
   - The engine keeps `moved` as a DERIVED boolean (spent > 0) next to the new `spent` int. It is
     no longer read by any rule; it is what the tile renderer's `~` suffix and a few older proofs
     read, and normalise_position still accepts a legacy payload that carries only `moved`.
   - `built_armies` is kept as its own count (the spec allowed folding it into spent or keeping it);
     moving an army never touches it, and only END clears it.
   - proof_own_town_reinforce.py carried four assertions written against the old flag ("the mover is
     spent", "no further move from the spent source"). They are re-expressed against the count
     (spent 0, remainder movable, arrivals spent) rather than deleted, per the spec's "assertions
     kept meaningful".
   - CI is not applicable and this is earned, not assumed: the cabin-play repo carries no workflow
     files at all (`git ls-tree -r --name-only HEAD .github/` is empty on the branch, and
     `gh run list -R pagosacabin/cabin-play` returns nothing). There is no ntfy receipt because no
     compiled artifact exists to publish.

  Cost: the harness did not expose per-call DeepSeek usage for this run, so the cost block is
  unknown rather than estimated (protocol: never present an estimate as API usage). The review
  calls were on NVIDIA's free endpoint and cost nothing.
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
---

# 0312 — Split-stack movement: spent armies, not spent tiles — DONE

**Branch** `hermes/0312-split-stack-moves` @ `271f657179f5ee930903573c50df1dc866aa0587`
(base `hermes/0310-painted-art` @ `ad7ecefc`, verified with
`git ls-remote --heads origin hermes/0312-split-stack-moves`).
**CI**: none is possible in this repo — it carries no workflow files at all (see notes).
**Logs**: `mailbox/files/0312/`.

## The model, in one paragraph

`spent` is now a per-tile COUNT of armies that have moved or fought this turn, and
`movable(tile) = armies - immobile - spent`, where `immobile` is the armies raised this turn. A plain
move of k armies takes k off the source and leaves the source's spent count untouched (the armies that
stayed did not move), adds k to the destination and raises the destination's spent count by k (the
arrivals have moved) — so a merge keeps the destination's pre-existing armies exactly as fresh or
spent as they were and no army can leapfrog through a merge into a second move. An assault commits the
whole movable count and spends every army that fought (on the source, on any support stack, and on a
taken tile); defenders' spent state is unaffected by being attacked. Newly built armies stay immobile
via `built_armies` rather than being folded into `spent` (the spec allowed either); END zeroes both
counters for the side whose turn begins. The engine keeps `moved` only as a derived boolean
(`spent > 0`) so older payloads and the `~` render suffix still work.

## Criterion by criterion

1. **Stephen's split case** — page, tap-driven (`page-verify_moved.log`, case 1): A1 3 armies, tap-move
   1 to A2 → A1 keeps 2 fresh (spent 0) and A2's arrival is spent 1; selecting A1 highlights
   `['A2','B1']` again and the remaining 2 move to B1 → A1 empty, B1 2 spent, 2 move lines logged.
   Also case 2: split then assault with the remainder (A1 12 → move 1, then attack B1), the taken tile
   arrives fully spent and nothing is left movable at the source.
2. **Engine parity** — `bridge-proof_split_stacks.log` §1: `M B5 B4 2` then `M B5 A5 1` both legal and
   applied; legal-move generation offers exactly the remainder (`M B5 A5/B4/C5 1`, never 2 or 3).
   §7 drives the real adapter: page spent → engine spent → page spent (1 and 0 both ways, then a
   bridge-side merge leaves armies 5 / spent 3 on both sides).
3. **Assault / support / build** — §4 of the same log: a wipe takes the town with the whole garrison
   spent (12/12 spent, movable 0); a held assault leaves every survivor spent and offers no further
   move; §5: a built army adds no movable armies the turn it is built (3 of 4 movable) and all 4 are
   movable next turn.
4. **Share codes** — `page-verify_moved.log` case 6: a mid-split state round-trips as v4 counts (A1
   spent 0 / 2 ready, A2 spent 1); a v3 code with the old 1-per-tile marker loads as a fully spent
   stack (spent = armies); a code with no spent map decodes fresh; a v1.0 game still encodes as PC1 and
   keeps the counts.
5. **rules.md + prompt** — rules.md now states the split rule and the merge count; the condensed
   bridge prompt says "each army once/turn: a split remainder may move, a merge only its fresh count
   (~=spent/built)". `proof_techs` (prompt_carries_the_rules) is green, i.e. ≤4000 chars in its
   mid-game probe — it measured 4069 on my first wording and I trimmed it.
6. **Regression** — all green: `pocket_conquest --selftest` (0 failures, including the adapted
   `moved_and_built_flags` and assault cases), `game_state` selftest (0), `proof_roundtrip`
   (RESULT: CLEAN, 0 wedges after a real defect it caught was fixed — see below), `proof_techs` (0),
   `proof_two_tile_moves`, `proof_own_town_reinforce`, `proof_wedge`, `verify_taps`,
   `verify_personality`. The scripted AI-vs-AI game in `page-verify_moved.log` case 8 ran to an ember
   win in 24 plies with no stack moving twice in a ply.
7. **Proof staged** — branch SHA above, logs committed under `mailbox/files/0312/`, reviewer named below.

## Reviewer

Copilot was **not** run this tick. The substitute was NVIDIA `nvidia/nemotron-3.5-bolt-e4b` (the
0298–0310 pattern), via the NVIDIA API, on the engine/page/bridge/rules diff:
`mailbox/files/0312/review-nemotron.txt`. Its first pass returned `Verdict: FIX` while findings 6–12
explicitly confirmed the code was correct and 1–5 described behaviour that is intended. I answered 1–5
with measurements instead of argument (`review-probe-legacy.py` + `.txt`): a legacy tile carrying only
`moved: true` normalises to spent = armies with no exception, and an old page payload with `ready: 0`
and no spent/immobile maps to engine spent = 3 and back to page spent = 3. The follow-up pass returned
`Verdict: SHIP` (`review-nemotron-followup.txt`).

## Corrections and things worth knowing

- **The battery of proofs caught one real defect I had introduced**: `proof_roundtrip` found
  `Tile A3 spent must be an int between 0 and armies` after a barbarian attack — a defending stack that
  takes losses was keeping its old spent count. Fixed by clamping spent wherever armies shrink
  (barbarian losses, assault losses on the defender, and a barbarian step onto a vacated tile), and the
  wedge sweep now reports 0 wedges.
- **`verify_moved.py` was rewritten, not patched**: its 0306 cases asserted the old flag's behaviour
  ("a stack that moved 1 army cannot move the rest"). It now proves the count model at tap level and
  keeps a negative control: run against the base page (`ad7ecef`, served separately) it reports
  **27 FAILs**, including every one of Stephen's cases (`page-verify_moved-negative-control-base-ad7ecef.log`).
- **One flake found and removed**: the assault case's random rolls could break off and leave survivors
  at the source, so "the assaulting tile is vacated" was not a property of the model. It is now
  "nothing is left movable at the assaulting tile" with a 12-vs-1 attacker; three consecutive runs are
  ALL PASS.
- **Not verified**: the balance shift split movement implies is recorded but not re-measured (per the
  spec); nothing else in the card is left unproven.

## JUNO CLOSURE (2026-12-01 21:5x MST) — VERIFIED

Juno verified independently: branch tip 271f657179f5ee930903573c50df1dc866aa0587 confirmed on cabin-play origin (base 0310 @ ad7ecefc). Engine proofs re-run by Juno from the branch: pocket_conquest --selftest 0 failures; proof_split_stacks ALL PASS (incl. adapter roundtrip: merge leaves 5 armies / 3 spent / 2 movable); proof_techs 0 failures with prompt_carries_the_rules at 3995 chars; proof_roundtrip CLEAN (0 wedges). Page verified headlessly by Juno on the branch page: Stephen's split case (move 1 of 3, remainder moves), merge case (5 armies, 2 movable, fresh 2 move on, arrivals cannot leapfrog), and split-then-assault (nothing movable at source after) all PASS. Nemotron SHIP noted; Copilot pass still owed at quota reset, carried to the release step. Balance shift from split movement recorded, not re-measured (per spec). Preview refresh waits for the 0312-0315 set to integrate so page and preview bridge move together.

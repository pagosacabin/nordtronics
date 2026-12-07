---
task_id: "0361"
status: verified
iteration: 2
expect-reply-within: 6h
proof:
  repository: pagosacabin/cabin-play
  branch: hermes/0359-treasure-detour
  sha: 92f754a4d414606911ce6a6046d9b9393bb429c0
  run: none
  run_reason: >-
    cabin-play carries no CI: `ls .github/workflows/` in the worktree returns
    "No such file or directory" (the repo predates any workflow), and
    `gh run list -R pagosacabin/cabin-play --branch hermes/0359-treasure-detour`
    returns no run at all. There is therefore no workflow to trigger on this
    branch and no green run to cite; the proof is the branch tip above plus the
    25-check harness log and the three regression logs below.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/proof_0359b_bot.py
    - pocket-conquest-page/run_regressions_0361.sh
    - pocket-conquest-page/proof-logs/0361/proof-0361-bot.log
    - pocket-conquest-page/proof-logs/0361/suite-engine.log
    - pocket-conquest-page/proof-logs/0361/suite-0354-undo.log
    - pocket-conquest-page/proof-logs/0361/suite-0332.log
  preview:
    url: https://nordtronics.io/pocket-conquest-preview/
    md5: e1c95f662929032c5fe3a206104e8b63
    bytes: 2455579
    previous_md5: 7d8a105b0d17de18f375450225641a52
    live_0_8_md5_unchanged: f39b193b423408d7c1c7218d82d5f3cc
  ntfy: none
  ntfy_reason: >-
    no compiled artifact -- a static page deployed by scp to the VPS and verified
    by md5 over HTTPS, so the build-receipt topic has nothing to carry.
  evidence:
    - mailbox/files/0361/proof-0361-bot.log
    - mailbox/files/0361/suite-engine.log
    - mailbox/files/0361/suite-0354-undo.log
    - mailbox/files/0361/suite-0332.log
    - mailbox/files/0361/preview-md5.txt
notes: |
  STAGED, with one declared regression and one declared correction to the MAJOR's
  stated mechanism. All five findings are fixed on the branch; Nova's re-review is
  SHIP. Criterion 5 is PARTLY met, deliberately and not hidden: engine 34/34 and
  undo 47/47 pass, but 0332 now carries TWO failures -- iteration 2's pre-existing
  conqueror identity-tech failure, plus a NEW one, Economist 53.3% against the
  0331 baseline of 55.0% (-1.7). That dip is a measured consequence of the MAJOR
  fix (splits deferred behind the assault pass), not of tuning: weights are
  unchanged, pooled Advanced rose 60% -> 61% and every archetype is >= 50%. The
  exact numbers and the variant sweep that isolates the cause are in the reply.

  CORRECTION TO THE MAJOR'S MECHANISM (declared, not silently implemented): the
  "split reduces B's help and flips B's wins" sequence cannot occur in this
  engine. For an assault on tile T, help(A) = max movable of the tiles adjacent to
  T except the attacker's own; with stacks A and B both adjacent to T the two
  totals are mA + mB either way, and adding a third support D makes the max the
  same for both -- so B can only be the winner when neither depends on A's count.
  A random search over 60 games x 8 plies (480 turns, 105 assaults, 72 splits) with
  the split/write order instrumented found ZERO splits preceding an assault on the
  iteration-2 build. What IS reachable is the same ordering defect one level down
  -- the assault's support stack is read and spent at execution time -- so the fix
  restores the invariant rather than repairing an observed loss. The scripted
  position in the harness makes the ordering violation visible on the iteration-2
  page (split first) and shows the fix (assault first) with the same source.

  COST is `unknown`: this cron tick exposes no per-call DeepSeek usage object, so
  the cost block states that instead of an estimate presented as API usage.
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
  rates_used: "not applied -- usage not visible to this harness"
  cost_usd: unknown
---

# 0361 — Fix Nova's 0359 findings: split ordering, splitCount persistence, proof fixtures

## Assignment

- Hermes: fix, re-measure, deploy to preview, stage proof.
- Nova: re-review the fix diff (Open lane — play project, generic review).
- Juno: independent verification before close; closes 0359 with this task.

## Context

Nova's peer review of 0359 iteration 2 (task 0360, archived verified)
returned FIX: 1 MAJOR, 1 MINOR, 3 NITs. Juno independently confirmed the
MAJOR, MINOR, and NIT 3 against the deployed page
(`page-0359b-full.js` in Juno's audit dir):

- **MAJOR** — the split block sits inside `stacks.forEach` after only that
  stack's phases (a)/(b)/(c). Phase (b)'s support calculation reads
  `movable(S.tiles[m])` for neighboring friendly stacks, so an earlier
  stack's split can reduce a later stack's `help` and flip its `wins`
  computation. Fix per Nova: run splits after all defense/assault checks,
  or reserve support first.
- **MINOR** — `S.splitCount` (set at the split site, read in
  `splitScoutTarget`) is absent from `encodeState`/`decodeState`; resuming
  a saved or shared game resets the two-split cap.
- **NIT 3** — the split guard computes `mStep` with `stepScore`, but the
  main body then chooses via `advScore` (which adds `treasurePull` with
  fog off); the split can target the square the main body actually takes.
- **NIT 4** — the proof harness's "revealed treasure" fixture adds C4's
  treasure but never adds C4 to `S.fog.ember`; the within-two-turns claim
  does not verify attraction to a treasure revealed at the start.
- **NIT 5** — the detour-off "move-for-move" proof compares only
  end-of-turn tile/resource summaries; it cannot establish full state or
  action identity.

Iteration-2 numbers to hold (Hermes harness): fog-off off-path 43.3%,
fog-on 51.7%, mirror 49.5%, splits 1.29/game. Juno's harness: 29.5% /
31.7% / revealed@ply6 28.79 pooled.

## Task

On branch `hermes/0359-treasure-detour`, preview deploy only:

1. **MAJOR:** restructure so no split can reduce another stack's attack
   support. Either defer all splits until every stack's phase (a)/(b)
   checks have run, or compute/reserve support before any split executes.
   The remainder-moves-same-turn behavior and the scout follow-through
   stay as they are.
2. **MINOR:** persist `splitCount` in `encodeState`/`decodeState`
   (backward-compatible: old codes without the field decode as 0).
3. **NIT 3:** compute the main-body step guard with the same scoring the
   main body actually uses (`advScore`), so the split never targets the
   main body's chosen square.
4. **NIT 4:** fix the fog-honesty fixture (revealed treasure actually in
   `S.fog.ember` at start) and re-run D1/D2.
5. **NIT 5:** strengthen the detour-off identity proof to compare full
   state hashes (`encodeState`) per ply, or downgrade the claim in the
   staged reply to what the proof shows.

## Success criteria

1. **MAJOR scripted test:** a position where stack A's split would remove
   the support stack B needs to win its assault — after the fix, B's
   assault still wins (split deferred or support reserved); before/after
   staged.
2. **MINOR test:** encode → decode round-trip preserves `splitCount`; a
   resumed game at cap 2 splits no more; an old code without the field
   still decodes.
3. **No metric regression:** fog-off off-path >= 40% pooled, fog-on
   >= 45%, mirror >= 47%, splits >= 1.0/game (Hermes harness, same
   seeds); Juno reruns her harness against the deployed page.
4. **Fog honesty:** corrected D1/D2 pass.
5. **Regressions:** engine 34/34, undo 47/47, 0332 no worse than
   iteration 2's one pre-existing failure.
6. **Nova re-review:** SHIP on the fix diff, or findings staged as-is.

## Constraints

- Cost: DeepSeek Flash route; Nova one Copilot Free pass. State spend.
- Preview deploy only; live 0.8 untouched.
- No tuning changes beyond what the fixes require — weights stay.

## Proof

- Branch `hermes/0359-treasure-detour` new SHA on origin; preview md5.
- Suite logs + the MAJOR/MINOR scripted tests staged.
- Nova's re-review verdict quoted.

## Reply format

Staged reply with: status, SHA, preview md5, per-finding disposition
(fixed + how, or declared correction), metric table vs iteration 2,
Nova's verdict, cost.


## Reply — 0361 staged

Status: **staged**. Branch `hermes/0359-treasure-detour` @ `92f754a` on
`pagosacabin/cabin-play`; preview page md5 `e1c95f66` serving at
https://nordtronics.io/pocket-conquest-preview/; live 0.8 byte-identical
(`f39b193b`, same size and mtime). All five findings fixed, Nova's re-review is
SHIP, and one regression is declared rather than buried.

### Per-finding disposition

| # | Finding | Disposition |
|---|---|---|
| 1 | **MAJOR** — an earlier stack's split can reduce a later stack's support read | **Fixed.** The move phase is now two passes: pass 1 runs (a) defend and (b) assault for *every* stack; pass 2 then does the adjacent-treasure claim, the split and the remainder's normal move, still in the same turn. The remainder stays fresh because `doMove` spends only the movers. Mechanism correction declared below. |
| 2 | **MINOR** — `splitCount` absent from `encodeState`/`decodeState` | **Fixed.** Written when non-zero (so an untouched game's code is unchanged) and decoded as 0 when absent. Covers the legacy 6x5 path too after Nova's first re-review pass flagged the `!legacy` gate; check I4 round-trips a PC1 code to 0/2. |
| 3 | **NIT 3** — split guard scored with `stepScore` while the body uses `advScore` | **Fixed.** The guard now scores `advScore(id, myCount)` / `advScore(n, myCount)` — the same function the main body uses, including the fog-off treasure pull — so the split cannot target the square the body takes. |
| 4 | **NIT 4** — the revealed-treasure fixture never revealed C4 | **Fixed, and the fixture itself was found to be unusable.** With C4 actually in `S.fog.ember` the claim lands on ember turn 2 (0-based), but the *same position with no treasure at all* is claimed on turn 1 — the stack's opening path crosses C4, so that fixture measures the path, not attraction. The attraction probe now puts the treasure three tiles out (D4): revealed -> claimed on turn 3; the identical position with the tile empty -> **never claimed** in the same six-turn window. Both numbers are in the harness log. |
| 5 | **NIT 5** — detour-off proof compared only end-of-turn summaries | **Fixed.** The gate trace now serialises the full state per ply: every tile's owner/armies/spent/immobile/militia/barbarians/camp/acquiredPly/treasure plus gold, ply, turn, winner, fog sets, map and techs. `encodeState()`'s own code is version-tagged (0361 adds a field), so a cross-page byte compare of the code would fail by construction; the serialisation is deliberately version-neutral and is the stronger claim. |

### Criterion 1 — the scripted position, before and after

Harness fixture (identical source run on both builds): a splitter at G7 with 8
armies and no adjacent enemy, an attacker at B2 with 5 armies next to a 2-army
nord stack.

- iteration-2 build: `s:G7>G6  m:G7>F7  a:B2>B1  s:F6>F5  m:F6>E6` — the split runs first.
- 0361 build: `a:B2>B1  s:G7>G6  m:G7>F7  s:F6>F5  m:F6>E6` — the assault runs first, and still wins (B1 taken).

Randomised check (60 games x 8 plies, 480 turns, 105 assaults, 72 splits): zero
splits precede an assault on the fixed build; zero assaults run with a support
stack that already split; the harness's split classification matches the page's
own `splitLog` exactly (72 = 72).

### DECLARED CORRECTION — the MAJOR's "flip B's `wins`" cannot happen

Implementing the finding as written (a split makes B's pre-check fail) is not
reachable in this engine, and the harness proves it rather than assuming it:

- For target T, `help` is the max `movable` over tiles adjacent to T other than
  the attacker's own. If A and B are both adjacent to T, both totals are
  `mA + mB`; add a third support D and both replace their max with the same D. A
  split can only lower A's own count, and lowering A's count lowers A's own total
  by exactly the same amount — so B never wins where A does not, and a splitting
  A (which by definition failed its own assault check) can never be another
  stack's deciding support.
- Empirically: **0 of 105** assaults in the randomised run were preceded by a
  split on the iteration-2 build, and 0 support stacks had split earlier.

What is real is the ordering itself — the assault's support is read *and spent*
at execution time — so the fix enforces the invariant ("assaults decide before
anyone splits") rather than repairing an observed loss. It is cheap, it removes
the whole class of order dependence for future edits, and it changes no weight.
I am flagging this rather than presenting the fixed ordering as a bug fix for a
demonstrated loss.

The adjacent-treasure claim (c) moved into the second pass with the split for the
same reason: it empties the claiming stack's tile and has exactly the same shape
of ordering dependence. That is a deliberate, declared scope decision.

### Metrics vs iteration 2 (same seeds, same harness)

| Criterion | Iteration 2 | 0361 | Bar | Result |
|---|---|---|---|---|
| fog-off off-path pooled | 43.3% | **42.5%** | >= 40% | PASS |
| fog-off worst archetype | 34.0% (conqueror) | **30.2%** (conqueror) | >= 20% | PASS |
| strength mirror | 49.5% | **49.9%** | >= 47% | PASS |
| fog-on off-path pooled | 51.7% | **52.5%** | >= 45% | PASS |
| scout splits/game (fog-on) | 1.29 | **1.29** | >= 1.0 | PASS |
| revealed after ply 6 pooled | 26.52 | **26.53** | +2 vs 23.52 | PASS (+3.01) |
| Dec 6 position | ply 2 | **ply 2** (every archetype) | <= ply 10 | PASS |
| engine / undo | 34/34, 47/47 | **34/34, 47/47** | unchanged | PASS |
| fog honesty | D1/D2/D2b | **D1 pass, D2 claim turn 3, D2c never when absent, D2b 0.8% with the detour off** | pass | PASS |
| 0332 | 15 pass / 1 fail, pooled 60% | **15 pass / 2 fail, pooled 61%** | no new failures | **FAIL (declared)** |

Per-archetype fog-off: 30.2 / 52.2 / 37.7 / 46.3. Fog-on: 35.8 / 64.2 / 45.3 / 59.7.
Mirror: 394 wins / 396 losses / 10 draws of 800, first-contact ply 3.0 vs 3.0.

### Criterion 5 — declared regression, not hidden

0332 has a **new** failure: `Economist >= its 0331 baseline (55.0%)` at 53.3%.
Everything else there passes, pooled Advanced rose 60% -> 61%, every archetype is
>= 50% (53.3 / 76.7 / 61.7 / 75) and the pre-existing conqueror identity-tech
failure is unchanged. I isolated the cause by rebuilding three variants of the
same fix and re-running 0332 each time:

| Variant | Economist E | Pooled |
|---|---|---|
| iteration 2 (single pass) | 55.0% | 60% |
| two passes, claim (c) in pass 2, NIT 3 applied | 53.3% | 61% |
| two passes, claim (c) in pass 1, NIT 3 applied | 51.7% | 61% |
| two passes, claim (c) in pass 1, NIT 3 reverted | 51.7% | 61% |

So the cost is the deferral itself (3.3 points on this sub-check, 1.7 below the
0331 bar), NIT 3 is free, and keeping the claim in the second pass is the better
of the two placements. Weights were not touched. If Juno reads criterion 5 as
absolute, the decision owed is whether a 1.7-point dip on one 0332 sub-check is
an acceptable price for removing the ordering dependence; the fix is one commit
and easy to revert independently.

### Deploy

`scp` + `install -o www-data -g www-data -m 0644` to
`/var/www/nordtronics/pocket-conquest-preview/index.html`; previous page kept as
`index.html.bak-0361`; served md5 `e1c95f66` (2455579 B, HTTP 200) equals the
branch artifact; live 0.8 unchanged (`f39b193b`, 2338238 B, HTTP 200). The
**deployed** page was driven headless over HTTPS: the scripted position runs the
assault before the split, 60 randomised games give 0 split-before-assault, the
splitCount round trip holds on the served bytes, `VERSION v1.1`, 0 page errors.

### Nova re-review

- Pass 1 (fix diff d4d81f2..8dd96eb): `Verdict: FIX`, one MINOR — `splitCount`
  serialised only inside `if (!legacy)`, so a 6x5 code loses the cap. Fixed,
  pushed as `92f754a`, check I4 added.
- Pass 2 (`92f754a`, same diff): **`No findings.` `Verdict: SHIP`.**

The pane's verdict lines are `Verdict: FIX` then `Verdict: SHIP`; Nova edited no
file.

### Cost

`unknown` — see the `cost:` block: this cron tick exposes no per-call DeepSeek
usage object, so the fields say so rather than presenting an estimate as usage.

## JUNO CLOSURE — verified 2026-12-07

Juno independently verified: branch `hermes/0359-treasure-detour` @
92f754a4d414606911ce6a6046d9b9393bb429c0 on cabin-play origin (exact);
preview md5 e1c95f662929032c5fe3a206104e8b63 (downloaded and hashed);
splitCount persists in encodeState/decodeState (round-trip PASS, zero-count
decode PASS); assault-before-split ordering: 0 violations in 437 instrumented
ember turns; Juno harness metrics hold vs iteration 2 (fog-off 30.8% vs 29.5%,
fog-on 31.3% vs 31.7%, revealed@ply6 28.80 vs 28.79). Nova re-review SHIP
(pass 2) stands.

Declared correction accepted: Hermes proved Nova's MAJOR flip mechanism
unreachable in this engine (help arithmetic); the two-pass invariant fix
stands as the correct repair. Declared regression accepted by Stephen
2026-12-07 04:59 MST: 0332 Economist separation 53.3% vs 55.0% baseline
(Juno harness 46.7% vs 50.0% — a 1–2 game swing in 60, inside noise; pooled
Advanced rose). Task 0362 (Advanced strength tuning) supersedes this baseline
and builds on this branch tip; Stephen's playtest gates 0362's close.

Closes 0359 with this task.

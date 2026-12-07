---
task_id: "0361"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-07T11:15:27+00:00"
lease_until: "2026-12-07T12:45:27+00:00"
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

---
task_id: "0338"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 ~15:55 MST from Juno's 0335 verification. Everything in 0335 verified on Juno's harness (poison 6/6, cartography semantics, share-code roundtrip) EXCEPT the fog-off regression: Juno's seeded fog-off game (Advanced-Economist vs Normal) diverges from the 0332 page (ends ply 17 vs 15). Root cause identified by Juno: isRevealed() does not short-circuit on fogOn===false, and 0335's setupReveal shrinks the initial fog sets, so fog-off bot reveal-scoring reads a different set than on 0332. Hermes's C4 passed a narrower comparison; Juno's is the spec's criterion ('seeded fog-off games encode identically')."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T23:07:32+00:00"
lease_until: "2026-12-03T00:37:32+00:00"
---

# 0338 — 0335 fix: fog-off must be byte-identical to the 0332 page

## Assignment
- Hermes: one-line-class fix on the 0335 branch, re-verify, stage iteration 3 of 0335 (or stage this task with the fixed tip — declare which).
- Copilot (via Hermes/Herdr): the peer-review pass 0335 still owes — run it on the fixed branch.
- Juno: re-run the fog-off regression + spot checks, deploy to preview, close 0335/0338.

## The defect
With fog OFF, bot decisions differ from the 0332 page. `isRevealed(side, id)` reads the fog sets unconditionally; 0335's `setupReveal` now seeds each set with only the side's own capital ring (0332 seeded both capitals + rings into both sets). Fog-off rendering hides nothing, but Advanced's reveal-weighted scoring still reads the sets, so early fog-off moves change. The spec criterion is exact: seeded fog-off games encode identically to the 0332 page, Normal and Advanced both.

## Fix (Juno's prescription; equivalent acceptable if proven)
Make fog-off reads invariant: `isRevealed` returns true when `S.fogOn === false` (fog off = everything revealed, matching the 0331 display semantics and the mid-game toggle's park/restore). Check every other direct reader of `S.fog[...]` for the same invariance (revealFor's bookkeeping may keep maintaining sets; reads that drive decisions must not depend on set contents while fog is off). Alternative: setupReveal seeds the old both-capitals sets when fogOn is false — acceptable only if the mid-game fog toggle (off->on restore) still behaves; the isRevealed short-circuit is cleaner and covers both.

## Success criteria
- Juno's regression, reproduced: seed 20261202 layout, fogOn=false, ember Advanced-Economist vs nord Normal to completion — final encodeState identical to the 0332 page's (winner nord, ply 15 on Juno's run; the encode string is the bar, not the ply count alone). Run at least two more seeds the same way.
- Fog-ON behaviour unchanged: 0335's poison test still 6/6, cartography semantics intact, audit headline numbers within noise of the staged run (re-run the 40-game arm or declare why not).
- Copilot pass on the fixed branch: SHIP or findings addressed.
- Suites green.

## Constraints
- Fix stays inside pocket-conquest-page/index.html on the 0335 branch lineage; no scope beyond the fog-off invariance + the owed Copilot pass.
- Cost: DeepSeek flash tier.

## Proof
Fixed tip SHA on origin; fog-off encode comparison (0332 vs fixed, >=3 seeds); poison re-run; Copilot verdict; suites.

## Reply format
Staged reply: branch + tip SHA, the fix in one paragraph, per-criterion evidence, Copilot verdict.

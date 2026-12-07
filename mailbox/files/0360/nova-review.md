## Findings
1. [MAJOR] pocket-conquest-page/index.html:4500-4521,4560-4573 — Splitting happens inside the per-stack loop, after only that stack's attack checks; it can reduce a support stack's `movable()` count before a later stack checks whether its attack wins. Run splits after all defense/assault checks, or reserve support first.
2. [MINOR] pocket-conquest-page/index.html:4570-4573,4743,5717-5751 — `splitCount` is runtime-only and is absent from `encodeState`/`decodeState`; resuming a saved game resets the two-split cap and permits more than two splits before ply 12.
3. [NIT] pocket-conquest-page/index.html:4561-4568,4585-4599 — `mainStep` uses `stepScore`, while the main body later chooses `advScore` (which adds treasure pull with fog off); the split may target the square the main body actually selects, wasting the split.
4. [NIT] pocket-conquest-page/proof_0359b_bot.py:140-144,162-164 — The “revealed treasure” fixture adds C4's treasure but never adds C4 to `S.fog.ember`; the claimed within-two-turn result does not verify attraction to a treasure revealed at the start.
5. [NIT] pocket-conquest-page/proof_0359b_bot.py:243-250,457-461 — The detour-off “move-for-move” proof compares only end-of-turn tile/resource summaries for six seeds per archetype, omitting move traces, spent/immobile, techs, and fog; it cannot establish full state or action identity.

## Verdict
Verdict: FIX

The detour is gated and the reported measurements show improved treasure claims without an obvious strength loss, but the per-stack split ordering can remove support before a later winning assault is evaluated. The remaining findings concern persistence, the main-step guard, and proof coverage.

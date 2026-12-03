---
task_id: "0344"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 ~21:30 MST by Juno while verifying 0343. The declared proof_0340_page step-G flake is a real page bug that can strand a friend-mode turn: the page can emit a tile with spent > armies, the bridge refuses the move (\"tile E7 spent must be between 0 and 3\"), and pressing End turn again resends the same invalid payload. Seen twice (0340 A4, 0343 G), intermittent because it needs combat losses after spent is set. Fix before Stephen and Bethany's playtest goes far; the stored game is never corrupted (refusals leave it unchanged) and a fixed page resends the same position cleanly."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T04:30:56+00:00"
lease_until: "2026-12-03T06:00:56+00:00"
---

# 0344 — Fix spent > armies payload refusal (friend turn can strand)

## Assignment
- Hermes: reproduce deterministically, fix page-side, prove, stage. Page-only change expected.
- Copilot: open-lane review (page/game logic; bridge validation is correct and stays).
- Juno: verify (repro case against the branch bridge + deployed preview after page push), push the fixed page to preview, report.

## Context
Bridge validation (game_state.py:300-303) requires 0 <= spent <= armies and immobile + spent <= armies per tile — correct invariants; `spent` counts armies that acted this turn and cannot exceed survivors. The page can violate them: spendAll() sets spent = armies when a stack fights, but assault/defense/barbarian-phase losses then reduce armies without reducing spent (see finishAssault paths and the barbarian phase inside endPly; endPly resets spent only for the incoming side, line ~931). statePayload copies spent verbatim (lines ~2589/2603), so the payload carries spent > armies and the bridge refuses with 400. In friend mode the page unlocks and says "press End turn again" — but the resend carries the same invalid tile, so the turn strands until the position changes. The PC3 code path tolerates it (decodeState does no spent validation; movable() clamps at 0), which is why codes never showed it.

## Task
1. Reproduce deterministically: a scripted position where a stack fights, loses armies, and the end-of-turn payload has spent > armies (or immobile + spent > armies). Show the pre-fix payload refused by the bridge (400 with the spent message) — a headless driver case is fine.
2. Fix at the source so page state itself always satisfies the invariants: after any army loss (assault rounds, defender losses, barbarian attacks), clamp spent to armies and immobile to armies - spent on the affected tiles. Belt-and-braces: also clamp in statePayload so no future path can emit an invalid tile. Declare which sites you changed.
3. Keep semantics: survivors who fought stay spent; movable() behavior unchanged for valid states. encodeState/decodeState (PC3 codes) byte-identical or declare the diff and why.

## Success criteria
- Deterministic repro: pre-fix payload refused (400 spent message); post-fix same position accepted (200) with spent clamped to survivors.
- proof_0340_page: 3 consecutive full runs ALL PASS (step G included) on the fixed page.
- Regression: proof_friends 30/30, proof_techs 0 failures, proof_0335 28/28 on the fixed tree.
- No bridge change (server.py/game_state.py untouched) — the validation is right.

## Constraints
- Branch from hermes/0343-preview-integration (c118fdf) so the fix rides the integration tree. Preview page push is Juno's after verification; live untouched.
- Cost: DeepSeek flash tier.

## Proof
Branch + tip SHA; repro log (pre-fix refusal + post-fix acceptance); the 3 proof_0340_page run logs; regression logs; diff summary of changed sites.

## Reply format
Staged reply: branch + tip; root-cause site(s) named; repro result; run results; page md5 for Juno's push.

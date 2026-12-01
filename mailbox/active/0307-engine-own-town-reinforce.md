---
task_id: "0307"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-01 on Stephen's word (\"File both fix tasks now\") for finding F1 from 0305. Base: hermes/0305-logistics-two-tile-tap @ 28f6d792e18a5763e35822797ee3225dafc98976. Stack the fix branch on that tip. Do NOT merge to hermes/v11-integration or main, no deploy — the next integration is Stephen's call."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T20:25:18+00:00"
lease_until: "2026-12-01T21:55:18+00:00"
---

# 0307 — Engine: your OWN militia town is a fight target (0305 finding F1)

## Assignment
- Hermes: fix the engine predicate, run the engine proofs, stage proof.
- Newton: code support if Hermes routes it via Herdr.
- Copilot: peer review. If quota blocks again (as on 0305), NVIDIA nemotron substitute as on 0298/0301/0303/0305 — say which ran.
- Juno: independent verification of the branch SHA and test log before close.

## Context
Finding F1 from 0305 (`mailbox/files/0305/findings.md`), pre-existing: the Python engine's `pocket_conquest._is_attack_target()` returns True for any town with `militia > 0` regardless of owner. Consequences in Juno mode (bridge games):
- Range 1: a move onto your OWN militia town is "legal" and `apply_move` resolves an assault against your own militia — the stack never reinforces and the attacker takes losses in place. Evidence (evidence-engine.log): `is_legal=True, after apply A2 armies=0, A1 armies stays at the source`.
- Range 2 (Logistics): the same tile is excluded from `move_destinations`, so an own town is not offered as a two-tile reinforcement at all.

The page already behaves correctly: `moveDestinations()` allows an own town (`defenseOf(dt) > 0 && dt.owner !== side` is false for your own tile) and `doMove` reinforces it — proven by 0305's `verify_taps.py` case 9 (A1 2 armies → A3 own town militia 2 leaves `A3 = {owner: nord, armies: 2, militia: 2}`, no attack panel). rules.md: a town "fights with its militia, not with the owner's stack," and a captured town "regrows under town growth" — owned towns carry militia, so this predicate bites any stack sent to reinforce one.

Vault pages: none needed — the facts are in findings.md F1 and `pocket-conquest-bridge/rules.md`.

## Task
1. Fix `_is_attack_target()` (and any sibling predicate that shares the mistake) so militia defend only against a side other than the town's owner, and an own militia town accepts a reinforcing move at range 1 and range 2.
2. Preserve every real fight: an enemy-owned militia town still assaults; a barbarian stack still fights wherever it stands, including a barbarian-occupied town (0300 semantics: occupied towns pay no income until the barbarians are destroyed — moving onto one must fight them, not reinforce past them); enemy stacks still fight; a two-tile move still cannot end on or pass through a fight tile, and still takes no pincer.
3. Branch: `hermes/0307-engine-own-town-reinforce`, stacked on `hermes/0305-logistics-two-tile-tap` @ 28f6d792e18a5763e35822797ee3225dafc98976. Engine/bridge files (`pocket-conquest-bridge/`) plus test files.

## Success criteria
1. Range 1: a move onto your own militia town reinforces — armies add to the town, militia unchanged, no assault, no losses, mover spent.
2. Range 2 (Logistics): an own militia town is offered in `move_destinations`/`legal_moves()` and a two-tile reinforcement applies; a two-tile move still cannot end on or pass through an enemy fight tile.
3. Enemy militia town: still an attack target at range 1 (assault resolves per the combat rules); still excluded as a two-tile destination.
4. Barbarian-occupied town: still a fight — a move onto it assaults the barbarians; the town returns to its owner with 0 militia on victory (0300 behavior unchanged).
5. Page/engine agreement: the engine now matches the page's case-9 behavior (own-town reinforcement) — add the agreement case to the engine proof.
6. Regression: engine selftest passes; 0305's `proof_two_tile_moves.py` still passes (updated only where a check legitimately depended on the old predicate); the F1 evidence case fails on the base revision and passes on the fix (negative control committed).
7. Proof staged: branch SHA on origin + committed test log (PASS/FAIL counts) + peer-review verdict.

## Constraints
- One deliverable: own towns reinforce in the engine; every real fight still fights.
- No rules changes beyond aligning the predicate with rules.md and the page. `rules.md` is canonical.
- Do not merge to `hermes/v11-integration` or main; do not deploy. The live bridge keeps running v1.0 until Stephen calls the integration.
- Cost: DeepSeek-flash tier for build/test work; no premium-model spend.

## Proof
- Branch `hermes/0307-engine-own-town-reinforce` SHA on origin (Juno verifies against origin herself).
- Committed test log under `mailbox/files/0307/` (engine proof results + base negative control).
- Peer-review verdict in the staged reply (reviewer named).

## Reply format
Staged reply with: branch name + tip SHA; what changed in the predicate (before/after); test results per success criterion (counts, not adjectives); reviewer + verdict; anything left unverified, named plainly.

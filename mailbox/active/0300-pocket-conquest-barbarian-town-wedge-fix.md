---
task_id: "0300"
status: in_progress
iteration: 3
proof: []
notes: "Amended 2026-11-30 23:15: added defect (c) — _barbarians_attack leaves armies on an ownerless neutral town. Same class of wedge, same round-trip test covers it."
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T11:04:25+00:00"
lease_until: "2026-12-01T12:34:25+00:00"
---

# 0300 — Pocket Conquest: fix the barbarian-occupied-town wedge

## Assignment

- Hermes routes the software step to Newton via Herdr; Copilot peer-review step on the finished work (reviewer, never the proof — open lane: game engine, generic review). Juno verifies.

## Context

- A bot-vs-bot simulation (120 games, rush bot both sides) found the engine wedges in ~10–14% of games: it produces a state it then refuses to accept. Traced case: neutral town Southmere (militia 3) with a 2-army barbarian stack sitting on it; a 7-army stack attacked it and the engine allowed the move; the result gave the stack ownership of the tile while the barbarians were still there; the next call failed with "Tile C5 carries barbarians and cannot have an owner."
- Juno confirmed both halves of the mechanism in the engine on `hermes/v11-integration` (`pocket-conquest-bridge/pocket_conquest.py`):
  - (a) The assault picks one defender: `is_barbs = not is_militia and dst.get("barbarians", 0) > 0`. A town with militia > 0 AND barbarians > 0 is treated as a militia-only fight; on capture the code zeroes the militia, skips the barbarian clear (`if is_barbs` is False), sets `dst["owner"] = side` — leaving an owned tile carrying barbarians, which `normalise_position` rejects.
  - (b) `_grow_towns` grows militia on EVERY town, including barbarian-occupied ones. rules.md says an occupied town "returns with 0 militia and regrows" — regrowth happens only after a player stack defeats the barbarians. That is how the town reached militia 3 while occupied in the first place.
  - (c) A second defect in the same class, found by the same outside simulation: in `_barbarians_attack`, when surviving barbarians attack a neutral town and do NOT wipe its militia, the code writes the surviving militia count into the tile's `armies` field (`if def_tile["owner"] == "neutral" or def_tile["owner"] is None: def_tile["armies"] = defenders`). `normalise_position` rejects that state twice over: armies > 0 with no owner, and a neutral militia town carrying armies. Juno confirmed the lines in the engine; the militia already lives in `town["militia"]`, so the `armies` write is redundant and wrong. The simulation harness had to normalize it away to keep testing. The existing engine and agent self-tests both pass — they never exercise this path.
- Base: `hermes/v11-integration` @ 9a59ed9.

## Task

1. Fix the assault: attacking a barbarian-occupied town must resolve the barbarian stack as well as the militia — fight the barbarians after the militia, per rules.md ("no income until a player stack defeats them"). Ownership transfers only once the barbarians are cleared. If the attacker cannot clear them, it does not take the tile.
2. Fix town growth: barbarian-occupied towns do not grow militia. A town regrows only once it is back in player hands.
3. Fix `_barbarians_attack`: a barbarian attack on a neutral town must never leave armies on the tile — the surviving militia stays in `town["militia"]` only, and the `armies` field stays 0 while the tile is ownerless.
4. Update rules.md if any resolution needs wording the rules do not already carry. The rules stay canonical; the engine must match them.
5. Add the round-trip regression test: every `apply_move` output must pass `normalise_position` again — and the same invariant must hold after every `barbarian_turn` step. Run long random games (bot-vs-bot or random-move games, at least the scale that used to wedge ~10–14% of games) and assert the invariant holds on every produced state. Report the wedge rate before and after the fix.

## Success criteria

- One branch pushed to origin; its SHA is reported.
- The traced scenario no longer wedges: an assault on a militia-plus-barbarian town resolves both and never leaves an owned tile carrying barbarians.
- Occupied towns do not grow militia.
- A barbarian attack on a neutral town never leaves armies on the tile — surviving militia stays in `town["militia"]` only.
- The round-trip test passes over long random games (0 wedges), covering both `apply_move` outputs and `barbarian_turn` steps; engine selftests, proof_techs, and the page harness pass on the branch tip (same pre-existing failures as the integration tip, each declared).
- No rule or balance change beyond the two fixes above; no change to main or the live v1.0 page/bridge.
- Copilot review step done or declared (substitute reviewer named if Copilot is unavailable).

## Constraints

- Cost: DeepSeek flash, thinking disabled. No new paid services.
- Secrets never go in task files or staged replies.
- Do not merge anything into main. Do not deploy anything.

## Proof

- The staged reply plus evidence in `mailbox/files/0300/` (the regression test log with wedge rate before/after, harness/proof/selftest logs, review disposition).

## Reply format

- Staged reply: the branch + SHA, what changed in the assault and growth code, the round-trip test result (games run, wedges before/after), the review disposition.

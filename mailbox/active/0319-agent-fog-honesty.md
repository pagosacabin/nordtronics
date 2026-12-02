---
task_id: "0319"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 01:2x MST from Juno's vetting of Claude's repo review (Stephen forwarded). Two fog-honesty leaks confirmed in code: (1) the custom-agent POST sends statePayload with full tile contents (treasure/camp/barbarians on face-down tiles); (2) the built-in bot's movement funnel avoids unrevealed defenders (isAttackTarget without an isRevealed gate). The Juno bridge path is safe (bridge masks server-side) and must stay unchanged. Base: hermes/0315-splash-home @ 2b1617d1. 0320 (difficulty) builds on this branch."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T10:31:01+00:00"
lease_until: "2026-12-02T12:01:01+00:00"
---

# 0319 — Fog honesty: mask the custom-agent payload, gate the bot's movement on revealed info

## Assignment
- Hermes: mask the agent-mode payload to Ember's fog view, gate bot movement avoidance on revealed tiles, fix the docs wording, prove all three.
- Juno: independent verification (payload inspection + bot scenarios + bridge roundtrip unchanged), then close.

## Context
Principle: every AI opponent plays with the information its side has revealed — the same information a human on that side would have.

Leak 1 (custom agent): `runAgentTurn()` POSTs `statePayload("ember")` to the user's endpoint. The payload's board carries `treasure`, `camp`, and `barbarians` for every tile, revealed or not, plus enemy army counts on unrevealed tiles. A custom agent can therefore plan on face-down contents. The Juno bridge path is different and stays as-is: the bridge is the referee, needs true state to adjudicate, and masks server-side before the model sees anything (proof_bridge_fog). Only the direct-to-endpoint agent payload leaks.

Leak 2 (built-in bot): attack selection is correctly gated (`isAttackTarget(...) && isRevealed(side, n)`), but the movement funnel returns early on `isAttackTarget(nt, side)` with no revealed check — so the bot never steps onto a tile secretly holding barbarians, militia, or an enemy stack. A human blundering into a hidden camp gets assaulted; the bot has x-ray avoidance.

## Task
1. Branch `hermes/0319-agent-fog-honesty` off `hermes/0315-splash-home` @ 2b1617d1.
2. Agent payload masking: the custom-agent POST sends Ember's view — for tiles Ember has not revealed, no treasure/camp/barbarian contents and no enemy stack/army information (terrain stays: capitals, hills and plains are face-up per the rules; own-side information stays complete). Revealed tiles carry full contents as today. The bridge payloads (create/move) are byte-unchanged.
3. Bot movement gate: the funnel's defender-avoidance applies only to revealed tiles. An unrevealed neighbor is treated as unknown — the bot may step in, and doMove resolves any assault honestly, exactly as for a human. Attack selection and support logic unchanged.
4. Docs wording: the agent pane text that says the page POSTs "the full game state" now says it POSTs Ember's view of the game state with fog applied. Check the Docs screen for the same claim and align it.
5. Proofs (committed under `mailbox/files/0319/`):
   - Payload inspection: fresh game agent payload contains no treasure/camp/barbarian/enemy-army data on unrevealed tiles; revealed tiles intact; bridge create payload unchanged in shape (diff against pre-change capture).
   - Bot scenarios: bot steps onto an unrevealed camp tile and the assault resolves; bot still avoids revealed defenders; bot still attacks revealed targets as before.
   - Page suites green; one Juno-mode roundtrip against the preview bridge still clean.

## Success criteria
1. Custom-agent payload carries only Ember's revealed information.
2. Bot movement uses only revealed information; honest blunders into hidden defenders are possible.
3. Docs wording matches behavior on both surfaces.
4. Bridge path unchanged; suites green; proofs committed.

## Constraints
- No difficulty or bot-strength changes here (0320 owns those); Normal bot behavior changes only where fog honesty requires it.
- No engine/bridge changes.
- Cost: DeepSeek-flash tier.

## Proof
- Branch tip SHA on origin (Juno verifies against origin herself).
- Committed logs + payload captures under `mailbox/files/0319/`.

## Reply format
Staged reply with: branch SHA + base; what the masked payload contains per tile class; bot scenario results; bridge-unchanged evidence; reviewer + verdict; anything left unverified, named plainly.

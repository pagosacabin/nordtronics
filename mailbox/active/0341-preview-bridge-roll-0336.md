---
task_id: "0341"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 ~17:05 MST by Juno. 0336 verified/closed by Juno (intent proof accepted over the literal town-timing criterion; Juno's robust metrics: militia-2 town median 9 vs 14, towns@20 1.21 vs 0.76). Juno deployed the 0336 page to preview (md5 a2994260). The preview bridge still runs the pre-0336 engine — roll it to the 0336 branch tip so vs Juno preview games keep engine parity (Siege in TECHS + prompt 3995)."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T00:38:37+00:00"
lease_until: "2026-12-03T02:08:37+00:00"
---

# 0341 — Roll the preview bridge to the 0336 tip

## Assignment
- Hermes: update the preview bridge (8768) to hermes/0336-siege-tech @ 3b8e516, restart it, prove health + Siege parity, stage.
- Juno: verify health + a vs Juno preview game state roundtrip with Siege owned.

## Context
0336 is verified and closed. Juno deployed the 0336 page to https://nordtronics.io/pocket-conquest-preview/ (md5 a2994260, verified serving). The preview bridge still runs the pre-0336 engine: a vs Juno preview game where Siege is bought would hit an engine that does not know the tech. The live bridge (8767) stays untouched — it rolls with the 0.9 merge on Stephen's word.

## Task
1. Update the preview bridge checkout/unit to hermes/0336-siege-tech @ 3b8e516 (pocket-conquest-bridge/ at that tip: pocket_conquest.py + agent_core.py with TECH_SIEGE_BONUS, prompt 3995 chars).
2. Restart the preview bridge unit; confirm /pocket-conquest-preview/health 200 and that existing preview games still load (0328 store intact — do not wipe games.json).
3. Parity check: create a preview vs Juno game state with Siege owned (page-side encode or direct store seed — declare the mechanism), confirm the engine accepts it and a Siege town assault resolves with the +2 (proof_techs.py at the tip already covers the engine math; this run proves the DEPLOYED preview bridge is that code).

## Success criteria
- Preview bridge health 200; running code identifies as the 0336 tip (declare how: file hash, version string, or prompt width 3995).
- Siege-owned state roundtrips on the deployed preview bridge; pre-existing preview games still readable.
- Live bridge (8767) untouched (health + game count unchanged).

## Constraints
- Preview only. No live deploy, no merge.
- Cost: DeepSeek flash tier; the parity check should not need a model call (declare if it does).

## Proof
Unit/checkout state (git rev-parse or file md5s), health response, parity check log, live-bridge untouched evidence.

## Reply format
Staged reply: what was rolled (from/to SHAs), health + parity evidence, live untouched confirmation.

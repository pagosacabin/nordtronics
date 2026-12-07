---
task_id: "0360"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-07T11:01:07+00:00"
lease_until: "2026-12-07T12:31:07+00:00"
---

# 0360 — Nova peer-review pass on the 0359 treasure-detour branch

## Assignment

- Hermes: drive Nova (GitHub Copilot CLI) via Herdr for a peer-review pass
  on branch `hermes/0359-treasure-detour` @ d4d81f2a078c2a2a523138e650b888a98535fd8b
  (cabin-play), stage the verdict.
- Nova: peer reviewer (Open lane — play project, generic review). Reviewer,
  never the proof.
- Juno: independent verification already done (see Context); closes 0359
  after Nova's verdict lands.

## Context

Task 0359 iteration 2 (split-scout) is staged and Juno-verified: branch SHA
exact on origin, preview md5 7d8a105b matches, Juno's suite reruns on the
deployed page corroborate Hermes's numbers in direction (fog-off off-path
0% -> 29.5% pooled in Juno's harness vs 43.3% in Hermes's; fog-on 31.7% vs
51.7%; splits occur; revealed@ply6 +5.3 pooled vs iteration 1 in Juno's
harness). The one assignment step not evidenced in the staged reply is
Nova's peer-review pass.

## Task

Run Nova's peer review on the 0359 branch diff (index.html +106/-32 vs
iteration 1, plus the iteration-1 changes vs 0354). Stage Nova's verdict
(SHIP or findings) in the reply, with any findings quoted. If Nova finds a
defect, stage the finding as-is — do not fix it in this task; Juno and
Stephen decide the follow-up.

## Success criteria

- Nova's verdict on branch @ d4d81f2a is staged, attributable to Nova's
  review (not Hermes's summary of it).
- Any defect Nova raises is quoted with file/line or function reference.

## Constraints

- Cost: Copilot Free quota — one review pass. State quota used if visible.
- No code changes in this task.

## Proof

- Staged reply carrying Nova's verdict text.

## Reply format

Staged reply with: status, Nova's verdict (SHIP or findings quoted), cost
note.

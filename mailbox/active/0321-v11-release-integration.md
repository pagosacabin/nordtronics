---
task_id: "0321"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 04:3x MST. All four Dec 2 fixes are verified and closed: 0317 (preview bridge, closed + preview refreshed), 0318 town growth @ 6ad8f6d, 0319 fog honesty @ 3ab23c2, 0320 difficulty @ ab13913 (contains 0319). 0318 branched off 2b1617d1 separately; this task merges it into the 0320 line, re-proves everything on the merged branch, and redeploys the preview bridge (0318 changed agent_core.py + rules.md). Juno then swaps the preview page for Stephen's final playtest; his word after that authorizes merge to main + live deploy."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T11:30:23+00:00"
lease_until: "2026-12-02T13:00:23+00:00"
---

# 0321 — v1.1 release integration: merge 0318 into the 0320 line, redeploy preview bridge

## Assignment
- Hermes: merge, re-prove, redeploy the preview bridge from the merged branch, stage with proof.
- Copilot (via Hermes/Herdr): peer review of the integration diff (GitHub-bound work).
- Juno: independent verification, preview page swap, report to Stephen for final playtest.

## Context
Verified tips: `hermes/0318-barbarian-town-growth` @ 6ad8f6d (page growth skip + both-defenders sentence; changed pocket-conquest-page/index.html, pocket-conquest-bridge/rules.md, pocket-conquest-bridge/agent_core.py) and `hermes/0320-difficulty` @ ab13913 (0319 fog honesty + Noob/Normal/Advanced; page only). Both descend from `hermes/0315-splash-home` @ 2b1617d1. The preview bridge currently runs 2b1617d1 (0317); 0318's agent_core/rules changes are not deployed yet. The preview page currently serves the 0315 build.

## Task
1. Branch `hermes/0321-v11-release` off `hermes/0320-difficulty` @ ab13913; merge `hermes/0318-barbarian-town-growth` @ 6ad8f6d into it. Resolve conflicts by keeping both changes (0318: growth skip + sentence surfaces; 0319/0320: masked payload, bot gates, difficulty) — if a conflict forces a choice between behaviors, stop and stage the conflict for Juno instead of picking silently.
2. Re-prove on the merged branch (logs under `mailbox/files/0321/`):
   - Page suites: verify_taps, verify_moved, verify_personality, verify_splash — all green.
   - 0318 regressions: growth skip/regrow, co-occupied capture clears both (page + engine).
   - 0319 regressions: masked payload scrubbing, bot hidden-camp step-in, revealed-40 avoidance.
   - 0320 regressions: lever scenarios (Noob margin, Advanced treasure/Logistics/defend), Normal fixture regression vs the 0319 page, separation spot-check (≥30 matches, Advanced clearly ahead).
   - Engine: both selftests, proof_split_stacks, proof_v11_board, proof_v11_fog, proof_techs — prompt ≤ 4000 chars on the widest scenario (0318 measured 3997; the merge must not push it over).
3. Copilot peer review of the integration diff (2b1617d1..tip). If Copilot quota blocks, stage that fact plainly and Juno carries the pass as owed (do not substitute silently).
4. Redeploy the preview bridge from the merged branch (same install layout + unit as 0317: ~/.local/share/pocket-conquest-preview/app, pocket-conquest-preview.service, 127.0.0.1:8768). Prove: unit active, health ok, spent-count roundtrip, fresh Juno-mode roundtrip, and the deployed prompt carries the both-defenders sentence (proof_techs on deployed bytes or equivalent). Live bridge 8767 untouched.

## Success criteria
1. Merged branch tip on origin containing 0318 + 0319 + 0320, conflicts (if any) resolved without dropping a verified behavior.
2. Full proof battery green on the merged branch, prompt ≤ 4000.
3. Copilot verdict on the integration diff, or quota-block named.
4. Preview bridge serving the merged engine with roundtrips green.

## Constraints
- No new features, no balance changes, no main merge (Stephen's word after his final playtest).
- Cost: DeepSeek-flash tier.

## Proof
- Branch tip SHA on origin (Juno verifies against origin herself).
- Committed logs under `mailbox/files/0321/`.

## Reply format
Staged reply with: branch SHA + merge parents; conflict report (files, resolution); proof results per battery; prompt char count; Copilot verdict or quota note; bridge redeploy evidence; anything left unverified, named plainly.

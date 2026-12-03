---
task_id: "0343"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 ~18:00 MST by Juno after verifying 0340 (29/29 Juno two-client checks) and 0341. Preview currently serves the 0336 page + 0341 bridge (0336 engine + 0328 store). The 0340 branch is 0338-lineage: its page and bridge lack Siege. Preview needs one integrated tree: 0336 (Siege) + 0340 (friend sessions) + 0328 store, page and bridge together, so Stephen can playtest Siege AND send Bethany a join link from the same preview."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T04:00:32+00:00"
lease_until: "2026-12-03T05:30:32+00:00"
---

# 0343 — Preview integration: Siege + friend sessions on one tree

## Assignment
- Hermes: merge hermes/0336-siege-tech into the 0340 tree (page + bridge), deploy page + preview bridge, prove all three modes on the deployed preview, stage.
- Copilot: peer review the merge (open lane for page/game logic; the bridge diff is already locked-lane SHIP from 0340 — re-review only if the merge touches friend-route code beyond conflict resolution).
- Juno: verify on the deployed preview (health, Siege roundtrip, two-client friend run against the preview bridge), report to Stephen.

## Context
Verified state: 0336 Siege closed (page live on preview, md5 a2994260; preview bridge rolled by 0341 to 2cca918 = 0336 engine + 0328 store). 0340 friend sessions verified by Juno (branch 1578f298: create/join/move enforcement, restart survival, 0600 hashed tokens, 10,603 B/game at 100 sessions; Copilot LOCKED 7/7). But 0340's base is the 0338 tip + 0328 merge — no Siege in its page or engine. Deploying either branch alone to preview drops the other feature. 0329 resume-mode is a sibling branch and stays OUT of this integration; it joins at the 0.9 main merge on Stephen's word.

## Task
1. Merge hermes/0336-siege-tech (3b8e516) into hermes/0340-friend-sessions (1578f298) on a new branch (suggested: hermes/0343-preview-integration). Resolve conflicts; declare every manual hunk. The result must carry: Siege (page TECHS + combat + bot estimates + engine TECH_SIEGE_BONUS + prompt ≤4000), friend sessions (routes, join/invite, page online UI), 0328 store, 0335 Cartography + capital fog, 0338 fog-off fix.
2. Deploy: page to https://nordtronics.io/pocket-conquest-preview/ (Juno does the page push on your staged word, or declare the page md5 for Juno to push — page deploys are Juno's chunk recipe); preview bridge (8768) rolled by you to the integration tree, games.json preserved (backup first, md5 before/after declared).
3. Prove on the DEPLOYED preview: /health 200; pre-existing preview games load (a0f3ce7f11becda1 + 9ec0f786efd64e17); Siege roundtrip (POST /games with nord=[siege] echoes siege; proof_techs 0 failures on deployed files); friend two-client run against the preview bridge (create -> join -> A moves -> B poll sees -> B moves -> out-of-turn 409); vs Juno game create 200.
4. Regression: proof_0335 + proof_0336 (P6 literal criterion will fail as before — declare it, intent metrics are Juno's closed ruling) + proof_friends on the integration tree.

## Success criteria
- Deployed preview serves Siege AND friend sessions from one tree; all step-3 checks pass on the deployed endpoints (not just the branch).
- Preview games.json preserved across the roll (md5 declared before/after; the two named games return 200).
- Live bridge (8767) and live page untouched (health + md5 declared).
- No regression: 0335 proof 28/28, proof_friends 30/30, proof_techs 0 failures on the integration tree.

## Constraints
- Preview only. No main merge (0.9 train is Stephen's call after playtest).
- 0329 stays out; declare the preview still lacks resume-mode.
- Cost: DeepSeek flash tier.

## Proof
Integration branch SHA on origin; merge conflict log (or "zero manual hunks" with the merge commit shown); deployed-endpoint check log; games.json md5s; regression logs; Copilot verdict if the merge touched friend-route code.

## Reply format
Staged reply: branch + tip; merge summary; deployed checks with status codes; md5s (page, games.json before/after, live untouched); regression results; what Stephen taps to try it ("Start online game" under Play online).

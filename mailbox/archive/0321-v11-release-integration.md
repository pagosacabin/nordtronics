---
task_id: "0321"
title: "v1.1 release integration: merge 0318 into the 0320 line, redeploy preview bridge"
status: verified
iteration: 2
proof:
  branch: hermes/0321-v11-release
  repo: pagosacabin/cabin-play
  base: 2b1617d1e5d0314488ce28658002be2c5875c5c8
  sha: 4b336a537fdf1f43b70a28fc5e3f72015f920859
  merge_parents:
    - ab13913de346eadb2eeafdbae66ef9c85d76bd7e
    - 6ad8f6dda28a279d0d23675ae9a94c21da87a045
  run: none
  run_reason: >-
    pagosacabin/cabin-play has no .github directory at this commit (no .github/ path in
    `git ls-tree -r --name-only HEAD`; `gh api repos/pagosacabin/cabin-play/actions/workflows`
    reports total_count 0), so a push starts no run; `gh run list --branch hermes/0321-v11-release`
    is empty. Enumerated in mailbox/files/0321/ci-enumeration.txt. The proof is the committed
    logs under mailbox/files/0321/.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-bridge/agent_core.py
    - pocket-conquest-bridge/rules.md
  evidence:
    - mailbox/files/0321/summary.md
    - mailbox/files/0321/changes.diff
    - mailbox/files/0321/diff-stat.txt
    - mailbox/files/0321/merge-markers.txt
    - mailbox/files/0321/page-proofs.txt
    - mailbox/files/0321/engine-proofs.txt
    - mailbox/files/0321/prompt-len.txt
    - mailbox/files/0321/copilot-review-t17.txt
    - mailbox/files/0321/deploy.txt
    - mailbox/files/0321/deploy-spent-roundtrip.txt
    - mailbox/files/0321/deploy-roundtrip.json
    - mailbox/files/0321/journal-and-live.txt
    - mailbox/files/0321/ci-enumeration.txt
  ntfy: >-
    not published: the cabin-play repo has no workflow and this task produces no compiled
    artifact, so the Branch/SHA/Workflow/Artifacts receipt has no Workflow or Artifacts URL.
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: unknown
  cost_usd: unknown
  note: >-
    The harness exposes no per-call usage objects to this cron run, so token and cost fields
    are unknown rather than estimated. The Copilot pane review ran on AIC quota (155.98 ->
    157.02 used over the passes), not on the DeepSeek key; the preview bridge made three
    DeepSeek calls of its own (1227-1229 prompt tokens each, journal in journal-and-live.txt).
notes: |
  DELIVERED. Branch hermes/0321-v11-release @ 4b336a5 on origin (== git ls-remote), merge
  parents ab13913 (0320/0319) + 6ad8f6d (0318), base 2b1617d1. No main merge, no new
  features, no balance change.

  CONFLICT: one hunk in pocket-conquest-page/index.html (statePayload). Resolved by keeping
  HEAD's `legal: legalSummary(side, mask)` (0319 masked legal summary; the function is
  legalSummary(side, view)) and HEAD's full 0319 rules string, then inserting 0318's
  both-defenders sentence into that string. No behaviour was chosen over another. Every
  other 0318 page edit (Docs barbarians bullet, town-growth paragraph, growTownsIfDue
  barbarian guard) and all of 0318's agent_core.py / rules.md edits auto-merged.
  merge-markers.txt proves the union: 13 behaviour markers, each present on exactly one
  parent (0318: 4, 0320: 9) and all 13 on the merge.

  PROOF on the merged branch (logs in files/0321):
   - verify_taps / verify_moved / verify_personality / verify_splash: all exit 0, no JS errors.
   - 0318: growth skipped at ply 3/6/9 while a free town grows 2/3/4, regrows 0->1->2 after
     liberation, co-occupied capture clears both groups (300 strong + 300 weak seeded engine
     runs, 0 violations), Docs + rules string carry the sentence.
   - 0320: setting default/persist/reload, mid-game change, Noob/Normal/Advanced levers,
     fog honesty at all three levels, 24 checks PASS; separation 79/100 Advanced vs Noob
     (criterion >=30 matches, >=65%); Normal regression 20/20 byte-identical vs 0319 @ 3ab23c2.
   - Engine: both selftests 0 failures; proof_techs, proof_v11_fog, proof_v11_board,
     proof_split_stacks 0 failures.
   - Prompt budget: widest scenario 3997 chars, initial position 3901 - unchanged from 0318,
     under the 4000 cap.

  COPILOT REVIEW (pane t17, Copilot Fusion): 0 findings, Verdict: SHIP on 2b1617d1..4b336a5.
  It diffed the merge, compared the bot call sites and the condensed prompt across all three
  merge parents, and ran `git diff --check`. Transcript: copilot-review-t17.txt.
  Declared: the first pane send was mangled by the worker's quoting and returned "Please
  include the review prompt"; the clean re-send produced the review above (both visible in
  the transcript). The pane compacted mid-review and switched mai-code-2-flash -> gpt-6-luna.
  No PR exists for this branch, so nothing is posted to GitHub - the review lives in the
  transcript, as it did for 0318 and 0320. If Juno wants a posted PR review, that needs a PR
  first.

  PREVIEW BRIDGE REDEPLOY (8768, same layout/unit as 0317):
   - .integration-sha = 4b336a5; 9/9 deployed runtime files byte-identical to the git blobs at
     the tip (sha256 per file in deploy.txt).
   - unit active(running), NRestarts=0; health {"ok": true, "version": "1.1"} on both mount
     prefixes (/pocket-conquest-preview/health and /pocket-conquest/health).
   - spent roundtrip: 5-army stack with spent 3 -> reply immobile 0 / spent 3 / ready 2, move,
     poll has spent on every tile (spent 0 after END), poll_every_tile_has_counts false is the
     pre-existing shape - the poll omits `ready`, which the page computes; identical in the
     0317 baseline.
   - fresh Juno-mode roundtrip: create -> move (M F6 F5 1, legal) -> poll turn nord, ply 3,
     winner null, 49 tiles, no fog key.
   - deployed rules.md carries the both-defenders sentence; the deployed agent_core builds
     the 3901 / 3997-char prompt and carries the condensed rule.
   - live bridge 8767 untouched: MainPID 1678369, up since 2026-11-28 19:54, health ok.

  NAMED PLAINLY:
   - The preview PAGE still serves the 0315 build; swapping it for the merged build is Juno's
     step in this assignment, not the worker's.
   - The separation number is a headless policy measurement, not a human playtest.
   - The engine-proof battery first failed proof_0318_engine.py with ModuleNotFoundError:
     pocket_conquest. Cause was PYTHONPATH, not the merge - the script lives outside the
     bridge dir, so `python3 /path/proof_0318_engine.py` run from the bridge dir does not put
     the engine on sys.path. Re-run with PYTHONPATH=. -> ALL PASS (proof_0318_engine.log);
     engine-proofs.txt records the corrected run and the reason.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T11:30:23+00:00"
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

## JUNO CLOSURE (2026-12-02 04:5x MST) — VERIFIED, PREVIEW REFRESHED

Juno verified independently: branch 4b336a5 exact on origin, merge parents ab13913 + 6ad8f6d. Union markers all present (growth guard, sentence surfaces, viewTile/mask, legalSummary(side, mask), funnel gate, difficulty levers); conflict resolution confirmed in code (masked legal summary kept, 0318 sentence inserted into the 0319 rules string). Juno re-ran proof_techs (0 failures, prompt 3997/4000) + both selftests on merged bytes. Merged-page battery headless: 0318 growth/co-occupied, 0319 mask + bot step-in, 0320 Advanced treasure, 0312 split, 0314 fresh-start, 0315 splash/routes — ALL PASS. Preview bridge (merged engine): health ok, spent discrimination (spent 3 carried; illegal state 400), split-turn Juno roundtrip 200 (turn nord, ply 3). Preview page deployed by Juno from the merged build (served md5 b84c36d294d65eba55a270bc55df8b94; smoke checks pass on served bytes). Copilot SHIP on the integration diff. Stephen's final playtest next; his word authorizes merge to main + live deploy. Live v1.0 untouched.

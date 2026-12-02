---
task_id: "0324"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 09:18 MST on Stephen's deploy word (\"0322 task works great, I'd send it\") after his first playtest game on the 0322 preview build. This is the v1.1 release: merge the 0322 line to main and redeploy the live bridge. 0323 (difficulty highlight) is in flight separately and ships after as a page-only patch — do not wait for it."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T16:30:12+00:00"
lease_until: "2026-12-02T18:00:12+00:00"
---

# 0324 — v1.1 release: merge 0322 line to main, redeploy live bridge

## Assignment
- Hermes: Copilot release pass, merge to main, redeploy the live bridge from main, stage with proof.
- Copilot (via Hermes/Herdr): peer review of the full release diff (main..0322 tip) before the merge.
- Juno: independent verification, live page deploy + smoke checks, report to Stephen.

## Context
Stephen playtested the 0322 preview build this morning (won his first game) and gave the deploy word at 09:18 MST. The release line is `hermes/0322-second-player-army` @ 0ef1402a (0321 integration + second-player compensation), Juno-verified and closed. Main still sits at db316d4 (v1.0 era). The 0292 umbrella carried two release-step items: the live deploy itself and a Copilot pass over the v1.1 work — this task discharges both.

## Task
1. Copilot peer review of the full release diff `db316d4..0ef1402a` (the whole v1.1 line: 0309 integration, 0310 art, 0312–0315 fixes, 0318–0320, 0321 integration, 0322 compensation). Findings with severities + a Verdict line. If quota blocks, stage that fact plainly and stop before merging — Juno takes it to Stephen rather than merging unreviewed.
2. On Copilot SHIP (or FIX items resolved and re-passed): merge `hermes/0322-second-player-army` into `main` in pagosacabin/cabin-play via SSH push. Report the merge commit SHA and main's new tip.
3. Redeploy the LIVE bridge from main (same install layout + unit as the current live deployment, 127.0.0.1:8767). Prove: unit active, /health ok, deployed files hash-match main's blobs, and a fresh Juno-mode roundtrip whose state reads ember capital 4 / nord capital 3 with a legal Juno reply. Preview bridge 8768 stays as-is (0323 will need it).
4. Confirm the live bridge's rules prompt carries the SETUP compensation sentence and the both-defenders sentence (proof_techs on deployed bytes or equivalent).

## Success criteria
- Copilot SHIP on the full release diff (or the quota block staged plainly with no merge).
- main's tip is the merge of 0ef1402a; merge SHA reported.
- Live bridge redeployed from main: health ok, hashes match, roundtrip shows 4/3 setup and a legal reply.
- Preview bridge untouched and still healthy.

## Constraints
- Merge only on Copilot SHIP; a FIX verdict means fix on the 0322 branch, re-pass, then merge.
- 0323 is not part of this release; do not merge it here.
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Copilot scrollback under mailbox/files/0324/; merge commit SHA + main tip (ls-remote); deploy log with file hashes vs main blobs; health + roundtrip transcript; proof_techs prompt check on deployed bytes.

## Reply format
Staged reply: Copilot verdict, merge SHA + main tip, per-criterion pass/fail with evidence pointers, anything that surprised you.

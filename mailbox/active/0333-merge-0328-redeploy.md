---
task_id: "0333"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 12:18 MST on Stephen's word (\"Merge 0328 and redeploy both bridges\"). 0328 (bridge persistence) is Juno-verified on branch hermes/0328-bridge-persistence @ 9237f40, Copilot locked-lane SHIP. This task merges it to main and redeploys both bridge instances with the new StateDirectory units."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T21:45:35+00:00"
lease_until: "2026-12-02T23:15:35+00:00"
---

# 0333 — Merge 0328 to main, redeploy both bridges with persistence

## Assignment
- Hermes: merge, install units, redeploy both bridges, prove, stage with proof.
- Juno: independent verification (merge SHA on origin, live roundtrip, poll the pre-restart game id), report to Stephen.

## Context
Stephen approved the merge at 12:18 MST. 0328 makes the bridge game store persistent (atomic 0600 state file, corrupt-file preservation, fail-closed 503, `StateDirectory=` in both units). The branch is verified; what remains is landing it: merge to main, install the updated unit files, redeploy both bridge instances (live 8767, preview 8768) from main, and prove a live restart keeps games.

## Task
1. Merge `hermes/0328-bridge-persistence` @ 9237f40 into `main` in pagosacabin/cabin-play via SSH push (--no-ff merge as in 0324; report merge SHA + main tip; verify the merged tree matches the branch tree for the bridge files).
2. Install both unit files from main (`pocket-conquest-bridge.service`, `pocket-conquest-preview.service`) into `~/.config/systemd/user/`, `systemctl --user daemon-reload`. Confirm the only unit changes vs the currently deployed units are the StateDirectory lines (diff them and stage the diff).
3. Before restarting anything: check no live game is in flight (journal `game_move` recency, as in 0324). Redeploy bridge files from the main worktree into both instances' app dirs (same layout as the 0324 deploy; keep backups), update `.integration-sha`, restart both units.
4. Proofs:
   - Both units active; /health 200 on 8767 and 8768 (local + Serve paths).
   - Deployed files hash-match main's blobs (both instances).
   - State files created in each StateDirectory, mode 600.
   - Restart-mid-game on the LIVE bridge: create a randomised-board game, play a move, restart the live unit, GET the game (200, same state), next move 200.
   - Leave one additional live-bridge game created BEFORE the final restart and report its game id in the staged reply, so Juno can poll it afterward and confirm it survived independently.
   - Preview bridge: health + one create/move roundtrip after its restart.
   - proof_roundtrip + proof_techs on deployed bytes (prompt ≤ 4000 chars, unchanged).

## Success criteria
- main's tip is the 0328 merge; merge SHA reported and verifiable on origin.
- Both bridges redeployed from main: health ok, hashes match, state files present mode 600.
- Live restart-mid-game proof passes end to end; the reported pre-restart game id answers after the restart.
- No live game was in flight at restart time (journal check staged).

## Constraints
- Merge only the verified 0328 tip (9237f40); no other changes ride along.
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Merge SHA + main tip (ls-remote); unit diffs; deploy log with hashes; health + restart-mid-game transcripts; the pre-restart game id; proof logs under mailbox/files/0333/.

## Reply format
Staged reply: merge SHA + main tip, per-criterion pass/fail with evidence pointers, the pre-restart game id, anything that surprised you.

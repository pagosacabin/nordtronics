---
task_id: "0316"
status: in_progress
iteration: 2
proof: []
notes: "Nudge filed 2026-12-01 evening: Stephen reports the laptop rebooted, and Hermes staged 0312/0313 the same evening, so the worker is running again. 0262's restore_screen = true has been in ~/.config/herdr-core/config.toml since 2026-11-26 and the mechanism was proved in an isolated core; the owed proof is the real-core reboot recovery. If Herdr is not actually up, stage that finding instead of starting it. 0264 (the reboot decision) is moot once this stages — Juno closes it on 0262's verification."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T05:47:45+00:00"
lease_until: "2026-12-02T07:17:45+00:00"
---

# 0316 — Nudge: verify restore_screen kept the pane across the reboot, stage 0262

## Assignment
- Hermes: verify the post-reboot Herdr state and stage 0262 with the evidence.
- Juno: verify the staged 0262, close 0262 + 0264, ntfy Stephen.

## Context
Task 0262 proved the restore_screen mechanism in an isolated herdr-core and set `restore_screen = true` in the real config (2026-11-26), but the real-core reboot proof was deliberately not done: the machine has no autologin and herdr-core has no boot autostart, so the proof needs Stephen's hands. The laptop has now rebooted and Hermes's worker is running again (0312/0313 staged the same evening). What remains is the observation: did the kept terminal(s) — t17 copilot-main was the named one — come back with their prior screen restored above the "-- the program above ended; this is a new shell --" marker?

## Task
1. Read the current Herdr state: `hc server status`, `hc ls`, and the pane/terminal list. Note which terminals exist now versus the pre-reboot layout (crew space, tabs Hermes / Copilot / Hermes 2 / Antigravity; t17 copilot-main).
2. For the kept terminal(s), read the recovered screen (`hc read` or equivalent) and determine whether prior screen content was restored above the ended-program marker, or the shell came back blank. Report exactly what you see — a blank recovery is a valid finding, not a failure to hide.
3. Commit the evidence (server status, terminal list, recovered-screen captures) under `mailbox/files/0316/`.
4. Stage 0262: move it to staged with status + proof pointing at the 0316 evidence, stating plainly whether restore_screen held across the real reboot.

## Success criteria
1. Post-reboot Herdr state captured: server status + terminal list committed.
2. The kept-pane question answered from evidence: restored screen content shown, or blank recovery shown — either way, named plainly.
3. 0262 staged with proof referencing the committed evidence.
4. Nothing restarted, killed, or reconfigured in the process — read-only verification.

## Constraints
- Read-only: no server stop/start, no config edits, no pane surgery. If Herdr is not actually up, stage that finding instead of starting it.
- Cost: DeepSeek-flash tier.

## Proof
- Evidence files under `mailbox/files/0316/` on origin.
- 0262's staged reply referencing them.

## Reply format
Staged reply for 0316 (short): what the post-reboot state shows, whether the kept pane's screen restored, and confirmation that 0262 is staged. 0262's own staged reply carries the full proof.

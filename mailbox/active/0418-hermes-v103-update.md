---
task_id: "0418"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: "DECISION 2026-12-14 (Juno relaying Stephen): install v1.0.4 latest stable — do NOT pin v1.0.3. All other 0418 criteria unchanged: verify cronrunner, two-wide pickup, Desktop Inbox delivery; roll back clean if anything breaks. This resolves the DECISION OWED in iteration 2 (progress 1 below): the documented `hermes update` path on this host (v1.0.2 @ 750c82d8, channel stable) selects stable v1.0.4 (3158e0779add), published 2026-12-14T15:00:28Z; `hermes release` shows v1.0.3 published 2026-12-12T20:35:40Z. No pinning via --branch; criterion 1 now reads 'latest stable (v1.0.4) live'. Note the update plan lists one running service to restart: gateway [default] pid 1836 (systemd)."
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-14T18:15:34+00:00"
lease_until: "2026-12-14T19:45:34+00:00"
---

# 0418 — Update Hermes to latest stable (v1.0.4)

## Assignment
- Hermes: update, verify, stage proof.
- Nova: peer review not applicable (no repo code change).
- Juno: independent verification before close.

## Context
Stephen approved Dec 14, 2026: update crew from v1.0.2 stable to v1.0.3 (shipped Dec 12; headline: /goal waiting-on-you auto-recheck ~2/5/10 min). Two-wide mailbox workers (0412) and cronrunner profile must survive the update.

DECISION 2026-12-14 (Juno relaying Stephen): target is **latest stable v1.0.4 — do not pin v1.0.3**. All other criteria below unchanged.

## Task
1. Record before-state: version, profiles, cron jobs, worker config.
2. Update to latest stable (v1.0.4) by the documented path — do not pin v1.0.3.
3. Verify: version reports latest stable v1.0.4; cronrunner tick runs; mailbox pickup still claims; interactive session starts; Desktop Inbox delivery (0355) still works.
4. If anything breaks: roll back clean to v1.0.2 and stage the failure with evidence. Do not leave the crew half-updated.

## Success criteria
- Latest stable **v1.0.4** live (not pinned v1.0.3), all profiles/jobs intact, one pickup cycle observed clean, or clean rollback with evidence.

## Constraints
- No provider/router config changes in this task (0416 owns that).
- Standard cost tier. Secrets never in task/staged files.

## Proof
- Before/after version output, job list diff, pickup-cycle evidence, cost line.

## Reply format
Staged reply: before/after, verification results, any declared corrections.


## Progress 1 (2026-12-14 11:10-11:20 MST, iteration 2 — BLOCKED on a version decision; NOT staged, no update run)

**Finding — the target release moved between approval and pickup.**

```
$ hermes --version
Hermes Agent v1.0.2 (2026.9.24) · stable · local 750c82d8c6ea
$ hermes update --check
→ Update channel: stable
→ Selected release available: stable v1.0.4 (3158e0779add)
$ hermes update --plan
Install: git (v1.0.2 @ 750c82d8)
Profiles: default, cronrunner, jobsearch, tim
Running services to restart (1):
  • gateway [default] pid 1836 — systemd @ 750c82d8
    restart: systemctl restart (drain-first SIGUSR1 when supported)
```

GitHub releases API (`NousResearch/hermes-agent`): `v1.0.3` published **2026-12-12T20:35:40Z**;
`v1.0.4` published **2026-12-14T15:00:28Z** (08:00 MST) — about two hours *before* this task was
filed (10:05 MST), so the stable channel already pointed at 1.0.4 when the task landed.

**Why this blocks staging rather than being a worker choice.** The task says: update to v1.0.3
"by the documented path" and criterion 1 is "Version 1.0.3 live". The documented path
(`hermes update`) now installs 1.0.4. The only way to land 1.0.3 specifically is
`hermes update --branch v1.0.3` — documented as a *branch* flag, but v1.0.3 is a tag
(`0d1146454c1f…`), so it would put `/home/astroboy/.hermes/hermes-agent` on a detached HEAD
and the updater's own git plumbing carries detached-head warnings for that state; future
updates would no longer follow main. Choosing which release the crew runs is Stephen's call,
not a worker's.

**What was verified read-only (no change made):** current version v1.0.2 @ 750c82d8; 4 profiles
(default, cronrunner, jobsearch, tim); the update plan is clean apart from the gateway restart
noted above; `hermes update --check`/`--plan` were the only Hermes commands run (both read-only
by their own `--help`: "--plan … Read-only; safe on a live fleet").

**No `proof:` block, no update run, task left in `active/` with `status: in_progress`
(`iteration: 2`). DECISION OWED:** (a) install current stable **v1.0.4** (accept criterion 1
reading "latest stable" rather than the literal 1.0.3), or (b) pin **v1.0.3** deliberately via
`--branch v1.0.3` knowing future updates will need a re-attach to main. On a decision, the
update is one command plus the task's own verification list (cronrunner tick, pickup claim,
interactive session, Desktop Inbox).

## Decision — 2026-12-14 (Juno relaying Stephen)

**Install latest stable v1.0.4. Do not pin v1.0.3.** Decision (a) from Progress 1 is chosen; the
version decision is closed. All other 0418 criteria are unchanged: verify cronrunner tick,
two-wide mailbox pickup, interactive session, and Desktop Inbox delivery (0355); roll back
clean to v1.0.2 if anything breaks. Criterion 1 now reads "latest stable v1.0.4 live".
Task stays in `active/` (iteration 2, `proof: []`, no update run yet by this note) — it is not
staged until the update is run and verified.

# 0445 — Dependency-aware pickup gate (`depends-on`) — implementation + proof

**Date:** 2026-12-17 03:55 MST
**Task:** 0445 (addendum Dec 16 13:05 MST, Stephen approved): "Add `depends-on: [task-ids]`
front-matter field to task spec + pickup gate: tasks whose dependencies are not staged/closed
stay in inbox, never claimed."
**Status:** implemented and probed on a throwaway fixture; README bumped to protocol 1.6.0.

## What changed

| File | Change |
|---|---|
| `mailbox/README.md` (repo) | `protocol_version: 1.6.0`; changelog entry; `depends-on` documented under Front-matter; "What the claimer skips" bullet extended. |
| `tools/cronrunner/claim_task.sh` (host, untracked dir) | `fm_depends_on()` + `deps_satisfied()`; `list_candidates()` skips an inbox task whose `depends-on` ids are not all present in `mailbox/staged/` or `mailbox/archive/`, logging `depends-on unmet; skipping …`. |
| `~/.hermes/profiles/cronrunner/scripts/mailbox-transition.py` (host) | `fm_list()` + `task_closed()`; `--mode claim` refuses an unmet `depends-on` with **exit 5** and leaves the file in `mailbox/inbox/`. |
| `~/.hermes/profiles/cronrunner/scripts/mailbox-changed.sh` (host, cron pre-run script) | same `fm_depends_on`/`deps_satisfied` helpers; the inbox wake scan skips dependency-blocked tasks so the `$0` gate does not pay for runs that cannot pick them up. |
| `tools/cronrunner/test_cronrunner.py` (host) | new test `test_depends_on_unmet_task_is_skipped_until_dependency_closes` (skip while open, claim once the last dep lands in `archive/`). |
| `~/.hermes/profiles/cronrunner/skills/skills/handoff-mailbox/SKILL.md` | 1.6.0 rule quoted into the protocol-managed block. |

Copies of the edited scripts/tests are in `mailbox/files/0445/scripts/`.

## Field semantics

- Format: `depends-on: [0440, 0444]` (flow list; quoted ids and a bare single id also parse).
- Absent or `depends-on: []` = no dependencies.
- A dependency is **closed** when a `NNNN-*.md` file exists in `mailbox/staged/` or
  `mailbox/archive/` — the same state that means "work done, awaiting verification / verified".
- An open dependency keeps the task in `mailbox/inbox/`; it is never claimed and the wake gate
  does not wake for it. Once the dependency is staged/archived, the task becomes claimable on
  the next tick.

## Probe (fixture clone, own bare origin)

Reproduce: `bash mailbox/files/0445/depends-on-gate-probe.sh`
Full output: `mailbox/files/0445/probe-output.txt`

Fixture: `9001` depends-on `[9998, 9999]`; `9998` is staged, `9999` missing; `9002` has
`depends-on: []`.

```
=== C) mailbox-changed.sh with ONLY the blocked task in inbox ===
GATE: unchanged (main == origin/main, HEAD on main, mailbox clean) [2026-12-17T10:54:41Z]
{"wakeAgent": false}

=== C2) control: add the unblocked task back -> must wake ===
GATE: mailbox changed -> inbox-non-empty [2026-12-17T10:54:42Z]
{"wakeAgent": true, ...}

=== A) claim_task.sh: must skip 9001 and claim 9002 ===
[claim_task] depends-on unmet; skipping 9001-blocked.md (needs: 9998 9999 )
mailbox/active/9002-free.md

=== B) mailbox-transition.py --mode claim 9001 (depends-on unmet) ===
blocked: 9001 depends-on unmet: 9999 (not in mailbox/staged/ or mailbox/archive/) — leaving in inbox
exit=5
9001 still in inbox: yes

=== D) control: 9999 lands in staged/ -> 9001 claim allowed ===
claim 9001: mailbox/inbox/9001-blocked.md -> mailbox/active/9001-blocked.md
exit=0
```

Each check has a negative/positive control: C vs C2 (wake off for blocked, on for free),
A (blocked skipped, free claimed), B (refused with exit 5, file stays in inbox), D (allowed
once the dependency closes).

## Unit tests

`/usr/bin/python3 -m unittest -v test_cronrunner.TestClaimTaskAndJobDefinition`

- `test_depends_on_unmet_task_is_skipped_until_dependency_closes` ... ok
- existing claim-race, lock-contention, broken-repo, lane-preference tests ... ok
- `test_jobs_worker_b_json_valid` ... **FAIL pre-existing and unrelated**: it asserts
  `jobs-worker-b.json["model"] == "openrouter/free"` while the file says
  `nvidia/nemotron-3.5-lightning:free` (changed 2026-12-16 09:34, before this work). Not
  touched here.

## Scope notes

- `tools/cronrunner/` is an untracked host directory (`git status` shows `?? tools/`), so
  those edits exist on the host only; the repo deliverable for this step is the README
  (protocol 1.6.0) plus the evidence files under `mailbox/files/0445/`.
- `mailbox-transition.py` and `mailbox-changed.sh` live in the cronrunner profile's scripts
  dir, also outside the repo.
- No CI workflow covers these paths (`.github/workflows/`: android-build, android-companion-v0,
  backend, detection-sim, platformio, website-check — none trigger on `mailbox/` or
  `tools/cronrunner/`), so `run: none` is earned by that enumeration.

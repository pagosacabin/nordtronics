---
task_id: "0295"
status: verified
iteration: 2
proof:
  branch: none
  sha: none
  run: none
  branch_reason: >-
    Read-only verification: no code changed, no branch was created, and no CI run can
    evidence it. The proof is the report in this reply plus the evidence files in
    mailbox/files/0295/. The one workflow a mailbox/ push to main can trigger is
    website-check.yml (on.push.branches: [main, ...]; it builds the site and exercises none of
    this verification); the other five are path- or branch-gated away from mailbox/: android-build.yml
    (branches: android-toolchain-setup), android-companion-v0.yml (listed hermes/* branches,
    paths android/companion-v0/**), backend.yml (paths backend/**), detection-sim.yml
    (paths python/detection-sim/**), platformio.yml (paths firmware/* , python/detection-sim).
    That site build did run, once per push, and is green at both tips — run 46539827215 @
    1619527 (evidence commit) and run 46539838271 @ 25edb0b (staging commit), conclusion
    success with matching headSha. Neither run executes any part of this verification.
  files: []
  files_reason: >-
    No repository file under test changed; no card, config, service or DB row was written
    (every read was `sqlite mode=ro`, `hermes kanban ls/show/diagnostics/dispatch --dry-run`,
    or an in-process call to the dispatcher's own guard function against a read-only COPY of
    the DB). The evidence files added are this reply's proof pointers.
  evidence:
    - mailbox/files/0295/kanban-ls.txt
    - mailbox/files/0295/kanban-show-t_3c3bc243.txt
    - mailbox/files/0295/dispatch-dry-run.txt
    - mailbox/files/0295/diagnostics.txt
    - mailbox/files/0295/guard-event-timeline.txt
    - mailbox/files/0295/respawn-guard-probe.txt
    - mailbox/files/0295/guard-source-excerpt.txt
    - mailbox/files/0295/board-context.txt
notes: |
  DONE — dispatch is clear, verified read-only. Nothing was changed: no card, config,
  service or DB row; no credential touched; no build, deploy or filing.

  CHECK 1 (archived): `hermes kanban ls` shows only the two done cards; with `--archived`
  t_3c3bc243 appears as `— t_3c3bc243 archived cronrunner gate probe`. `hermes kanban show`
  reads `status: archived`, and its event stream ends `16:31:31 respawn_guarded` then
  `16:32:31 archived`. Board counts: archived=1, done=2 — i.e. the whole board is terminal.

  CHECK 2 (dispatch clear): `hermes kanban dispatch --dry-run --json` returns every bucket
  empty — respawn_guarded [], auto_blocked [], crashed [], timed_out [], stale [],
  spawned [], skipped_locked false, memory_pressure null. No blocker_auth anywhere in it.

  CHECK 3 (diagnostics): `hermes kanban diagnostics` -> "No active diagnostics on this
  board." (only the informational `kanban.dispatch_profiles: any` line).

  WHY THE EMPTINESS IS NOT VACUOUS (this is the part a dry-run alone cannot tell you):
  the board has ZERO non-terminal cards, so a clean dry-run would be expected even from a
  guard that was broken. Two independent probes close that gap:
    (a) Event stream: blocker_auth fired 8,935 times over seven days at ~1/min (59 of them
        in the hour before the archive) and the count drops to 0 after the archived event.
        The stop is observed in the data, not inferred.
    (b) Live guard on a read-only COPY of the DB: calling kanban_db_dispatch.check_respawn_guard
        directly still returns "blocker_auth" for t_3c3bc243 and None for both done cards.
        So the guard still matches; dispatch is clear because an archived row is never offered
        to it (`_dispatch_lane_task` calls the guard only per ready/review row,
        kanban_db_dispatch.py:2101), not because the guard stopped working.

  WHAT REMAINS (diagnosis only, per the task — not applied): the stale `last_failure_error`
  is still stored on the archived row, so un-archiving or reopening t_3c3bc243 would re-park
  dispatch on blocker_auth on the very next tick. The 0294 hardening findings are unchanged
  and still unowned: resolve the assignee profile against the kanban root instead of the
  ambient HERMES_HOME, and require metadata.published_pr for an OWNER/REPO completion
  contract. Neither is needed for dispatch to be clear today.

  TIMING NOTE: the archived event is stamped 2026-11-30 16:32:31 MST, ~1 min before the
  ~16:33 Stephen recalls running the command; consistent with his action, and it means the
  cleanup did land. No second archive or repair command was run by this worker.

  Cost: see the cost block — the harness exposes no per-call usage objects for this run, so
  every token field is `unknown` rather than estimated.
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
  note: "The harness exposes no per-call usage objects for this run, so every token and cost field is unknown instead of estimated. No paid services were used beyond the model itself; all verification was local `hermes kanban` reads and sqlite mode=ro."
---

# 0295 — Verify: kanban archive of t_3c3bc243 cleared swarm dispatch

## Verdict

**Dispatch is clear.** All three checks pass, and the clear state is attributable rather than
vacuous: the blocker_auth guard is still live and still classifies the old card, but the card is
archived and an archived row is never offered to the guard. Nothing was changed by this worker.

## 1. t_3c3bc243 is archived

`hermes kanban ls` (ready/active view) lists only the two completed cards. With `--archived`:

```
— t_3c3bc243  archived  cronrunner            gate probe
✓ t_4e6ccf0f  done      cronrunner            local-only probe
✓ t_4b8e59ff  done      cronrunner            [0248] Fix the scratch unittest suite (goal-mode live proof)
```

`hermes kanban boards` → `default  archived=1, done=2`. `hermes kanban show t_3c3bc243` reads
`status: archived`, and the tail of its 8,938-event stream is the transition itself:

```
[2026-11-30 16:31] respawn_guarded {'reason': 'blocker_auth'}
[2026-11-30 16:32] archived
```

Evidence: `mailbox/files/0295/kanban-ls.txt`, `mailbox/files/0295/kanban-show-t_3c3bc243.txt`.

## 2. Dispatch dry-run is empty

```
$ hermes kanban dispatch --dry-run --json
{
  "reclaimed": 0, "crashed": [], "timed_out": [], "stale": [], "auto_blocked": [],
  "promoted": 0, "reaped_terminal_workers": [], "spawned": [], "skipped_unassigned": [],
  "skipped_nonspawnable": [], "skipped_per_profile_capped": [], "auto_assigned_default": [],
  "respawn_guarded": [], "rate_limited": [], "skipped_locked": false, "memory_pressure": null
}
```

No `respawn_guarded` entries, no `blocker_auth`, nothing blocked or waiting.

Evidence: `mailbox/files/0295/dispatch-dry-run.txt`.

## 3. Diagnostics are clean

```
$ hermes kanban diagnostics
kanban.dispatch_profiles: any
No active diagnostics on this board.
```

No `critical stranded_in_ready`, no diagnostics of any severity.

Evidence: `mailbox/files/0295/diagnostics.txt`.

## Why the clear result is not an empty-board artifact

A dry-run over a board with zero non-terminal cards would look identical even if the guard had
silently stopped working, so the state was proved twice more, both read-only:

1. **Event stream** (`mailbox/files/0295/guard-event-timeline.txt`): blocker_auth fired **8,935**
   times at ~1/min from 2026-11-23 11:42:44 to **2026-11-30 16:31:31** (59 of them inside the last
   hour), and **0** times after the 16:32:31 archive event. The stop is visible in the data.
2. **The guard, called live against a read-only copy of the DB**
   (`mailbox/files/0295/respawn-guard-probe.txt`, `guard-source-excerpt.txt`):

   ```
   t_3c3bc243 -> check_respawn_guard: blocker_auth
   t_4e6ccf0f -> check_respawn_guard: None
   t_4b8e59ff -> check_respawn_guard: None
   ```

   The guard still matches the card. It is simply never consulted: `_dispatch_lane_task` calls
   `check_respawn_guard` only for ready/review rows (`kanban_db_dispatch.py:2101`), so archiving
   is what removes the card from consideration — exactly the effect Stephen's command was meant to
   have.

## What remains (diagnosed, not applied)

- The archived row still carries the old `last_failure_error` text, so **reopening or
  un-archiving t_3c3bc243 would re-park dispatch on blocker_auth immediately.** Leave it archived;
  if it must return, clear that field first (block+unblock rewrites it, per 0294).
- The 0294 hardening items remain unowned and are not needed for dispatch to be clear today:
  resolve the assignee profile against the kanban root rather than the ambient `HERMES_HOME`, and
  require `metadata.published_pr` when a completion contract is written in OWNER/REPO form.

## Scope

Read-only throughout: `hermes kanban ls / ls --archived / boards / show / diagnostics /
dispatch --dry-run`, `sqlite3` reads with `mode=ro` (plus a consistent backup copy in the worker
scratch dir for the in-process guard call), and reads of the installed dispatcher source. No card,
config, service, credential or DB row was written; no build, deploy or filing was performed.

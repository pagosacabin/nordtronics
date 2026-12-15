---
task_id: "0294"
status: verified
iteration: 2
proof:
  branch: none
  sha: none
  run: none
  branch_reason: >-
    Read-only investigation: no code changed, no branch was created and no CI run can
    exist. The proof is the report in this reply plus the evidence files in
    mailbox/files/0294/. Enumerated triggers on main, so the "no run" is earned:
    android-build.yml (push, branch android-toolchain-setup), android-companion-v0.yml
    (push, listed hermes/* branches + paths android/companion-v0/**),
    backend.yml (paths backend/**), detection-sim.yml (paths python/detection-sim/**),
    platformio.yml (paths firmware/tank-monitor|node-v1|wildfire-node-v1|python/detection-sim),
    website-check.yml (push, branches main + listed hermes/*). A mailbox/ and mailbox/files/
    push matches only website-check.yml on main, which builds the site — it exercises none
    of this work, so a green run there would evidence nothing about it.
  files: []
  files_reason: >-
    No repository file under test changed; nothing was built, deployed, configured or
    mutated. The evidence files added are the reply's proof pointers.
  evidence:
    - mailbox/files/0294/board-state.txt
    - mailbox/files/0294/root-cause-repro.txt
    - mailbox/files/0294/probe-command-audit.txt
    - mailbox/files/0294/dispatch-dry-run.json
    - mailbox/files/0294/diagnostics.txt
notes: |
  DONE — read-only diagnosis, staged. All four questions answered in the body.

  SHORT ANSWER: `blocker_auth` is not an auth check. It is a regex over
  tasks.last_failure_error (kanban_db_dispatch.py:62, :1622). No token, session, service or
  network call is involved, so no credential can be at fault or be fixed to clear it.

  ROOT CAUSE (proven, reproduced byte-for-byte): the card is a leftover of the 2026-11-23
  11:42 0246 goal-mode probe. That worker created and completed it with
  HERMES_HOME=<worker scratch>/cache/scratch/0246/kh. kanban_home() ignores HERMES_HOME
  (board DB shared across profiles by design, kanban_db.py:391), so the card landed on the
  real board — but resolve_profile_env() DOES follow HERMES_HOME (profiles.py:2322/2336), so
  acceptance looked for profiles/cronrunner under the scratch dir, failed, and emitted the
  "cannot be resolved / fix that profile's GitHub credentials" receipt. Reproduced with the
  same call under three ambient homes: this worker's and the gateway's both resolve
  (classification "missing", not auth); a cache/ scratch home reproduces the recorded
  detail character for character. The same tick's sibling "local-only probe" completed fine
  because a local-only contract returns before any profile resolution.

  THE CARD: t_3c3bc243 "gate probe", 0 task_runs, 1 pr_acceptance receipt, 8,911
  respawn_guarded events at ~1/min since 2026-11-23 11:42:44. Its contract
  (pagosacabin/nordtronics) also cannot pass even with a resolvable profile: a repo-form
  contract returns "missing" without metadata.published_pr (validate_contract accepts
  OWNER/REPO, collect_acceptance can only resolve a PR URL). Recommend archiving it as a
  probe artifact; block+unblock is the alternative that clears last_failure_error, since
  unblock only acts on blocked|scheduled cards.

  FIX OWED (decision, not applied): one `hermes kanban archive t_3c3bc243` clears dispatch
  immediately. Optional hardening is a code change and belongs in its own task: resolve the
  assignee profile against the kanban root instead of the ambient HERMES_HOME; warn at
  create when the ambient root has no live profiles/<assignee>; and require published_pr
  for an OWNER/REPO contract.

  NOTHING WAS CHANGED: no credential, config, file, service, card or DB row. All reads were
  sqlite mode=ro, `hermes kanban show/ls/diagnostics/dispatch --dry-run`, and in-process
  calls to collect_acceptance (which perform GitHub reads only, and none of them ran for
  the two resolving probes because they return at contract validation). No secret value is
  printed anywhere in the evidence; the only credential named is the variable GITHUB_TOKEN
  and its .env line number.

  Cost: see the note in the cost block — the harness exposes no per-call usage objects
  for this run, so the token fields are `unknown` rather than estimated.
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
  note: "The harness exposes no per-call usage objects in this cron run, so every token and cost field is unknown rather than estimated. Rate window is off-peak (23:00-00:00 UTC, Monday)."
---

# 0294 — Why the kanban swarm dispatcher refuses with `blocker_auth`

**Short answer: there is no credential problem, and there never was.** `blocker_auth` is not a
check — it is a text-pattern respawn guard over one persisted string on the card. The string was
written on 2026-11-23 by a probe that ran the PR-acceptance gate with a throwaway `HERMES_HOME`;
the gate could not find the `cronrunner` profile *relative to that throwaway root*, called it an
identity failure, and the resulting sentence contains the word "auth". Nothing has been able to
clear it since, because the card never ran — not once, in 172 hours.

Everything below is read-only. No credential, config, file or service was changed.

## 1. What `blocker_auth` actually checks

`hermes_cli/kanban_db_dispatch.py:62` defines `_RESPAWN_BLOCKER_RE`:

    quota | rate.?limit | 429 | 403 | auth | authenticat(e|es|ed|ing|ion) | authoriz* | authoris* |
    authz | unauthorized | forbidden | billing | subscription | access_denied |
    permission_denied | invalid_api_key

and `check_respawn_guard` (`kanban_db_dispatch.py:1622-1625`) is the whole of it:

    err = tasks.last_failure_error
    if err and latest_outcome != "crashed" and _RESPAWN_BLOCKER_RE.search(err):
        return "blocker_auth"

So the guard needs **no token, no session, no service and no network**. It asks one question: does
the card's stored `last_failure_error` contain any of those words. `blocker_auth` is therefore a
*classification of a past failure message*, not a live authentication check — which is why nothing
you do to credentials changes it.

Evidence: `mailbox/files/0294/root-cause-repro.txt` §1; `board-state.txt` shows
`task_runs rows for this card: 0`.

## 2. Which credential it names, and why it failed

The message the guard is reading, verbatim from the card:

    PR acceptance auth: GitHub refused the acceptance read (assignee profile 'cronrunner' cannot be
    resolved) as assignee profile 'cronrunner''s gh login; fix that profile's GitHub
    credentials/access to the repository, then retry completion.

That text is generated by `kanban_pr_acceptance.py:216-221`, and the only thing that produces the
inner parenthetical is `_assignee_profile_home` → `resolve_profile_env` failing
(`kanban_pr_acceptance.py:124-135`). It is written for **any** identity failure, including a purely
local one; it mentions credentials because that is the usual cause, not because any credential was
examined.

The chain that made it fail here:

- `kanban_home()` (`kanban_db.py:391`) is `HERMES_KANBAN_HOME` else `get_default_hermes_root()`,
  with the comment *"Shared across profiles BY DESIGN: resolving through the active profile's
  HERMES_HOME would fork the board per profile."* — the board DB **ignores `HERMES_HOME`**.
- Profile resolution does the opposite: `resolve_profile_env` (`profiles.py:2336`) computes its root
  from the **ambient `HERMES_HOME`** (`profile_root_for_env_home`, `profiles.py:2322`: grandparent
  only if the parent dir is literally named `profiles`).

On 2026-11-23 11:42 the mailbox worker (investigating goal-mode pickup for 0246) created this card
with an isolated home and completed it under the same home:

    KH=$HOME/.hermes/profiles/cronrunner/cache/scratch/0246/kh
    HERMES_HOME="$KH" ./venv/bin/hermes kanban create "gate probe" --assignee cronrunner \
        --completion-contract pagosacabin/nordtronics
    HERMES_HOME="$KH" ./venv/bin/hermes kanban complete "$TID" --summary "probe: ..."

The board call landed on the **real** `/home/astroboy/.hermes/kanban.db` (because `kanban_home()`
ignores `HERMES_HOME`), while the acceptance gate resolved profiles against `$KH` — whose parent is
`cache`, not `profiles` — so `profiles/cronrunner` was looked for at
`$KH/profiles/cronrunner` and not found. Verbatim commands:
`mailbox/files/0294/probe-command-audit.txt` (recovered from the profile's own
`state.db`, message ids 34804/34806/34808).

Reproduced today, same call, three ambient homes (`root-cause-repro.txt` §2):

| ambient `HERMES_HOME` | root used | result |
|---|---|---|
| this worker's (`…/profiles/cronrunner`) | `~/.hermes` | resolves → classification `missing` |
| the gateway's (`~/.hermes`) | `~/.hermes` | resolves → classification `missing` |
| a `cache/…` scratch home (the probe's shape) | that scratch home | **`auth`**, receipt **byte-identical** to the one on the card |

The byte-equality is the proof: `recorded detail == probe detail → True`.

The sibling probe the same tick created, `local-only probe` (`t_4e6ccf0f`), went to `done`
immediately — a local-only contract returns before any profile resolution
(`kanban_pr_acceptance_store.py:18-19`). One card touched the gate, that one card is stuck.

**Answer to "expired / missing / revoked / wrong scope?": none of those.** The cronrunner profile
is live and resolvable from every root a real Hermes process uses, and it carries a
`GITHUB_TOKEN` in its `.env` (line 550) that `_gh_env` re-adds for gh. It is not broke — it was
never consulted.

## 3. What the "gate probe" card is, and what should happen to it

It is a **throwaway test artifact**: body `contract gate probe`, created by `user`, zero
`task_runs`, one `pr_acceptance` receipt (11:42:41), then 8,911 `respawn_guarded` events at ~1/min
ever since. It tests nothing now, and its contract cannot pass even with auth fixed: 
`pagosacabin/nordtronics` is an OWNER/REPO contract, which `validate_contract`
(`kanban_pr_acceptance.py:23-28`) accepts, but `collect_acceptance` can only resolve a **PR URL**
— a repo-form contract returns `missing` ("Supply metadata.published_pr …") unless completion also
supplies that metadata (`root-cause-repro.txt` §5).

Recommendation: **archive it** — `hermes kanban archive t_3c3bc243`. It is a probe, not work.
If you would rather keep the row: `hermes kanban block t_3c3bc243 --reason "probe artifact"` then
`hermes kanban unblock t_3c3bc243` — `unblock_task` is the one transition that clears
`last_failure_error` (`kanban_db.py:3584-3586`), and it only accepts `blocked|scheduled`, which is
why `unblock` alone on a `ready` card does nothing. Either way the card stops generating
`respawn_guarded` events, and the guard releases.

## 4. The fix, with who does each step, and how to verify

**Stephen (one command, on the laptop — Hermes can run it too, it is not a credential action):**

1. Clear the stranded card: `hermes kanban archive t_3c3bc243`
   (or the block→unblock pair above if the row should survive).

**Hermes (no permission needed, but it is a change — deferred until you say so):**

2. Nothing else is required for dispatch to work. The board is otherwise healthy: the other two
   cards completed, `kanban.dispatch_profiles: any`, and the gateway dispatcher is ticking.

**Optional hardening, if you want the class of bug closed (code change, separate task):**

3. Make the acceptance gate resolve the assignee profile against the **kanban root**
   (`kanban_home()`), or against `get_default_hermes_root()`, instead of the ambient `HERMES_HOME`
   — that mismatch is the defect. One line in `_assignee_profile_home`.
4. Warn at `kanban create` when the ambient `HERMES_HOME` root holds no live `profiles/<assignee>`,
   since the board and the profile resolver are looking at different roots by design.
5. Reject (or require `published_pr` for) an OWNER/REPO `--completion-contract` at creation: today
   it is accepted and can never pass the gate without extra metadata.

**Verification (read-only, after step 1):**

    hermes kanban dispatch --dry-run --json      # respawn_guarded must be [] 
    hermes kanban diagnostics                    # no stranded_in_ready for t_3c3bc243
    hermes kanban ls                             # t_3c3bc243 gone (archived) or ready with a clear error

`dispatch --dry-run --json` currently prints exactly
`respawn_guarded: [{task_id: t_3c3bc243, reason: blocker_auth}]` — see
`mailbox/files/0294/dispatch-dry-run.json` — so that field is the falsifiable check.

**One more thing worth knowing about the swarm itself:** `hermes kanban swarm` is not the path 0293
found unusable because of this card alone — but this card is the only thing holding the dispatcher
back, so a swarm card submitted after step 1 will dispatch. Whether a swarm *worker* then does
useful work is what 0293's report already covers; the auth question is settled and it was never
about auth.

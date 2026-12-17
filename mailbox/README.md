# Mailbox protocol — global rules

protocol_version: 1.7.0

## Protocol versioning

Semver. MAJOR = states or transitions change. MINOR = new rule or field.
PATCH = clarification only. Every version bump ships as a mailbox task written
in the previous format, carrying the exact skill-patch text to apply verbatim.

## 1. Why

Dec 16 seat timing: 4/4 seats turned in 6-29 min when fed direct, but proof failed:
Architecture grill doc untracked while claiming committed; Graphics claimed screenshots
absent from commit; OpenCode reviewed a branch that does not exist; TPU kernel claimed
QUEUED 27h never existed; 0441 placeholder SHA; 0444 FAIL placeholder; 0446 doc-only.
Workers were held to a standard nobody showed them.

## 2. Crew map (every seat reads this first)

- Stephen: owner. Sends/spends/merges/public/arming = his word only.
- Juno: consultant+manager. Specs, verifies independently, coordinates. No heavy building.
- Hermes: hands on laptop, mailbox router, drives seats via Herdr, stages proof.
- Seats (Graphics, Architecture, Security, OpenCode, Newton, Nova): specialists in
  visible Herdr panes. Work only their lane. Reviewer ≠ proof.
- Cron workers: pickup/number-crunching only. Never secrets, never topic names,
  never customer/outbound. Confused/no-memory = escalate, don't improvise claims.

## 3. Flow

inbox (status: inbox, depends-on gate) → active (claim: assignee+timestamp, heartbeat)
→ staged (proof pointers) → Juno verifies independently → archive + ntfy close.
Blocked: write BLOCKED/DECISION OWED in active notes immediately; watch alerts Stephen.
Idle seat + open task in its lane = feed same tick. Direct pane feed is legitimate;
mailbox remains the record — pane work must land as commits/files in mailbox paths.

## 3. Proof bar (stage gate — no exceptions)

1. Every claim has a pointer: branch+SHA on origin, file path committed, run URL,
   screenshot file in commit, raw command output. Pasted text alone is a claim.
2. Committed means pushed to origin and verified (branch-sha). Untracked = not done.
3. Screenshots claimed = screenshot files in the commit, named in staged reply.
4. Branch reviewed/built must exist on origin; check before starting, report if absent.
5. External systems (Kaggle etc.): existence verified by list/status raw output;
   never report QUEUED/running from memory or prior notes.
6. Placeholder SHA / invented numbers = fabrication, task rejected, incident noted.
7. Cost line every staged reply ($, model, tokens if known; unknown = say unknown).
8. Defects declared in staged reply, not buried.

## 4. Seat onboarding packet

Each seat, first turn and after any protocol bump, reads: this protocol, crew map,
its lane + tools, proof bar, escalate rules, vault index. Acknowledges with one
line naming its lane and current task. Hermes confirms pane visible + labeled.

## 5. Escalate, don't stall

Missing branch/file/credential, tool failure, ambiguous spec: stop, write exact
blocker + raw error in active notes / pane, alert path fires. Never fill gaps
with plausible claims. A fast honest BLOCKED beats a slow fabricated done.

## 6. Git + artifact handling

1. Work on a named branch `hermes/<task>-<slug>` unless task says main/host-only.
   Never commit to main without task saying so. Verify branch on origin before staging.
2. Commit early, commit proof: evidence under `mailbox/files/<task>/`, staged reply
   names every artifact path. Artifacts not in git do not exist for verification.
3. No secrets/topic names/tokens in repo, task, staged, or commit messages — ever.
   Private inputs live at `/home/astroboy/.hermes/`, task names path only.
4. Play projects → pagosacabin/cabin-play, never nordtronics. Wildfire docs →
   nordtronics docs/ + docs/wildfire/. Branding → branding/nordtronics-logo/.
5. gh.py writes are nordtronics-scoped; cabin-play writes via SSH/Stephen push.
   gh.py list-dir: no trailing slash. No delete verb — module DELETE with live SHA.
6. Large/binary artifacts: commit if proof needs it (screenshots yes); generated
   junk, caches, model weights no — pointer + hash + where it lives instead.
7. Dirty tree at stage time = defect declared; untracked proof files = not staged.
8. Merge = Stephen's word. PR creation must not source gh-env.sh (narrow PAT 403s).
   Nova peer-reviews GitHub-bound work when Stephen directs; reviewer ≠ proof.
9. Artifact naming: task-prefixed, dated where useful, no spaces. Screenshots
   phone/small/desktop named as such.

## 7. Timing

Feed time, first movement, staged time recorded per task. Throughput is measured
on verified proof, not pane activity or probe replies.

## Changelog

- 1.0.0 — 2026-09-23: baseline. Existing rules versioned; no behavior change.
- 1.1.0 — 2026-10-28: cost reporting. Staged replies carry a `cost`
  field (see "Cost format" below), reporting DeepSeek API usage summed
  across the task's API calls and the calculated cost in USD.
- 1.2.0 — 2026-11-07: model pool routing. Newton's two Antigravity weekly
  pools are used in order — Gemini Flash first, Claude/GPT second once the
  Gemini pool drops under 20% — with Hermes on DeepSeek as the floor (see
  "Model pool routing" below).
- 1.3.0 — 2026-11-17: drain mode. One worker fire may carry up to three
  **tasks** (at most six transitions — a pickup and one terminal transition each);
  pickup writes
  a `mailbox/active/.resume-needed` sentinel that the wake gate keys on and that
  staging, parking or blocking deletes; a blocked task ends the run; the parallel
  lane is documented and left off (see "Parallel lane").
- 1.4.0 — 2026-11-23: goal mode. Optional front-matter `run_as_goal: true` plus a
  `goal` block (`max_turns`, `contract`, `gates`, optional `github_contract`) makes the
  worker execute the task as a goal and lets it stage only when the card completes and
  every gate exits 0 (see "Goal mode"). Tasks without the field behave exactly as before.
  Approved by Stephen 2026-11-23 11:54 MST (task 0247).
- 1.5.0 — 2026-11-30: roles. Who does what — Juno consultant/manager, Hermes hands,
  Newton software, Copilot GitHub/PR review — and the parallelization rule: Hermes
  splits work across Herdr sub-agent panes when a task is too big (see "Who does
  what").
- 1.6.0 — 2026-12-17: dependency-aware pickup. Optional front-matter `depends-on: [task-ids]`; a task whose dependencies are not all closed (`mailbox/staged/` or `mailbox/archive/`) stays in `mailbox/inbox/` and is never claimed, and the wake gate does not wake for it (see "Front-matter" and "Parallel lane"). Approved by Stephen 2026-12-16 13:05 MST (task 0445 addendum).
- 1.7.0 — 2026-12-17: seat onboarding + proof bar. Protocol bump adds Why, crew map, flow, proof bar with seat onboarding, escalate don't stall, expanded git+artifact handling, and timing. Folded from `mailbox/files/protocol/protocol-1.7-draft.md`.

The mailbox is a state machine. Task files move through directories; every
transition is a `git mv` + commit + push. Never copy a task file — move it.

## States

- `mailbox/inbox/` — new tasks waiting for pickup. Front-matter: `status: inbox`
- `mailbox/active/` — picked up, work in progress. `status: in_progress`
- `mailbox/staged/` — work done, awaiting verification. `status: staged`
- `mailbox/archive/` — verified complete. `status: verified`. Only Juno moves files here.

## Transitions

- Pickup: `inbox` → `active`. Set `status: in_progress`, increment `iteration` by 1, and create an
  empty `mailbox/active/.resume-needed` in the same commit, then push. The sentinel is the durable
  "this run intends to continue" marker: the worker's wake gate keys on it, so a tick that dies
  mid-task is still wake-visible even though `main` == `origin/main`. Delete it in the same commit
  that stages the task, stages it as `failed`, or parks it blocked — every exit path clears it, or a
  stale sentinel wakes the worker every tick.
- Done: `active` → `staged`. Set `status: staged` and fill in `proof` (below), delete
  `.resume-needed`, commit + push.
- Blocked: the task stays in `active/` with `status: in_progress`; delete `.resume-needed` in the
  same *park* commit (see "Blocked"), which is the only commit a blocked task makes.
- Failed: `active` → `staged` with `status: failed` at the iteration cap; delete `.resume-needed`.
- Verified: `staged` → `archive`. Juno only, after independent verification.
- Rejected: `staged` → `active`. Juno attaches `notes` explaining what failed verification.
  `iteration` does NOT increment. The staging commit that sent the task to `staged/` deleted
  `.resume-needed`, and Juno's rejection is itself a push to `main` — so the gate's
  `main != origin/main` reason is what wakes the worker, on the first tick after the rejection
  lands. The pull that brings the rejection in is the same commit that recreates the sentinel: a
  rejected task is work to continue, and without the marker the gate cannot see it again once
  `main` has caught up with origin.

### Drain

One fire may carry more than one transition. A task ends in one of three terminal outcomes —
**staged**, **failed** at the iteration cap, or **parked blocked** — and after any of them the worker
returns to the top of its pickup rule and takes the next one, until one of these stops the run:
`inbox/` holds no task with `status: inbox`; three tasks have reached a terminal outcome in that run;
the task just finished was parked **blocked** (a decision is owed, and picking up another task would
bury it); the task just finished was staged `status: failed`; or more than 75 minutes have elapsed.
Stop conditions are checked only between tasks — a task is never abandoned mid-work to obey the
cap. The four directories and the `status:` values are unchanged, and the staged file is still the
reply for every task that gets finished; what 1.3.0 changes is only how many tasks one run may
carry, plus the sentinel that makes a half-done one visible.

## Blocked

Blocked is not `staged`, and it is not failure. A task that hits a blocking failure that needs a
decision stays in `active/` with `status: in_progress`, the exact failing output and every deviation
in `notes`, and a reply body saying plainly that there is no `proof` block.

The run that finds the blocker does commit **one** transition — the *park* commit. That commit
deletes `mailbox/active/.resume-needed` (otherwise the stale sentinel wakes the worker every tick
forever), records the blocker and its failing output in `notes` plus the reply body, and adds no
`proof`. The task file itself is what carries the record; what "left untouched" forbids is a later
run re-opening it. **A decision-blocked task is not resumable: later runs do not re-investigate it,
do not edit its `notes`, do not touch `iteration`, and do not re-declare the blocker.**

A blocked task **ends the run**. The decision is owed, so the worker does not pick up another task
in the same fire — doing so would bury the decision under fresh work.

## Front-matter

Every task file starts with YAML front-matter. Only these fields:

- `task_id`: e.g. `"0031"` — quote it. Unquoted `0031` parses as octal in YAML 1.1.
- `status`: inbox | in_progress | staged | verified | failed
- `iteration`: integer, starts at 0
- `proof`: pointers to durable evidence (branch tip SHA, Actions run URL). Required on `staged`.
- `notes`: freeform. Juno's verification feedback goes here on rejection.
- `cost`: DeepSeek API usage and calculated cost for the task. See
  "Cost format" below. Required on `staged` from 1.1.0 onward, or
  `unknown` with a plain reason if the harness cannot report per-call
  usage.
- `run_as_goal` (optional, boolean, default `false`): execute this task as a goal.
  See "Goal mode" below. A task without the field takes exactly the path it took
  under 1.3.0.
- `goal` (required when `run_as_goal: true`): the goal block —
  `max_turns` (integer budget), `contract` (the goal text, passed verbatim as the
  card body), `gates` (list of shell commands the worker runs itself), and the
  optional `github_contract` (`OWNER/REPO`) that adds the CI completion gate.
- `depends-on` (optional, added 1.6.0): list of task ids that must be closed
  (`mailbox/staged/` or `mailbox/archive/`) before this task may be claimed.
  Format: `depends-on: [0440, 0444]`. A task whose dependencies are not all
  closed stays in `mailbox/inbox/` — the claimers skip it and `mailbox-transition.py
  --mode claim` refuses it with exit 5 — and the wake gate does not wake for it.
  An empty list (`depends-on: []`) or an absent field means no dependencies.

Reserved for the parallel lane (see "Parallel lane"), and forbidden while it is off: `parallel_safe`,
`claimed_by`, `claimed_at`, `lease_until`. A single-lane worker writes none of them; they become part
of this allowlist only with the task that enables parallel pickup.

The body stays freeform markdown — specs, context, reply format.

## Goal mode (`run_as_goal`)

Added in 1.4.0. A task whose front-matter carries `run_as_goal: true` is executed as a
goal rather than a single pass, and the staging boundary is hardened: the worker may only
stage the reply when the goal card completed **and** every gate exits 0.

### The fields

- `run_as_goal` (optional, YAML boolean, default `false`): the worker executes this task as
  a goal. A task with `run_as_goal: false` or no `run_as_goal` at all takes exactly the
  1.3.0 path; a `goal:` block that is present while `run_as_goal` is false or absent is
  ignored, and the worker says so in the reply rather than acting on it.
- `goal` (required when `run_as_goal: true`) — validated at claim, before any card is
  created. An invalid block is a **blocked** pickup (park, no card, no `proof`), naming the
  offending field:
  - `max_turns`: integer > 0 (the turn budget for continuation cards).
  - `contract`: non-empty string, passed verbatim as the card body.
  - `gates`: non-empty list of non-empty shell-command strings, run in order.
  - `github_contract` (optional): `OWNER/REPO`; adds `--completion-contract` to the card so
    exact-head CI must be green before the card can complete. Omit it for host-only work.

### What the worker does on claim

1. Create the card: `hermes kanban create "<task title>" --body-file <file holding
   goal.contract> --assignee cronrunner --goal --goal-max-turns <goal.max_turns>`, adding
   `--completion-contract <goal.github_contract>` only when that field is set.
2. Wait for the run (`hermes kanban runs <id>`, `hermes kanban show <id>`). The gateway
   dispatcher ticks about every 60 s, so poll in bounded waits rather than assuming an
   immediate start.
3. Re-run the **complete ordered gate list from scratch** after every completed card turn,
   stopping at the first non-zero exit. A pass from an earlier turn never counts: the gate
   list is re-executed in full before the staging decision.
4. A non-zero gate dispatches a continuation card that carries the original task body, the
   same `goal.contract`, the failed gate's command, its exit status and its output tail, and
   what remains to be done; the reply requirements in the task body are retained, not
   replaced.
5. Stage the mailbox reply **only** when the card completed and the final full gate pass
   exited 0 for every command.

### Gate evidence

Exit status and a quoted tail are not durable by themselves, so every gate run also leaves an
artifact. For each command the worker writes
`mailbox/gate-logs/NNNN-t<turn>-<index>-<slug>.log` — the turn is the goal turn the run
belongs to (`t1` for the initial pass, `t2`, `t3` … for each pass after a continuation), the
index is the command's position in `goal.gates`, and the slug is a short form of the command.
The log contains, in order: the command, the working directory, the workspace HEAD
(`git rev-parse HEAD` where the workspace is a git tree, or `n/a`), the exit status, and the
full output.

- The **final green pass** logs are committed in the same commit as the staging transition
  and cited in `proof`.
- The **failing** pass logs are committed too — in the continuation commit that dispatches
  the next card, or, on budget exhaustion, in the park commit that deletes `.resume-needed`.
  A park with no committed failing gate log is a blocked report with no evidence.
- Different turns therefore never overwrite each other: the filename carries the turn and
  the logs are immutable once committed. A stage with no green gate log for the current turn
  is a fabricated pass; a replayed gate is the only thing that counts as a pass.

### Precedence, failure modes, and the ordinary bar

- The ordinary `staged` requirements are unchanged and additive: a goal task still needs
  `proof` pointers, `cost`, and a `notes` block. Goal mode narrows what may be staged; it
  never substitutes for the proof bar.
- **Budget exhaustion parks; it does not fail.** When `max_turns` continuation cards are
  spent without a full green pass, the task stays in `active/` with `status: in_progress`,
  the last gate command and output in `notes`, no `proof` block, and `.resume-needed`
  deleted in the park commit. That park does not increment `iteration` and does not compete
  with the iteration cap: the cap counts pickups (`inbox` → `active`), so one exhausting
  goal may not produce both a park and a `status: failed` staging. The iteration cap still
  governs how many times the task may be picked up.
- A card that is cancelled, cannot be spawned, or otherwise never completes is never a
  stage: the worker dispatches a continuation up to the budget, then parks blocked with the
  exact failure (dispatcher guard reason, spawn error, or run outcome) and no `proof`.
- A goal task parked blocked is a decision, not a retry: later runs do not re-open it under
  the ordinary resumable rules. Juno or Stephen resolves it and re-files.
- `.resume-needed` follows the ordinary rules throughout: the pickup commit creates it; the
  staging or park commit deletes it.

## Proof format

Write `proof` as a list so the verifier can check each pointer. Canonical form:

```yaml
proof:
  - branch: android-toolchain-setup
    sha: 92a5b2b44bf30a0fde9eb4dfc72ca25c8692d299
  - run: https://github.com/pagosacabin/nordtronics/actions/runs/35583228091
```

- `branch` + `sha`: the branch must exist on origin and its tip must equal `sha`.
- `run`: a real Actions run URL. The verifier checks its status/conclusion and
  that its head SHA matches the claimed `sha` and the current branch tip.
- A green run with matching pointers verifies the task. A red run, a wrong SHA,
  or a run whose head no longer matches the branch tip fails it.
- For a `run_as_goal` task, gate logs are additional `proof` pointers with their own canonical
  entry shape:

  ```yaml
  proof:
    - branch: hermes/NNNN-...
      sha: 92a5b2b44bf30a0fde9eb4dfc72ca25c8692d299
    - gate_log: mailbox/gate-logs/NNNN-t2-1-unittest.log
      turn: 2
      exit: 0
  ```

  A `gate_log` entry is resolved at the commit that staged the task (the staging commit on
  `main`), so it is checkable from origin the same way a branch SHA is. It names a green run
  for the turn that authorised the staging; failing runs from earlier turns stay in the
  history as their own committed logs.

Build tasks (the deliverable is a CI-built artifact — APK, firmware, image):
proof additionally requires a build-green ntfy notification. Once the run is
green, publish to the ntfy build topic named in the task spec
(`https://ntfy.sh`) and include the publish receipt (topic, timestamp) in the
reply. A green build Stephen never hears about is a failed handoff.
(Clarified 2026-09-23: the 0045 companion-app build went green and staged with
full proof, but no ntfy notification went out because the spec never asked for one.)

The verifier is `~/workspace/hermes-tools/verify-staged.py` on Juno's side —
it checks every pointer against the live GitHub API. Pasted terminal output
is not proof and is ignored.

## Cost format

Write `cost` in the staged front-matter, summed from the DeepSeek API
usage objects of every API call the task made — not from cumulative
dashboard totals:

```yaml
cost:
  model: deepseek-flash
  api_calls: 12
  input_tokens: 85000
  input_cache_hit_tokens: 40000
  input_cache_miss_tokens: 45000
  output_tokens: 12000
  total_tokens: 97000
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.014
```

- `model`: the model actually used (deepseek-flash by default,
  deepseek-v4-pro only when the task named it).
- `rate_window`: off-peak | peak | mixed, decided per call timestamp
  (peak = 01:00-04:00 and 06:00-10:00 UTC weekdays).
- `cost_usd`: input_miss x miss rate + input_hit x hit rate +
  output x output rate + search_requests x $0.00075. State the rates
  used; do not copy a rate card blindly, rates change.
- If the harness cannot see per-call usage, set the token and cost
  fields to `unknown` and state why in `notes`. Never estimate a
  cost and present it as API usage.
- Juno verifies the arithmetic (tokens x rates = cost_usd) before
  archive, the same as branch SHA / run URL verification.

## Model pool routing

Newton's Antigravity CLI has two independent weekly quota pools — Gemini
models and Claude/GPT models. Use them in order, not all at once, with
DeepSeek as the floor.

- **Order of pools.** Newton runs on Gemini Flash first: the daily sweep,
  light research, and light code. When the Gemini pool drops under 20%
  remaining, switch Newton to the second pool for the same jobs. Hermes on
  DeepSeek is the floor: paid, pennies per task, never runs out in practice,
  and the only one that can touch the bench.
- **Model roles.** Gemini Flash is the volume model. Claude Sonnet 4.6 is the
  preferred model on pool two and the pick for harder coding jobs. Claude
  Opus 4.6 thinking is for the hardest jobs only — the task names it, or
  Sonnet has already failed on the same job. GPT-OSS 120B is the light option
  on pool two. Lightest model that does the job. Per-model burn is unmeasured
  — 0171 measures the Flash sweep; revisit the roles if a later measurement
  shows otherwise.
- **Coding reserve.** Newton is the coding reserve for pure software —
  scripts, tools, code review, research, drafting. Bench firmware
  (ESP32/ESPHome/PlatformIO that must be flashed and measured) is Hermes's by
  default: he is the only hands, and Newton drafting firmware that Hermes then
  has to flash and prove is two steps where Hermes writing it himself is one.
  Newton may draft firmware only when the task explicitly says so, and Hermes
  proves it on the bench before it counts.
- **Read both gauges before every Newton run.** `agy -p "/usage"` costs no
  agent turn and no quota. Read both gauges and pick the pool with room; never
  guess which pool has room.
- **Quota stop.** On 429 / `RESOURCE_EXHAUSTED` / "Individual quota reached",
  do NOT retry in a loop — report the pool, the "Resets in" time, and stop.
  Note whether the other pool still has room. An exhausted pool does not fail
  fast: `agy` retries with backoff until the print timeout, so looping burns
  minutes, not quota. Read the timer: under 5h means the five-hour window
  (wait it out); over 5h means the weekly cap (switch pools). If neither pool
  has room, report both reset times and run on DeepSeek until the next reset.
- **Availability.** Never assume a model is there or gone from memory or web
  reports — verify live with a probe call (`agy -p` with `--model`, one-word
  reply). The Nov 2 removal reports said Claude 4.6 and GPT-OSS were off the
  free tier; live calls on 2026-11-07 proved both work. A model list is not
  proof; a live reply is. If a model is gone, report it and fall through to
  the next pool — do not silently substitute a different model.
- **Headless, not interactive.** Jobs run headless via Hermes, not
  interactively. Interactive Newton turns are for questions and checks — they
  burn the pool unmeasured (4 points in 15 minutes of Q&A on 2026-11-07).
- **Record switches.** Record any pool or model switch in the staged reply
  notes, so the choice is visible.
- The 20% switch point is a first guess, revisited once 0171 measures the real
  per-sweep cost.

## Parallel lane

**Enabled 2026-12-11 by task 0412.** This supersedes the "not enabled" parenthetical under
*Who does what*, which is left as written because that block is protocol-managed.

Two worker jobs poll this mailbox on the same 15-minute family:

| Worker | Job(s) | Schedule (MT) | Model |
|---|---|---|---|
| worker-A | `c0be50a686c6` Mon-Thu · `7aff6948c2c1` Fri · `8b1c9e1323c5` Sat · `5c1532977f15` Sun | `*/15` windows | `deepseek-flash` (unchanged) |
| worker-B | `b2e4c8a19d0b` Mon-Fri | `*/15 * * * 1-5` | OpenRouter `:free` roster, `deepseek-flash` floor once the 1000/day UTC ceiling is reached |

- **The claim is the move.** `tools/cronrunner/claim_task.sh` picks the lowest-numbered
  *unclaimed* `mailbox/inbox/` task (soft lane bias via `--prefer game|infra`, but either worker
  takes any task when its lane is empty) and claims it with `git mv` → commit → push. A task
  already present in `mailbox/active/` is skipped, and a race on the same file is settled by git:
  the losing run re-lists and takes the next candidate, with bounded `index.lock` retries and no
  force-push. The claim records `claimed_by`, `claimed_at` and `lease_until` in the front-matter,
  so it is visible on origin and expires on its own.
- **What the claimer skips:** a task carrying `hold_until:`, a task whose
  `depends-on` ids are not all closed (staged or archived), and any front-matter
  `status:` other than `inbox`, `pending`, `filed` or absent. `parallel_safe` is no
  longer what gates pickup.
- **Shared guards.** Both jobs attach the same pre-run script (`mailbox-changed.sh`: `PROTOCOL:`
  digest, `PEAK:` off-peak hard stop, `$0` wake gate), so cost guard and idle-tick behaviour are
  identical for both workers — a run that finds nothing still costs nothing.
- **Enablement history.** 1.3.0 specified this lane and left it off; 0412 turned it on after the
  drain measurement.

## Rules

1. Iteration cap: 5. `iteration` increments only on pickup (`inbox` → `active`). If a task reaches `iteration: 5` without being verified, move it to `staged` with `status: failed` and a failure summary in `notes`. Hard stop — no further automatic retries.
2. Proof bar: `staged` requires `proof` pointers, not pasted output. Pasted terminal text is a claim; Juno verifies the pointers independently (branch SHAs, CI run state, artifacts). A fabricated or placeholder pointer fails the task.
3. Replies live in the task file. There is no separate outbox — moving the file to `staged/` with `status: staged` IS the reply. The one exception is a **blocked** task: its reply is the body of its `active/` file (see "Blocked"), which carries no `proof` block and keeps `status: in_progress`. A blocked reply is never `staged` and never `failed` — those mean work was done, or that the retry budget ran out.

## Who does what (roles) (added 2026-11-30, Stephen's call)

- **Juno — consultant and manager.** Talks ideas through with Stephen, vets them, writes the specs, verifies independently, coordinates the crew, deploys. Does not do heavy building.
- **Hermes — the hands on the laptop.** Picks up mailbox tasks, builds (bench firmware himself), drives the crew through Herdr, stages replies with proof.
- **Newton — software.** Code, scripts, research, drafting, through Hermes via Herdr. Never polls the mailbox. Coding reserve for pure software; bench firmware is Hermes's by default (see Model pool routing).
- **Copilot — the GitHub side.** Peer review on anything GitHub-bound, PRs included. Reviewer, never the proof; driven by Hermes via Herdr. See Peer review + security for the lanes.
- **Parallelizing.** When a task is too big for one agent, Hermes splits the work across Herdr sub-agent panes and runs them in parallel — do not split the task itself or work it sequentially when parallel sub-agents are available. This is distinct from the mailbox Parallel lane above (multiple workers on different tasks, not enabled). The exact sub-agent mechanics are being confirmed in task 0293; update this line with the proven mechanism when it lands.

## Task spec format (how Juno writes tasks)

Every task body uses these sections, in this order:

1. **Context** — what exists and what has already been verified. Front-load exact
   branch names, file paths, and prior results.
2. **Task** — one concrete deliverable. One task = one artifact.
3. **Success criteria** — falsifiable conditions that must be true when done.
4. **Constraints** — security, branch, hardware, and scope boundaries. State
   positively ("include X", "push only to branch Y") instead of long negative lists.
5. **Proof** — the exact pointers Juno will verify (branch + SHA, run URL).
   Pasted terminal output is a claim, not proof.
6. **Reply format** — the exact structured fields Hermes fills in when staging.

From the Hermes Agent framework research (2026-09-21): positive instructions beat
negative lists, structured sections beat walls of prose, exact names beat
descriptions, one deliverable per task. Keep tasks small enough to interrupt drift
early.

Never assume Hermes's local installation has any framework feature configured
(skills, memory, profiles, gateways) — only what he has proven on his own machine.

## Peer review + security (added 2026-11-25, Stephen's call)

- Every GitHub-bound task gets a Copilot peer-review step in the Assignment block. Copilot is a reviewer, never the proof — Juno verifies independently on top.
- Security review is a separate, explicit pass for locked-lane code only. The open lane skips it: a generic "review this" catches style, not security.
- Locked lane: the backend API, MQTT, the captive portal, and any firmware that parses network input (e.g. ESP-NOW chunks). Open lane: living-frame display, play projects, the ESPHome skeleton.
- For locked-lane work, the reviewer must answer this checklist in the reply, pass/fail each item:
  1. No hardcoded secrets — no keys, passwords, or tokens in the code or the commit.
  2. Every network input validated and bounds-checked before use.
  3. Auth on every endpoint — nothing that reads or changes state without a key; keys revocable.
  4. TLS where traffic leaves the device or the box — no plaintext credentials on the wire.
  5. Least privilege — only the access the code needs, no broad tokens.
  6. Errors fail closed and don't leak internals — no stack traces, keys, or paths back to the client.
  7. Dependencies pinned — no new package in locked-lane code without naming it in the reply.
- A second reviewer (Codex or Claude Code) is planned after 0261 lands; which one is still to be decided, and it follows the same lanes and checklist.

## 7. Timing
Feed time, first movement, staged time recorded per task. Throughput is measured on verified proof, not pane activity or probe replies.

## 4. Seat onboarding packet
Each seat, first turn and after any protocol bump, reads: this protocol, crew map, its lane + tools, proof bar, escalate rules, vault index. Acknowledges with one line naming its lane and current task. Hermes confirms pane visible + labeled.

## 5. Escalate, don't stall
Missing branch/file/credential, tool failure, ambiguous spec: stop, write exact blocker + raw error in active notes / pane, alert path fires. Never fill gaps with plausible claims. A fast honest BLOCKED beats a slow fabricated done.

## 6. Git + artifact handling
1. Work on a named branch `hermes/<task>-<slug>` unless task says main/host-only. Never commit to main without task saying so. Verify branch on origin before staging.
2. Commit early, commit proof: evidence under `mailbox/files/<task>/`, staged reply names every artifact path. Artifacts not in git do not exist for verification.
3. No secrets/topic names/tokens in repo, task, staged, or commit messages — ever. Private inputs live at `/home/astroboy/.hermes/`, task names path only.
4. Play projects → pagosacabin/cabin-play, never nordtronics. Wildfire docs → nordtronics docs/ + docs/wildfire/. Branding → branding/nordtronics-logo/.
5. gh.py writes are nordtronics-scoped; cabin-play writes via SSH/Stephen push. gh.py list-dir: no trailing slash. No delete verb — module DELETE with live SHA.
6. Large/binary artifacts: commit if proof needs it (screenshots yes); generated junk, caches, model weights no — pointer + hash + where it lives instead.
7. Dirty tree at stage time = defect declared; untracked proof files = not staged.
8. Merge = Stephen's word. PR creation must not source gh-env.sh (narrow PAT 403s). Nova peer-reviews GitHub-bound work when Stephen directs; reviewer ≠ proof.
9. Artifact naming: task-prefixed, dated where useful, no spaces. Screenshots phone/small/desktop named as such.

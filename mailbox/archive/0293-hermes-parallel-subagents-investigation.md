---
task_id: "0293"
status: verified
iteration: 2
proof:
  branch: none
  sha: none
  run: none
  branch_reason: >-
    This task is a read-only investigation: no code changed, no branch was created and
    no CI run can exist. The proof is the report in this reply plus the evidence files
    in mailbox/files/0293/ (herdr-kanban-commands.txt and parallelization-report.md).
  files: []
  files_reason: >-
    No repository file changed. The two evidence files added are the reply's proof
    pointers, not deliverables under test.
  evidence:
    - mailbox/files/0293/parallelization-report.md
    - mailbox/files/0293/herdr-kanban-commands.txt
notes: |
  DONE — read-only investigation, staged. Four questions answered in the body; the
  full report with the command output is mailbox/files/0293/parallelization-report.md.

  SHORT ANSWER: two mechanisms exist. (a) Herdr panes via `hc` are live and scriptable
  (hc run --bg / send / wait / read / exec; templates copilot-review and vault-answer;
  live panes t3, t17 copilot [status: error], t19 agy, t1c/t1f "Hermes 2", t1n
  antigravity) — that is how Copilot and Newton are already driven, so parallel agents
  ARE possible today by running one agent per pane. (b) `hermes kanban swarm` exists
  (parallel workers -> verifier -> synthesizer) and has run here once (card
  t_4b8e59ff, 0248, 2026-11-23 12:12->12:13), but it is NOT usable right now:
  `hermes kanban ls` shows t_3c3bc243 "gate probe" ready 171.8 h with no worker and
  `hermes kanban dispatch --dry-run --json` returns
  respawn_guarded [{task_id: t_3c3bc243, reason: "blocker_auth"}], which
  `hermes kanban diagnostics` flags as critical stranded_in_ready. So a swarm card would
  sit ready forever until that auth blocker is fixed.

  KNOWLEDGE: Hermes knew Herdr was a router (0292's notes record live checks of both
  builder routes: Newton 0% on both pools, Copilot pane quota error) but nothing in 0292's
  notes, the staged 0292a reply or the mailbox skill mentions parallel sub-agents —
  `grep -ci 'parallel|sub-agent|subagent'` returns 0 on both task files. He did not
  consider it, and protocol 1.5.0 (which now requires it for oversized tasks) landed
  today, after 0292.

  WHY NOT: no rule or habit; both named agent routes were out of quota, so a "parallel"
  split would have been N DeepSeek workers; the task's three files are two
  implementations of the same rules in two languages, so parallel edits collide unless
  the split is by file; N panes need N supervision loops inside one cron tick; and the
  kanban worker path is broken (above).

  COST: Stephen's "a bit more in the moment, about the same total" holds. Measured
  context: a full-file review prompt for 0292b-sized work was 55,258 tokens, a diff-only
  pass 13,309. Three workers at ~30k input each ~ 90k input ~ $0.014 at DeepSeek flash
  miss rates ($0.15/M in, $0.60/M out); the same files must be read either way, so the
  extra is duplicated spec/context. Parallel buys wall-clock and costs merge supervision.

  RECOMMENDATION: split by file (engine / page / docs), one agent per Herdr pane, Hermes
  as the single writer and merger, and fix the kanban blocker_auth before relying on
  swarm. 0292c is the first good candidate. Bench firmware stays single-agent.

  No code, no task filed, no live service touched, no pane typed into.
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
  unknown_reason: >-
    The cron harness does not expose per-call API usage to the agent, so token counts and
    cost are recorded as unknown rather than estimated.
---


# 0293 — Investigate: why wasn't 0292 parallelized across Hermes sub-agents?

## Assignment

- Hermes investigates himself — this is a question about his own capabilities and decisions, not a software build, so it stays with Hermes; do not route it to Newton. Stage the reply with the report and evidence.

## Context

- Task 0292 (Pocket Conquest v1.1) was split into 0292a/b/c because Hermes reported it did not fit one task. He delivered engine increment 1 (7×7 board + town growth) on branch `hermes/0292-v11-board-growth` @ 8a96d7e and blocked on the split. Stephen approved the split.
- Stephen's point (2026-11-30): Hermes has the ability to split himself off into other agent sub-agents — especially with Herdr — and parallelize tasks. Stephen is not sure Hermes knows that. Parallelizing costs a bit more in the moment, but the total requests should be about the same.
- Known facts on Juno's side (verify, do not assume): the live Herdr manager (herdr-core 0.1.22) has a crew space with panes named Hermes, Copilot, Hermes 2, Antigravity; Hermes routes software steps to Newton via Herdr; Newton's pools were at 0% (reset Dec 4) and the Copilot pane was in quota error during 0292. Juno does not know whether Hermes can spawn or drive parallel Hermes sub-agents, or whether he knew about it during 0292.

## Task

Investigate (read-only — no code changes, no new tasks filed, no live services touched) and report:

1. Capability: can Hermes run parallel sub-agents via Herdr on his machine (e.g. the Hermes 2 pane, or spawning new panes)? Describe the mechanism exactly as it exists — what is proven on his machine, not what the docs say in general. Name the commands or Herdr operations involved.
2. Knowledge: did Hermes know about this capability when he worked 0292? Did he consider parallelizing it?
3. Why not: why didn't he parallelize 0292 — what blocked it (capability gap, cost, coordination/merge conflicts between parallel branches, the worker-cycle model, something else)? Be specific.
4. Cost and mechanics: what would it take to parallelize a task like 0292 — the mechanics, and the cost in DeepSeek requests (Stephen's understanding is that parallel costs a bit more in the moment but roughly the same total; confirm or correct that with numbers if you can).

## Success criteria

- A written report answering all four questions, staged as the reply, with evidence pointers (Herdr state, pane list, any docs or logs consulted).
- No code changes, no new tasks filed, no live services touched.

## Constraints

- Read-only investigation. No building, no filing, no deploys.
- Cost: DeepSeek flash, thinking disabled. No new paid services.
- Secrets never go in task files or staged replies.
- Do not assume what the local installation has — only what is proven on the machine.

## Proof

- The report in the staged reply plus the evidence files in `mailbox/files/0293/`.

## Reply format

- Staged reply: the four answers in order, each with its evidence pointer, plus any recommendation for how parallelization should work next time.

## Answers

**1. Capability — what is proven on this machine.** Two mechanisms, only one live.
(a) Herdr panes: `hc run <cmd|template> [task] --bg`, `hc send`, `hc keys`, `hc wait`,
`hc read`, `hc exec` — every pane survives detach, so N agents run at once with no shared
state. `hc ls` right now: t3 zsh (crew/Hermes), t17 copilot `status: error` (quota), t19
agy, t1c/t1f "Hermes 2", t1n antigravity, t3m/t3n repo shells. Templates: `copilot-review`,
`vault-answer`. This is the mechanism Copilot review and Newton builds already use.
(b) `hermes kanban swarm "<goal>" --worker P:TITLE --verifier V --synthesizer S` — parallel
worker cards plus verifier and synthesizer, each in an isolated workspace. It has run here:
card `t_4b8e59ff` (0248) created 2026-11-23 12:12, completed 12:13. **It is not dispatching
today**: `t_3c3bc243` "gate probe" has been `ready` for 171.8 h, and
`hermes kanban dispatch --dry-run --json` returns
`respawn_guarded: [{task_id: "t_3c3bc243", reason: "blocker_auth"}]`; `hermes kanban
diagnostics` calls it `critical stranded_in_ready`. So the swarm path needs that auth fix
before it can carry a task.

**2. Knowledge.** He knew Herdr was a router — 0292's notes record live quota checks of both
builder routes (Newton 0% / 0%, Copilot pane error) — but he did not consider parallel
Hermes sub-agents: `grep -ci 'parallel|sub-agent|subagent'` is **0** on both
`mailbox/active/0292-…` and `mailbox/staged/0292a-…`. Protocol 1.5.0, which now says to split
oversized work across Herdr panes, landed today, after 0292 was worked.

**3. Why not.** No rule and no habit (one claim / one worker / one tick); both named agent
routes were out of quota, so a parallel split would have been N DeepSeek workers; 0292's
three files are two implementations of the same rules in two languages, so parallel edits
collide unless the split is by file; N panes need N supervision loops inside one cron tick;
and the kanban worker path is broken (above).

**4. Cost and mechanics.** Split by file — worker A the Python engine, worker B the page,
worker C the docs — with the rule text given verbatim to each and the other files declared
off-limits; drive them with `hc run --bg` per pane, `hc wait` with deadlines, `hc read` each,
and let Hermes be the single writer/merger and run the one proof that matters. Money:
a 0292b-sized full-file review prompt measured 55,258 tokens this session (a diff-only pass,
13,309); three workers at ~30k input ≈ 90k tokens ≈ $0.014 at DeepSeek flash rates. Roughly
the same total, because the same files are read either way — parallel buys wall-clock and
costs merge supervision. 0292c is the first good candidate; bench firmware stays
single-agent.

Full report and raw command output: `mailbox/files/0293/parallelization-report.md`,
`mailbox/files/0293/herdr-kanban-commands.txt`.

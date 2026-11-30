# 0293 — why 0292 was not parallelized across Hermes sub-agents

Read-only investigation, run 2026-11-30 15:29-15:47 MST by cronrunner. Evidence files:
`herdr-kanban-commands.txt` (raw command output, 42 lines), this report. No code changed,
no task filed, no live service touched, no pane typed into.

## 1. Capability — what exists on this machine, exactly

Two mechanisms exist. They are not the same, and **only one of them works today**.

**(a) Herdr panes (`hc`, herdr-core 0.1.22) — available and in use.** `hc` runs a program in
a terminal that survives detach, and the whole lifecycle is scriptable:

    hc run <cmd|template> [task] [--bg]   # start it (--bg: don't wait)
    hc send <t> <text> / hc keys <t> ...  # drive it
    hc wait <t> [--output X]              # block until it stops working
    hc read <t>                           # its screen + history
    hc exec '<cmd>'                       # run in the panes' own environment
    hc templates                          # copilot-review, vault-answer

Live crew panes right now (`hc ls`): t3 zsh "crew / Hermes", t17 copilot `status: error`
(quota), t19 agy, t1c/t1f "Hermes 2" shells, t1n antigravity, plus two repo shells. So a
"parallel sub-agent" is: `hc run --bg '<agent CLI> "<task>"'` per pane, then `hc wait`/
`hc read` each — N agents at once, each with its own pane and no shared state. That is how
Copilot review and Newton builds are already driven.

**(b) `hermes kanban swarm` — exists, proven once, **not dispatching today**.**

    hermes kanban swarm "<goal>" --worker P:TITLE[:SKILLS] ... --verifier V --synthesizer S

creates parallel worker cards, a verifier card and a synthesizer card; the gateway
dispatcher spawns each as its own profile/workspace. Precedent of it actually running: card
`t_4b8e59ff` "[0248] Fix the scratch unittest suite (goal-mode live proof)" — created
2026-11-23 12:12, completed 12:13, workspace `/home/astroboy/.hermes/kanban/workspaces/t_4b8e59ff`.

**The blocker found this run:** `hermes kanban ls` shows `t_3c3bc243 "gate probe"` **ready for
171.8 h with no worker**, and `hermes kanban dispatch --dry-run --json` answers
`respawn_guarded: [{task_id: t_3c3bc243, reason: "blocker_auth"}]`. `hermes kanban diagnostics`
flags it `critical  stranded_in_ready`. So the kanban worker path cannot spawn from this
profile until that auth blocker is fixed — a swarm would sit `ready` exactly like the probe.

## 2. Knowledge — did Hermes know during 0292?

Partly, and not the part that mattered.

- He knew about **Herdr as a router**: 0292's own notes record live checks of both builder
  routes — "Newton (agy) both pools at 0%: 'Gemini Models Weekly Limit Remaining 0%'" and
  "Copilot pane t17 is `status: error` (monthly quota exceeded)". He drives Copilot and
  Newton through Herdr routinely.
- He did **not** consider parallel *Hermes* sub-agents: nothing in 0292's notes, the staged
  0292a reply or the mailbox skill mentions splitting the build across panes or a kanban
  swarm. The skill's only "Parallel lane" text is the mailbox's multi-worker lane, marked
  "documented and left off". So the answer is: he knew the panes existed, he did not know
  (or did not recall) that he could run several agents at once for one task — and there was
  no protocol rule telling him to. Protocol 1.5.0, which now says "when a task is too big
  for one agent, Hermes splits the work across Herdr sub-agent panes", landed **today**
  (2026-11-30), after 0292 was worked.

## 3. Why not — the specific blockers, in order

1. **No rule and no habit.** Before 1.5.0 nothing asked for it, and the mailbox model is
   one claim, one worker, one tick. Every instinct in the skill points at a single agent.
2. **Every candidate agent was out of quota.** At 0292's time Newton's two pools were at 0%
   (reset Dec 4) and Copilot's pane was in quota error. A parallel split would therefore have
   been N DeepSeek workers, not a mix — available, but it means N sessions on the same repo.
3. **Merge surface.** 0292's own shape was the problem: engine + bridge + page are three files
   that touch the same rules in two languages (Python and the page's JS). Parallel workers on
   the same two files produce conflicting edits, and the page must match the engine rule for
   rule — that is a sequential, single-owner job unless the split is by file.
4. **Coordination cost inside one tick.** A cron tick has a wall-clock budget (75 min in this
   job) and each pane agent needs its own supervision loop (`hc wait`/`hc read`, approvals).
   N panes means N supervision loops, and a tick that dies strands N half-done agents.
5. **The kanban worker path is currently broken** (finding 1b), so the one mechanism built for
   parallel workers would not have spawned anything.

## 4. Cost and mechanics — and whether Stephen's "about the same total" holds

**Mechanics for next time** (the shape that fits this repo):

- Split **by file**, not by rule: worker A the Python engine (`pocket_conquest.py` +
  `proof_*.py`), worker B the page (`pocket-conquest-page/index.html`), worker C the docs
  (`rules.md`, bridge prompt). Give each the same rule spec text verbatim and tell every
  worker the other files are off-limits.
- Run them as `hc run --bg '<agent> "<task>"'` in three panes, then `hc wait` each with a
  deadline, `hc read` each, and have **Hermes** do the merge and run the one proof that
  matters (the engine-vs-page rule diff + the page harness). Hermes stays the single writer
  to the branch.
- Do not use `hermes kanban swarm` until the `blocker_auth` is fixed; if it is fixed, the
  swarm graph (workers → verifier → synthesizer) is the better fit because it gives each
  worker an isolated workspace and a verifier card.

**Cost.** Money is not the constraint, and Stephen's "about the same total" is right for a
split like this:

- A worker re-reads the spec and the files it needs. On 0292b-sized work a full-file review
  prompt was ~55k tokens (measured this run: the pass-3 review of engine + page was 55,258
  prompt tokens) and a diff-only pass ~13k. Three workers at ~30k input each ≈ 90k input
  tokens ≈ **$0.014** at DeepSeek flash's miss rate ($0.15/M), plus output at $0.60/M.
- The total is close to one sequential session because the *same* files have to be read
  either way; the extra is the duplicated spec/context, which is small. What parallel buys is
  wall-clock (three files at once instead of in series) and what it costs is merge risk and
  supervision attention.

**Recommendation.** Use pane-parallelism when a task splits cleanly by file and the split is
worth the merge supervision — 0292c (fog + barbarians + full rules.md + page UI) is exactly
such a task and would have been the first good candidate. Keep bench firmware single-agent
(one pair of hands, one serial port). Do not parallelize the mailbox itself: one claim, one
tick.

---
task_id: "0356"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
---

# 0356 — Advanced-delegation model routes: fast/deep, proven by usage

## Assignment

- Hermes: configure, test, stage proof.
- Copilot: not applicable — no repo code change.
- Juno: independent verification of staged usage evidence before close.

## Context

Stephen installed the official `advanced-delegation` plugin (NousResearch
v1.2.0, toggle On, Dec 4) and updated Hermes Desktop the same morning,
which he believes also updated the regular Hermes install. The plugin adds
two `delegate_task` backends: model routes (`delegation.backend:
model_map`) — the agent picks a named route per subagent — and profile
routes (`delegation.backend: profile_routes`). Configured via
`hermes delegation config` or `/delegation`; writes only
`delegation.backend` and `delegation.backends.*` in the active profile's
config.yaml. Requires Hermes >= 0.22.5.

Why routes, in Stephen's terms: the MoA trial (0349) spent Pro tokens on
every third turn for no measured gain (2.8x cost). Model routes spend the
expensive model only on subagents whose task warrants it. Baseline today:
every subagent runs the default model (DeepSeek Flash) — no routing exists
to measure against, so the acceptance evidence is per-delegation model
identity + cost, staged from usage records.

Models already funded and proven on this install (0349 evidence):
deepseek-flash (default) and deepseek-v4-pro (MoA reference). No new
providers, no new keys.

## Task

1. **Version + plugin state (report first).** Report the installed Hermes
   version after Stephen's Desktop update (CLI and backend), confirm the
   advanced-delegation plugin is installed and enabled, and show the
   current delegation config (`hermes delegation config --show` or
   equivalent). If the update did NOT move the CLI/backend version, say so
   plainly with the version evidence — do not update anything further.
2. **Configure model routes** in the active (default) profile:
   - `fast` → deepseek-flash
   - `deep` → deepseek-v4-pro
   Use the `provider:` form so keys stay in .env/auth.json. Do NOT put any
   `api_key` value in config.yaml (the plugin stores route api_keys in
   plain text — that form is refused for this task).
   Route descriptions (one line each, these reach the model): fast =
   "routine work: file ops, sweeps, formatting, simple edits"; deep =
   "hard reasoning: debugging, design trade-offs, code review".
   Set the backend to model_map. Leave profile routes unconfigured.
3. **Prove routing with two delegations.** From a fresh session:
   - Delegate one trivial task (e.g. summarize a short file) — expect the
     agent to pick `fast`; stage the usage record showing the Flash model.
   - Delegate one genuinely hard task (e.g. analyze a real code snippet
     for a subtle bug, or reason through a design trade-off with
     constraints) — expect `deep`; stage the usage record showing the
     V4 Pro model.
   If the agent picks the "wrong" route for either, that is data, not
   failure: stage what it picked and why, and whether an explicit route
   instruction in the delegation changes the pick. The mechanism being
   proven is that routes resolve to different models with different costs.
4. **Cost evidence.** Stage per-delegation cost from the usage records
   (model, tokens, USD at the rates used in 0349: $0.15/M input miss,
   $0.003/M input hit, $0.60/M output — or current rates if they changed,
   stated). Expected direction: deep delegation costs more per token than
   fast; both complete correctly.
5. **Leave it live.** Routes stay configured after the task. State in the
   reply how Stephen changes or disables them (`hermes delegation config`,
   `/delegation`), in one or two lines.

## Success criteria

1. Installed version + plugin state reported with evidence; update
   question answered (did the Desktop update move the backend?).
2. Config staged: backend = model_map; fast/deep routes present with the
   descriptions above; no api_key value anywhere in config.yaml (grep
   evidence).
3. Two delegations staged with usage records naming different models
   (Flash vs V4 Pro), or a declared correction explaining the picks.
4. Per-delegation costs staged with rates stated.
5. No other config changed (before/after delegation-config diff staged).

## Constraints

- No new providers, keys, or spending beyond the two test delegations.
- Standard cost tier for the task itself; the deep test delegation is the
  only Pro spend and stays small (one bounded task).
- Do not configure profile routes or Daybreak routes in this task.
- Declared-correction path: if the installed plugin's config surface
  differs from the marketplace description (field names, commands),
  build to the installed reality, declare the correction with evidence,
  and continue within the task's intent.

## Proof

- Version/plugin output; delegation config before/after.
- Usage records for both test delegations (model + tokens + cost).
- Grep evidence: no api_key in config.yaml.
- Cost line for the task as usual.

## Reply format

Staged reply with: version answer, config diff, both delegations' model +
cost evidence, route-pick behavior notes, how Stephen adjusts routes, and
any declared corrections.

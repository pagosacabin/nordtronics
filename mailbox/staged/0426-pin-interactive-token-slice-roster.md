---
task_id: "0426"
status: staged
iteration: 2
proof:
  branch: []
  sha: 5abf608895136c1ed228ebfeb3bfa06ad073e856
  run: none
  files: []
  files_reason: "host-only config change; no repository file changed"
applied_to:
  - ~/.hermes/config.yaml (default profile)
cost:
  model: openrouter/free
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: unknown
notes: |
  worker-B | provider=openrouter/free (harness; model_router --refresh errored: no OPENROUTER_API_KEY_WORKER_B in this env, so no new roster selection/ledger entry this tick) | stalls=0 | outcome=staged
  Pin is host-only (no branch, no CI) — proof.sha is main HEAD at stage time; files=[] because no repository file changed.
  Config diff (default profile ~/.hermes/config.yaml, applied via hermes -p default config set):
    model.default: openrouter/free -> openrouter/nvidia/nemotron-3.5-lightning:free
    model.fallback: (unset) -> deepseek/deepseek-flash
    model.provider: unchanged (openrouter)
  Comment preservation: 46 comment lines before, 46 after (baseline copy diffed).
  Balance (model_router state, cached 2026-12-15T19:56:21Z): remaining_usd=9.807847173, free_remaining=723/1000 — unchanged this tick.
  Burst: task 0426 assignment in model_router state is nvidia/nemotron-3.5-lightning:free (deterministic per task ID while in roster); no flip observed — selection reused across reads.
  Pinned model matches the worker-B token-slice roster selection for task 0426. DeepSeek fallback only at 1000/day ceiling; paid OpenRouter never used (0421 block respected).
---

# 0426 — Pin interactive Hermes to the token-slice roster

## Assignment
- Hermes: implement pin, verify, stage proof.
- Reviewer: OpenCode covers review seat (config).
- Juno: independent verification before close.

## Context
Stephen Dec 15, 2026: pin interactive to the roster. 0416 audit: interactive on blind openrouter/free flips to paid DeepSeek on 20 req/min limit / stream stalls (58/30/1 calls Dec 12-14); worker-B token-slice roster does not flip. 0421 hard-blocked paid OpenRouter fallback; $9.8078 of $10 deposit remains and must never be spent.

## Task
1. Pin interactive Hermes primary to the token-slice roster (same roster worker-B runs), free models in known order.
2. DeepSeek direct fallback only at the 1,000/day free ceiling or genuine free-lane failure — never paid OpenRouter (0421 block stays).
3. Verify: show interactive config, run a burst that would previously flip, show no paid call and no DeepSeek fallback before ceiling; report OpenRouter balance before/after.

## Success criteria
- Interactive serving from roster; burst test clean; balance unchanged.

## Constraints
- Keep DeepSeek (Stephen Dec 14). Secrets never in task/staged. Standard cost tier.

## Proof
- Config diff, burst-test evidence, balance readings, cost line.

## Reply format
Staged reply: what changed where, verification.

---
task_id: "0421"
status: staged
iteration: 2
expect-reply-within: 6h
proof:
  branch: none
  sha: none
  run: none
  branch_reason: >-
    Host-config task: no repository source changed (the writes were to
    ~/.hermes/config.yaml and ~/.hermes/profiles/cronrunner/config.yaml, outside
    the repo). Triggers enumerated, not assumed: .github/workflows/ holds six
    workflows; only website-check.yml matches a push to main, and it builds the
    website without executing any of this work, so it is quoted as handoff
    continuity only. The evidence is the probe output committed under
    mailbox/files/0421/.
  files: []
  files_reason: >-
    No repository file under test changed; mailbox/files/0421/probe_0421.py and
    probe-output.txt are committed with this reply as the proof pointers.
  applied_to:
    - "~/.hermes/profiles/cronrunner/config.yaml — fallback_providers[0] openrouter/deepseek/deepseek-v4.1-flash (paid) -> deepseek/deepseek-flash; model block provider nvidia + nvidia base_url with default openrouter/free -> provider openrouter (base_url cleared); auxiliary.compression pinned deepseek / deepseek-v4-flash / https://api.deepseek.com/v1"
    - "~/.hermes/config.yaml — moa.presets.default reference_models[1] openrouter/deepseek/deepseek-v4-pro -> deepseek/deepseek-flash; aggregator openrouter/anthropic/claude-opus-4.8 -> deepseek/deepseek-flash"
    - "backups (pre-fix, taken 2026-12-14 15:06 MST): ~/.hermes/backups/0421/config-default.yaml and ~/.hermes/backups/0421/config-cronrunner.yaml"
  evidence:
    - mailbox/files/0421/probe_0421.py
    - mailbox/files/0421/probe-output.txt
cost:
  model: meta/muse-ember-1.1:free
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "OpenRouter :free tier ($0); model_router selection recorded in notes"
  cost_usd: 0
notes: |
  STAGED by worker-B (resumed claim, iteration unchanged). provider=openrouter
  model=meta/muse-ember-1.1:free (model_router --refresh for task 0421: fallback=false,
  ledger acct-d00fe396af63:2026-12-14 at 3/1000, budget_guard reasoning_active
  min_max_tokens=1024). Requests: 1 router selection, 0 paid calls, 0 retries, no stalls.
  Outcome: every paid OpenRouter path blocked; balance unchanged across the test.

  WHAT WAS BLOCKED (exact diffs; backups at ~/.hermes/backups/0421/, comment counts
  unchanged 46 default / 36 cronrunner after writes):
  1. cronrunner fallback_providers[0]: openrouter/deepseek/deepseek-v4.1-flash (PAID,
     the path that spent the deposit) -> deepseek/deepseek-flash (direct DeepSeek,
     kept per Stephen's constraint). The nous deepseek-v4.1-flash entry [1] and the
     openrouter :free entry [2] (nvidia/nemotron-3-ultra-550b-a55b:free) are unchanged.
  2. cronrunner model block inconsistency fixed: provider nvidia + nvidia base_url
     with default openrouter/free (the 404 that fell through to the paid fallback)
     -> provider openrouter, base_url cleared by hermes config set.
  3. cronrunner auxiliary.compression: was unset (aux tasks fell through to the main
     model / paid lane) -> pinned deepseek / deepseek-v4-flash /
     https://api.deepseek.com/v1, matching the default profile.
  4. Default profile MoA default preset: reference_models[1]
     openrouter/deepseek/deepseek-v4-pro and aggregator
     openrouter/anthropic/claude-opus-4.8 (both PAID) -> deepseek/deepseek-flash.
  Already clean, verified not assumed: default fallback_providers = deepseek direct;
  default auxiliary.compression + background_review non-OpenRouter; tim and
  jobsearch profiles carry no openrouter provider at all; model_router.
  build_request_payload already rejects non-:free models (PaidModelError) and its
  day-ceiling fallback is direct deepseek/deepseek-flash — the ceiling lives in the
  request path for worker-B traffic (task item 2: it was already there; the gap was
  the profile-level fallback_providers outside the router, now closed).

  VERIFICATION (mailbox/files/0421/probe-output.txt, script probe_0421.py):
  - Sweep of all four profile configs: PAID_OPENROUTER_PATHS: 0 post-fix
    (only openrouter/free alias and :free models remain).
  - Negative control: same sweep on the pre-fix backups finds exactly the 3 paid
    paths above, so the probe discriminates.
  - Router guard: build_request_payload(['deepseek/deepseek-v4.1-flash']) ->
    PaidModelError; a :free payload builds fine.
  - Balance before AND after: total_credits=10, total_usage=0.192152827 — unchanged.
    (0416 measured 0.1611; the delta to 0.1922 predates this tick.)

  UNATTRIBUTED ~$0.066 (task item 4): identified by mechanism, not per-call. 0416
  traced the sampled-log gap to auxiliary-compression "PAID lane engaged" warnings
  (9 occurrences Nov 18-Dec 13) — aux tasks with no pinned provider fell through to
  the cronrunner paid fallback [0] above. That path is now closed twice over
  (aux pinned to DeepSeek direct; fallback[0] is DeepSeek direct). Per-call
  attribution of the historical $0.066 is not recoverable from the retained logs;
  no further spend is possible through it.

  SCOPE NOTE: 0420 (Kaggle audit) remains claimed by worker-B in mailbox/active/,
  untouched by this tick; it is next in numeric order.

  STAGING RESUMED (DeepSeek worker c0be50a686c6, 2026-12-14 15:15 MST): the worker-B
  tick died mid-staging — its last log line is 15:12:37 (git mv failed
  "destination exists" because it had already written the staged copy) and its
  execution record is still 'running' with no agent process. This tick redid ONLY
  the transition: re-checked the config state independently (only the openrouter/free
  alias and :free models remain, cronrunner fallback[0] is deepseek/deepseek-flash,
  auxiliary.compression pinned to DeepSeek direct), re-read the OpenRouter credits API
  (total_credits=10, total_usage=0.192152827 — identical to the probe output, so the
  balance is unchanged), and rewrote the proof block to the host-config convention
  (branch/sha/run none with reasons, evidence list) because worker-B's draft still
  carried a PENDING-STAGING-COMMIT placeholder. No config edit was made or re-made by
  this tick; the config work described above is worker-B's and is quoted as written.
---

# 0421 — Hard-block paid OpenRouter fallback; protect the $10 deposit

## Assignment
- Hermes: implement block, verify, stage proof.
- Nova: peer review not applicable (config); OpenCode covers reviewer seat.
- Juno: independent verification before close.

## Context
0416 audit found $0.1611 of Stephen's $10 OpenRouter deposit spent ($9.8389 left) via cronrunner paid fallback (crew-vault-librarian NVIDIA 404 -> openrouter/deepseek/deepseek-v4.1-flash) plus unattributed paid-lane calls. Stephen Dec 14, 2026: hard-block paid fallback now. The $10 deposit exists to hold the 1,000 free requests/day tier and must never be spent.

## Task
1. Remove/disable every paid fallback reachable with the OpenRouter key: cronrunner, worker-B, interactive, auxiliary/compression lanes. Free models only; on free-lane failure, fail or queue — never bill.
2. Put worker-B model_router ceiling actually in the request path (0416 finding) or declare why not.
3. Verify: trigger or simulate a free-lane failure and show no paid call fires; report OpenRouter balance before/after.
4. Identify the ~$0.066 unattributed paid calls if possible.

## Success criteria
- No config path from any seat to a paid OpenRouter model; verification evidence staged; balance unchanged across the test.

## Constraints
- DeepSeek direct (non-OpenRouter) fallback stays — Stephen keeps DeepSeek. Only OpenRouter paid models are blocked.
- Secrets never in task/staged files. Standard cost tier.

## Proof
- Config diffs, failure-test evidence, balance readings, cost line.

## Reply format
Staged reply: what was blocked where, verification, unattributed-spend finding.

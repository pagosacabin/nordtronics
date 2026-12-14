---
task_id: "0416"
status: staged
iteration: 2
expect-reply-within: 6h
proof:
  branch: none
  sha: none
  run: none
  run_reason: >-
    Read-only audit, no repository code changed. Enumerated .github/workflows/: android-build.yml,
    android-companion-v0.yml, backend.yml, detection-sim.yml, platformio.yml, website-check.yml —
    none triggers on this work (the deliverable is a staged report + evidence under mailbox/files/0416/).
    No config file was modified by this task.
  files: []
  evidence:
    - mailbox/files/0416/seat-inventory.txt
    - mailbox/files/0416/openrouter-key-status.json
    - mailbox/files/0416/generation-audit.txt
    - mailbox/files/0416/qwen-openrouter.txt
    - mailbox/files/0416/free-rosters.txt
    - mailbox/files/0416/config-fingerprint.txt
    - mailbox/files/0416/commands.txt
  saved_at: "2026-12-14T17:00:00Z"
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 1
  rate_window: off-peak
  rates_used: "n/a — the harness in this cron run does not expose per-call usage objects"
  cost_usd: unknown
notes: |-
  ROUTER AUDIT (2026-12-14 09:52-10:05 MST, worker-A / cronrunner/c0be50a686c6). Read-only; no config
  changed, no branch, no deploy. Evidence bundle committed under mailbox/files/0416/ (index README).
  The harness does not expose per-call DeepSeek usage to this worker, so token/cost fields are
  `unknown` per the cost-format rule; one web_search + one web_extract (Qwen free-tier facts) were used.
  Headline: the $10 OpenRouter deposit HAS been spent ($0.1611 month-to-date, $0.0306 in the current
  UTC day), and the path is cronrunner's paid fallback — see defects 1-2.
---

# 0416 — Router audit: every seat/provider verified, Kaggle lane, Qwen options

## Reply — plain summary first

**Verdict: DeepSeek stays; the free lanes mostly work, but the $10 rule is being broken and two
routing bits are not doing what the config says.**

1. **The $10 OpenRouter deposit is NOT untouched.** `GET /api/v1/key` at 2026-12-14T16:56:48Z reports
   `usage = 0.161101649`, `limit = 10`, `limit_remaining = 9.838898351` (usage_daily 0.030631355,
   usage_weekly 0.030631355). $0.1611 of the deposit is gone. `free_model_daily_requests` is
   76/1000 used (924 remaining).
2. **Who spent it:** the **cronrunner** profile's `fallback_providers[0]` is the PAID SKU
   `openrouter/deepseek/deepseek-v4.1-flash`. On 2026-12-13 17:00 MST job `fd5302421a30`
   (crew-vault-librarian, model/provider unset) resolved `deepseek-flash` against the profile's
   `provider: nvidia` (integrate.api.nvidia.com) → `404 page not found` → fell through to that paid
   fallback: 18 calls, **$0.025551**. Audited paid calls in the logs: Dec 1 UTC $0.016968 (3 calls),
   Dec 6 $0.052814 (23), Dec 13-14 $0.025551 (18) = $0.095333; ~$0.066 is unattributed from sampled
   logs (auxiliary-compression "PAID lane engaged" warnings, 9 occurrences Nov 18–Dec 13).
3. **Worker-B's `model_router.py` ledger/ceiling is not in the request path.** The job's model is
   literally `openrouter/free` (OpenRouter's own random free-model router — it only selects `:free`
   SKUs; all audited calls cost $0). `state/model_router_state.json` shows only 2 recorded requests
   (2026-12-12) while OpenRouter's own free counter is at 76 used today. The per-workload $0-limit
   keys (INTERACTIVE / WORKER_B / OPENCODE) do not exist — only the shared `OPENROUTER_API_KEY`.
4. **The "unplanned DeepSeek Flash" in interactive is the free router stalling into a configured
   fallback.** Default profile is `model.default: openrouter/free (provider openrouter)` with
   `fallback_providers: [deepseek/deepseek-flash]`; interactive main session used `deepseek-flash`
   58 / 30 / 1 calls on Dec 12/13/14 after `Stream stale for 240s` kills (9 / 8 / 1 per day;
   1 fallback event per day). openrouter/free itself billed $0.000000 on every audited call
   (meta/muse-ember-1.1:free on Dec 12-14 — one model all three days).
5. **Seats that are merely quota-waiting:** Newton's Gemini weekly pool is 0%, resets
   **2026-12-14T19:18:42Z** (12:18 MST today), and `agy models` exposes only 4 Gemini ids (no
   Claude/GPT pool on this host). Nova/Copilot pane `t49` is worse than quota: status `error`,
   "You must be logged in ... /login", "Authentication token found but could not be validated"
   (monthly quota reset Jan 2, 2027 09:31 MST per 0394's dashboard check). OpenCode is healthy
   (Zen free models, last review sessions Dec 12 07:06 UTC) and is currently the only reviewer lane.
6. **Worker health defect:** the Saturday worker-A job `8b1c9e1323c5` has `failure_streak: 14`
   (14 FAILED output files Dec 12-13, "Hermes can't reach the model provider. You may be offline").
   Sun job 1 failure; worker-B 1 failure (Dec 11 repetition-loop). DeepSeek itself answers:
   balance $2.03, `is_available: true`.
7. **Qwen:** none of the lanes already configured has a free Qwen. OpenRouter lists 47 Qwen ids,
   **0 with a `:free` SKU**; NVIDIA's 33-model catalogue has 0 Qwen; OpenCode's 29 ids (18 Google +
   11 Zen free) have 0 Qwen. Paid-only cheapest Qwen options are priced in the table below.
   **Recommendation: no Qwen seat now** (nothing fits the $0-limit-key / never-spend-$10 rule).
   The only free-Qwen path is Alibaba Model Studio (Singapore) new-user free quota (≈1M tokens per
   model, 90 days, e.g. qwen3-coder-flash / qwen3.7-flash), which needs a new account+key and the
   console "Free Quota Only" switch (defaults OFF → pay-as-you-go risk). If Stephen wants one trial,
   that is the single candidate, covering OpenCode's drafting/review lane — not a worker seat.

## 1. Seat/provider inventory (configured vs actually served)

Full table and log excerpts: `mailbox/files/0416/seat-inventory.txt`. Short form:

| Seat | Configured primary / fallback | What actually served Dec 12–14 (logs) | Quota / state |
|---|---|---|---|
| Hermes interactive (default profile) | `openrouter/free` (provider openrouter) / `deepseek/deepseek-flash` | openrouter/free 4/25/15 calls (all :free, $0; meta/muse-ember:free); deepseek-flash 58/30/1 (fallback after stalls); nvidia nemotron 7/6/8 (incl. bg-review) | DeepSeek balance $2.03, available; 18 stream-stale kills |
| worker-A (cronrunner, 4 job ids) | deepseek-flash / deepseek (per job); profile cron.model deepseek-flash | deepseek/deepseek-flash 361/193/100 calls; **one paid OpenRouter fallback: 18 × deepseek/deepseek-v4.1-flash, $0.025551** | Sat job failure_streak 14; 89 stream-stale kills |
| worker-B (job b2e4c8a19d0b) | openrouter/free (openrouter), reasoning minimal; README claims model_router rotation + 1000/day ceiling | openrouter/free via OpenRouter's free alias — Dec 11: 220 calls across 7 :free SKUs; Dec 14: 44 calls (audited 22: meta/muse-ember 15, liquid 2, nemotron 1+1+1, flint 2), all $0 | router ledger stale (2 requests; last state write Dec 11 18:22 MST); 1 failed run Dec 11 |
| OpenCode | google key + opencode Zen free list (29 ids) | deepseek-v4.1-flash-free (Zen) 6 sessions, nemotron-3.5-lightning-free 1; openrouter nemotron-3-ultra:free 2 sessions ($0.000205); google gemini fails 2 | healthy, idle since Dec 12 07:06 UTC |
| Newton (agy) | Antigravity Gemini models | nothing served | **0% weekly**, resets 2026-12-14T19:18:42Z; only gemini-4-hydrogen-{low..xhigh} visible |
| Nova (Copilot) | Copilot pane t49 | nothing served (OpenCode covered reviews) | monthly quota exceeded; now also **logged out** ("Authentication token found but could not be validated. Use /login"); quota reset Jan 2, 2027 09:31 MST |

Silent / unplanned fallbacks named:
- interactive `openrouter/free` → `deepseek/deepseek-flash` (1 event/day Dec 12–14; 58+30+1 calls) after
  240 s stream stalls — the "fell back to DeepSeek Flash unplanned".
- cronrunner → `openrouter/deepseek/deepseek-v4.1-flash` **paid** (2 fallback log events at Dec 13
  17:00, 18 billed calls) after nvidia 404; and `PAID lane engaged for auxiliary task` warnings
   (9 across Nov 18–Dec 13) from auxiliary compression falling back to the same paid OpenRouter SKU.
- auxiliary compression: `deepseek-v4-flash` timeout → main-model fallback, 4 events Dec 12–14 in
  default profile (aux_model_fallback).

## 2. Router rules: enforced vs assumed

| Rule | Config reality | Enforced? |
|---|---|---|
| Token-slice roster (`tools/cronrunner/model_router.py`) | Present, tested, 43 KB; per-workload key table defined | **Not in the request path.** Cron jobs call Hermes with `model=openrouter/free`; the prompt only mentions model_router in a note. Ledger records 2 requests total; OpenRouter's own counter says 76 used today. |
| Per-workload `$0`-limit keys | Code resolves `OPENROUTER_API_KEY_INTERACTIVE/WORKER_B/OPENCODE` → falls back to `OPENROUTER_API_KEY` | **Not created.** Only the single shared key exists (same value in `~/.hermes/.env` and cronrunner `.env`). |
| Flip to DeepSeek at 1,000/day OpenRouter free ceiling | `model_router.py` implements it with a UTC ledger; job prompt repeats it | **Assumed only.** Nothing reads the ledger; OpenRouter's own daily counter (76/1000 today) is the only real gate, and Hermes has no hook to flip on it. |
| "Never spend the $10" | No code path in model_router spends; `build_request_payload` rejects non-`:free` | **Broken outside model_router:** cronrunner `fallback_providers[0]` is `openrouter/deepseek/deepseek-v4.1-flash` (paid). $0.1611 spent. |
| OpenRouter key cap | key `limit: 10` (the $10 deposit), `is_free_tier: false` | Cap exists but is now $9.84, not $10. |
| Default interactive model | `openrouter/free` (changed Dec 11 14:16 MST from deepseek-flash; previous fallback list was nvidia nemotron + nvidia deepseek) | In effect; model choice is OpenRouter's random free alias, not a pinned model. |
| cronrunner profile model block | `model.default: openrouter/free` **with `provider: nvidia` and nvidia base_url**, `cron.model: deepseek-flash` | **Internally inconsistent** — jobs that omit provider (crew-vault-librarian) get deepseek-flash sent to NVIDIA → 404 → paid fallback. |
| Cron job pins | worker-A 4 jobs: deepseek-flash/deepseek; worker-B: openrouter/free/openrouter; 0b32bc199a4e paused | Confirmed from jobs.json. |

## 3. Kaggle lane (proposal only; 0415 still in progress by worker-B)

Assuming 0415 proves CLI auth + quota + one retrieved output, proposed routing rules:
- **What goes to Kaggle:** batch-only, restartable, no bench/interactive part, ≥10 min of compute,
  parallel-friendly — e.g. Pocket Conquest balance/mirror sims (hundreds–thousands of games), graphics
  compression batches, large sweeps. Nothing that touches the ESP32 bench, serial ports, or live deploy.
- **Who submits:** worker-A (deepseek) or Hermes interactive submits; worker-B/free lanes can draft
  kernels and parse outputs. Submission always via `kaggle kernels push` (file-based kernel), never an
  interactive session (sessions cap at 12 h GPU / 9 h TPU and burn quota while open).
- **Quota discipline:** assume 2×T4 ≈30 h/week, TPU v5e-8 ≈20 h/week (phone verification needed for
  GPU; TPU skipped). CPU-first for proofs; GPU only when the job needs torch. One kernel per
  experiment, explicit stop, dataset mount for inputs, `kaggle kernels output` retrieval into a
  scratch path (never committed raw).
- **Gate:** no wiring into any Hermes cron job until 0415 lands its proof (quota numbers + one
  completed kernel + timing). Then one proposal task for the first real batch job, with a measured
  wallet-of-quota log (kernel ref, machine shape, wall time, quota burn).

## 4. Qwen options (priced honestly, live reads 2026-12-14)

Free lanes already in use — **zero Qwen**:
- OpenRouter: 47 Qwen ids, 0 with `:free` (full list `mailbox/files/0416/qwen-openrouter.txt`).
- NVIDIA integrate API: 33 models, 0 Qwen.
- OpenCode: 18 google + 11 Zen free ids, 0 Qwen. Zen's free set is deepseek-v4.1-flash-free,
  nemotron-3.5-lightning-free, nemotron-3.5-super-vl-free, muse-ember-1.1-free, flint-v1.1-free,
  hy4-flash-free, iceman-free, mimo-v2.6-flash-free, subq-savant-1.4-free, tidepool-alpha-free,
  big-pickle.

Cheapest **paid** Qwen on OpenRouter (USD per 1M tokens, tools=yes):
| id | context | input | output | note |
|---|---|---|---|---|
| qwen/qwen4-35b-a3b | 1,048,576 | $0.024 | $0.144 | cheapest current |
| qwen/qwen3.7-flash | 1,000,000 | $0.03 | $0.13 | cheapest flagships-class |
| qwen/qwen3.8-27b | 1,024,000 | $0.035 | $1.50 | long ctx, output pricey |
| qwen/qwen3.8-flash | 1,000,000 | $0.15 | $0.47 | |
| qwen/qwen3-coder-next | 262,144 | $0.12 | $0.80 | coder |
| qwen/qwen3-coder-flash | 1,000,000 | $0.195 | $0.975 | coder, 1M ctx |
| qwen/qwen3-coder | 262,144 | $0.30 | $1.00 | coder |

Free but **not in an existing lane**: Alibaba Model Studio (Singapore/international) new-user free
quota — typically 1,000,000 tokens per model, 90 days, incl. qwen3-coder-flash, qwen3.7-flash,
qwen3.5/3.6/3.7 families (verified via vendor docs + the awesome-free-ai-coding provider page,
2026-12-10 probe). Requires a new Alibaba account + `ALIBABA_MODEL_STUDIO_API_KEY`, and the console
"Free Quota Only" switch must be enabled (default is OFF → automatic pay-as-you-go). It is a quota
stop, not a hard $0 spend cap like the per-workload OpenRouter keys.

**Recommendation:** add **no Qwen seat** now. Paid Qwen cannot run under a $0-limit key (it would
spend), and no existing free lane carries Qwen. If Stephen wants exactly one trial, the only candidate
is **qwen3-coder-flash on Alibaba Model Studio's free quota** (Singapore, Free-Quota-Only enabled),
covering OpenCode's drafting/coding lane as a reviewer/second-opinion model — not worker-A/B runtime.
No action taken; this is a decision for Stephen.

## 5. Verdict list

**Broken / needs a decision:**
1. **$10 deposit being spent** — $0.1611 month-to-date ($0.0306 today); root cause cronrunner
   `fallback_providers[0] = openrouter/deepseek/deepseek-v4.1-flash` (paid).
2. **cronrunner model block self-contradictory** — `model.default: openrouter/free` + `provider: nvidia`
   + nvidia `base_url` + `cron.model: deepseek-flash`; jobs without an explicit provider mis-route
   (crew-vault-librarian got a 404 from NVIDIA, then the paid fallback).
3. **Worker-B router/ledger/ceiling not wired** — the OpenRouter-bound runs use the `openrouter/free`
   alias; the 1000/day ledger guard is documentation, not enforcement (2 ledger entries vs 76 free
   requests used today).
4. **Saturday worker-A failure streak 14** ("Hermes can't reach the model provider" ×14, Dec 12–13).
5. **Interactive on openrouter/free stalls into DeepSeek Flash** — 18 stream-stale kills and 3
   fallback events in 3 days; users see unplanned DeepSeek Flash.
6. **Nova pane is logged out** (not just quota) — `Use /login`; OpenCode is the only working reviewer.
7. **Per-workload $0-limit keys do not exist** — shared key only.

**Merely quota-waiting:** Newton (Gemini 0%, reset 2026-12-14T19:18:42Z = 12:18 MST today);
Nova/Copilot (monthly reset Jan 2, 2027 09:31 MST, plus the login defect); OpenCode healthy/idle.

**Recommended FIRST config change (one change, Stephen decides):**
In `~/.hermes/profiles/cronrunner/config.yaml`, replace the paid entry at
`fallback_providers[0]` — `{provider: openrouter, model: deepseek/deepseek-v4.1-flash}` — with a
free-or-deepseek-only chain (e.g. `{provider: deepseek, model: deepseek-flash}` and drop the second
paid `nous` deepseek-v4.1-flash entry, keeping the existing
`openrouter/nvidia/nemotron-3-ultra-550b-a55b:free` entry). This one bounded edit stops the
deposit bleed on every cronrunner fallback without touching DeepSeek-primary behavior.
Second (separate) change after that: align `cronrunner.model.provider`/`base_url` with
`cron.model` (or set an explicit provider on the provider-less `fd5302421a30` job) so no job sends
`deepseek-flash` to NVIDIA and gets a 404.

---

## Task as filed

# 0416 — Router audit: every seat/provider verified, Kaggle lane, Qwen options

## Assignment
- Hermes: audit + report. No config changes in this task without Stephen's word on the findings. Newton/Nova not needed.

## Context
Weekend of Dec 12-13, 2026 got wonky: Hermes interactive fell back to DeepSeek Flash unplanned (blind openrouter/free router suspected), Newton quota-out until Dec 14 ~12:18 MST, Nova out of Copilot credits until Jan 2, 2027, OpenCode covering seats. Stephen's direction Dec 14: do NOT get rid of DeepSeek; make sure all the other brains are actually working; keep offloading to free models/tools; Hermes routing work to the appropriate location is the goal. Kaggle free compute is being spiked in 0415 as a batch lane (sims, graphics jobs). Stephen also asked whether a Qwen model can be pulled in affordably.

## Task
1. Seat/provider inventory: for each seat (Hermes interactive, worker-A, worker-B, OpenCode, Newton, Nova) report configured primary + fallback, what model actually served Dec 12-14 (from logs/ledger), stall counts, quota state and reset times. Flag every silent/unplanned fallback.
2. Router rules as they actually stand: token-slice roster vs blind openrouter/free, per-workload $0-limit keys, flip-to-DeepSeek at the 1,000/day OpenRouter ceiling. State what is enforced in config vs assumed. The $10 OpenRouter deposit is never spent — Stephen's hard rule.
3. Kaggle lane: assuming 0415 proves CLI + quota, propose routing rules for batch jobs (Pocket Conquest sims/audits, graphics compression) to Kaggle. Proposal only.
4. Qwen options: which Qwen models are reachable free (OpenRouter free tier, Zen, other free lanes already in use) vs cheap-paid; context limits, rate limits, coder variants specifically. Any Qwen seat must fit the $0-limit-key rule to be recommended. Report cost honestly; recommend at most one seat to trial and say which lane it would cover.
5. Verdict list: what is broken, what is merely quota-waiting, what config change you recommend first. One change at a time, Stephen decides.

## Success criteria
- Every seat accounted for with served-model evidence, not config intentions.
- Silent fallbacks named.
- Qwen free/paid options priced with limits; recommendation fits the never-spend-the-$10 rule.
- No config changed in this task.

## Constraints
- DeepSeek stays. No provider removed, no paid routing enabled, no keys created with spend authority.
- Secrets never in repo/task/staged files.
- Evidence over summaries: log excerpts, ledger counts, quota readings.

## Proof
- Staged reply with the inventory table, fallback list, Qwen table, and recommended first change.

## Reply format
Stage to mailbox/staged/0416-router-audit-qwen.md with front-matter status, iteration, proof pointers, notes. Plain summary first.

## Amendment (Stephen, Dec 14, 2026, after filing)
Preferred Qwen route: run a Qwen model (Qwen4 if open weights exist and fit, otherwise best open Qwen coder) on Kaggle GPUs/TPU as a batch seat — free open-weights inference instead of paid API. In the audit, check: which Qwen4/Qwen3 coder weights are actually open and downloadable, VRAM fit on 2x T4 16 GB (quantization included), TPU v5e-8 feasibility (note identity-verification gate), and realistic tokens/sec + session-shape limits for crew jobs.

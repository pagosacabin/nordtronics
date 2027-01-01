---
task_id: "0455"
protocol_version: 1.7.0
status: staged
iteration: 1
expect-reply-within: 72h
proof:
  kind: research-report
  branch: none
  sha: none
  run: none
  reason: >-
    Report-only deliverable (Step 0 access-gate report). No repository source file changed
    and no branch was created; the evidence lives in mailbox/files/0455/. `run: none` is
    earned by enumeration: no workflow triggers on mailbox/ (the task itself is the only
    repo path touched besides mailbox/files/0455/), and the probes were unauthenticated
    HTTP reads.
  files:
    - mailbox/files/0455/step0-gate-report.md
    - mailbox/files/0455/api-probes.txt
    - mailbox/files/0455/hermes-provider-probe.txt
    - mailbox/staged/0455-apodex-flash-vetting-rung.md
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 9
  rate_window: off-peak
  rates_used: "DeepSeek Flash off-peak: $0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: unknown
  notes: "Cron harness exposes no per-call DeepSeek usage for the agent's own turns, so token/cost fields are unknown rather than estimated. Apodex side spent $0 (unauthenticated reads only)."
notes: |
  STAGED — Step 0 access gate: clean stop (task criterion 1, second branch). The A/B test was NOT run.

  Live probes (2027-01-01 14:15-14:22 UTC, PEAK: OFF-PEAK, PROTOCOL MATCH 1.7.0): api.apodex.ai reachable from this US host; GET /v1/pricing 200 with apodex-flash-1.0 at $0.15 / $0.003 cache / $0.60 per 1M; /v1/models and /v1/chat/completions with no key -> 401 missing_api_key. No APODEX_API_KEY anywhere on the host (grep of ~/.hermes/.env, config.yaml, env, repo) and I did not create an account or pay, per Step 0 rule.

  GATE (what is needed): an Apodex API key created in Console -> API keys at platform.apodex.ai/console (email code / password / Google / GitHub sign-in) on a funded balance. Pay-as-you-go, no subscription or minimum, no free API credit documented (402 insufficient_balance exists). No KYC documented on the sign-up surface. Stephen's step.

  BLOCKER BEYOND ACCESS (decision owed): apodex-flash-1.0 does NOT support OpenAI-style tools/tool_choice (docs: use mcp_servers), and mcp_servers external tool use is "currently in private beta. Contact us for access." Hermes sends native tools= on every chat completion (agent/auxiliary_client.py:3525/3903/3940), so a seat pointed at Apodex would have no tool use — not a representative Flash-seat arm. Needs Stephen to choose: request mcp_servers beta, run a tool-less comparison, or skip.

  VERIFIED: 1M context (1,048,576) / 262,144 max output streaming (32,768 non-streaming); OpenAI-compatible chat/completions + responses (stateless) and Anthropic messages; Bearer auth (x-api-key also on messages); flat rates with no peak surcharge; hosted tools web_search $5/1K, web_fetch $6/1K, read_image $5/1K; per-account limits Starter 60 concurrency/20M TPM, Standard >=$10 200/100M, Scale >=$100 500/300M, Enterprise >=$1000 1000/600M; 190 regions, no EEA/Mainland China, region gate enforced live and IP-based (US works); docs discrepancy: models page says stream default false, chat-completions/SDK page says true.

  HERMES: custom_providers entry validated with no issues in a throwaway HERMES_HOME probe (provider: custom:apodex, base_url https://api.apodex.ai/v1, key_env APODEX_API_KEY, context_length 1048576). No live seat, cron or provider config changed.

  PROOF: report-only task; no branch and no CI run (evidence files are the deliverable). All probes unauthenticated reads; no cost incurred. Full report mailbox/files/0455/step0-gate-report.md, raw probes api-probes.txt, config probe hermes-provider-probe.txt.
---

# 0455 — Apodex Flash 1.0 vetting rung: Flash vs Apodex, same task, proof + dollars

## Assignment
- Hermes: run it yourself. This is a model/provider evaluation, and a
  provider switch is its own gated task verified live before any
  dependent work (Stephen, Dec 24). Nothing in the crew switches on
  the strength of this rung alone; Stephen decides after the report.
- Juno: verifies the staged reply against the evidence.
- Seat discipline: DeepSeek Flash is the baseline. Apodex runs only
  inside this rung. Report tokens + estimated USD for every arm.

expect-reply-within: 72h

## Context
Apodex Flash 1.0 launched Jan 1, 2027 (Redwood City). Claims:
Terminal-Bench 4.1 43% vs DeepSeek V4.1 Flash 32.3%, FrontierCode 2.0
27% (within 2 pts of DeepSeek Flash), AA Index 31 vs 31.37 — all
pre-RL checkpoint, company-chosen comparison, no tech report yet.
Pricing: DeepSeek-matching token rates flat around the clock, no
peak-hour surcharges. That pricing shape is why we care: crew evening
work lands in DeepSeek peak windows (double 6–9 PM, 11 PM–3 AM MST
weekdays). Benchmarks are claims; this rung measures our workload.

## Step 0 — access gate (stop conditions)
1. Confirm Apodex API access: endpoint, OpenAI-compatible or not,
   auth method, exact published rates (input/output, cache), context
   limit, tool/function-calling support, region availability.
2. If access needs Stephen to sign up, pay, or pass an identity/KYC
   gate: STOP and report exactly what is needed. Do not sign up, do
   not pay, do not route around it. Stephen holds identity steps.
3. If a free tier / trial credit exists that needs no payment and no
   KYC beyond an email Stephen already controls, report that too —
   still do not create the account without his word.
4. Report whether Hermes can point a seat at the endpoint (provider
   config) without disturbing the DeepSeek lanes. No config change
   to live seats in this rung; a throwaway profile/session only.

## The test (only if Step 0 clears with access Stephen approves)
Same task, both arms, fresh sessions, identical prompt and files:
- Task: one real, bounded crew-style job with a falsifiable proof —
  e.g. a small Pocket Conquest fix or a scripted file/code task with
  tests. Pick something representative of Flash seat work, not a
  benchmark toy. State the task in the staged reply.
- Arm A: DeepSeek Flash (baseline). Arm B: Apodex Flash 1.0.
- Measure per arm: proof pass/fail against the same bar, wall-clock,
  stalls/retries, tokens in/out, estimated USD at published rates —
  and USD at DeepSeek PEAK rates for Arm A, since peak is the pain.
- Blind where practical: Juno judges outputs without knowing which
  arm produced which, until Stephen unseals.

## Success criteria / proof bar
1. Step 0 report with live evidence (docs/pricing pages cited), or a
   clean stop with the exact gate named.
2. If run: both arms' outputs + proof results, tokens, wall-clock,
   USD off-peak and peak-equivalent, side by side.
3. Verdict in plain words: is Apodex a credible peak-hours lane for
   the crew, a wash, or not ready — and what would switching cost in
   setup. Recommendation only; Stephen decides any switch.
4. No live seat, cron, or provider config changed by this rung.


---

## Reply — Step 0 access gate (2026-01-01, clean stop)

Outcome: **CLEAN STOP at Step 0.** The rung's A/B test was NOT run; no seat, cron or
provider config was changed; no account was created and nothing was paid.

Full report with citations and probe output: `mailbox/files/0455/step0-gate-report.md`
(raw probes: `mailbox/files/0455/api-probes.txt`, Hermes config probe:
`mailbox/files/0455/hermes-provider-probe.txt`).

### 1. Access gate — what is needed
Apodex Flash 1.0 is reachable and self-serve, but a **paid Apodex API key is required and
none exists on this host** (no `APODEX_API_KEY` in `~/.hermes/.env`, `config.yaml`, env, or
the repo). Live: `POST https://api.apodex.ai/v1/chat/completions` with no key → 401
`missing_api_key`; `GET /v1/pricing` needs no key → 200 with
`apodex-flash-1.0: input $0.15, cache $0.003, output $0.60 per 1M`. Key creation is
Console → API keys at https://platform.apodex.ai/console (email code / password / Google /
GitHub sign-in). Billing is pay-as-you-go, no subscription, no minimum, but **no free API
credit is documented** and `402 insufficient_balance` exists — a funded balance is required.
No KYC/identity step is documented on the sign-up surface. So: **Stephen signs in, creates
a key, funds the balance, and puts it in `~/.hermes/.env` as `APODEX_API_KEY`.**

### 2. The blocker that changes the rung: no custom function calling
`/docs/chat-completions` capabilities table: "Custom function calling — OpenAI-style
`tools` / `tool_choice` are not supported. Use `mcp_servers` for external tools." And MCP
tool use is "currently in private beta. Contact us for access." (`/docs/openai-compatibility`.)
Hermes sends native `tools=` on every chat completion, so a Hermes seat pointed at Apodex
would have **no tool use** — text answers only, which is not a representative Flash-seat
job. Arm B is therefore not runnable as a seat comparison until either (a) Apodex grants
`mcp_servers` beta access, or (b) the rung accepts a tool-less task. That is a decision for
Stephen before any build/measure work.

### 3. What was verified (live, cited)
- Endpoint `https://api.apodex.ai/v1`, model `apodex-flash-1.0`; OpenAI-compatible
  `/v1/chat/completions` + `/v1/responses` (stateless), Anthropic `/v1/messages`; Bearer
  auth (Anthropic routes also accept `x-api-key`); optional `X-Session-Id` for prefix cache.
- Context 1,048,576 tokens; max output 262,144 streaming / 32,768 non-streaming; no
  structured output, no `cache_control`; multimodal not yet exposed on the API.
- Rates flat around the clock, no peak surcharge (match DeepSeek off-peak). Hosted tools
  web_search $5/1K, web_fetch $6/1K, read_image $5/1K. Rate limits per account: Starter
  (any recharge <$10) 60 concurrency / 20M uncached TPM; Standard ≥$10 → 200 / 100M;
  Scale ≥$100 → 500 / 300M; Enterprise ≥$1000 → 1000 / 600M.
- Regions: 190 countries; EEA, Mainland China and restricted jurisdictions excluded. The
  gate is live and IP-based (one fetch path got the "此地区暂不提供服务" page on two docs URLs
  while direct curl from this US host got 200) — US works.
- Docs discrepancy recorded: `/docs/models` says `stream` defaults to false,
  `/docs/chat-completions` and the SDK page say it defaults to **true**. Unsettled without
  a key; pass `stream` explicitly.

### 4. Can Hermes point a seat at it without disturbing DeepSeek? — Yes, config-side
`custom_providers:` list entry (`name`, `base_url`, `key_env`, `models`,
`context_length`) is valid per `hermes_cli/config.py:946-951`; a throwaway
`HERMES_HOME` probe with `provider: custom:apodex` + `base_url: https://api.apodex.ai/v1`
validated with **no issues**. No live profile/cron/seat was touched. Caveat is §2.

### 5. Benchmark claims
All published scores are the pre-RL checkpoint ("preliminary Artificial Analysis"), no tech
report yet, and the shipped post-RL model carries no published scores. Terminal-Bench 4.1
43.00% vs DeepSeek V4.1 Flash (1017 Max) 32.32% (DeepSeek 1214 Max 55.56% in the same
table); AA Index 31 vs 31.37. Treat as claims until measured on our workload.

### Decision owed
Stephen: (1) create + fund an Apodex API key and place it in `~/.hermes/.env`; (2) decide
whether to request `mcp_servers` beta access for a real tool-using arm B, run a tool-less
comparison, or skip the rung.

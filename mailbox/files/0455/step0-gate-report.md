# 0455 — Step 0 access gate: Apodex Flash 1.0

Run: 2027-01-01 07:00–07:2x MST (14:00–14:2x UTC), PEAK: OFF-PEAK, PROTOCOL MATCH 1.7.0.
Outcome: **CLEAN STOP at Step 0** (task criterion 1, second branch). The rung's test was
NOT run. No seat, cron or provider config was changed.

## What was verified live (all from this host, 2027-01-01 ~14:15–14:22 UTC)

### Endpoint, model id, auth
- Base URL `https://api.apodex.ai/v1`; model id `apodex-flash-1.0`.
- OpenAI-compatible `POST /v1/chat/completions`, `POST /v1/responses` (stateless subset);
  Anthropic `POST /v1/messages`. Auth: `Authorization: Bearer $APODEX_API_KEY`
  (Anthropic routes also accept `x-api-key`). Also `X-Session-Id` optional header to
  improve prefix-cache hit rate.
- Live probe: `POST https://api.apodex.ai/v1/chat/completions` with no key →
  HTTP 401 `{"error":{"code":"missing_api_key","type":"invalid_request_error"}}`.
  `GET /v1/models` with no key → HTTP 401 `missing_api_key`. So the endpoint is up and
  answering from here; it needs a key we do not have.
- `GET https://api.apodex.ai/v1/pricing` needs no key → HTTP 200, body:
  `{"data":[{"id":"apodex-1-1-deep-research","input_per_1m_usd":5,"output_per_1m_usd":20},
  {"id":"apodex-1-1-deep-solve","input_per_1m_usd":5,"output_per_1m_usd":25},
  {"id":"apodex-flash-1.0","input_per_1m_usd":0.15,"output_per_1m_usd":0.6,"cache_per_1m_usd":0.003}],"object":"list"}`

### Rates, context, limits (docs + live pricing endpoint agree)
| Item | Value |
|---|---|
| input / cached / output per 1M | $0.15 / $0.0030 / $0.60 — flat 1x across the whole 1M window, no peak surcharge |
| context window | 1,048,576 tokens |
| max output | 262,144 streaming; 32,768 non-streaming (non-stream >32768 → HTTP 400) |
| hosted tools (billed per call, separate from tokens) | web_search $5.00/1K, web_fetch $6.00/1K, read_image $5.00/1K |
| rate limits (per account, all keys share) | Starter (<$10 cumulative recharge) 60 concurrency / 20M uncached TPM; Standard (>= $10) 200 / 100M; Scale (>= $100) 500 / 300M; Enterprise (>= $1000) 1000 / 600M |
| error codes | 400 invalid_request · 401 invalid_api_key · 402 insufficient_balance / api_key_quota_exceeded · 403 unsupported_country_region_territory / function_calling_not_allowed · 404 model_not_found · 429 concurrency_limit_exceeded |

Sources: https://platform.apodex.ai/docs/pricing , /docs/models , /docs/chat-completions ,
/docs/rate-limits , /docs/api-keys , https://www.apodex.com/flash .

### The two blockers for the rung as written
1. **No custom function calling on apodex-flash-1.0.** Chat Completions capabilities table:
   "Custom function calling — OpenAI-style `tools` / `tool_choice` are not supported. Use
   `mcp_servers` for external tools." And the compatibility matrix caps that: "External tool
   use (MCP) — Supported via the `mcp_servers` request parameter; currently in private beta.
   Contact us for access." (`/docs/chat-completions`, `/docs/openai-compatibility`.)
   Hermes drives every tool through native `tools=` on the chat completion
   (`agent/auxiliary_client.py:3525`, `:3903`, `:3940`), so a Hermes seat pointed at Apodex
   would have **no tool use** — it could answer text only, which is not a representative
   Flash-seat workload (the rung's own bar is "one real, bounded crew-style job with a
   falsifiable proof" fixed via tools). Arm B is therefore not runnable as a seat comparison
   until either (a) Apodex grants `mcp_servers` beta access, or (b) the rung accepts a
   tool-less task, which would not measure the thing it wants to measure.
2. **No API credential exists on this host, and creating one is Stephen's step.** No
   `APODEX_API_KEY` anywhere: `grep -rIl -i apodex` over `~/.hermes/.env`,
   `~/.hermes/config.yaml` and the repo finds only the mailbox task and git logs; `env |
   grep -i apodex` is empty. The key is created in Console → API keys after an account
   sign-in at https://platform.apodex.ai/console (email one-time code, password, Google or
   GitHub). Docs describe pay-as-you-go billing with no subscription and no minimum, but
   **no free API credit is documented** and the error catalogue includes `402
   insufficient_balance`, i.e. a funded balance is needed before paid calls. I did not sign
   up and did not pay (task's Step 0 rule). No KYC or identity step is documented on the
   sign-up surface I could read; there is an institutional "Apodex Frontier Program" (free
   pilot access for institutions, application-based) but that is a separate programme, not
   a self-serve API free tier.

### Regions
"190 supported countries and regions; not available in the European Economic Area (EEA),
Mainland China, and certain restricted jurisdictions" (apodex.com/flash FAQ; list at
https://www.apodex.com/supported-regions). The gate is live and IP-based: during this run
the docs pages `/docs/quickstart` and `/docs/rate-limits` rendered a "此地区暂不提供服务"
("service not available in your region") page to one fetch path while direct `curl` from
this host (US, Colorado) returned 200 with the English docs, and `api.apodex.ai/v1/pricing`
answered 200. US access works.

### Docs discrepancies worth recording
- **`stream` default**: `/docs/models` says "stream 默认 false", while
  `/docs/chat-completions` and the SDK page say `stream` defaults to **true** and warn to
  pass it explicitly. Cannot settle without a key; pass `stream` explicitly either way.
- `/docs/chat-completions` front matter says "with built-in reasoning, tool calling, and 1M
  context" while its own capabilities table says custom function calling is not supported —
  the "tool calling" there means the hosted tools / mcp_servers, not OpenAI tools.
- No structured output (`response_format` / `json_schema`); no `cache_control`; multimodal
  image/document inputs "supported on the platform but not yet exposed via the public API".

### Can Hermes point a seat at it without disturbing the DeepSeek lanes? — Yes, config-side
Hermes supports a `custom_providers` list entry: `name`, `base_url`, `api_key` or
`key_env`, `models`, `context_length`, `api_mode`, … (valid fields at
`~/.hermes/hermes-agent/hermes_cli/config.py:946-951`). Probe (throwaway
`HERMES_HOME=/tmp/hm0455probe`, no live config touched):

    model: {provider: custom:apodex, model: apodex-flash-1.0}
    custom_providers: [{name: apodex, base_url: https://api.apodex.ai/v1,
                        key_env: APODEX_API_KEY, models: [apodex-flash-1.0],
                        context_length: 1048576}]
    -> validate_config_structure: no issues

That is the shape a throwaway profile would use for the rung; nothing was written to any
live profile, cron job or seat. (Key would live in `~/.hermes/.env` as `APODEX_API_KEY`,
mode 600, referenced with `${APODEX_API_KEY}`.)

### Benchmark claims — treat as claims
Press release / apodex.com/flash, "preliminary Artificial Analysis" numbers, all for the
**pre-RL** checkpoint: Terminal-Bench 4.1 43.00% vs DeepSeek V4.1 Flash (1017 Max) 32.32%
(but DeepSeek 1214 High 54.55% / 1214 Max 55.56% in the same table), FrontierPhysics 4.00%
vs 1.13%, FrontierCode 2.0 27% vs 28.24%, AA Index 31 vs 31.37. No tech report yet
(promised January 2027); the shipped post-RL model carries no published scores
(dev.to, 2027-01-01, "the version you can actually call today completed that RL stage, and
the release carries no scores for it at all").

## Decision owed (exactly what is needed from Stephen)
1. Sign in / create an account at https://platform.apodex.ai/console and create an API key
   (Console → API keys; shown once), fund the balance (Starter tier starts at any recharge;
   ≥$10 moves to Standard 200 concurrency / 100M TPM), and put the key in
   `~/.hermes/.env` as `APODEX_API_KEY` (do not paste it in chat/mailbox).
2. Decide the tool-calling question, because it changes what the rung can measure:
   - ask Apodex for `mcp_servers` private-beta access, then arm B can be a real tool-using
     seat; or
   - accept a tool-less comparison (text-only task) — cheaper but not representative of a
     Flash seat's work; or
   - skip the rung.

No cost was incurred: all probes were unauthenticated reads (pricing endpoint, 401s, docs).

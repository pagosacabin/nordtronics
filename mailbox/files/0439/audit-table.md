# 0439 — Audit table (cronrunner / jobs / seats). Taken 2026-12-16 09:35–09:40 MST.

## Cronrunner jobs (profile `cronrunner`, `~/.hermes/profiles/cronrunner/cron/jobs.json`)

| Job | id | model / provider BEFORE | paid/free BEFORE | time constraint BEFORE | model / provider AFTER | paid/free AFTER | time constraint AFTER |
|---|---|---|---|---|---|---|---|
| Mailbox worker-A Mon-Thu | `c0be50a686c6` | deepseek-flash / deepseek | paid | `*/15 4-17,21,22 * * 1-4` + `PEAK:` hard stop | unchanged | paid | unchanged — paid DeepSeek keeps its off-peak window and PEAK gate |
| Mailbox worker-A Fri | `7aff6948c2c1` | deepseek-flash / deepseek | paid | `15 3-23 * * 5` + PEAK stop | unchanged | paid | unchanged |
| Mailbox worker-A Sat | `8b1c9e1323c5` | deepseek-flash / deepseek | paid | `15 * * * 6` + PEAK stop (weekend off-peak anyway) | unchanged | paid | unchanged |
| Mailbox worker-A Sun | `5c1532977f15` | deepseek-flash / deepseek | paid | `15 0-17,21,22 * * 0` + PEAK stop | unchanged | paid | unchanged |
| Mailbox worker-B Mon-Fri | `b2e4c8a19d0b` | `openrouter/free` / openrouter (job model; the worker then ran `model_router.py` for its OpenRouter sub-calls) | free in theory — 40 consecutive provider-unresponsive failures (job model/rotation unusable) | `*/15 * * * 1-5` BUT the shared `PEAK:` line hard-stopped it at peak exactly like worker-A | `nvidia/nemotron-3.5-lightning:free` / openrouter (live roster id, verified 2026-12-16) | free | `*/15 * * * 1-5` unconditional; PEAK stops it only if `model_router.py` returns `fallback: true` (i.e. the call would be paid deepseek/deepseek-flash) |
| Upwork lead sweep | `892982733bba` | deepseek-flash / deepseek | paid | `0 5 * * *` (05:00 MDT, off-peak) | unchanged | paid | unchanged |
| crew-vault-librarian | `fd5302421a30` | none → inherited profile default, which was invalid and silently fell back to deepseek-flash (paid) | paid in practice | `0 17 * * 0` | inherits the fixed default: nvidia/nemotron-3.5-lightning:free | free | unchanged (no time constraint; weekly job) |
| Mailbox poll (Nvidia) | `0b32bc199a4e` | nvidia/nemotron-3.5-lightning-30b-a3b / nvidia | free (NVIDIA developer tier) | n/a — disabled+paused | unchanged | free | n/a |

## Cronrunner profile default (`config.yaml` `model.default`)

| | value | what Hermes actually did | paid/free |
|---|---|---|---|
| BEFORE | `openrouter/nvidia/nemotron-3.5-lightning:free` (provider openrouter) | sent the literal id to OpenRouter → HTTP 400 `openrouter/nvidia/nemotron-3.5-lightning:free is not a valid model ID` → silently fell back to `deepseek-flash via deepseek` (billed) | **paid** |
| AFTER | `nvidia/nemotron-3.5-lightning:free` (provider openrouter) | answers with `MODEL_OK`, session logs model `nvidia/nemotron-3.5-lightning:free`, provider openrouter, cost 0.0 | **free** |

## Seats (not cron; no time constraint unless stated)

| Seat | model | paid/free | time constraint |
|---|---|---|---|
| Hermes interactive (default profile) | deepseek-flash / deepseek | paid | none (on demand) |
| Security officer (Herdr `t4b`, profile security-officer) | deepseek-flash / deepseek | paid | none |
| OpenCode (Herdr `t45`) | OpenCode Zen "Big Pickle" | free | none |
| Newton (Herdr `t48`, `agy` / Antigravity) | Gemini 4 Hydrogen | free tier (quota-limited, no time-of-day window) | none |
| Nova (Herdr `t49`, GitHub Copilot CLI) | Copilot CLI (subscription seat) | subscription seat | none — pane currently status **error** |
| Kaggle | Qwen2.5-32B on TPU v5e-8 (0431) | free quota (TPU 20 h/week untouched; GPU T4 measured in 0425) | queue only |

## Guard rails unchanged

- `model_router.py` `assert_payload_free()` / paid-model guard reject any non-`:free` id before an OpenRouter payload can be sent; 0421 hard block on paid OpenRouter fallback untouched; OpenRouter credit not spent by this task (usage_daily 0; key spend $0.192153 unchanged, remaining $9.807847 of $10).
- DeepSeek stays configured (worker-A jobs, security seat, fallbacks) — not removed.
- No schedule of a paid job was widened; no change increases paid usage.

# 0439 — Balances / cost (read 2026-12-16 09:35 MST via the provider APIs)

| Account | reading |
|---|---|
| DeepSeek | total_balance **$19.89** (topped_up 19.89, granted 0.00), is_available true |
| OpenRouter | key limit $10, remaining **$9.807847**, spend $0.192152827; credits total_credits 10 / total_usage 0.192152827; `usage_daily` 0, `usage_weekly` 0.061682533 |
| OpenRouter free tier | `free_model_daily_requests`: used 198, limit 1000, **remaining 802** (UTC day 2026-12-16) |

Cost incurred by this task:
- DeepSeek: two pre-fix probes billed to the paid fallback — $0.00204087 + $0.00189579 = **$0.00393666** (the fix itself and all post-fix probes cost $0.0).
- OpenRouter: $0 — the free-model probes are `:free` ids; `usage_daily` is 0 and the $10 deposit is untouched.

Note on "before": no balance snapshot was taken before the first change (the first API read was after the fix). The table is the post-change reading; the task's own spend is the metered session-cost figures above.

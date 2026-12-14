# 0416 evidence bundle

Read-only audit outputs referenced by the staged reply `mailbox/staged/0416-router-audit-qwen.md`.

| file | contents |
|---|---|
| `seat-inventory.txt` | per-seat configured vs served model, stalls, quota, paid-spend attribution |
| `openrouter-key-status.json` | live `GET /api/v1/key` at 2026-12-14T16:56Z (label removed) |
| `generation-audit.txt` | 378 OpenRouter generations resolved to model + cost from log ids |
| `qwen-openrouter.txt` | every Qwen id on OpenRouter with context, price, tool support |
| `free-rosters.txt` | live OpenRouter :free list, NVIDIA model list, OpenCode model list |
| `config-fingerprint.txt` | model/fallback/cron sections + mtimes + cronrunner job table (no secrets) |
| `commands.txt` | the read-only commands used |

No config file was modified by this task. Secret values never appear in these files.

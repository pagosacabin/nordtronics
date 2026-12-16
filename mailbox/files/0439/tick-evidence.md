# 0439 — Tick evidence: cronrunner on a free model

Source: `~/.hermes/profiles/cronrunner/state.db` (`sessions` table), queried 2026-12-16 09:40 MST.

| when (local) | kind | model | billing provider | cost USD | what it was |
|---|---|---|---|---|---|
| 09:22:02 | oneshot | deepseek-flash | deepseek | 0.00204087 | `hermes -p cronrunner chat -q "Reply with exactly: MODEL_OK"` **before** the fix — printed `⚠️ Model fallback: openrouter/nvidia/nemotron-3.5-lightning:free … is not a valid model ID; using deepseek-flash via deepseek.` |
| 09:27:16 | oneshot | deepseek-flash | deepseek | 0.00189579 | probe before the config write (same fallback path) |
| 09:27:35 | oneshot | nvidia/nemotron-3.5-lightning:free | openrouter | 0.0 | probe with `-m nvidia/nemotron-3.5-lightning:free` → `MODEL_OK`, no fallback warning |
| **09:33:30** | **oneshot** | **nvidia/nemotron-3.5-lightning:free** | **openrouter** | **0.0** | **`hermes -p cronrunner chat -q "Reply with exactly: MODEL_OK"` with NO model override, i.e. the cronrunner profile default — after the fix.** Reply `MODEL_OK`, no fallback. |

Session ids: 09:22:02 `local-4bfc9019…`, 09:27:16 `local-ec404912…`, 09:27:35 `local-f8894634…`, 09:33:30 `local-01fc9444…`.

Worker-B's own cron tick in flight at the time of the change was executions #3383 (b2e4c8a19d0b, started 09:18:14, scheduled instant 16:00 UTC), which had started on the OLD job model `openrouter/free` (session `local-7ac7ea5d…`, model `openrouter/free`, cost 0.0, 09:24:46 claimed 0441). The first worker-B fire that starts after the edit uses `nvidia/nemotron-3.5-lightning:free`; the 09:30 fire (#3385) was recorded `Fire claim lost; execution was not started.` because #3383 was still running.

For contrast, the paid lane is unchanged and still bills in its window: executions #3384 (c0be50a686c6, started 09:30:03, scheduled 16:30 UTC — off-peak) session `local-ec111f70…`, model `deepseek-flash`, provider deepseek, cost 0.0141 and rising (worker-A on 0440).

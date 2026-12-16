# Overnight crunch capacity with no paid spend (night of 2026-12-16/17)

- **worker-B (cronrunner, free lane)** — `*/15 * * * 1-5` independent of PEAK after this fix: up to 96 free ticks overnight on weekdays. Free request budget today: 802/1000 remaining (resets 00:00 UTC). Caveat: the free roster is best-effort — the past 24 h had consecutive unresponsive failures; the job model is now pinned to a verified free id (`nvidia/nemotron-3.5-lightning:free`) instead of the broken `openrouter/free` alias.
- **Kaggle** — TPU v5e-8 quota 20 h/week untouched (0431 kernel `stephennordlund/qwen-tpu-0431` was QUEUED at last poll); GPU T4 rung measured 19.9–26.4 tok/s for Qwen2.5-1.5B fp16, quality FAIL, batch/offload only (0425). Overnight TPU queue is the only "number-crunching" lane that does not touch a paid balance.
- **OpenCode seat (t45)** — OpenCode Zen free model ("Big Pickle"), idle, usable for review work overnight at $0.
- **Newton (t48, Antigravity)** — free-tier Gemini 4 Hydrogen, quota-limited per window (not time-of-day); last seen `done` after the 0394 follow-up review.
- **Nova (t49, Copilot CLI)** — subscription seat, pane in `error` state (login/auth); no free capacity until fixed.
- **Not free (do not queue overnight at peak):** worker-A deepseek-flash jobs (paid; keep their off-peak windows) and the interactive Hermes/Security seats (deepseek-flash, paid, on demand).

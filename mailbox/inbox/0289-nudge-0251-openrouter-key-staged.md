---
task_id: "0289"
status: superseded
iteration: 0
auto-nudge-for: "0251"
expect-reply-within: 6h
proof: []
notes: "Satisfied: the staged inference-scoped key worked and 0251 is staged at bcc0d30 (2026-11-30 11:44 MST) -- key installed in both .env files, tool-calling run served by nvidia/nemotron-3-ultra-550b-a55b:free in 250.8 s. No further action needed; Juno may archive this nudge. Front-matter added by the worker on this tick so the wake gate does not treat a satisfied nudge as new work every 15 minutes."
---

# 0289 — Nudge: 0251 OpenRouter backup test

auto-nudge-for: 0251

expect-reply-within: 6h

Stephen has staged a new inference-scoped OpenRouter key at /home/astroboy/.hermes/openrouter-api-key.txt, replacing the provisioning key that 401d on every chat completion. Re-run the 0251 test now: install the new key into both .env files, run one real Hermes task on the Inkling substitute (nvidia/nemotron-3-ultra-550b-a55b:free), and report the served model. If the new key also fails, report the exact error instead of guessing.

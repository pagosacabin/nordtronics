# 0289 — Nudge: 0251 OpenRouter backup test

auto-nudge-for: 0251

expect-reply-within: 6h

Stephen has staged a new inference-scoped OpenRouter key at /home/astroboy/.hermes/openrouter-api-key.txt, replacing the provisioning key that 401d on every chat completion. Re-run the 0251 test now: install the new key into both .env files, run one real Hermes task on the Inkling substitute (nvidia/nemotron-3-ultra-550b-a55b:free), and report the served model. If the new key also fails, report the exact error instead of guessing.

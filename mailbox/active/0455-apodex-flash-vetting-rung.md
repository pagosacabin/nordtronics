---
task_id: "0455"
status: in_progress
iteration: 1
protocol_version: 1.7.0
proof: []
notes: ""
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

---
task_id: "0349"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-03 ~07:50 MST by Juno on Stephen's yes to the daily-learning finding: Hermes Mixture of Agents presets (docs: https://hermes-agent.nousresearch.com/docs/user-guide/features/mixture-of-agents). Stephen approved: list presets, build a DeepSeek-only preset, prove it A/B on one hard task vs plain Flash. Note Hermes runs v0.23.2 (updates parked); the docs describe the current release, so MoA availability on the installed version is part of what this task establishes."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T15:00:33+00:00"
lease_until: "2026-12-03T16:30:33+00:00"
---

# 0349 — MoA preset: DeepSeek-only build + A/B proof vs plain Flash

## Assignment
- Hermes: inventory, build the preset, run the A/B, stage the numbers.
- Juno: verify the staged evidence (preset config, both run logs, cost figures) and report to Stephen. No Copilot step — no GitHub-bound code ships from this task.

## Context
Stephen's cost rule for the crew: smart-tier work carries an explicit cost bound. MoA presets pair the running model (DeepSeek V4.1-Flash) with a stronger reference model consulted on a fanout cadence, so hard tasks get Pro-level review at a fraction of full-Pro cost. Stephen approved a proof run before any standing use. The docs finding (2026-12-03 daily learning): a DeepSeek-only preset — Flash aggregator, DeepSeek V4 Pro reference at high effort, fanout every 3rd turn — composes with /goal.

## Task
1. Inventory: run `hermes moa list` (and `--help` on the moa subcommands). Record verbatim whether MoA exists on the installed v0.23.2. If it does not, stage that finding with the version evidence and stop — that is a valid result, not a failure.
2. Build preset `deepseek-review`: aggregator = current DeepSeek Flash; reference = DeepSeek V4 Pro, high effort; fanout every 3rd turn. Show the preset config as written.
3. A/B proof on one hard, falsifiable task, same task both runs:
   - Author the test once: a spec-to-code exercise with a provided test suite — a LoRa packet codec (encode/decode, CRC-16, sequence wraparound, truncated/corrupt frame rejection) with edge cases enumerated in the spec. The tests are fixed before either run starts.
   - Run A: preset `deepseek-review` enabled. Run B: MoA disabled (`enabled: false`), plain Flash. Same spec, same tests, fresh session each.
   - Report per run: tests passed/total, turns, tool calls, wall time, and actual API cost from the provider usage objects (never an estimate presented as usage; if usage objects are unavailable, say so and give token counts instead).

## Success criteria
- `hermes moa list` output staged verbatim, with the installed version named.
- If MoA exists: preset config shown; both A/B runs complete against the identical pre-fixed test suite; per-run numbers (tests, turns, tool calls, cost) in a table.
- A plain verdict sentence: where the preset helped, hurt, or made no difference on this task — evidence-bound, no extrapolation beyond the one task.
- If MoA does not exist on v0.23.2: staged finding names the version gap and what release introduced it (from the docs/releases), and stops there.

## Constraints
- Cost ceiling: total A/B spend ≤ $1.00. If the preset run alone trends past that, stop and report instead of finishing.
- The preset is a trial: do not make it the default for worker/cron runs. Standing adoption is Stephen's call after the numbers.
- No secrets in the task or reply; API keys stay where they already live.

## Proof
Staged reply with: moa list output, preset config, the fixed test suite (or its path + hash), both run logs, the numbers table, the verdict sentence.

## Reply format
Staged reply: availability finding first, then preset, then the A/B table, then verdict.

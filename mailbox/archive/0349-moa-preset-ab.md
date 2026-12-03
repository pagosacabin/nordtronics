---
task_id: "0349"
status: verified
iteration: 2
proof:
  branch: main
  sha: bb59c90748da9f1c119bf1746be7db98ed2245de
  run: https://github.com/pagosacabin/nordtronics/actions/runs/47135647011
  files:
    - mailbox/files/0349/README.md
    - mailbox/files/0349/moa-inventory.txt
    - mailbox/files/0349/normalized-preset.yaml
    - mailbox/files/0349/SPEC.md
    - mailbox/files/0349/test_lora_codec.py
    - mailbox/files/0349/prompt.txt
    - mailbox/files/0349/run_ab.sh
    - mailbox/files/0349/log-run-a.txt
    - mailbox/files/0349/log-run-b.txt
    - mailbox/files/0349/usage-run-a.json
    - mailbox/files/0349/usage-run-b.json
    - mailbox/files/0349/moa-trace-summary-run-a.json
    - mailbox/files/0349/final-lora_codec-a.py
    - mailbox/files/0349/final-lora_codec-b.py
    - mailbox/files/0349/ab-numbers.md
    - mailbox/staged/0349-moa-preset-ab.md
  applied_to:
    - /home/astroboy/.hermes/config.yaml (moa.presets.deepseek-review + moa.presets.default + moa.default_preset)
cost:
  model: deepseek-flash
  api_calls: 73
  input_tokens: 53884
  input_cache_hit_tokens: 6788480
  input_cache_miss_tokens: 53884
  output_tokens: 32240
  total_tokens: 6874604
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.048
  ab_spend_usd: 0.025
  ab_spend_detail: "run A $0.0183 + run B $0.0065, computed from the per-run usage objects at the same published rates (see mailbox/files/0349/ab-numbers.md)"
notes: |
  MoA EXISTS on the installed build, and the honest A/B verdict is NEGATIVE-WITH-ONE-CAVEAT:
  on this task the preset changed no outcome, cost 2.8x, and took 3.2x as long. Both runs
  passed 22/22 on their first pytest invocation; the MoA advisor's two consultations added
  only generic process advice ("read both files, run pytest once") and a speculative
  "if torch or numpy is imported" branch that does not apply. The caveat that keeps this from
  being a flat no: the task was evidently too easy to separate the models — a 22-test codec
  with an unambiguous spec is one-shot work for Flash — so this measures the preset's OVERHEAD,
  not its ceiling. A harder task is needed before adoption is judged on merit.

  VERSION CORRECTION: the task says Hermes runs v0.23.2; the installed build is v0.23.5
  (2026.9.24, stable, local a428f5344f77, Python 3.14.9). `hermes moa list` therefore exists
  and works — no version-gap finding is owed. Captured verbatim in moa-inventory.txt.

  PRESET AS WRITTEN (default profile, /home/astroboy/.hermes/config.yaml; written with
  `hermes config set`, which preserved all 46 comment lines — baseline copy diffed):
    moa:
      presets:
        deepseek-review:
          reference_models:
          - {provider: deepseek, model: deepseek-v4-pro, reasoning_effort: high}
          aggregator: {provider: deepseek, model: deepseek-flash}
          fanout: every_n:3
          enabled: true
        default:   # preserved verbatim from the built-in preset
          reference_models:
          - {provider: openai-codex, model: gpt-5.5}
          - {provider: openrouter, model: deepseek/deepseek-v4-pro}
          aggregator: {provider: openrouter, model: anthropic/claude-opus-4.8}
          enabled: true
      default_preset: default
      save_traces: false
      trace_dir: ''
  WHY BOTH PRESETS: a user `moa.presets` map is authoritative (moa_config.apply_user_moa_presets
  replaces rather than deep-merges), so writing only the new preset silently DELETED the built-in
  `default` preset and made deepseek-review the default by fallback — observed, then fixed by
  re-declaring `default` and setting default_preset explicitly. `hermes moa list` now reports
  "Default: default", "Active in config: (off)". Nothing is active for worker/cron runs: the
  cronrunner profile's config has no `moa` key at all (checked), and no job or cron model string
  names moa:deepseek-review.

  MODEL NAMES VERIFIED LIVE, not from memory: GET https://api.deepseek.com/v1/models returns
  exactly `deepseek-flash` (DeepSeek-V4.1-Flash) and `deepseek-v4-pro` (DeepSeek-V4-Pro), both
  advertising effort levels low/high/max. Both preset slots use those live IDs.

  A/B METHOD: one fixed spec (SPEC.md) and one fixed 22-test suite (test_lora_codec.py), authored
  BEFORE either run and proven satisfiable first — a throwaway reference implementation scored
  22 passed, so a 0/22 in either run would have meant the suite, not the model. Identical prompt
  text (prompt.txt), fresh `hermes -z` session per run, separate working directory, same Python
  (a scratch venv with pytest 9.2.0). Run A `-m moa:deepseek-review`, run B `-m deepseek-flash`.

  THE ADVISOR REALLY FIRED (this is the part a MoA test can silently skip): 2 trace records in
  run A's single user turn, i.e. iterations 1 and 4 of 5 acting-model calls — exactly the
  every_n:3 cadence (first iteration, then every third). Each record carries the reference
  slot deepseek:deepseek-v4-pro[reasoning=high] with its own usage and cost. A `user_turn`
  fanout would have produced one record; `per_iteration` would have produced five.

  NUMBERS (full table and arithmetic in ab-numbers.md):
    tests            A 22/22   B 22/22 (both first pytest invocation, 0 failed attempts)
    api calls        A 5 + 2 advisor   B 9
    tool calls       A 6        B 9
    wall clock       A 99 s     B 31 s
    output tokens    A 7,187 (+3,939 advisor)   B 3,336
    cost             A $0.0183  B $0.0065  (rate-card recomputation; harness estimate $0.0151
                     for A, exact $0.0065 for B — the $0.0031 gap is entirely the MoA
                     aggregator line and is reported, not smoothed: the aggregator is priced
                     through a separate `last_aggregator_slot` path in agent/turn_usage.py)
  Spend for the whole task: $0.048 (this worker run) + $0.025 (A/B) = ~$0.073, inside the
  $1.00 ceiling with room to spare.

  VERDICT: on one hard-but-small codec task, the preset helped nowhere, hurt cost (2.8x) and
  latency (3.2x), and made no difference to correctness; its advice was generic. Do not adopt
  it as a standing default on this evidence. Re-test on a task where Flash visibly struggles
  before spending further.

  PROCESS NOTES / DEVIATIONS, all declared:
  - The preset was written to the DEFAULT profile, not the cronrunner worker profile. The task
    speaks of "the running model (DeepSeek V4.1-Flash)" as Stephen's Hermes; the default profile
    is that Hermes (model.default: deepseek-flash) and is where a user would type /moa. The
    worker profile was left untouched so the trial cannot leak into cron work.
  - `moa.save_traces` was turned on (with trace_dir in scratch) for run A to capture the advisor
    evidence, then set back to false/'' — both writes and the restored values are in the preset
    block above.
  - The first attempt at run A was killed at 180 s by this worker's own command timeout, not by
    the agent; its working directory was reset (lora_codec.py removed) and the run redone from
    scratch, so the numbers above come from a single clean run. Its stray trace file was not
    used.
  - No feature branch: this task changes a host config and mailbox evidence only, so `run:` points
    at the Website Check run for the evidence commit (the only workflow a mailbox push to main
    triggers — android-build/android-companion-v0/backend/detection-sim/platformio all filter on
    paths this commit does not touch). Website Check validates the website tree only; it does NOT
    evidence the config change, which is evidenced by moa-inventory.txt and
    normalized-preset.yaml. The staging commit that carries this reply is one commit later and
    triggers the same single workflow.
  - No ntfy receipt: nothing was compiled or flashed, so the build topic does not apply.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T15:00:33+00:00"
lease_until: "2026-12-03T16:30:33+00:00"
---

# 0349 — MoA preset: DeepSeek-only build + A/B proof vs plain Flash

## Availability finding (first, as asked)

MoA exists on the installed build. `hermes --version` -> `Hermes Agent v0.23.5 (2026.9.24) ·
stable · local a428f5344f77`. The task expected v0.23.2; the host is one minor ahead of that,
and `hermes moa` is present with `list` / `configure` / `delete` subcommands. Verbatim output
(also in `../files/0349/moa-inventory.txt`):

```
Mixture of Agents presets
Default: default
Active in config: (off)

  deepseek-review
  Reference models (advise once per user turn by default):
    1. deepseek:deepseek-v4-pro [reasoning=high]
  Aggregator: deepseek:deepseek-flash (acting model — runs every step and carries almost all of the cost)

* default
  Reference models (advise once per user turn by default):
    1. openai-codex:gpt-5.5
    2. openrouter:deepseek/deepseek-v4-pro
  Aggregator: openrouter:anthropic/claude-opus-4.8 (acting model — runs every step and carries almost all of the cost)
    note: Aggregator is on openrouter; the whole tool loop will be billed there, not to deepseek.
```

## Preset `deepseek-review` (as written)

```yaml
moa:
  presets:
    deepseek-review:
      reference_models:
        - provider: deepseek
          model: deepseek-v4-pro
          reasoning_effort: high
      aggregator:
        provider: deepseek
        model: deepseek-flash
      fanout: every_n:3
      enabled: true
    default: { ...built-in preset re-declared verbatim, see notes... }
  default_preset: default
  save_traces: false
  trace_dir: ''
```

`normalize_moa_config()` round-trip (proving the cadence parses, not just stores) is in
`../files/0349/normalized-preset.yaml`: `fanout: every_n:3`, `default_preset: default`,
`active_preset: ''`.

## A/B table

Test task: `lora_codec.py` (LoRa frame codec — CRC-16/CCITT-FALSE, sequence wraparound,
truncated/corrupt rejection, stream re-assembly). Fixed spec + fixed 22-test suite authored
before either run; suite proven satisfiable against a throwaway reference implementation first.

| | Run A — `deepseek-review` (MoA) | Run B — plain Flash |
|---|---|---|
| tests passed / total | **22 / 22** | **22 / 22** |
| failed test attempts before green | 0 | 0 |
| API calls | 5 (+2 advisor) | 9 |
| tool calls | 6 | 9 |
| wall clock | 99 s | 31 s |
| output tokens | 7,187 (+3,939 advisor) | 3,336 |
| cost (usage objects x published rates) | **$0.0183** | **$0.0065** |

Advisor consultations: 2, at iterations 1 and 4 of 5 — the `every_n:3` cadence, confirmed from
the MoA trace (`../files/0349/moa-trace-summary-run-a.json`), not assumed from config.

## Verdict

On one self-contained codec task, the preset **made no difference to correctness, cost 2.8x more
and took 3.2x longer**; its advisor contributed only generic process advice, so there is no case
for adopting it as a standing default on this evidence — re-test on a task where Flash visibly
struggles before judging the preset itself.


## JUNO CLOSURE (2026-12-03 ~08:25 MST)
Verified independently: usage objects committed verbatim (usage-run-a/b.json); rate-card arithmetic recomputed by Juno — run A $0.007037 acting + $0.011217 advisor = $0.018254, run B $0.006498, matching ab-numbers.md; MoA trace confirms the Pro advisor fired twice at the every_n:3 cadence with its own usage/cost; the 22-test suite was sha256-pinned and proven satisfiable (reference implementation 22/22) before either run. Verdict stands as staged: negative-with-one-caveat — identical correctness, 2.8x cost, 3.2x latency, generic advisor output; the task was too easy to measure the preset's ceiling. The preset exists in the default profile but is active nowhere (worker profile has no moa key). Version correction accepted: Hermes runs v0.23.5, not v0.23.2. Total spend ~$0.073 vs the $1.00 ceiling. Standing adoption: Stephen's call; Juno's recommendation is a re-test on a task where Flash visibly struggles before any adoption.

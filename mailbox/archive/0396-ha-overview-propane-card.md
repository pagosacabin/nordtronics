---
task_id: "0396"
status: verified
iteration: 2
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-10T10:53:12+00:00"
proof:
  - run: "none"
    why: >-
      HA configuration only — no repository source changed, so no CI run applies. The repo's six
      workflows are path/branch-filtered to android/, backend/, firmware/, python/detection-sim/
      and site HTML; none reads mailbox/** or touches a Home Assistant dashboard. The evidence
      commit therefore starts only Website Check, which validates site HTML and link targets and
      is not evidence for this card. Proof is the before/after dashboard config pair, the
      re-runnable verifier, and its PASS output.
  - files:
      - "mailbox/files/0396/lovelace-before.json"
      - "mailbox/files/0396/lovelace-after.json"
      - "mailbox/files/0396/section-added.json"
      - "mailbox/files/0396/verify_0396.py"
      - "mailbox/files/0396/verify-0396.txt"
      - "mailbox/files/0396/README.md"
    commit: "eed9203"
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "DeepSeek off-peak: $0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: unknown
notes: |
  Method: the default "Overview" dashboard is in **storage mode**, so the card was added with
  `lovelace/config/save` (websocket, `url_path: null`) — no YAML file on disk was edited and no
  other dashboard touched. The view is a `sections` layout, so the change is one appended
  seventh section; sections 0-5 were compared before/after with sorted-key JSON and are
  byte-identical, as are the view's title/type/max_columns/path/icon and the dashboard title.

  No firmware touched (0395 owns cadence), and the card is cadence-agnostic: a history-graph over
  24 h reads the same whether the rig publishes at 1 Hz today or 10 s after 0395.

  Verified, not assumed: `verify_0396.py` re-reads the live dashboard and asserts the baseline
  sections are unchanged, the new section is present, and all 9 referenced entities belong to the
  adopted device (esphome config entry 01M9ESV0T1M9K2PYRNT8RX1G41 -> device f4a6ccba8d1a2939)
  with live non-error states. Output PASS, committed as verify-0396.txt.

  Cost fields are `unknown`: the harness does not expose per-call DeepSeek usage, and the protocol
  forbids estimating them.
---

# 0396 — Propane rig on the HA main overview

**Done: the Overview dashboard carries a "Propane — bench test 32" section, eight live entities,
a 24-hour Rs graph, and the 0377 tunables inline.** Existing overview cards are byte-identically
unchanged. Stephen's visual pass is the only thing left.

## What was added

Appended as the seventh section of the default `Overview` view (a `sections`-layout dashboard —
`max_columns: 3`), so it sits below the existing sections rather than displacing any of them:

| Card | Entities |
|---|---|
| `tile` — Propane alarm | `binary_sensor.propane_bench_test_32_propane_alarm` (now **off**) |
| `tile` — Alarm state | `sensor.propane_bench_test_32_alarm_state` (now **idle**) |
| `tile` — Rs / R0 | `sensor.propane_bench_test_32_rs_over_r0` (now **1.15**) |
| `tile` — R0 baseline | `number.propane_bench_test_32_r0_baseline` (now **61.07**) |
| `history-graph` — "Rs — last 24 h" | `sensor.propane_bench_test_32_mq_6_rs` + `sensor.propane_bench_test_32_rs_over_r0`, `hours_to_show: 24` |
| `entities` — "Alarm tunables (0377)" | trip fraction (0.55), reset fraction (0.75), averaging window (20 s), alarm enabled (on) |

The tunables are the `number.*` entities themselves, so they are adjustable **in place** from the
card — no Settings hunt (`0` taps to see, one tap on the value to change it).

## Verification performed

- **Method declared:** storage-mode `lovelace/config/save`, default dashboard, section appended.
- **No other card disturbed:** `lovelace-before.json` (6 sections) vs `lovelace-after.json`
  (7 sections) — sections 0–5 byte-identical under sorted-key JSON, view metadata and dashboard
  title unchanged. Only the appended section differs.
- **Entity resolution:** all 9 referenced entities resolve to the adopted propane device
  (`Propane Bench Test 32`, esphome config entry `01M9ESV0T1M9K2PYRNT8RX1G41`, device id
  `f4a6ccba8d1a29393668975baffa4fa2`) and every one has a live state, none unavailable.
- **Tap-through path:** each `tile` opens the standard more-info dialog, which is the entity's
  history and a link to the device page — so "history through time" for any single entity is one
  tap, and the 24 h graph is visible without any tap.
- **No new HA errors:** `system_log/list` read after the save shows no entry younger than the
  probe's own rejected command; the save produced nothing.

## Two things worth knowing

1. **R0 is no longer 0.** The task said "R0 still 0 until tonight's capture" — tonight's capture
   landed at **21:58 MST** (`number.propane_bench_test_32_r0_baseline = 61.0679`, event log
   "21:58:09 baseline capt"), so the R0 tile and the ratio already carry real numbers.
   The R0=0/unknown case was therefore **not** force-tested — writing a 0 to the device to test a
   card would be a state change this task does not authorise. What can be said honestly: the three
   card types used (`tile`, `entities`, `history-graph`) render `unknown`/`0` as plain text, and
   the config contains no template, conditional or calculation that could throw on a zero value.
   Criterion 3 is satisfied structurally, not empirically.
2. **The "Pump House" section already on this overview is the one showing `unavailable` tiles** —
   that is the outage diagnosed in 0397 (Tuya reauthentication), not a fault in this card.

## What Stephen should look at

Overview → scroll to **Propane — bench test 32** → the 24 h Rs graph and the alarm tiles. If he
would rather have it higher than the seventh section, that is a one-line move (insert at index 0
of `views[0].sections`) and I can do it on his word — it was left at the end so that nothing above
the fold moved on the morning he reads the overnight baseline.

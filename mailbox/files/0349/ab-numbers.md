# 0349 A/B numbers

Task: implement `lora_codec.py` from a fixed SPEC.md against a fixed 22-test suite
(`test_lora_codec.py`, sha256 18249beed801f21bce35326cab9034935b14cb79f79e50b77b596645c03afc81,
authored and proven satisfiable — 22 passed — against a throwaway reference
implementation before either run started). Identical `prompt.txt` for both runs;
fresh `hermes -z` session each; separate working directory each.

| | Run A — preset `deepseek-review` (MoA) | Run B — plain Flash |
|---|---|---|
| model command | `-m moa:deepseek-review` | `-m deepseek-flash` |
| tests passed / total | 22 / 22 | 22 / 22 |
| pytest runs that failed first | 0 | 0 |
| user turns | 1 | 1 |
| assistant turns | 5 | 9 |
| API calls (acting model) | 5 | 9 |
| advisor (v4-pro) calls | 2 | 0 |
| tool calls | 6 (read 3, terminal 2, write 1) | 9 (terminal 5, read 2, write 1, patch 1) |
| wall clock | 99 s | 31 s |
| input tokens (cache miss) | 15,463 | 25,258 |
| input tokens (cache hit) | 135,168 | 235,776 |
| output tokens | 7,187 (4,036 reasoning) | 3,336 (638 reasoning) |
| advisor tokens (v4-pro) | 5,144 miss + 1,024 hit + 3,939 out | — |
| final file | 208 lines / 6,574 B | 149 lines / 5,127 B |
| cost — Hermes estimate field | $0.015116 | $0.006498 |
| cost — rate-card recomputation | $0.018254 | $0.006498 |

Rates used (https://api-docs.deepseek.com/quick_start/pricing, fetched 2026-12-03,
off-peak window — run time 08:05-08:10 MST = 15:05-15:10 UTC, Thursday):

- deepseek-flash: miss $0.15/M, hit $0.003/M, output $0.60/M
- deepseek-v4-pro: miss $0.66/M, hit $0.022/M, output $1.98/M

Arithmetic (acting model, run A): 15,463 x 0.15e-6 = 0.002319; 135,168 x 0.003e-6 = 0.000406;
7,187 x 0.60e-6 = 0.004312 -> 0.007037.
Advisor calls (run A, both records in moa-trace-summary-run-a.json):
  5,144 x 0.66e-6 = 0.003395; 1,024 x 0.022e-6 = 0.000023; 3,939 x 1.98e-6 = 0.007799 -> 0.011217
  (the trace's own per-record cost_usd sums to 0.0112168 — agreement to 6 decimals)
Run A total = 0.018254. Run B: 25,258 x 0.15e-6 = 0.003789; 235,776 x 0.003e-6 = 0.000707;
3,336 x 0.60e-6 = 0.002002 -> 0.006498 (identical to the harness estimate).

Discrepancy to note: for run A the harness's own estimate ($0.015116) is $0.003138
below the rate-card recomputation, entirely in the aggregator line; for run B the two
agree exactly. The MoA aggregator cost is priced through a separate path
(`last_aggregator_slot`), so this is reported as an accounting gap in the harness, not
smoothed over. Either figure puts A at 2.3x-2.8x B; the verdict below does not depend
on which is used.

Both runs' usage objects are committed verbatim: usage-run-a.json, usage-run-b.json.

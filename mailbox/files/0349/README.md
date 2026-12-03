# 0349 evidence index

| File | What it is |
|---|---|
| `moa-inventory.txt` | `hermes --version`, `hermes moa --help`, `hermes moa list` — verbatim, captured after the preset was written |
| `normalized-preset.yaml` | the two presets as `normalize_moa_config()` reads them (proves `fanout: every_n:3` parses, and that `default_preset` is still `default`) |
| `SPEC.md` | the fixed spec handed to both runs |
| `test_lora_codec.py` | the fixed 22-test suite, authored before either run; sha256 18249beed801f21bce35326cab9034935b14cb79f79e50b77b596645c03afc81 |
| `prompt.txt` | the identical prompt string for both runs (sha256 59085039242122060b82f7ecabe76d77c9a46735acaaabfef4708dedec17cba1) |
| `run_ab.sh` | the driver: fresh `hermes -z` session per run, per-run usage file, wall timing, post-run pytest |
| `log-run-a.txt`, `log-run-b.txt` | full stdout of each run plus the driver's rc / wall / post-run pytest block |
| `usage-run-a.json`, `usage-run-b.json` | the harness `--usage-file` objects (tokens, api_calls, session id) |
| `moa-trace-summary-run-a.json` | per-record MoA trace summary for run A: the reference slot, its usage/cost, and the first 600 chars of each advisor reply — proof the v4-pro advisor actually fired (2 consultations in one user turn, i.e. a per-iteration cadence, not `user_turn`) |
| `final-lora_codec-a.py`, `final-lora_codec-b.py` | the two solutions as left on disk (208 and 149 lines) |
| `ab-numbers.md` | the A/B table and the cost arithmetic |

The test suite was proven satisfiable before either run: a throwaway reference
implementation (not committed, not shown to either run) scored 22 passed.

# 0356 — evidence index

Host task: configure advanced-delegation model routes (`fast`/`deep`) in the **default**
profile and prove routing with two delegations. No repository code changed.

| File | What it shows |
|---|---|
| `version-and-plugin.txt` | `hermes --version` (v0.23.6, git install, commit `a6d60eda`), the reflog entry that moved HEAD `a428f534 → a6d60eda` at 2026-12-04 08:58:12 MST (the Desktop update), the plugin row (advanced-delegation 1.2.0, enabled, catalog:official@610da681), `plugin.yaml`, and the pre-existing dirty file in the install tree. |
| `delegation-config-show.txt` | `hermes delegation config --show` before (Default) and after (Model routes, 2 routes, default `fast`). |
| `delegation-section.before.yaml` / `.after.yaml` | The `delegation:` block before and after, extracted from config.yaml. |
| `delegation-config.diff` | Full unified diff of config.yaml: one added block, nothing else. |
| `config-comment-preservation.txt` | Comment-line count 46 before / 46 after, sha256 before/after, delegation-section line counts. |
| `api-key-grep.txt` | No `api_key:` value anywhere in config.yaml (only `*_API_KEY` names inside comments). |
| `route-schema.txt` | The `delegate_task` `option` schema the model sees: `enum: [fast, deep]` with the two one-line descriptions. |
| `fast-run.log`, `usage-fast.json` | Trivial delegation: subagent summary + `fast / deepseek-flash`; parent `--usage-file` totals. |
| `deep-run.log`, `usage-deep.json` | Hard delegation (correctness review of `pump.py`): eight findings + `Route: deep / Model: deepseek-v4-pro`; parent usage totals. |
| `usage-records.json` | Per-delegation usage from `state.db` (`session_model_usage` + `session.delegate_task` result): model, cache-miss / cache-hit / output tokens, reported USD, and USD recomputed from the rate card (matches to the microdollar). |
| `pump.py` | The snippet the deep subagent reviewed (scratch artifact, not a repo file). |
| `configure_routes.py` | The script used to write the routes: the plugin's own `store.save_routes` / `store.set_mode` (Hermes `update_user_config`), with a hard assertion that it writes `/home/astroboy/.hermes/config.yaml`. |

Reproduce the write (default profile):

```bash
cd ~/.hermes/hermes-agent
HERMES_HOME=~/.hermes ./venv/bin/python configure_routes.py
```

`hermes delegation config` is interactive only (no non-interactive flags), so the routes were
written through the plugin's own store API rather than by hand-editing YAML; that is the same
writer the CLI editor uses.

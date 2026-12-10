# 0397 — HA cabin sensor outage: evidence

Read-only diagnostic artifacts. Nothing here changed HA, the MQTT broker, or any node.

## Contents

| File | What it is |
|---|---|
| `probe_0397.py` | The harness. Re-runs the whole collection; takes no state-changing action. |
| `run.json` | HA Core version/state/timezone at capture time. |
| `states-unavailable.json` | Every entity in `unavailable` with its `last_changed`/`last_updated`. |
| `registry.json` | Entity registry, device registry and config-entry list (raw). |
| `repairs.json` | Active repair issues (this is what dates the Tuya auth failure). |
| `system-log.json` | HA `system_log` entries (integration-level errors). |
| `statistics-last.json` | Last hourly long-term statistics point per target entity (survives recorder purge). |
| `history.json` | Recorder state history for each target (note: the state table begins 2026-12-06T23:44Z). |
| `lan.json` | `ip neigh` after a /24 sweep, ping results, mDNS `_esphomelib._tcp` browse. |

## Re-running

`websockets` is not in `/usr/bin/python3` on this host; use an interpreter that has it:

```bash
/home/astroboy/.hermes/hermes-agent/venv/bin/python probe_0397.py <outdir>
```

Credentials are read from `~/.hermes/.env` (`HASS_URL`, `HASS_TOKEN`) and are never written out.

## Two caveats a reader must know

1. **The recorder state table was reset at 2026-12-06T23:44Z.** Before that point there is no
   per-state history, so every "last seen" in the reply comes from `statistics-last.json`
   (long-term statistics, which survived) rather than from recorder states.
2. **`system-log.json` contains one ERROR caused by this probe itself** — a
   `recorder/list_statistic_ids` call with `statistic_type: measurement`, which HA rejected
   (`expected 'sum' or 'mean'`). Rejected command, no state change; declared rather than edited out.

# 0396 — Propane overview section: evidence

The card was added by editing the **default "Overview" Lovelace dashboard in storage mode**
(`lovelace/config/save`, `url_path: null`). No YAML file on disk was touched and no other
dashboard was changed.

## Contents

| File | What it is |
|---|---|
| `lovelace-before.json` | The dashboard config as read immediately before the write. |
| `lovelace-after.json` | The dashboard config as read back immediately after the save. |
| `section-added.json` | The one section this task appended (the seventh). |
| `verify_0396.py` | Re-runnable verifier: baseline sections byte-identical, new section present, every entity resolves to the adopted device and has a live state. |
| `verify-0396.txt` | Output of that verifier (PASS). |

## What the diff is

`before` has **6** sections, `after` has **7**. Sections 0–5 compare byte-identical
(`json.dumps(..., sort_keys=True)`), the view's `title`/`type`/`max_columns`/`path`/`icon` and the
dashboard `title` are unchanged, and the appended section is the only difference. So no existing
overview card was disturbed.

## Re-running the verifier

`websockets` is not in `/usr/bin/python3` on this host:

```bash
/home/astroboy/.hermes/hermes-agent/venv/bin/python verify_0396.py
```

Credentials come from `~/.hermes/.env` (`HASS_URL`, `HASS_TOKEN`); nothing secret is written here.

## What this evidence does **not** show

No browser render. A Lovelace dashboard needs an interactive login, and a long-lived API token
cannot drive the frontend, so "renders with live data" is evidenced by config validation (HA
accepted the save), the read-back diff, and every referenced entity resolving to the propane
device with a live non-error state — which is the substitute the task's own proof line allows.
The visual confirmation is Stephen's (criterion 4).

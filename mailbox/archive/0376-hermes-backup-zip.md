---
task_id: "0376"
title: "Hermes: take a Backup & Transfer zip of the Hermes home and report its size"
status: verified
iteration: 2
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T16:27:54+00:00"
lease_until: "2026-12-09T17:57:54+00:00"
proof:
  - version: "Hermes Agent v0.23.6 (2026.9.24) · stable · local a6d60eda2aa6; install dir /home/astroboy/.hermes/hermes-agent; install method git; Python 3.14.9. `hermes --version` also prints 'Update available — run hermes update'; NOT applied (the task forbids an upgrade)."
  - feature: "Backup & Transfer IS present in v0.23.6: `hermes backup` documents -o/--output, -q/--quick, -l/--label, -k/--keep, and `hermes import <zip>` documents --force, --keep-host, --messaging-off. Both were used as documented."
  - backup:
      path: "/home/astroboy/hermes-backups/hermes-backup-2026-12-09.zip"
      bytes: 418629148
      mb_decimal: 418.6
      mib: 399.2
      mode: "600 (owner astroboy:astroboy)"
      entries: 5946
      uncompressed_bytes: 1396267763
      ratio: "30.0 % of uncompressed"
      sha256: "12e21ae22fe25aacea6d58cc80d780e596da60bd4712e05f5b8f5a71c3f45015"
  - integrity: "unzip -t: 'No errors detected in compressed data of /home/astroboy/hermes-backups/hermes-backup-2026-12-09.zip.' (full tail in ../files/0376/unzip-test-tail.txt)"
  - scratch_restore: "hermes import <zip> --force into an empty HERMES_HOME under the worker scratch dir: exit 0, 5,936 files / 1.40 GB, profile aliases cronrunner/jobsearch/tim restored, 'Restored into a non-default home; leaving the gateway service alone'. Scratch copy deleted afterwards; the live home was never a restore target."
  - docs: "https://hermes-agent.nousresearch.com/docs/user-guide/backup-and-transfer (Backup & Transfer) and /docs/reference/cli-commands#hermes-backup"
  - files: []
    files_reason: "Host-only task: no repository file changed. The zip is a secret-bearing artifact and is deliberately not committed, not uploaded and not copied anywhere."
  - applied_to:
      - "/home/astroboy/hermes-backups/hermes-backup-2026-12-09.zip (created, mode 600)"
  - evidence:
      - ../files/0376/version.txt
      - ../files/0376/zip-ls.txt
      - ../files/0376/sha256.txt
      - ../files/0376/unzip-test-tail.txt
      - ../files/0376/entry-count.txt
      - ../files/0376/components.txt
      - ../files/0376/scratch-restore-top-level.txt
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 1
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: unknown
notes: >-
  Ran the documented backup, verified it three ways (integrity, entry count, and a scratch
  restore into an empty HERMES_HOME), and measured what dominates it. Zip is 418,629,148 B
  (418.6 MB decimal / 399.2 MiB) with 5,946 entries and 1.40 GB uncompressed -- a 30 %
  ratio, most of the reduction being the two SQLite databases. The backup was taken with
  HERMES_HOME=/home/astroboy/.hermes (the real home, not this tick's cronrunner profile), so
  it carries every profile including cronrunner, tim and jobsearch. Nothing was upgraded and
  nothing in the live home was written except the zip itself; the scratch restore was in a
  throwaway HERMES_HOME under the worker scratch tree and was deleted. No secret content,
  token or config value appears in this reply -- sizes, counts, names and hashes only.
  COST: this harness exposes no per-call usage to a cron tick, so the token and cost fields
  are 'unknown' rather than estimated.
---

# 0376 — Backup & Transfer baseline: 418.6 MB

## Version and feature availability

Installed: **Hermes Agent v0.23.6 (2026.9.24) · stable · local `a6d60eda2aa6`**, git install
at `/home/astroboy/.hermes/hermes-agent`, Python 3.14.9. `hermes --version` also reports
"Update available — run 'hermes update'"; **not applied**, per the task.

Backup & Transfer is **present and usable** in this version:

```
hermes backup  [-o OUTPUT] [-q] [-l LABEL] [-k N]
hermes import  zipfile [--force] [--keep-host] [--messaging-off]
```

`hermes backup` archives the Hermes home (config, skills, sessions, every profile, data) and
excludes the hermes-agent codebase, the per-profile runtime downloads (`models/`, `runtimes/`,
`node/`), root `cache/` regenerables, browser profiles, SQLite WAL sidecars and Unix sockets.
The documented method is `hermes backup` (or Settings ▸ Backup & Transfer, which runs the same
command) and the documented restore is `hermes import <zip>`.

## The baseline zip

| | |
|---|---|
| path | `~/hermes-backups/hermes-backup-2026-12-09.zip` (dir created for this task; the CLI default would have been `~/hermes-backup-<timestamp>.zip`) |
| size | **418,629,148 bytes = 418.6 MB** (399.2 MiB) |
| entries | **5,946 files**, 1,396,267,763 B uncompressed (1.40 GB) — 30.0 % ratio |
| SHA-256 | `12e21ae22fe25aacea6d58cc80d780e596da60bd4712e05f5b8f5a71c3f45015` |
| permissions | `-rw-------` (mode **600**, `astroboy:astroboy`) — it carries `.env`, `auth.json`, `api.key` and every session, so it stays owner-only and stays on this laptop |
| integrity | `unzip -t` → **"No errors detected in compressed data"** |

Taken with `HERMES_HOME=/home/astroboy/.hermes` so it is the **real home**, not this tick's
cronrunner profile: all three profiles (`cronrunner`, `tim`, `jobsearch`) and the root config
are inside.

## What dominates it

| size | files | component |
|---|---|---|
| 765.0 MB | 1,069 | `profiles/cronrunner/` (586.5 MB of it is that profile's `state.db`) |
| 308.4 MB | 1 | root `state.db` |
| 70.9 MB | 539 | `profiles/tim/` |
| 57.3 MB | 16 | `skills/.hub/` (56.3 MB is the one `hermes-index.json` cache) |
| 49.4 MB | 1 | `bin/uv` |
| 38.9 MB | 1 | `bin/tirith` |
| 22.0 MB | 1 | `logs/mcp-stderr.log` |
| 17.9 MB | 1,042 | `.curator_backups/blobs` |
| ~5 MB each | — | `logs/agent.log.{1,2,3}`, `logs/gateway.log.1` |

**Conversations dominate:** the two SQLite databases alone are 894.9 MB uncompressed — 64 %
of the archive. Everything else that looks large is either a bundled binary (`uv`, `tirith`)
or a regenerable cache (`skills/.hub/index-cache`). Skills proper, memory, persona and cron
jobs are small.

What that means for placement: ~400 MB compresses well enough to live on the VPS or an
external drive without thought; the growth rate is the thing to watch, and it is driven by
`state.db` history rather than by skills or config.

## Restore and undo (from the docs)

- **Restore here:** `hermes import <zip>` — replaces what the archive has, per profile.
- **Restore onto a cloud agent / another machine:** `hermes import <zip> --keep-host`
  (`--messaging-off` additionally lands every bot switched off, so this laptop keeps
  answering). It prints the **undo point** it takes before writing anything, and the undo is
  `hermes import <undo point> --force --keep-host`. The last 3 backups are kept by default
  (`-k`), custom-named zips are never pruned.
- **Scratch restore performed:** yes — `hermes import … --force` into an empty `HERMES_HOME`
  under the worker scratch tree returned 0, restored **5,936 files / 1.40 GB**, and reported
  "Profile aliases restored: cronrunner, jobsearch, tim" and "Restored into a non-default
  home; leaving the gateway service alone". Top-level structure and the full component list
  are in `../files/0376/`. The scratch copy was deleted afterwards; the live home was never
  a restore target.

## What was not done

No upgrade, no config change, no restore over the live home, no upload and no commit of the
zip. The pre-existing `~/hermes-backups/hermes-home-0042-20260922-174750.tar.gz` (167 MB,
Sep 22) was left untouched; nothing was pruned (`-k 0`).

# 0448 — Cronrunner herdr-core (hc) access: diagnosis + proof

**Date:** 2026-12-16 18:55 MST
**Task:** 0448 (pulled from cron inbox; Juno driving interactively) — core fix for 0445.
**Verdict:** Environment is fine; cronrunner CAN drive Herdr panes. The worker was failing because it used `hc exec <terminal> <cmd>`, which is not a pane command.

## Exact error observed (worker-B session)

Captured from `~/.hermes/profiles/cronrunner/state.db`, session `local-f1b4d06f9218887a2f9abe9bd51fffbc0d3e84d9496b8af1e0bce593a90a1888`, 2026-12-16 22:36 UTC:

```
hc exec 't4f' 'echo hello' 2>/dev/null || echo "cannot exec t4f"
hc exec 't4d' 'echo hello' 2>/dev/null || echo "cannot exec t4d"
```

Output:

```
cannot exec t4f
cannot exec t4d
```

Direct reproduction of the underlying error:

```
$ hc exec 't4f' 'echo hello'
{"error":{"hint":"","kind":"spawn_failed","message":"cannot start t4f: No such file or directory (os error 2)"}}
exit 1
```

`hc exec` takes **one shell command** and runs it on the herdr-core server. A terminal address is not accepted as the first argument; `t4f` is treated as the program name. The same happens for `t4d`.

## Environment checks from cronrunner's own context

Probed via `hermes -p cronrunner -z` (cronrunner profile terminal tool), session `local-3b675e519c5da537b820674b964c66608f6d2d006cd00d0a1ce02f6d908a3f99`:

```
PATH=/home/astroboy/.local/bin:/home/astroboy/.bun/bin:/home/astroboy/bin:/home/astroboy/.hermes/hermes-agent/.hermes/bin:...:/home/astroboy/.hermes/profiles/cronrunner/bin:...
HOME=/home/astroboy
XDG=/run/user/1000
/home/astroboy/.local/bin/hc
{"core":{"id":"b5f627c1098bc294d1c08d5017248613","name":"home"},"live":10,"pid":1951,"version":"0.1.23"}
srwxr-xr-x. 1 astroboy astroboy 0 Dec 13 07:19 /run/user/1000/herdr-core/default.sock
```

- **Binary:** `/home/astroboy/.local/bin/hc` → `herdr-core` v0.1.23.
- **PATH:** includes `/home/astroboy/.local/bin` and the cronrunner profile bin; crontab also sets `PATH=/home/astroboy/.local/bin:/usr/sbin:/usr/bin:/bin`.
- **Socket:** `/run/user/1000/herdr-core/default.sock`, `srwxr-xr-x astroboy astroboy`; directory mode 700, same uid as the cron job.
- **Home:** `HOME=/home/astroboy` (terminal `home_mode: auto` keeps the real home); `HERMES_HOME` is the cronrunner profile, which does not affect `hc`.
- **Toolset:** cronrunner `platform_toolsets.cron` includes `terminal`; `disabled_toolsets` does not disable it. The worker used the terminal tool successfully.
- **XDG:** `XDG_RUNTIME_DIR=/run/user/1000` is present in the cronrunner terminal environment.

## Root cause

Not PATH, socket, permissions, toolset, or profile home. The cronrunner environment can run `hc` and reach the shared herdr-core socket. The worker misread the skill's `hc exec '<cmd>'` note as `hc exec <terminal> <cmd>`, got `spawn_failed`, hid it with `2>/dev/null`, and concluded the seat panes were unreachable.

## Wiring applied

Updated the cronrunner copy of the `handoff-mailbox` skill:
`/home/astroboy/.hermes/profiles/cronrunner/skills/skills/handoff-mailbox/SKILL.md`

- Added an explicit warning: `hc exec` takes ONE shell command, not a terminal address; `hc exec 't4f' 'echo hello'` fails with `cannot start t4f: No such file or directory (os error 2)`.
- Listed the pane commands: `hc ls`, `hc get <t>`, `hc read <t>`, `hc send <t> '<text>' --wait`, `hc wait <t>`, `hc keys <t> enter`.
- Recorded the cronrunner environment facts (binary/socket/PATH/toolset/HOME) so future workers can verify before driving a seat.

The mailbox worker jobs already attach the `handoff-mailbox` skill (`skills: ['github', 'kicad-mcp-server', 'handoff-mailbox']`), so the corrected text is loaded on subsequent ticks.

## Cron-run pane send/read proof — Graphics t4d

From `hermes -p cronrunner -z` (cronrunner profile terminal tool):

```
hc send --wait --timeout 120 t4d 'Probe from cronrunner 0448: reply with exactly CRON_HC_PROBE_OK and nothing else.'
```

Output:

```json
{"started":true,"status":"idle","turn":1,"wait":{"children":[],"ended":true,"exit_code":null,"reason":"status","signal":null,"status":"done","terminal":"t4d","turn":2}}
```

`hc read t4d --lines 60` then showed:

```
❯ Probe from cronrunner 0448: reply with exactly CRON_HC_PROBE_OK and nothing else.
...
☤ Hermes
CRON_HC_PROBE_OK
```

The Graphics seat processed the turn in ~2.5s and returned to idle. This is the cron-run send/read proof.

## Architecture launch proof — t4f

`hc keys t4f enter` dismissed the first-run telemetry prompt:

```
{"status":null,"turn":0}
✓ Shared metrics off. Change it any time with `hermes setup telemetry`.
```

`hc read t4f` then showed the Hermes welcome screen with `Profile: architecture`, `19 tools · 1 skills`, and the `architecture ❯` prompt. A follow-up probe:

```
hc send --wait --timeout 120 t4f 'Probe from cronrunner 0448: reply with exactly ARCH_PROBE_OK and nothing else.'
```

returned:

```json
{"started":true,"status":"idle","turn":0,"wait":{"children":[],"ended":true,"exit_code":null,"reason":"status","signal":null,"status":"done","terminal":"t4f","turn":1}}
```

and `hc read t4f` showed:

```
☤ Hermes
ARCH_PROBE_OK
```

The Architecture seat is live and responsive. Caveat: `hc ls` still labels t4f as `zsh / running` while `hc get t4f` reports foreground `hermes` (pid 920313); trust `hc get`/`hc read` over the `hc ls` agent label for this pane.

## Commits

- Proof file added under `mailbox/files/0445/0448-hc-access-proof.md`.
- 0445 notes updated with this root cause and pointer.

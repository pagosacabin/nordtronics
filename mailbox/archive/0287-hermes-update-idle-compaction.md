---
task_id: "0287"
title: "Update Hermes to v0.23.5 and prove idle compaction"
status: verified
iteration: 2
expect-reply-within: 24h
proof:
  kind: host-only
  branch: none
  sha: none
  run: none
  reason: >-
    Local host change only (Hermes v0.23.5 update, the idle-compaction config key, and the live
    gateway's compaction behaviour). No repository file changed, so there is no branch, no CI run
    and no ntfy receipt; `run: none` is earned by enumerating the workflows below, not assumed.
  files:
    - mailbox/files/0287/idle-compaction-proof.log
  applied_to:
    - "/home/astroboy/.hermes/hermes-agent — tree detached at a428f5344f777ccafe389c79d5b09384abef1437 (v0.23.5)"
    - "/home/astroboy/.hermes/config.yaml — compression.idle_compact_after_seconds: 3600"
    - "/home/astroboy/.hermes/profiles/cronrunner/config.yaml — compression.idle_compact_after_seconds: 3600"
    - "hermes-gateway.service (default profile) — re-started by Stephen 2026-11-30 13:24:19 MST, MainPID 1986725"
  evidence:
    - "gateway gate line: \"Idle compaction: 8561s idle >= 3600s, ~225,008 tokens > 104,857 floor\" (13:31:57 MST, live pid 1986725)"
    - "compaction done: messages=37->17 rough_tokens=~54,838; the same turn's API call went out at in=67,240 instead of ~225,000"
    - "next pickup: history=18, in=67,266, cache 100%, no second Idle compaction line (no re-compaction loop)"
    - "state.db: session local-3be73c2… now 23 rows compacted=1, 18 active, message_count=18"
    - "old pid 152866 gone; new MainPID 1986725 launched the v0.23.5 tree a428f5344f7"
    - "control: the same session's 11:05-11:09 turns on the old pid ran in=224,915/224,944/224,968 with no Idle compaction line at all"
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
  rates_used: "unknown"
  cost_usd: unknown
  note: "The worker harness exposes no per-call usage objects; the two delegated proof turns' usage is quoted from agent.log in the body (in=67,240/out=11 and in=67,266/out=8) rather than estimated."
notes: |-
  STAGED — all four criteria met after Stephen re-started the gateway himself at 13:24:19 MST.
  Criterion 4 (a real >=3600 s idle compaction on the live service) is now PROVED, not inferred.

  THIS TICK: resumed the parked 0287 because inbox/0291 is the nudge that unblocks it (the task
  itself says the restart was Stephen's). No new pickup: iteration stays at 2. What it did:
  waited for the restart to show up, then ran one pickup on the idle proof session and one
  follow-up pickup to show where the next turn starts. No config edit, no update, no restart,
  no pane touched.

  THE PROOF (verbatim lines in mailbox/files/0287/idle-compaction-proof.log):
   - gateway: MainPID 1986725, ActiveEnterTimestamp 2026-11-30 13:24:19 MST; the pre-update pid
     152866 is gone; the launched tree is a428f5344f777ccafe389c79d5b09384abef1437 = v0.23.5.
   - session local-3be73c2… idle since 11:09:19 (8,549 s). Its next message, at 13:31:57, logged
     "Idle compaction: 8561s idle >= 3600s, ~225,008 tokens > 104,857 floor", compression ran
     37 -> 17 messages (~54,838 rough tokens), and the turn's first API call went out at
     in=67,240 instead of ~225,000.
   - the next pickup two minutes later ran history=18, in=67,266 (cache 100%), with no second
     Idle compaction line — the summarized transcript is what the session now carries
     (state.db: 23 rows compacted=1, 18 active, message_count=18).
   - that gate line is the live-process read-back the nudge asked for: 3600 is the value the
     gateway itself loaded. The contrast that makes it non-vacuous: the same session's
     11:05-11:09 turns on the OLD pid ran at in=224,915/224,944/224,968 with no such line.

  Corrections to the parked notes: the "armed ~4 minute systemd-run restart" never existed and
  was already withdrawn on 11-30 11:45; nothing was pending this time either — the process
  change is Stephen's own manual restart, timestamped above.

  DEVIATIONS: (i) two deepseek-flash turns were run on the proof session (trigger + next
  pickup) — the only spend this tick added; (ii) the earlier 5 s threshold probe is still
  declared in the body as history and both profiles read 3600 now; (iii) 0291 was marked
  status: superseded in this same commit so the wake gate stops treating it as new work.

  `run: none` is earned by enumeration, not assumed: .github/workflows/ holds six workflows
  (android-build, android-companion-v0, backend, detection-sim, platformio, website-check) and
  every one triggers on a branch allow-list and/or repo paths (android/, backend/, python/,
  firmware/, website/). Nothing in any of them can observe a change under ~/.hermes, and this
  task has no branch, so no run is triggerable. No ntfy receipt: there is no compiled artifact.

  Cost block is `unknown` because this harness exposes no per-call usage objects to the worker;
  the DeepSeek usage of the two proof turns is quoted from agent.log in the body instead.

---

# 0287 — Hermes v0.23.5 + idle compaction

Local-only change on the laptop. No repo branch, no CI run — the task said so itself.
**All four criteria are met.** Criterion 4 — a real >=3600 s idle compaction — fired on the live
gateway at 13:31 MST on 2026-11-30, after Stephen re-started it himself; `proof:` is therefore
`kind: host-only` (no branch, no CI run, no ntfy receipt).

## 1. Update: v0.23.2 -> v0.23.5 (stable channel) — DONE

Install method is `git` (`/home/astroboy/.hermes/hermes-agent`, `install-stamp.json`
`updateMechanism: self`), so the update path is the product's own updater, not a package
manager. `hermes update --check` resolved the stable channel to exactly the requested release
before anything was touched:

```
$ hermes update --check
→ Update channel: stable
→ Selected release available: stable v0.23.5 (a428f5344f77)
  Run `hermes update` to install it.
```

`hermes update --plan` (read-only) named what it would restart:

```
Update plan:
  Install: git (v0.23.2 @ ae2a81cc)
  Profiles: default, cronrunner, jobsearch, tim
  Running services to restart (1):
    • gateway [default] pid 152866 — systemd @ ae2a81cc
      restart: systemctl restart (drain-first SIGUSR1 when supported)
```

The update itself (3m46s):

```
$ hermes update --yes --no-gateway-restart
→ Switching to source commit a428f5344f
→ Pulling updates...
⚠ Local changes were restored on top of the updated codebase.
  ✓ Cleared 155 stale __pycache__ directories
  ℹ Updating config format (v53 → v54)…
✓ Update complete! (v0.23.2 → v0.23.5) [detached @ a428f5344f7]
→ Gateway restart deferred (--no-gateway-restart); restart gateways separately.
```

Version and tree after the update (`mailbox/files/0287/version-and-tree.txt`):

```
$ hermes --version
Hermes Agent v0.23.5 (2026.9.24) · stable · local a428f5344f77
Install directory: /home/astroboy/.hermes/hermes-agent
Install method: git
Python: 3.14.9

$ git -C ~/.hermes/hermes-agent log --oneline -1
a428f5344f7 fix(cli): decode raw arrows at the read, keep every other key as it was

$ git -C ~/.hermes/hermes-agent status --short
 M tools/tts_tool.py
```

The one local uncommitted file (`tools/tts_tool.py`, a 23-line timeout fix) was stashed by the
updater and restored cleanly — the tree carries exactly the same single modification as before
the update.

## 2. Config: `compression.idle_compact_after_seconds: 3600` — DONE

Set through the supported CLI, in both the worker profile and the default profile the gateway
serves:

```
$ grep -n idle_compact /home/astroboy/.hermes/config.yaml \
      /home/astroboy/.hermes/profiles/cronrunner/config.yaml
/home/astroboy/.hermes/config.yaml:62:  idle_compact_after_seconds: 3600
/home/astroboy/.hermes/profiles/cronrunner/config.yaml:74:  idle_compact_after_seconds: 3600

$ hermes config get compression.idle_compact_after_seconds            -> 3600
$ hermes -p cronrunner config get compression.idle_compact_after_seconds -> 3600
```

Full before/after diff (`mailbox/files/0287/config-diff.txt`) — the only changes are the key and
the format version the updater bumped; comment lines are unchanged (46→46, 36→36):

```
-  idle_compact_after_seconds: 0
+  idle_compact_after_seconds: 3600
-_config_version: 53
+_config_version: 54
```

## 3. Gateway and worker cycle after the update — VERIFIED (live gateway included)

- `hermes doctor` on a fresh v0.23.5 process: **All checks passed** (Python env, packages,
  config files, skills, all profiles).
- A fresh v0.23.5 gateway was booted and stopped in an isolated `HERMES_HOME`
  (`hermes gateway run --force`, SIGTERM after 40 s). It came up, loaded plugins, ran its cron
  scheduler and shut down cleanly. Stephen's running gateway and its bot connections were never
  touched; the one platform it reported (WhatsApp "enabled but not paired") is an artifact of
  that scratch home, not of the real service.
- A normal agent turn on the new code:

```
$ hermes -p cronrunner chat -q "Reply with exactly the word: worker-cycle-ok" --oneshot -Q
worker-cycle-ok
real 0m5.908s
```

- **Live service now verified.** Stephen restarted the gateway himself, outside the agent, at
  **2026-11-30 13:24:19 MST**. The service is a new process — **MainPID 1986725**; the
  pre-update pid **152866 is gone** (`ps` returns nothing) — launching the v0.23.5 tree at
  `a428f5344f777ccafe389c79d5b09384abef1437`. The discriminating old-vs-new pair: the same
  session ran turns at 11:05-11:09 on pid 152866 at in=224,915 / 224,944 / 224,968 with **no**
  idle-compaction line, and its 13:31 turn on pid 1986725 opened with one. The setting, not the
  feature, was the difference.

## 4. Idle compaction — PROVED on the live gateway

Two real idle windows were run and both came up empty, and the cause is now understood:

1. **Cron session refused.** The biggest old worker session (`local-fa60cf47…`, 258 messages)
   was resumed and left idle for 63 minutes. When the message was finally sent the CLI refused
   it: *"This chat belongs to a scheduled job and only runs that job, so your message was not
   run."* Cron sessions are read-only by design — they cannot be the subject of the proof.
2. **Local session, 63 minutes idle, 225K tokens — no compaction.** A local `deepseek-flash`
   session was filled to 644,197 characters (~225K tokens, 21 % of a 1M context) and idled from
   10:02 to 11:05. The next pickup ran (`IDLE-COMPACTION-PROOF-OK`), but ctx stayed at 225K and
   no `Idle compaction:` line was logged (`mailbox/files/0287/idle-proof-attempt-3600s.log`).
3. **Control probe.** The same session with `idle_compact_after_seconds` temporarily set to
   **5 s** and 60 s of real idle also did not fire. That rules out the threshold being the
   reason and points at the first guard in `_idle_compaction` (the setting itself).

Root cause: `hermes chat` does not run its turn in its own process — it submits it to the
running gateway. `agent.log` shows it plainly:

```
INFO gateway.run: response ready: platform=local chat=local-3be73c2…
```

That gateway (pid 152866) started on **2026-11-19** and holds the config it loaded then, i.e.
before this key existed. So `agent.compression_idle_compact_after_seconds` is 0 in the only
process that could compact, and `_idle_compaction` returns at
`if not (agent.compression_enabled and _idle_after > 0 and messages)`. This is the same fact the
updater warns about ("Gateways may still be serving pre-update modules").

The v0.23.5 mechanism itself checks out (`mailbox/files/0287/idle-compaction-diagnosis.txt`):
`_idle_compaction` takes its gap from the newest *pre-turn transcript* timestamp
(`idle_reference_timestamp`, #79357 — added precisely because the in-memory `_last_activity_ts`
is re-stamped at every turn entry), and calling that function on the stored rows returns a real
3809 s gap; `_should_idle_compact` returns **True** for that gap at 224,915 tokens against a
100,000-token floor. But "the code would fire if the process had the config" is a conclusion,
not the proof the task asks for.

### The proof (2026-11-30 13:31 MST, live gateway pid 1986725)

One real idle window, then one pickup. The session `local-3be73c2…` (deepseek-flash, 36 messages,
644,353 transcript characters) had gone idle at **11:09:19** — 8,549 s before this turn. Sending
its next message through the gateway produced, in the gateway's own log
(`~/.hermes/profiles/cronrunner/logs/agent.log`):

```
13:31:57,882 [local-3be73c2…] agent.turn_context: conversation turn: session=local-3be73c2… history=36
13:31:57,892 [local-3be73c2…] agent.turn_context: Idle compaction: 8561s idle >= 3600s,
             ~225,008 tokens > 104,857 floor (last compaction produced ~n/a)
13:31:57,894 agent.conversation_compression: context compression started: … messages=37 tokens=~225,008
13:32:15,463 agent.conversation_compression: context compression done: … messages=37->17 rough_tokens=~54,838
13:32:18,123 [local-3be73c2…] agent.conversation_loop: API call #1: … in=67240 out=11
```

That gate line is also the **read-back from the live process**: `8561s idle >= 3600s` is the value
the gateway itself loaded into `compression_idle_compact_after_seconds`. Had it still held the
pre-update process's 0, `_idle_compaction` would have returned at its first guard exactly as it
did at 11:05-11:09 on pid 152866.

The next pickup starts from the summarized transcript — same session, a second message two
minutes later:

```
13:32:54,166 [local-3be73c2…] conversation turn: … history=18 msg='Reply with exactly: SECOND-PICKUP-OK'
13:32:55,325 [local-3be73c2…] API call #1: … in=67266 out=8   (cache=67072/67266, 100%)
```

`history=18` (was 36), in=67,266 tokens on the wire (was 224,968), and **no second `Idle
compaction` line** — the stretch was already handled, so there is no re-compaction loop. In
state.db the session now carries 23 rows with `compacted=1` and 18 active rows
(`message_count=18`).

Raw bundle (all commands and outputs, including the CLI config read-back and the gateway process
table): `mailbox/files/0287/idle-compaction-proof.log`.

## 5. Resume integration (OSC 7577) — observation only

It shows as installed and enabled:
- `hermes_cli/program_resume.py` ("OSC 7577 Program Resume reporting for the interactive CLI
  surfaces") is present in the v0.23.5 tree;
- live config reads `display.program_status = true` and `display.program_resume = true`;
- the resumed CLI sessions above started with program-resume reporting active.

## Deviations

1. `compression.idle_compact_after_seconds` was temporarily 5 s for the control probe; both
   profiles are back at 3600 (verified by `grep`).
2. The live gateway restart was performed by **Stephen**, outside the agent (2026-11-30 13:24:19
   MST); this tick did not issue it and could not — the agent harness refuses gateway-lifecycle
   commands from inside the gateway process (guard: `cron/lifecycle_guard.py`). Nothing was routed
   around that guard. Two deepseek-flash turns were run on the proof session this tick (one to
   trigger the compaction, one to show the next pickup), which is the only spend this run added.
3. Two scratch `HERMES_HOME` gateways were started for observation and stopped; no messaging
   platform was connected and Stephen's gateway was not touched.

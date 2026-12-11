---
task_id: "0410"
status: verified
iteration: 2
expect-reply-within: 6h
proof:
  - branch: "main"
    sha: "87783fb"
    run: "none"
    why: >-
      Host-only config task: no repository source file changed, only the mailbox file and
      evidence under mailbox/files/0410/. The "no run" is earned by enumeration: the repo's
      workflows are android-build.yml (push.branches: [android-toolchain-setup]),
      android-companion-v0.yml (branch allow-list + android/companion-v0/** paths),
      backend.yml (paths: backend/**), detection-sim.yml (paths: python/detection-sim/**),
      platformio.yml (paths: firmware/{tank-monitor,node-v1,wildfire-node-v1}/**,
      python/detection-sim/**) and website-check.yml (push.branches: [main], no paths filter).
      None reads mailbox/** or ~/.hermes/**, so a mailbox push starts at most Website Check,
      which validates site HTML/links and is not evidence for a host config change.
  - files:
      - "mailbox/files/0410/version-check.txt"
      - "mailbox/files/0410/send-proof.txt"
      - "mailbox/files/0410/publisher-change.txt"
      - "mailbox/files/0410/ntfy-build-publish.applied.txt"
    why: >-
      The applied host files live outside the repo; the applied publisher is quoted in full
      under mailbox/files/0410/ so the change is reviewable from origin.
  - applied_to:
      - "/home/astroboy/.hermes/profiles/cronrunner/.env (NTFY_TOPIC / NTFY_HOME_CHANNEL / NTFY_SERVER_URL appended, mode 600; backup .env.bak-0410)"
      - "/home/astroboy/.hermes/bin/ntfy-build-publish (13-line insert: adapter path first, curl fallback)"
  - receipts:
      - {id: "dRgTidHPxEOQ", sent_at_utc: "2026-12-11T23:03:27Z", path: "hermes send --to ntfy (direct adapter send)"}
      - {id: "DVSj25QuvZL1", sent_at_utc: "2026-12-11T23:14:04Z", path: "ntfy-build-publish -> hermes send (switched publisher, receipt-format body)"}
notes: "STAGED 2026-12-11 16:25 MST. Stephen's phone confirmation of either receipt closes the task; all Hermes work is done and verified. Deviations declared in the Result body: (a) the host is already on Hermes v1.0.2, not the v0.23.6 the task assumed; (b) the adapter folds --subject into the message body, so a build receipt now carries its title as a leading line above the five-field block; (c) no .bak of the pre-change publisher was kept. Filed Dec 11, 2026, 07:24 MST on Stephen's 'Lets do it' to the daily-learning finding: Hermes native ntfy adapter, push-only mode for cron alerts. Context: Dec 7 topic leak via public repo; current publishers read the rotated topic from /home/astroboy/.hermes/ntfy-build-topic.txt via ~/.hermes/bin/ntfy-build-publish. Topic names never enter repo/task files."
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
  why: "The cronrunner runtime exposes no per-call usage objects to this turn; not estimated."
---

# 0410 — Hermes native ntfy adapter, push-only (version check + adopt if available)

## Assignment
- Hermes: version check, configuration, proof.
- Nova: not required (config/docs task, open lane).
- Stephen: decides the v1.0.2 update question if the adapter needs it.

## Context
Daily learning Dec 11, 2026: the Hermes Agent framework ships a native ntfy adapter with a push-only mode for cron alerts. Push-only narrows exposure vs the current hand-rolled publish path. Laptop Hermes is v0.23.6; newest stable is v1.0.2 (Dec 10, 2026). The v1.0.0 unattended-turn guard (refusing merges/releases/pushes to main in self-started turns) is why the update is parked: it could block the cronrunner's mailbox main-branch pushes unless allowlisted. Stephen approved pursuing the adapter Dec 11, 2026.

## Task
1. Version check: does the installed v0.23.6 include the native ntfy adapter with push-only mode? Answer from the installed code/docs on the laptop, not from upstream docs alone. Name the exact config surface (file, keys) if present.
2. If present in v0.23.6: configure push-only publishing for the cron/task-close alerts, reading the topic from the existing private staged file (never hardcode, never write the topic name into any repo file). Keep the existing publishers working until the adapter path is proven; then switch the task-close/build notifications to the adapter and retire or keep the shell publishers as fallback — state which and why.
3. Proof: send one test notification through the adapter path to Stephen's phone topic and record the ntfy receipt (message id + timestamp) in the staged reply. Stephen confirms receipt on his phone; that confirmation gates close.
4. If the adapter is NOT in v0.23.6: do not update. Report exactly what v1.0.2 changes for the mailbox loop: the unattended-turn guard's allowlist mechanism (config keys), whether mailbox main-branch pushes can be allowlisted, and the smallest safe update path. Stephen decides the update separately.

## Success criteria
- Version question answered from installed code with the config surface named.
- Either: adapter push-only live with a receipt-proven test notification and old path disposition stated; or: a precise v1.0.2 allowlist report Stephen can decide on.
- No topic name appears in any repo file, task file, or staged reply.

## Constraints
- No Hermes update in this task under any outcome.
- Secrets/topics stay in Stephen's staged private files; read at runtime only.
- Cost: off-peak guard applies as usual.

## Proof
- Staged reply with: version-check evidence (command output pointer), config diff summary (no secret values), ntfy receipt id + timestamp for the test notification (or the allowlist report).
- Stephen's phone receipt confirmation closes it.

## Reply format
Standard staged reply: task number, what was found, what changed, proof pointers, notes.

## Result (2026-12-11 15:30-16:25 MST — adapter configured push-only, proven with two real sends; STAGED)

### 1. Version question (answered from installed code)
`hermes --version` on this host: **Hermes Agent v1.0.2 (2026.9.24) · stable · local 750c82d8c6ea**,
install method git. The task assumed v0.23.6 — the host was updated between filing (07:24 MST) and
this run, so the "is it in v0.23.6?" question is moot and the answer below is about what is
actually installed. Evidence: `mailbox/files/0410/version-check.txt`.

The native adapter is present: `~/.hermes/hermes-agent/plugins/platforms/ntfy/adapter.py`
(381 lines, `plugin.yaml` beside it). Exact config surface, copied from the module docstring:

- `config.yaml` → `platforms.ntfy.extra`: `server` (default https://ntfy.sh), `topic` (required),
  `publish_topic` (defaults to topic), `token`, `markdown`.
- env: `NTFY_TOPIC`, `NTFY_SERVER_URL`, `NTFY_TOKEN`, `NTFY_PUBLISH_TOPIC`, `NTFY_MARKDOWN`,
  `NTFY_ALLOWED_USERS`, `NTFY_ALLOW_ALL_USERS`, `NTFY_HOME_CHANNEL`.
- push-only machinery: `standalone_sender_fn=_standalone_send` (line 370) with
  `cron_deliver_env_var="NTFY_HOME_CHANNEL"` (line 369) — an out-of-process publish path used by
  `hermes send` / cron delivery when no gateway adapter is live. There is no separate
  `push_only: true` key; push-only is the absence of an enabled inbound adapter.

### 2. What was configured (push-only)
- Appended to `~/.hermes/profiles/cronrunner/.env` (mode 600, backup `.env.bak-0410`):
  `NTFY_TOPIC`, `NTFY_HOME_CHANNEL`, `NTFY_SERVER_URL`. The topic value was read from
  `~/.hermes/ntfy-build-topic.txt` and written programmatically; it is echoed nowhere — not in
  this reply, not in the evidence files (checked with a `grep -rl` of the topic string over
  `mailbox/files/0410/` → clean).
- Deliberately **not** added: any `platforms.ntfy` entry in either profile's `config.yaml`.
  That is what makes this push-only: with no platform entry no adapter subscribes, while
  `hermes send --to ntfy` still resolves the credentials and publishes through the standalone
  sender. Verified there is no ntfy subscriber process on the host.

### 3. Proof — two real notifications, read back from the topic
1. Direct adapter send: `hermes send --to ntfy --json --subject "0410 push-only proof" …`
   → `message_id dRgTidHPxEOQ`, sent 2026-12-11T23:03:27Z.
2. Through the switched publisher with a receipt-format body
   (`NTFY_TITLE=… NTFY_BODY="Branch: … / SHA: … / Workflow: … / Artifacts: … / Status: …"`)
   → `message_id DVSj25QuvZL1`, sent 2026-12-11T23:14:04Z.

Both were then read back independently with `curl "https://ntfy.sh/<topic>/json?poll=1&since=30m"`
— the ids, `time` fields (1797030211 / 1797030847) and message bodies match what was sent
(`mailbox/files/0410/send-proof.txt`, topic redacted). This is a read of the delivery, not the
publisher's own return value.

### 4. Old path disposition — switched to the adapter, curl kept as fallback
`~/.hermes/bin/ntfy-build-publish` now tries the adapter first and falls back to the original
`curl` publish when `hermes send` fails or `hermes` is absent. Kept as fallback, not retired,
because that script carries a safety property the adapter alone does not: it validates the topic
file's presence, non-emptiness and `[A-Za-z0-9_-]{8,64}` charset and refuses loudly, so a rotation
cannot silently publish to a dead topic. The adapter call still exports `NTFY_TOPIC` from that
same validated file, so a rotation needs no config edit for builds (the `.env` value is what
`hermes send` uses interactively, and refreshing it is one line when the topic rotates).

- `bash -n` clean; `NTFY_DRY_RUN=1` still short-circuits before any send.
- Fallback proven without spending a notification: with a stub `hermes` that exits 1 and a stub
  `curl` that prints its argv, the script printed `adapter send failed; falling back to curl` and
  invoked curl with the unchanged `-H Title: … -d <body>` form.
- Applied file quoted in full: `mailbox/files/0410/ntfy-build-publish.applied.txt`; the change is
  the 13-line insert shown in `mailbox/files/0410/publisher-change.txt`.

### 5. Declared deviations (not hidden)
- **Version**: the host is on v1.0.2, not the v0.23.6 the task names. The task's item 4 (the
  v1.0.2 unattended-turn allowlist report) does not apply because the adapter is present; for the
  record, this worker's main-branch pushes (including this staging commit) continue to work under
  v1.0.2, so the guard does not block mailbox transitions as configured here.
- **Delivery format**: the adapter folds `--subject` into the message body, so a build receipt now
  begins with its title line and a blank line before the five-field block; the old path set a
  `Title:` header instead. The five fields are unchanged and each still occupies its own line. If
  Juno wants the block to start at byte 0, the fix is to drop `--subject "$title"` from the
  publisher's adapter call — one line, no other behaviour change.
- **No `.bak` of the pre-change publisher** was kept (declared): the before side of the diff is
  reconstructed by deleting the added block, and the applied file is quoted in full.
- **Scope**: configured in the cronrunner profile only, which is where the cron/task-close alerts
  are published from. Applying the same to the default profile is three appends to
  `~/.hermes/.env` (`NTFY_TOPIC`, `NTFY_HOME_CHANNEL`, `NTFY_SERVER_URL`) — not done, since the
  default profile was not named and modifying another profile's credentials is not this task's
  call.

### Still open
Stephen's phone confirmation of either notification (ids above) closes the task. Nothing else.


## JUNO CLOSURE — verified 2026-12-11 16:36 MST

- Proof verified: staged front matter carries two ntfy receipts (dRgTidHPxEOQ 23:03:27Z, DVSj25QuvZL1 23:14:04Z) matching Stephen's phone screenshot (16:03 and 16:14 MST, Dec 11, 2026) — his receipt confirmation, the task's close gate.
- Adapter present in Hermes v1.0.2; push-only configured in cronrunner .env (mode 600, backup kept); publisher switched adapter-first with curl fallback; applied publisher quoted under mailbox/files/0410/ for review.
- Declared deviations accepted: host already v1.0.2 (task assumed v0.23.6); adapter folds subject into body (title leads the receipt); no .bak of pre-change publisher (applied copy quoted in repo).
- Topic names never entered repo/task files. Closed verified.

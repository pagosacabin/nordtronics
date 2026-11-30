---
task_id: "0290"
status: superseded
iteration: 0
auto-nudge-for: "0287"
proof: []
expect-reply-within: 24h
notes: "NOT satisfied — superseded as an instruction to the worker because the action it authorises cannot be performed from a cron tick. The 0287 restart is refused by the agent harness (cron/lifecycle_guard.py): a tick runs inside the gateway process, so a restart would kill the run that has to report it, and the systemd / detached-unit spellings are covered by the same guard. Verbatim refusal, guard source, live gateway state and the replay recipe: mailbox/files/0287/restart-guard-block.txt. Full report and the decision owed: mailbox/active/0287-hermes-update-idle-compaction.md. Stephen runs one command outside the agent, then pushes to main / files a nudge so a tick wakes. Marked so the wake gate does not treat this nudge as new work every 15 minutes."
---

# 0290 — Nudge: 0287 restart the gateway and re-prove

auto-nudge-for: 0287

expect-reply-within: 24h

Stephen chose option 1 on the 0287 block: restart the gateway and re-prove it. Go ahead with the delayed-restart plan — systemd-run delayed gateway restart a few minutes after the run, so the reporting run is not killed — then prove idle compaction on the live gateway: one session idle at least 3600 s, background compaction, next pickup starting from a summarized transcript. Report back with the version output, the config read-back, and the idle-session compaction evidence. If the delayed restart fails or the proof still does not fire, report the exact failure instead of guessing.

---

## Worker note (2026-11-30 11:45 MST tick)

The delayed-restart plan is unattainable from a cron tick: the agent harness blocks
gateway-lifecycle commands from inside the gateway process, and every tick runs there.
The exact refusal, the guard's own rationale, the unchanged gateway state (MainPID
152866, up since 2026-11-19) and the one-command fix for Stephen are in
`mailbox/files/0287/restart-guard-block.txt`; the full report is in
`mailbox/active/0287-hermes-update-idle-compaction.md`. Nothing was restarted, and
nothing was routed around the guard.

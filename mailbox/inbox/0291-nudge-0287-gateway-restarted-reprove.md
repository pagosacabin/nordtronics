---
task_id: "0291"
status: superseded
iteration: 0
auto-nudge-for: "0287"
proof: []
expect-reply-within: 24h
notes: "SATISFIED — 0287 was staged in 320a805 (2026-11-30 13:36 MST) after Stephen's own gateway re-start at 13:24:19 MST. The live gateway (MainPID 1986725, v0.23.5 tree a428f5344f7) logged 'Idle compaction: 8561s idle >= 3600s, ~225,008 tokens > 104,857 floor', compacted the proof session 37 -> 17 messages, and the next pickup ran at history=18 / in=67,266 with no re-fire. Marked superseded so the wake gate stops treating this satisfied nudge as new work; evidence in mailbox/files/0287/idle-compaction-proof.log."
---

# 0291 — Nudge: 0287 gateway restarted, re-run the idle proof

auto-nudge-for: 0287

expect-reply-within: 24h

Stephen restarted the gateway himself with `hermes gateway restart` outside the agent, per his choice on the 0287 block. Verify the live gateway is the new process (new pid, v0.23.5, idle_compact_after_seconds 3600 actually loaded — not 0), then re-run the idle-compaction proof: one session idle at least 3600 s, background compaction, next pickup starting from a summarized transcript. Report the version output, the config read-back from the live process, and the idle-session compaction evidence. If the setting still reads 0 or the proof does not fire, report the exact failure instead of guessing.

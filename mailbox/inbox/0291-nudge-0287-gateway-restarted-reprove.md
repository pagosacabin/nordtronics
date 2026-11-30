# 0291 — Nudge: 0287 gateway restarted, re-run the idle proof

auto-nudge-for: 0287

expect-reply-within: 24h

Stephen restarted the gateway himself with `hermes gateway restart` outside the agent, per his choice on the 0287 block. Verify the live gateway is the new process (new pid, v0.23.5, idle_compact_after_seconds 3600 actually loaded — not 0), then re-run the idle-compaction proof: one session idle at least 3600 s, background compaction, next pickup starting from a summarized transcript. Report the version output, the config read-back from the live process, and the idle-session compaction evidence. If the setting still reads 0 or the proof does not fire, report the exact failure instead of guessing.

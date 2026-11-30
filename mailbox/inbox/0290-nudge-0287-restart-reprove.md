# 0290 — Nudge: 0287 restart the gateway and re-prove

auto-nudge-for: 0287

expect-reply-within: 24h

Stephen chose option 1 on the 0287 block: restart the gateway and re-prove it. Go ahead with the delayed-restart plan — systemd-run delayed gateway restart a few minutes after the run, so the reporting run is not killed — then prove idle compaction on the live gateway: one session idle at least 3600 s, background compaction, next pickup starting from a summarized transcript. Report back with the version output, the config read-back, and the idle-session compaction evidence. If the delayed restart fails or the proof still does not fire, report the exact failure instead of guessing.

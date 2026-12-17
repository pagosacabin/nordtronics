---
task_id: "0448"
status: inbox
iteration: 1
proof: []
expect-reply-within: 6h
depends-on: []
notes: "Stephen Dec 16 17:27 MST"
---

# 0448 — Cronrunner Herdr-core access

Root crawl cause: cron workers claim seat tasks, cannot drive Herdr panes, stage documentation/placeholder proof. Juno SSH+hc works headless; cronrunner is local, gap is profile/PATH/socket/toolset.

Task: diagnose exact blocker, wire herdr-core into cronrunner profile, prove cron-run send/read to a seat pane (Graphics t4d) and Architecture agent launch in t4f. Success: cron tick feeds a seat, seat turn starts, proof commits. No placeholder SHA.

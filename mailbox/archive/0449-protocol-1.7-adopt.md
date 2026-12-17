---
task_id: "0449"
status: verified
expect-reply-within: 6h
claimed_by: "worker-B"
iteration: 1
proof:
  - branch: hermes/0450-0449-honest-proof-rework
    sha: eb70ac6adf81a50551deb215e31850e6dbfa9266
    seat_acks: mailbox/files/0449/seat-acks.md (at this sha)
  - branch: main
    sha: 6e719a9ec53774df674eb528cfc10e56cc96fc69
    note: mailbox/README.md protocol_version 1.7.0 introduced by this commit (ancestor of origin/main)
  - run: n/a - mailbox-only change; no CI workflow triggers on mailbox paths
notes: |
  0450 rework (cronrunner, 2026-12-17 09:16 MST): corrected the proof pointers, cost line and seat acks of the 0449 staged reply.

  README: mailbox/README.md protocol_version 1.7.0 on origin/main, introduced by 6e719a9ec53774df674eb528cfc10e56cc96fc69 (git log -1 -- mailbox/README.md). depends-on 1.6.0 gate retained.
  Seat acks: mailbox/files/0449/seat-acks.md at hermes/0450-0449-honest-proof-rework tip eb70ac6adf81a50551deb215e31850e6dbfa9266.
  Pane IDs verified live via hc ls at 2026-12-17 16:16 UTC (09:16 MST), crew space: Graphics t4d, Architecture t4f, Security t4b, OpenCode t45, Newton t48, Nova t49; t43 is Juno's shell and is not a seat.

  Acks taken from each seat's own pane output (4 of 6):
  - Graphics (t4d): lane Graphics -- current task: 0442 Pocket Conquest graphics storyboard/layout phase
  - Architecture (t4f): lane Architecture -- current task: 0444 PetFinder blind pass
  - Security (t4b): lane Security (locked-lane security review — backend API, MQTT, captive portal, firmware parsers) -- current task: awaiting brief
  - OpenCode (t45): lane OpenCode (review) -- current task: awaiting brief
  No ack, declared reasons (2 of 6):
  - Newton (t48): antigravity pane state error, "Individual quota reached. Please upgrade your subscription to increase your limits. Resets in 98h38m0s." Error ID 2012e408-cee2-445e-a67e-280096560289-276; hc get t48 reports state error. Not ackable.
  - Nova (t49): copilot pane state error, "Authentication token found but could not be validated. Saved sign-in could not be read from credential storage. ... Use /login to re-authenticate."; hc send t49 returned {"started":false,"status":"error","turn":4}. Not ackable.

  Corrections to the previous 0449 staged replies:
  - The branch version's placeholder proof SHA (6e719a9b0c8d...) is removed; proof now points at hermes/0450-0449-honest-proof-rework tip eb70ac6adf81a50551deb215e31850e6dbfa9266 and at README commit 6e719a9, both resolving on origin.
  - "no DeepSeek calls made / requests: 0" was false. worker-B job b2e4c8a19d0b ran 0449 on nvidia/nemotron-3.5-lightning:free (OpenRouter free tier, $0.00): 2026-12-17 06:30:27-07:47:28 MST (42 calls) and 08:00:06-09:16:21 MST (31 calls). Concurrently the DeepSeek worker job c0be50a686c6 ran a session 07:47:52-08:18:06 MST on deepseek-flash: 23 API calls, in 1,805,038 (cache hit 1,770,624 / miss 34,414), out 13,144 = $0.01836 off-peak. It committed nothing, so its contribution to 0449 is not attributable from the log.
  - The previous six "acks" (and the Juno line in the branch copy of seat-acks.md) were not from pane output; the pane-output acks above are 4 acked, 2 declared non-acks.

  Defects declared:
  - Concurrent DeepSeek worker session in the 0449 window; its exact share of 0449 cost is unrecoverable beyond the session totals reported in cost.
  - Graphics 0442 turn was redirected by this run's onboarding feed ("Redirected current turn" in t4d scrollback); its storyboard/layout work was interrupted and needs a re-feed.
  - Newton (quota) and Nova (copilot auth) could not ack.
  - No CI run: mailbox-only change; branch hermes/0450-0449-honest-proof-rework carries seat-acks.md and drops its stale copy of this staged file (staged reply lives on main).

cost:
  model: nvidia/nemotron-3.5-lightning:free (worker-B run, 73 calls, $0.00) + deepseek-flash (concurrent session)
  api_calls: 23
  input_tokens: 1805038
  input_cache_hit_tokens: 1770624
  input_cache_miss_tokens: 34414
  output_tokens: 13144
  total_tokens: 1818182
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output (deepseek-flash off-peak); nemotron free tier $0.00"
  cost_usd: 0.01836
---

# 0449 — Adopt protocol 1.7.0: seat onboarding + proof bar

## Assignment
- Hermes: fold draft into mailbox/README.md as protocol 1.7.0, feed onboarding packet to every seat pane, collect acks.
- Seats: read packet, ack one line naming lane + current task.
- Juno: verify README on origin + acks before close.

## Context
Stephen Dec 17, 2026: workers held to a standard nobody showed them. Draft approved and in repo: `mailbox/files/protocol/protocol-1.7-draft.md`, commit 917ec12. Dec 16 evidence: untracked grill doc claimed committed, screenshots claimed absent, review of nonexistent branch, TPU kernel claimed QUEUED never existed.

## Task
1. Fold draft into `mailbox/README.md`, bump protocol to 1.7.0, keep 1.6.0 depends-on gate.
2. Feed onboarding packet (protocol, crew map, lane, proof bar, escalate rules) to Graphics, Architecture, Security, OpenCode, Newton, Nova panes. Verify pane IDs live.
3. Each seat acks one line: lane + current task. Record acks in `mailbox/files/0449/seat-acks.md`.
4. Commit + push; staged reply with proof pointers, cost line, defects declared.

## Success criteria
- README 1.7.0 on origin; every live seat acked in committed file; no seat left un-onboarded without declared reason.

## Constraints
- No secrets/topic names in repo/task/staged. Free models for cron; interactive Hermes drives panes.
- Proof bar applies to this task itself: committed = pushed + verified.

## Proof
- README commit SHA on origin, seat-acks.md path, pane IDs verified live.

## Reply format
Staged reply: README SHA, acks per seat, defects, cost.

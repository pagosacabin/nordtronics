# Seat acks — protocol 1.7.0 / task 0449 (corrected 2026-12-17, task 0450)

Pane IDs verified live via `hc ls` at 2026-12-17 16:16 UTC (09:16 MST), crew space:
Graphics t4d · Architecture t4f · Security t4b · OpenCode t45 · Newton t48 · Nova t49.
Juno (t43) is not a seat and is not listed as an ack.

Onboarding packet re-fed to each pane via `hc send` at 16:17–16:18 UTC:
"PROTOCOL 1.7.0 onboarding (mailbox/README.md; draft mailbox/files/protocol/protocol-1.7-draft.md sections 1 crew map, 3 proof bar, 5 escalate).
Reply with ONE line only, no other work: Seat: <your lane> -- current task: <task or awaiting brief>."

## Acked from the seat's own pane output (4 of 6)

- Graphics (t4d): "Seat: Graphics -- current task: 0442 Pocket Conquest graphics storyboard/layout phase"
- Architecture (t4f): "Seat: Architecture -- current task: 0444 PetFinder blind pass"
- Security (t4b): "Seat: Security (locked-lane security review — backend API, MQTT, captive portal, firmware parsers) -- current task: awaiting brief"
- OpenCode (t45): "Seat: OpenCode (review) -- current task: awaiting brief"

## No ack — declared reasons (2 of 6)

- Newton (t48): not ackable — antigravity pane returns quota error on every send. `hc get t48` → `{"app":"antigravity","state":"error","msg":"Individual quota reached. Please upgrade your subscription to increase your limits. Resets in 98h38m0s."}` (Error ID 2012e408-cee2-445e-a67e-280096560289-276; the 16:18 UTC attempt reported resets in 101h16m27s, Error ID ...-274). No ack line recorded.
- Nova (t49): not ackable — copilot pane cannot authenticate. `hc send t49` → `{"started":false,"status":"error","turn":4}`; pane output: "Authentication token found but could not be validated. Saved sign-in could not be read from credential storage. ... Use /login to re-authenticate." No ack line recorded.

## Defects declared

- Graphics t4d was mid-turn on 0442 when the packet arrived; `hc send` redirected that turn ("Redirected current turn ...") and Graphics answered the ack instead. Its 0442 storyboard/layout work was interrupted and needs a re-feed.
- Architecture t4f finished its in-flight 0444 turn, then acked.

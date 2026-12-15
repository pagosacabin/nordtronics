---
task_id: "0430"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-15T20:50:41+00:00"
lease_until: "2026-12-15T22:20:41+00:00"
---

# 0430 — Every specialist seat gets a visible Herdr pane (standing rule)

## Assignment
- Hermes: create pane for Security officer seat; encode rule for future seats.
- Juno: verify pane live and talkable.

## Context
Stephen Dec 15, 2026 standing rule: any seat/sub-agent we set up lives in Herdr desktop, visible, so Stephen can see what it's doing and Juno/Hermes can talk to it. First instance: Security officer seat (0429) currently a profile only, no pane — verified absent Dec 15 13:19 MST (panes: Hermes t47, Newton t48, Nova t49, OpenCode t45, Juno t43, repo shells t3m/t3n).

## Task
1. Create a persistent Herdr pane/tab for the Security officer seat in the crew space, labeled clearly (tab named for the seat), running the seat profile so its work is visible live.
2. Prove Juno can read the pane and Hermes can route a locked-lane review to it visibly (not headless).
3. Encode the standing rule in mailbox/README.md + crew vault: new seats get a Herdr pane at creation, same as Hermes/Newton/Nova.

## Success criteria
- Security officer pane live in crew space, readable, routing proven; rule written down.

## Constraints
- Standard cost tier. Seat keeps DeepSeek Flash, no fallback (0429).

## Proof
- Pane address/tab, screenshot or pane read, README/vault pointers, cost line.

## Reply format
Staged reply: pane details, routing proof.

## Addendum Dec 15, 2026 13:20 MST (Stephen)
OpenCode seat must stay running and in use — spreading work across free models is the point, quality still matters. Juno verified Dec 15 13:20 MST: t45 pane live but OpenCode program ended, idle shell in ~/wt/0392-pr11. Task extension: relaunch OpenCode in t45, keep it fed with review work, and add a liveness expectation — if a seat pane's program ends, Hermes relaunches it or reports it, never leaves a dead shell sitting.

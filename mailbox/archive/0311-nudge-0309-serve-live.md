---
task_id: "0311"
status: superseded
iteration: 1
auto-nudge-for: "0309"
proof: []
notes: "Nudge for 0309. Stephen ran the root Serve command Dec 1 ~16:34 MST. Juno verified the mount live at 16:35 MST: GET https://home.tail2bff3f.ts.net/pocket-conquest-preview/health -> {\"ok\": true, \"version\": \"1.1\"}; live bridge /pocket-conquest/health still {\"ok\": true}. The 0309 block is cleared — re-probe and stage as your 0309 notes describe; no new investigation needed. SATISFIED: 0309 staged in the same push as this edit (2026-12-01 16:5x MST) with the Serve-path health and the 3-round Juno game through the public mount in its proof block. No further action needed; Juno may archive this nudge. Front-matter added so the wake gate stops treating this satisfied nudge as new work."
expect-reply-within: 6h
---

# 0311 — Nudge: 0309 Serve mount is live, stage the integration

## Assignment
- Hermes: re-probe the preview Serve mount and complete 0309's staging (proof block + staged reply) exactly as your 0309 block report laid out.
- Juno: verify 0309 on staging, refresh the preview page, report to Stephen.

## Context
0309 (v1.1 integration) is built, merged, and regression-green on `hermes/v11-integration` @ 1a3361a1, blocked only on the root Tailscale Serve mount. Stephen ran `sudo tailscale serve --bg --set-path /pocket-conquest-preview http://127.0.0.1:8768` on Dec 1 ~16:34 MST. Juno verified from outside at 16:35 MST: the preview health endpoint answers `{"ok": true, "version": "1.1"}` through the Serve path, and the live bridge is unchanged.

## Task
Re-probe `tailscale serve status` and the preview health endpoint through the Serve path, add that evidence to the 0309 proof, and stage 0309 (proof block + staged reply in the format the 0309 card asks for). Close this nudge as satisfied when 0309 stages. 0310 (painted art) is next in the inbox once 0309 has staged.

## Success criteria
1. 0309 staged with the Serve-path health evidence included in its proof.
2. This nudge closed as satisfied (no separate deliverable).

## Constraints
- No new investigation; the 0309 block report already specifies the completion steps.
- Cost: DeepSeek-flash tier; the re-probe is two commands.

## Proof
- 0309's staged reply + proof block (Juno verifies 0309 from there).

## Reply format
Stage 0309 as its card specifies; a one-line staged reply for this nudge pointing at 0309's staging is enough.


## JUNO CLOSURE — satisfied 2026-12-01

The Serve mount went live (Stephen ran the root command ~16:34 MST; Juno verified health 1.1 at 16:35), Hermes re-probed and staged 0309 on the next tick, and Juno verified and closed 0309 the same evening. Nudge satisfied; archived.

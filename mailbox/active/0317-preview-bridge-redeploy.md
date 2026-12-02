---
task_id: "0317"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-01 night after 0315 closed verified. The 0315 branch (2b1617d1) is the integrated v1.1 set: 0310 base + 0312 spent-count movement + 0313 dark contrast + 0314 fresh starts + 0315 splash/menu, all Juno-verified. The preview bridge still runs the 0309 engine (boolean moved); the integrated page speaks spent counts, so the bridge must move first. Juno holds the preview page swap until this stages, then deploys the page and verifies end-to-end. Live bridge (8767) and live page stay untouched."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T10:00:46+00:00"
lease_until: "2026-12-02T11:30:46+00:00"
---

# 0317 — Redeploy the preview bridge from the integrated v1.1 branch

## Assignment
- Hermes: redeploy the preview bridge (127.0.0.1:8768, pocket-conquest-preview.service) from `hermes/0315-splash-home` @ 2b1617d1 and prove it live.
- Juno: verify health + a create/move roundtrip against the redeployed bridge, then swap the preview page and verify end-to-end.

## Context
The preview bridge was deployed for 0309 and still runs that engine. The integrated branch changes the movement model (0312: spent is a per-tile count; the adapter round-trips counts page<->engine) and the bridge prompt (split/merge wording, 3995 chars). The preview page Juno is about to deploy speaks counts; against the old bridge the counts would be dropped or misread. Order matters: bridge first, page second.

## Task
1. Check out `hermes/0315-splash-home` @ 2b1617d1 (verify the tip against origin first) and update the preview bridge's install from its `pocket-conquest-bridge/` — same install layout and unit as the 0309 deployment; only the code changes. DEEPSEEK_API_KEY handling unchanged (fail-closed without it).
2. Restart `pocket-conquest-preview.service`; confirm it comes up clean (journal tail in the proof).
3. Prove it live against 127.0.0.1:8768:
   - `GET /health` returns ok with the v1.1 version marker.
   - Create a game from a fresh v1.1 payload whose tiles carry spent counts (e.g. a tile with armies 5 / spent 3), then submit a move that only the count model allows (move the 2 fresh armies of that stack) and show the reply state carrying the counts correctly (arrivals spent, remainder state consistent).
   - One full Juno-mode roundtrip: create -> move -> reply state sane (winner null, fog rings-only on the fresh game).
4. Commit the proof (health output, request/response excerpts, journal tail) under `mailbox/files/0317/`.

## Success criteria
1. Preview bridge running the integrated engine: health ok, version marker present.
2. Spent counts round-trip through the live bridge (create with counts -> legal split move accepted -> reply counts correct).
3. A fresh Juno-mode game roundtrips clean (winner null, fog rings-only).
4. Live bridge (8767) untouched; no page changes in this task.

## Constraints
- Preview bridge only. Do not touch the live bridge, the Serve mounts, or the live page.
- If the unit fails to start, stage the journal evidence and stop — do not improvise a new deployment shape.
- Cost: DeepSeek-flash tier for the roundtrip calls; no premium spend.

## Proof
- Health + roundtrip evidence under `mailbox/files/0317/` on origin.
- Staged reply naming the branch SHA deployed and the unit state.

## Reply format
Staged reply with: branch SHA deployed; health output; the spent-count roundtrip result (request + reply excerpts); journal tail; anything left unverified, named plainly.

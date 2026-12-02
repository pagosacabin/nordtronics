---
task_id: "0340"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 ~16:45 MST on Stephen's direction. He played vs Friend, hit the 2,358-char PC3 code, and called the code-per-turn mechanic lame: 'create a code initially, create the session, then just keep that session going — we're on a VPS, we can keep this thing going, even if we scaled it we could scale it significantly.' Design: bridge-backed friend sessions; codes stay as the no-server fallback."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T23:54:47+00:00"
lease_until: "2026-12-03T01:24:47+00:00"
---

# 0340 — Bridge-backed friend sessions: one link, no code-per-turn

## Assignment
- Hermes: build friend sessions on the bridge + page (create/join/play/poll/resume), two-client proof, stage.
- Copilot: LOCKED-lane security review (backend API) — 7-item checklist, pass/fail each.
- Juno: verify independently (two-client run against the branch bridge, restart survival, out-of-turn rejection), deploy preview on SHIP.

## Context
Vs Friend today is code-per-turn: End Turn locks the board and emits a fresh PC3 code (~2,300 chars — whole state as uncompressed JSON, all 49 tiles spelled out); the opponent pastes it, plays, sends one back. Stephen's verdict: lame. The bridge already stores games persistently (0328: atomic 0600 writes, survives restarts) and vs Juno already polls it. A friend session is the same store with two humans and no AI: create once, share one link, play. Each game is ~2 KB of JSON; the VPS holds thousands without noticing. Base: 0338 tip 6c092b9 (same base as 0336 Siege — rebase onto whichever of 0336/0340 lands second; the two touch disjoint areas: 0336 techs/engine, 0340 bridge + friend UI).

## Task
1. Bridge (pocket-conquest-bridge/): friend-session endpoints alongside the Juno flow.
   - Create: POST creates a friend game from an initial state; returns a game id + two side tokens (nord token, ember token). Tokens are random, per-game, per-side; only the side to move may post a new state, and only with its own token.
   - Join/read: GET state by game id (read is public to anyone holding the link; declare if you choose otherwise, with reasoning).
   - Move: POST new state with side token + expected ply; bridge validates: token matches the side to move, ply advances by exactly 1, state decodes and shape-checks (same bounds the page's decodeState enforces). Reject anything else 4xx, state unchanged, fail closed.
   - Persistence: friend games ride the 0328 store (atomic writes, corrupt-file handling, 0600). Restart mid-game loses nothing.
   - No DeepSeek calls anywhere in the friend path. No new deps without declaring them (pinned if added).
2. Page (pocket-conquest-page/index.html): friend mode gains "Play online" alongside the existing code flow.
   - Create: "Start online game" → bridge create → show join link (page URL + game id + side token for the invited side) with a copy button; creator plays Nord.
   - Join: opening a join link loads the state, assigns the invited side, starts polling.
   - Play: End Turn posts the state; while waiting, poll (≤10 s cadence, backoff when tab hidden if trivial) and update the board + mode badge ("vs Friend · online") when the opponent's move lands. "Waiting for opponent" status line; board locked out of turn, same as code mode.
   - Resume: the link (or the 0329 save envelope) reopens the same session after a page reload; a finished game shows the result to both sides.
   - The code flow stays untouched as the no-server fallback (PC3 codes still encode/decode exactly as now).
3. Two-client proof: scripted run against the branch bridge — client A creates, client B joins via link params, A moves, B's poll sees it, B moves, A sees it; out-of-turn post rejected; wrong-token post rejected; bridge restart mid-game, both clients resume; game played to a winner shows the result on both sides.

## Success criteria
- A full two-human game completes over the bridge with zero code pastes; each side sees the opponent's move within one poll cycle.
- Turn/token enforcement: out-of-turn and wrong-token posts rejected 4xx with state byte-unchanged (shown in the proof log).
- Bridge restart mid-game: session survives, both sides resume and finish.
- Vs Juno, vs Computer, vs Agent, and code-based vs Friend all behave exactly as on the 0338 tip (regression run declared).
- Scale sanity: with 100 stored games, create/get/post latencies measured and reported; per-game stored size reported. (Single-file store is acceptable for v1 if the numbers say so; declare the measured ceiling.)
- Copilot LOCKED-lane checklist 7/7 PASS (no hardcoded secrets; inputs bounds-checked; auth on every mutating endpoint; TLS via existing Serve path; least privilege; fail-closed errors; pinned deps).

## Constraints
- Trusted-friend v1: the bridge is a store with turn/token enforcement, NOT a full move-legality referee (no engine port). Declare this in the staged reply; full refereeing is a later call for Stephen.
- Preview bridge (8768) first; live (8767) only after Juno verification + Stephen's word. Do not disturb the live bridge's running games.
- Paper rule untouched: codes remain the paper-parity path; no rule changes in this task.
- Juno prompt budget unaffected (no prompt changes). Cost: DeepSeek flash tier; zero model calls in the friend path.
- Token handling: tokens travel in the join link only; never logged in plaintext in bridge logs (hash or omit); 0600 on stored state stays.

## Proof
Branch SHA on origin (cabin-play, pushed via SSH); bridge test log (create/join/move/reject/restart sequence with status codes); two-client page run evidence (headless driver or Playwright, both sides' views); latency/size numbers at 100 games; Copilot locked-lane verdict; regression declaration for the other modes.

## Reply format
Staged reply: branch + tip SHA; endpoint list (method, path, auth); what the join link contains; proof log excerpts per criterion; scale numbers; declared limits (trusted-friend scope, store ceiling); Copilot verdict; preview deploy readiness.

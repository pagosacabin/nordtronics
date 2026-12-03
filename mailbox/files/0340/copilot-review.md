# 0340 — Copilot LOCKED-lane review (pane t17, copilot-main)

Reviewer: Copilot (gpt-6-luna) in Herdr pane t17, LOCKED lane (backend API), driven by
Hermes. Two passes on the same review thread; the follow-up was read at 2026-12-02 17:50 MST.

## Pass 1 — verdict FIX (two findings)

1. **MAJOR (tokens to creator)** — `POST /friends` returned *both* play tokens to the
   creator, so the "join link" it sent carried the opponent's own credential and the
   creator could move for them.
2. **NIT / item 6 (a read mutated state)** — `friend_state` refreshed `touched` on a
   plain GET: a rejected request still changed live in-memory state, without persisting it.

Both were fixed before the follow-up pass:

- `create_friend` now mints only the creator's token plus a single-use `invite`
  (SHA-256 at rest). New `POST /friends/{id}/join` exchanges the invite once for the
  opponent's token and clears it in the same persisted write (second join → 409, bad
  invite → 403). The page never puts a play token in the link.
- `friend_state` no longer writes; only `friend_move` (a persisted write) refreshes `touched`.

## Pass 2 — 7-item LOCKED checklist, verdict SHIP

Quoted from the pane (t17, after the follow-up request):

```
1. PASS — Tokens and invites are generated securely, hashed at rest, compared in constant
   time, and omitted from logs. (game_state.py:561-580,625,798-809 ; server.py:679-690)
2. PASS — Body size, ply, state shape, game ID, and token are validated.
   (server.py:642-645,702-704 ; game_state.py:114-123,240-260,804-819)
3. PASS — Joining requires the invite; moves require the current side's token and next ply.
   (server.py:672-715 ; game_state.py:607-647,665-672)
4. PASS — The app binds to loopback; HTTPS termination is provided by the documented
   Tailscale Serve path. (server.py:56,863 ; README.md:155-162)
5. PASS — Friend routes do not handle account data or filesystem paths, or invoke the
   model. (server.py:120-139,681-719)
6. PASS — Invite exchange and moves persist atomically before success responses; this
   relies on the configured single-process-per-state-file setup.
   (game_state.py:511-537,590-691 ; server.py:681-690,760-767)
7. PASS — No third-party dependencies are declared. (requirements.txt:1-5)
Findings: None.
Verdict: SHIP
```

Note on scope of the verdict: the review covered the bridge diff
(`server.py`, `game_state.py`, `pocket_conquest.py`) plus the page's fetch/state code.
The page half's UI was not part of the security lane; the page is proved by
`proof-0340-page.log` instead.

The review was not posted to GitHub: cabin-play carries no workflows and this branch has no
PR, so the pane is the review record and this file is its transcription.

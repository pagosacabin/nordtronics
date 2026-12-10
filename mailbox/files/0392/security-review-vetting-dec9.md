# Juno vetting of ChatGPT security review (Dec 9, 2026)
Method: each finding checked against shipped bridge code (server.py, game_state.py from cabin-play main, fetched Dec 9) and served preview page.

- PC-01 seat auth — CONFIRMED. do_GET game route: origin check only, returns full state by gid. No seat token anywhere in bridge.
- PC-02 client-authoritative state — CONFIRMED. game_move builds position from request body; only guard is reject-if-ply-older (`_ply(position) < _ply(stored)`); then adopts, computes legal moves from submitted position, applies AI move, stores. Forged gold/armies/ownership at equal-or-newer ply are accepted.
- PC-03 adopt unknown IDs — CONFIRMED. GameStore.adopt stores caller-chosen valid ids (docstring: restart recovery by design); move route calls it; create route alone gets CREATE_LIMITER (server.py:590), move path only general LIMITER (:585).
- PC-04 fog not a boundary — CONFIRMED for PvP, with nuance: bot fog masking exists server-side (view_for / proof_bridge_fog) for the AI opponent, but human seat reads return page_state_from_engine(position) unfiltered — no per-seat view. Finding stands.
- PC-05 rate limits — CONFIRMED. Global LIMITER 60/min burst 10, CREATE 20/5; do_GET calls no limiter.
- PC-06 thread-per-connection — CONFIRMED. ThreadingHTTPServer; SLOTS semaphore acquired only in POST path (:611); GET unbounded.
- PC-07 move race — CONFIRMED. Store lock is per-operation; move transaction (read → ply check → AI call → put) is not atomic per game. Ply check stops stale replays, not concurrent same-ply races; last put wins.
- PC-08 CORS — CONFIRMED. origin_allowed() returns True when ALLOWED_ORIGINS empty; startup log prints "any".

Existing-protections list also verified real (bounded body/headers, chunked rejection, atomic state replace, 0600, systemd sandboxing). Verdict: 8/8 findings stand; none stale. PC-01..PC-04 are PvP launch blockers per ChatGPT; Juno concurs. Folded into task 0392 as acceptance items.

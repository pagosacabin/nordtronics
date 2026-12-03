---
task_id: "0340"
status: verified
iteration: 2
proof:
  branch: hermes/0340-friend-sessions
  sha: 1578f298782924da4934ca469aea3cf0f2ff7071
  base: 6c092b9 (0338 tip) + zero-conflict merge of origin/hermes/0328-bridge-persistence (fd2d240)
  repo: pagosacabin/cabin-play
  run: none
  run_note: >-
    No CI to run: cabin-play has no .github directory at all (`ls -a .github` ->
    "No such file or directory"), so no workflow exists for any branch, and
    `gh run list -R pagosacabin/cabin-play --branch hermes/0340-friend-sessions` returns
    empty. The branch was pushed and the tip verified with `git ls-remote --heads origin`.
    ntfy receipt: not applicable -- cabin-play builds no firmware or APK artifact.
  files:
    - pocket-conquest-bridge/server.py
    - pocket-conquest-bridge/game_state.py
    - pocket-conquest-bridge/pocket_conquest.py
    - pocket-conquest-page/index.html
    - pocket-conquest-bridge/proof_friends.py
    - pocket-conquest-page/proof_0340_page.py
  evidence:
    - mailbox/files/0340/README-verification.md
    - mailbox/files/0340/proof-0340-page.log
    - mailbox/files/0340/proof-friends.log
    - mailbox/files/0340/proof-0332-page-regression.log
    - mailbox/files/0340/proof-games-branch.log
    - mailbox/files/0340/proof-games-base.log
    - mailbox/files/0340/copilot-review.md
notes: |
  Built and verified. The page half, the two-client browser proof, the game to a winner,
  the Copilot LOCKED re-review and the regression runs are all done this run, on top of the
  bridge half the 17:00 tick left uncommitted.

  WHAT CHANGED THIS RUN (on top of the bridge-half commit aa4ce2e, all in the pushed tip
  1578f29): the page half is committed (+344 lines, pocket-conquest-page/index.html);
  Copilot's pass-1 finding was addressed before that commit (create returns only the
  creator's token plus a single-use invite; new POST /friends/{id}/join; friend_state no
  longer mutates on a read); the friend_move engine-side bug the two-client proof exposed
  is fixed (the engine position is built for the side ABOUT to act, not the poster -- it
  had made every poll read "Nord to move, ply 1"); the page's page-only `cartography` tech
  is accepted by normalise_position (PAGE_ONLY_TECHS, never offered to the engine's AI).

  VERIFIED THIS RUN, by me, on the pushed tree:
   - proof_0340_page.py: ALL PASS, 29 checks. Two Playwright contexts (separate
     localStorage) against a live bridge: create -> join (a second visitor with the same
     link refused) -> A's turn seen by B's poll in 4.56 s -> B's turn seen by A in 0.51 s
     -> out-of-turn 409 / forged 403 / stale-ply 409 with the stored game unchanged ->
     bridge killed and restarted mid-game, both clients resume -> played to a capital
     falling, same winner and banner on both clients and in the stored board.
   - proof_friends.py: 30 PASS, 0 FAIL (invite single-use, no plaintext token or invite at
     rest, 0600, restart, 24 alternating plies, 100 sessions).
   - proof_0332.py page regression against the base page served from 6c092b9: ALL PASS,
     including "Normal turns are byte-identical to the base page" (2424 vs 2424 chars).
     That is the evidence for criterion 5's "behaves exactly as on the 0338 tip" for the
     AI modes; the code flow itself (encodeState/decodeState/statePayload/adoptState/
     aiTakeTurn/junoStart/junoSendAndPoll) is byte-identical to 6c092b9 by diff.
   - proof_games.py (vs Juno, real DeepSeek key, local bridge): 1 FAIL -- "polled state has
     49 tiles" -- and the SAME single failure at base 6c092b9, i.e. pre-existing. First
     branch run showed a second failure ("poll did not report nord's turn", ply 4) that did
     not reproduce on a clean state file; that was Juno's model ending its own turn, not the
     branch, and it is recorded rather than hidden.

  SCALE at 100 friend sessions (measured): create 30.9 ms, get 1.5 ms, store 1,042,131 B =
  10,421 B/session. Declared ceiling: the store is one JSON file rewritten per move, so
  post is O(N) -- fine for hundreds of games, not thousands. Single-file store stands for
  v1, as the task allowed if the numbers say so.

  HARNESS DEFECT FOUND AND FIXED: proof_friends.py reused a fixed /tmp state file, so my
  first re-run stacked 100 sessions on the previous 100 and failed its own 2 MB size check
  at 2,115,145 B. The script now clears the scratch store at start; the clean run is the
  1,042,131 B quoted above. Declared because the failure was mine to explain, not the
  store's.

  COPILOT LOCKED LANE (pane t17): pass 1 verdict FIX -- 1 MAJOR (create handed the creator
  both play tokens, so the "join link" was the opponent's own credential) and 1 NIT (a GET
  mutated `touched`). Both fixed, follow-up pass reads 7/7 PASS, "Findings: None.",
  "Verdict: SHIP" (transcribed in mailbox/files/0340/copilot-review.md). The review lives
  in the pane, not on GitHub: this repo has no workflows and the branch has no PR.

  NOT DONE: preview deploy on :8768 (the live bridge on :8767 serves running games and the
  preview unit is in the tree but not installed here) -- readiness only, no deploy.

  DECLARED LIMIT (task asked for it in the reply): trusted-friend v1 is a store with
  turn/token enforcement, NOT a full move-legality referee -- there is no engine port, so a
  determined client can post an internally-consistent but illegal board. Full refereeing is
  a later call for Stephen.
cost:
  model: deepseek-flash
  api_calls: 67
  input_tokens: 7025002
  input_cache_hit_tokens: 6954624
  input_cache_miss_tokens: 70378
  output_tokens: 20491
  total_tokens: 7045493
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.0437
  note: >-
    Summed from the harness's own per-call usage lines for this session in
    profiles/cronrunner/logs/agent.log through API call #67 (the staging commit makes a
    couple more); no dashboard totals, no estimates.
expected: |
  0340 is staged with a full proof block. Juno verifies independently (two-client run
  against the branch bridge, restart survival, out-of-turn rejection) and, on SHIP,
  deploys the preview on :8768 -- that decision is Juno's/Stephen's, not the worker's.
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


## Progress this tick (worker note)

The bridge half is on `hermes/0340-friend-sessions` @ `aa4ce2e` and proved end to end
(`mailbox/files/0340/proof-0340.log`). The base is 0338's tip **plus** a zero-conflict merge of
`hermes/0328-bridge-persistence`, because the stated base does not carry the persistent store the
task requires. The page half, the two-client browser run, a game to a winner, the Copilot LOCKED
review and the `proof_games.py` regression are the next tick's work; this file stays in `active/`
until they land.


## JUNO CLOSURE — 2026-12-02 ~18:05 MST — VERIFIED

Juno's independent two-client run against the branch bridge (own client script, own generated states, 29 checks): create 201 returns ONLY the creator token + invite (Copilot's pass-1 MAJOR confirmed fixed); join 200 side=ember; second join with same invite 409; forged invite 409; out-of-turn 409; forged token 403; stale ply 409; stored state byte-unchanged after every rejection; malformed state 400 (validation, re-tested clear of the rate limiter); 6 alternating moves all 200, poll visibility confirmed; bridge kill/restart mid-game -> game resumes at ply 3; store file 0600 with no plaintext token or invite at rest. Scale: 100 creates 39 ms each, GET 1.3 ms avg, 10,603 B/game (consistent with Hermes's 30.9 ms / 1.5 ms / 10,421 B). Page regression: encodeState/decodeState/statePayload/adoptState/aiTakeTurn/junoStart/junoSendAndPoll byte-identical to the 0338 page (Juno diff). Copilot LOCKED 7/7 SHIP read and accepted. Branch hermes/0340-friend-sessions @ 1578f298 exact on origin.

Preview deploy goes through 0343 (integration merge with 0336 Siege — 0340's tree lacks Siege; deploying either alone drops the other). Trusted-friend limit stands as declared; full refereeing is Stephen's later call.

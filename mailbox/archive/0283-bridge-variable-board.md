---
task_id: "0283"
title: "Pocket Conquest bridge: accept a variable board layout (random capitals/towns)"
status: verified
iteration: 2
closure: "Juno verified 2026-11-28 07:47 MST: branch hermes/0283-variable-board @ 892ce5ac4af6344b5da9871102d964b3c1531042 matches origin exactly in cabin-play. Capital map frozen per game at creation (POST /games), stored in GameStore, fallback to B5/E1 for adopted ids, fail-closed 400 for a capital outside the map; towns already payload-driven; engine untouched. Proof through Tailscale URL FAILURES: 0 -- randomised board (capitals A1/F5, towns C3 Mossford/E4 Pinewatch) create/move/poll 200, poll == engine replay; captured randomised capital reports winner via engine-direct + the move endpoint's correct 400 on a won position; fixed-board 0279 proof re-run FAILURES: 0. Nemotron SHIP (2 passes, 7/7 checklist); Copilot locked-lane pass over b703afa..892ce5a owed Nov 30 5 PM. Service restarted 07:34:56 MST, active, enabled, Linger=yes, deployed files sha256-identical to tip. Hermes wrote the code (Newton pools 0%, Copilot quota out) -- declared deviation, same as 0279. Page randomisation is now unblocked."
expect-reply-within: 24h
proof:
  branch: hermes/0283-variable-board
  repo: pagosacabin/cabin-play
  sha: 892ce5ac4af6344b5da9871102d964b3c1531042
  run: none
  run_note: >-
    cabin-play has no CI: `git ls-tree -r --name-only 892ce5a | grep -c '^\.github/'` is 0 and
    the checkout has no `.github` directory, so no workflow exists on this branch or on main
    and there is no run to cite. No ntfy receipt either: the deliverable is a Python service
    committed to cabin-play and deployed on the host, not a compiled artifact, and the task
    names no topic.
  review: >-
    The named gates were unavailable, each verified live today rather than assumed
    (mailbox/files/0283/reviewers-unavailable.txt): Copilot pane t17 answers "You have
    exceeded your monthly quota (Request ID: 00000-c928d8c3-4fce-4d5f-8036-13995e3ba537)";
    Antigravity is at 0% on BOTH pools (Gemini 0%, Claude/GPT 0%, weekly, reset
    2026-12-04T15:02Z / 20:13Z per `agy -p "/usage"`), so the substitute the task named could
    not answer either. Substitute reviewer used: nvidia/nemotron-3-ultra-550b-a55b (the same
    fallback 0279 used). Pass 1: all seven checklist items PASS, Verdict SHIP, four LOW
    findings. Pass 2 (dispositions, with the rate-limiter code the reviewer had not seen):
    AGREE on all four, Verdict SHIP. Transcripts committed. A Copilot locked-lane pass over
    b703afa..892ce5a is OWED when its quota resets (Nov 30, 5 PM).
  files:
    - pocket-conquest-bridge/game_state.py
    - pocket-conquest-bridge/server.py
    - pocket-conquest-bridge/proof_variable_board.py
    - pocket-conquest-bridge/README.md
  applied_to:
    - >-
      /home/astroboy/.local/share/pocket-conquest-bridge/app/ — game_state.py sha256
      c0ff29e3c56e4d3528ba1f0e9f525eed4e59d90dc2be9706b44d79575065d51f, server.py sha256
      90182a2a09ac65fd57553e9eed2a70acfe2690d4c0ab308cf05b95ad4b4c112e, proof_variable_board.py
      sha256 fb0e04e55d6c7c9c61cacc42e80fe529dad3daa683607cb216b43278a7ead6ec, README.md
      sha256 0a314d53a0543525e9e4da6c133918e85586310547fe3121a2020a710b66094a — each compared
      against `git show 892ce5a:<path>`, all four MATCH
    - >-
      pocket-conquest-bridge.service (user unit): restarted 2026-11-28 07:34:56 MST, active
      (running), enabled, Linger=yes
  evidence:
    - mailbox/files/0283/proof-randomised-board.txt
    - mailbox/files/0283/review-nemotron-3-ultra.txt
    - mailbox/files/0283/reviewers-unavailable.txt
    - mailbox/files/0283/service-status.txt
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "unknown"
  cost_usd: unknown
notes: |-
  DONE. The bridge no longer hardcodes the board: the capital map is recorded per game at
  creation, towns were already payload-driven, and the fixed board behaves as before.

  BUILD ROUTE DEVIATION (declared, not hidden). Step 1 said route the build to Newton via
  Herdr. Both Newton pools read 0% remaining on a live `agy -p "/usage"` (Gemini resets
  2026-12-04T15:02:05Z, Claude/GPT 2026-12-04T20:13:28Z) and Copilot's pane carries "You have
  exceeded your monthly quota" until Nov 30, so no Newton route existed and Hermes wrote the
  code on DeepSeek. The 0279 precedent is the same deviation with the same evidence.

  THE DESIGN. `CAPITAL_SIDE = {"B5": "S", "E1": "R"}` was the source of each capital's
  original side, so a capital anywhere else raised KeyError and the move failed.
     * `game_state.capital_mapping_from_page(payload)` freezes {tile: original side} from the
       POST /games payload — at creation a capital's owner IS its original side, which is the
       only moment that information exists.
     * `GameStore` keeps the map beside the position (`create(position, capitals)`,
       `get_capitals(gid)`). `adopt()` stores None: an id the service did not create has no
       map, so `engine_position_from_page` falls back to the default board and pre-0283 games
       keep working.
     * `engine_position_from_page(raw, side, capitals=None)` resolves capital tiles through
       the map. A capital outside the map is a 400 ("capital X is not in this game's capital
       map"), never a guessed side.
     * `server.POST /games` records the map; `POST /games/{id}/move` and the poll use it.
       Towns needed no change: `normalise_position`/`_normalise_tile` derive them from each
       tile's terrain + name, and the page already sends the name. Confirmed, not assumed:
       the randomised proof places towns at C3 ("Mossford") and E4 ("Pinewatch"), both
       outside D1/B3/E5, and they come back neutral with the right militia and their names.
     * No rule, page, Serve path or port changed; `pocket_conquest.py` and `agent_core.py` are
       untouched (the engine needed no change, as the task's own analysis said).

  PROOF (all through https://home.tail2bff3f.ts.net/pocket-conquest, rc=0, FAILURES: 0 —
  mailbox/files/0283/proof-randomised-board.txt). The board under test has capitals at
  A1 (nord) / F5 (ember) and towns at C3 / E4; the run first prints that the DEFAULT capitals
  B5/E1 and towns D1/B3/E5 are plains on it, so it cannot be the fixed board:
     POST /games                 -> 200, id 9adab8db9eccb40a, state.turn "nord", ply 1, winner null
     (player's own turn, one legal nord move applied locally, then END)
     POST /games/{id}/move       -> 200, Juno replied "M F5 E5 3", state.turn "nord", ply 3,
                                    both randomised capitals still correct, gold ember 17;
                                    engine replay: legal (9 legal nord moves on this board)
     GET  /games/{id}            -> 200, 30 tiles, polled board == the engine replay exactly
     GET  /health                -> 200 {"ok": true}
     POST /pocket-conquest-move  -> 200 {"move": "M E1 D1 3"}   (0275's endpoint unchanged)

  CAPTURED CAPITAL, and an honest limit in how it can be shown. Engine-direct: with the
  creation-time map, a board where nord holds F5 converts to capital "R" / owner "S", so
  `winner()` = "S" and `page_state_from_engine` reports winner "nord" (the exact conversion
  the service uses). Through the service the pair is: the same payload with F5 still ember's
  is played normally (200, control winner None), and with F5 held by nord the endpoint answers
  400 "the position has no legal moves" — because `pc.legal_moves` returns [] exactly when
  `winner()` is set, so the refusal IS the service's engine reporting the capture, and it can
  only see the capture because the stored map kept F5 as ember's capital. A won position
  cannot come back as a 200 with `winner` filled: the endpoint must not hand a move to a
  finished game. So the win is reported by the creation/poll conversion and by the engine,
  and the move endpoint's correct answer to a won state is 400. Stated plainly rather than
  dressed up as a full-game walkthrough.

  THE FIXED BOARD IS UNCHANGED BY ITS OWN PROOF: proof_variable_board.py re-runs 0279's
  `proof_games.py` unchanged against the same URL and quotes "FAILURES: 0" (create, move,
  poll, rewind 400, preflight 204, health, legacy endpoint, 29-tile 400, create burst
  200,200,200,429,429,429,429,429).

  TESTS: `game_state.py` gained five selftest cases (randomised round trip including towns at
  new tiles; refusal without a map; captured randomised capital reports the winner; the store
  remembers the map and adopt has none; the map argument is validated). Locally:
  `pocket_conquest.py --selftest` 0 failures, `agent_core.py --selftest` 0 failures,
  `game_state.py` 0 failures, `proof.py` 0 failing cases.

  PER-MOVE TOKEN COUNTS (the service's own DeepSeek calls, from the journal):
    randomised game  455 prompt (256 cached / 199 miss) + 7 completion = 462 total, 1005 ms
    control game     599 prompt (384 cached / 215 miss) + 9 completion = 608 total,  964 ms
    fixed board      510 prompt (256 cached / 254 miss) + 7 completion = 517 total,  954 ms

  REVIEW: see proof.review. Pass 1 returned SHIP with four LOW findings — (a) truncated
  validation text returned to the client, (b) "no rate limiting on /games or moves", (c)
  `adopt` accepting an arbitrary position, (d) 64-bit game ids. No checklist item failed, so
  nothing was fixed before staging; instead each disposition was put back to the reviewer with
  the code it had not seen, and pass 2 AGREED on all four and returned SHIP. (b) was factually
  wrong — two token buckets exist and the proof measures the 429s — and (c)/(d) are
  0279-reviewed behaviour (adopt only ever receives an engine-normalised position; the 64-bit
  id width is documented in `valid_game_id`). No code was changed for a LOW finding, and this
  paragraph is here so that is visible rather than implied.

  SERVICE: restarted on the new code at 07:34:56 MST, active (running), deployed copy
  sha256-identical to 892ce5a (four files, mailbox/files/0283/service-status.txt). Reboot
  survival: the unit is `enabled` and the user has `Linger=yes`, so the lingering user manager
  starts it at boot without a login — mechanism verified, reboot NOT performed (0262/0264 own
  the reboot, and 0262's autostart-chain evidence stands).

  COST BLOCK IS UNKNOWN ON PURPOSE: this cron harness does not expose per-call usage for its
  own model calls, and the protocol forbids estimating. The review calls were NVIDIA, not
  DeepSeek (pass 1: 4,391 prompt / 2,215 completion of which 1,766 reasoning, plus one
  truncated attempt; pass 2: 507 / 408); the service's per-move usage is the section above.
---

# 0283 — Pocket Conquest bridge: a variable board

**Done: the bridge accepts any capital/town layout, the map is recorded per game at creation, the fixed board is unchanged, and the laptop service is running the new commit.**

## 1. What was hardcoded, and what replaces it

`game_state.py` held `CAPITAL_SIDE = {"B5": "S", "E1": "R"}` and used it for every capital
tile, so a randomised board raised `KeyError` on `POST /games/{id}/move`. That dict is now
`DEFAULT_CAPITAL_SIDE`, used **only** as the fallback for a game id the service adopted
instead of creating.

| Moment | What happens |
|---|---|
| `POST /games` | `capital_mapping_from_page` reads each capital tile's owner (at creation the owner *is* the original side) and stores `{tile: "S"|"R"}` in the `GameStore` entry |
| `POST /games/{id}/move` | `GAMES.get_capitals(gid)` supplies the map; `engine_position_from_page(..., capitals)` sets the engine's `capital` field from it |
| `GET /games/{id}` | unchanged: `page_state_from_engine` reads the position the move produced |
| adopted id (no map) | falls back to the default `B5`/`E1` map, which is what keeps pre-0283 games alive across a restart |
| capital outside the map | 400 `capital X is not in this game's capital map` — fail closed, never a guessed side |

Towns never needed a table: `_normalise_tile` takes `terrain == "town"` plus the payload's
`name` and militia, and the page already sends both. The randomised proof puts towns at C3
and E4 and they round-trip with their names and militia.

## 2. Proof

Full transcript: `mailbox/files/0283/proof-randomised-board.txt` (through the Tailscale URL,
rc 0, `FAILURES: 0`).

```
board: capitals A1(S) / F5(R), towns C3=Mossford, E4=Pinewatch
       default capitals B5,E1 = plains;  default towns D1,B3,E5 = plains
POST /games                 200  id 9adab8db9eccb40a  turn nord  ply 1
POST /games/{id}/move       200  Juno: "M F5 E5 3"  turn nord  ply 3  (legal by engine replay)
GET  /games/{id}            200  30 tiles; polled board == engine replay
engine-direct capture       capital F5 = "R", owner = "S", winner = "S",
                            page_state_from_engine winner = "nord"
control (F5 still ember)    200  winner None
same board, F5 held by nord 400  "the position has no legal moves"  <- won, so no move is due
GET  /health                200  {"ok": true}
POST /pocket-conquest-move  200  {"move": "M E1 D1 3"}
proof_games.py (0279, unchanged)  FAILURES: 0
```

Why the captured-capital criterion is split like that: `pc.legal_moves` returns `[]` when
`winner()` is set, so a finished game can never come back from the move endpoint with
`winner` filled — the endpoint must refuse instead of handing out a move. The win itself is
proved where the service computes it (`page_state_from_engine` on the captured position), and
the live 400 proves the service's engine reached that verdict using the stored map. A
200-with-winner would have been a nicer screenshot and a worse service.

## 3. Review

| Pass | Reviewer | Result |
|---|---|---|
| 1 | nvidia/nemotron-3-ultra-550b-a55b | 7/7 checklist PASS; Verdict SHIP; four LOW findings |
| 2 | nvidia/nemotron-3-ultra-550b-a55b | AGREE on all four dispositions; Verdict SHIP |

Copilot (monthly quota) and Antigravity (both pools 0%) were verified unavailable today —
`mailbox/files/0283/reviewers-unavailable.txt`. **Owed:** Copilot locked-lane pass over
`b703afa..892ce5a` after Nov 30, 5 PM. Transcripts:
`mailbox/files/0283/review-nemotron-3-ultra.txt`.

## 4. Service

`systemctl --user status pocket-conquest-bridge` → **active (running)**, restarted on
`892ce5a`; the four deployed files are sha256-identical to the branch tip
(`mailbox/files/0283/service-status.txt`). Reboot survival: unit `enabled`, user `Linger=yes`
→ starts at boot without a login (mechanism verified; reboot not performed, 0262/0264 own it).

## 5. Per-move cost

`deepseek-flash`, thinking disabled, temperature 0: 455–599 prompt tokens (256–384 cached),
7–9 completion, 462–608 total, 0.95–1.0 s per Juno reply.

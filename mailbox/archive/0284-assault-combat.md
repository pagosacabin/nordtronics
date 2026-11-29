---
task_id: "0284"
title: "Pocket Conquest bridge: assault combat (margin-scaled losses)"
status: verified
iteration: 2
expect-reply-within: 6h
proof:
  branch: hermes/0284-assault-combat
  repo: pagosacabin/cabin-play
  sha: b44052e7edb3cc13d1b7e25f9a87869b9590ef36
  run: none
  run_note: >-
    cabin-play has no CI at all: `git ls-tree -r --name-only b44052e | grep -c '^\.github/'` is 0,
    the checkout has no `.github` directory, and `gh run list -R pagosacabin/cabin-play --branch
    hermes/0284-assault-combat` returns nothing. No workflow exists on this branch or on main, so
    there is no run to cite. No ntfy receipt either: the deliverable is a Python service committed
    to cabin-play and deployed on the host, not a compiled artifact, and the task names no topic.
  review: >-
    Copilot's locked lane was unavailable as the task states (monthly quota exhausted until
    2026-11-30 17:00), so the substitute 0275/0279/0283 used answered: nvidia/nemotron-3-ultra-550b-a55b.
    Pass 1 (full branch diff + the 7-item checklist): six PASS, one FAIL on item 5 (least privilege)
    because the prompt had not given the unit's hardening, and Verdict SHIP with two MEDIUM and two
    LOW findings. Pass 2, with the unit's hardening read off the live host and a disposition per
    finding: item 5 CONFIRMED PASS ("the original FAIL was based on incorrect assumptions"), all four
    findings CONFIRMED, Verdict SHIP. Transcripts committed. A Copilot locked-lane pass over
    892ce5a..b44052e is OWED when its quota resets (Nov 30, 5 PM).
  files:
    - pocket-conquest-bridge/pocket_conquest.py
    - pocket-conquest-bridge/agent_core.py
    - pocket-conquest-bridge/proof_assault.py
  applied_to:
    - >-
      /home/astroboy/.local/share/pocket-conquest-bridge/app/ — pocket_conquest.py sha256
      13dd915a4547ba0c94dc6b8ec0efd46cc1310cab96fc1eee9abfe558e85d20cb, agent_core.py sha256
      28556aebba3a07a2fbaa91a2fcc53edf7372f516bc946f99d28e3f77a631ee45 — each compared against
      the branch tip b44052e, both MATCH
    - >-
      pocket-conquest-bridge.service (user unit): restarted 2026-11-28 19:39:35 MST on that code,
      active (running), enabled, Linger=yes
  evidence:
    - mailbox/files/0284/proof-assault.txt
    - mailbox/files/0284/proof-games.txt
    - mailbox/files/0284/proof-variable-board.txt
    - mailbox/files/0284/selftests.txt
    - mailbox/files/0284/service-status.txt
    - mailbox/files/0284/review-nemotron-3-ultra.txt
    - mailbox/files/0284/review-nemotron-3-ultra-pass2.txt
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
  DONE. Assaults are now fought in rounds with margin-scaled losses, in the engine the deployed
  service runs and in the DeepSeek prompt Juno's moves are chosen from.

  SPEC SOURCE. The task cites ~/workspace/games/pocket-conquest/rules.md; that path does not exist
  on this host (`ls /home/astroboy/workspace` -> No such file or directory), it is in no branch of
  cabin-play (`git log --all -S'margin-scaled'` empty) and no copy exists elsewhere under $HOME.
  The task inlines the complete rules, so I implemented from the inline text and changed nothing
  that the text does not say. No rules were invented.

  PROTOCOL DEVIATION (declared): the pickup commit 7ff2253 did not create
  mailbox/active/.resume-needed, which the 1.4.0 pickup rule requires. The task completed in this
  one fire, so no sentinel was needed to make a half-done task wake-visible, and none is left
  behind; the staging commit is therefore the only sentinel-relevant commit.

  CORRECTIONS I MADE TO THE REVIEWER'S PASS 2 (its own words): its termination argument cites the
  tactics threshold (attackers >= defenders + 2 + hill) rather than the engine loop. The engine's
  termination is stronger and does not depend on that heuristic: every round removes at least one
  army from one of two bounded pools (each <= MAX_ARMIES), and the loop also exits as soon as the
  attacker is no longer strictly stronger, so it cannot exceed 2 * MAX_ARMIES rounds for any
  bounds-checked input.

  REVIEW FINDINGS, all dispositioned in pass 2: (1) MEDIUM partial state on a mid-loop exception --
  apply_move works on a deep copy and the caller stores nothing unless it returns, so no shared
  state can be half-updated; no change. (2) MEDIUM single-round tactics thresholds -- unchanged from
  the reviewed parent and advisory only; what did change is that the hint names the strongest
  commitment instead of the weakest viable split. (3) LOW support-only capture leaves 0 armies --
  intended, a pincer's support "stays put"; commented in the code. (4) LOW comment said the opposite
  of the code -- fixed in b44052e (comment only).

  WHAT THE WIRE PROOF DOES AND DOES NOT COVER. The two assaults driven through the Tailscale URL are
  Juno's own moves -- the bridge only ever resolves R's move (the page applies nord's). Both landed
  in one round this run (margin 9, and 20 vs 2). The multi-round grind and the stop rule are proved
  engine-direct against the deployed copy with a fixed roll sequence (case [3] of
  proof_assault.txt), which step 7 permits; the reply says so rather than implying a wire grind.
---

# 0284 — Pocket Conquest bridge: assault combat (margin-scaled losses)

**Done: assaults resolve in rounds, losses scale with the margin, the AI's stop rule breaks off a losing assault, and the laptop service is running it.**

## 1. Engine (`pocket_conquest.py`)

`resolve_attack()` is now one *round*: attacker + 1d6 vs defender + 1d6 (+1 on a hill), ties to the defender, and the loser loses `1 + floor(margin/3)` armies while the winner loses nothing. It also reports the `margin`, which the proof uses.

`apply_move()` replaces the single-roll combat branch with an assault loop:

- rounds until the defenders reach 0 (the stack moves in), or the attacker stops;
- **stop rule:** after each round, continue only while the attacker's remaining armies are strictly greater than the defenders'; otherwise the assault ends, the remaining armies stay on the starting tile, and the tile is not taken;
- the assault is the stack's one action: `moved` is set whether the stack wins and moves in, falls back, or is destroyed;
- **pincer:** the support stack's armies are added to the attacker's total every round and take losses after the main stack; the support never advances;
- neutral-town militia fights exactly the same way, and militia 0 remains a plain move (the existing non-combat branch);
- each round draws fresh rolls; with no injected RNG the sequence is still derived deterministically from the pre-move position and the move string, so a game replays identically.

`game_state.py` needed no change: it already keys mobility off `moved`/`built_armies`, and the state payload shape is untouched.

## 2. Prompt (`agent_core.py`)

The rules text now describes assaults: margin-scaled losses, ties to the defender, rounds until the garrison is wiped or the attacker breaks off, the explicit stop rule, and pincer support taking losses after the main stack. The strategy line tells the model to break off an assault that is grinding. The tactics hint list deduplicates to one entry per `(source, target)` naming the **strongest** commitment — the old list named the weakest viable split, and the model duly under-committed (5 of 20), turning a one-round wipe into a grind.

## 3. Proof

`proof_assault.py` (committed on the branch) runs against the deployed copy and the live URL; 46 checks, 0 failures.

Margin scaling, every margin 1..12: `m1->1 m2->1 m3->2 m4->2 m5->2 m6->3 m7->3 m8->3 m9->4 m10->4 m11->4 m12->5`.

**Big stack, one round, no losses** — engine-direct, 12 vs a 2-militia town: captured, garrison 0, the whole 12 moved in, source empty, `moved` set.

**Near-parity fallback, round by round** (3 vs a 2-militia town, fixed rolls):

```
round 1: 3+2=5 vs 2+2=4  margin 1 -> defender loses 1
round 2: 1+1=4 vs 1+6=7  margin 3 -> attacker loses 2
fell back: attacker 1 on its own tile, militia 1, tile not captured, stack moved,
           and the same stack has no assault left in legal_moves
```

The spec's own examples, exhaustively over all 36 roll pairs: 50 vs 10 wipes the stack in **1 round on every roll**; 20 vs 10 averages **2.61** rounds (min 2, max 4); 11 vs 10 averages **3.19** rounds — a grind, not a wipe.

**Through the Tailscale URL** (exact page requests: `POST /games`, `POST /games/{id}/move`, `GET /games/{id}`):

```
W1  game bfcf4e213e73e562 -> M C3 C2 10 | C2 ember/10 armies, C3 0 armies
    round 1: 10+6=16 vs 3+4=7  margin 9 -> defender loses 4  (captured, 0 attacker losses)
W2  GET /games/bfcf4e213e73e562 agrees with the move response
W1b game 8e82efef8595e10c -> M C3 C2 20 | C2 ember/20 armies, C3 0 armies
    one round, attacker losses 0, the uncommitted armies stay home
```

**The service really is the new engine** (discriminator): the same board, the same move `M C3 C2 10` and the same deterministic seed through the 0283 engine leave **C2 nord/1 and C3 at 10** — one round, maximum 2 losses, no capture. The deployed engine captures with 10 and empties C3. A single-roll engine cannot produce the margin-9 loss of 4.

**Nothing else moved:** `proof_games.py` and `proof_variable_board.py` re-run against the live URL, 0 failures each; `/health` returns `{"ok": true}`, `POST /pocket-conquest-move` returns a legal move, the fixed board plays, a 29-tile board is still rejected with 400, and the create bucket still 429s past its burst. `pocket_conquest.py --selftest`, `game_state.py --selftest` and `agent_core.selftest()` all report 0 failures (selftests updated for the new formula, plus new wipe/stop/destroy cases).

## 4. Service

Restarted on the new code at 19:39:35 MST, active (running); both changed files are sha256-identical to the branch tip `b44052e`. Per-move DeepSeek usage from the journal: prompt 562–1317 tokens (384–1152 cached), completion 1–9 tokens, so 569–1326 total per move.

**Reboot survival: the mechanism is verified, the reboot is not.** The unit is `enabled`, `Linger=yes`, and the lingering user manager has been up since 13:36:52 on Nov 18 — 14 s after the host booted at 13:36:38 — so it starts without a login. I did not reboot: 0262/0264 own that.

## 5. Limits of this proof

- The two URL assaults are **Juno's** moves; the bridge only ever resolves the opponent's move. The multi-round grind and the stop rule are proved engine-direct against the deployed copy, as step 7 allows.
- `rules.md` itself is unreachable from this host, so the rules implemented are the ones the task inlines (declared in `notes`).
- Copilot's locked lane is owed: a substitute (nemotron-3-ultra) returned SHIP, but the review lane the task names must still run over `892ce5a..b44052e` when the quota resets.

  Juno verification 2026-11-28: branch b44052e exact on origin; proof_assault.py 46 checks, 0 failures (read in full); service active since 19:39:35 MST, deployed hashes match the branch tip; nemotron 2x SHIP; Copilot locked-lane pass owed Nov 30 17:00. Closed.

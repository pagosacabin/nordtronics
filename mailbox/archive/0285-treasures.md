---
task_id: "0285"
title: "Pocket Conquest bridge: treasure tiles (gold, reinforcements, relics)"
status: verified
iteration: 2
expect-reply-within: 6h
proof:
  branch: hermes/0285-treasures
  repo: pagosacabin/cabin-play
  sha: b6f141987c09d74f1a84cd2e39bcb66f3503180b
  run: none
  run_note: >-
    cabin-play has no CI at all: `git ls-tree -r --name-only HEAD | grep -c '^\.github/'` is 0,
    `gh api repos/pagosacabin/cabin-play/contents/.github` answers 404, and
    `gh run list -R pagosacabin/cabin-play --branch hermes/0285-treasures --json databaseId,status`
    returns `[]` with exit 0. No workflow exists on this branch or on main, so there is no run to
    cite. No ntfy receipt either: the deliverable is a Python service committed to cabin-play and
    deployed on the laptop, not a compiled artifact, and the task names no topic.
  review: >-
    Copilot's locked lane was unavailable as the task states (quota exhausted until 2026-11-30
    17:00), so the substitute 0275/0279/0283/0284 used answered: nvidia/nemotron-3-ultra-550b-a55b.
    Pass 1 over b44052e..f74ae1e (service diff, 32,617 chars; the proof script is dev tooling and
    was excluded): all seven checklist items PASS, Verdict SHIP, four findings (two NIT, one LOW,
    one NIT). Pass 2 over the delta commit: finding 1 CONFIRMED and resolved, 2 and 3 CONFIRMED
    by design, 4 REJECTED as factually wrong; Verdict SHIP. Transcripts committed. A Copilot
    locked-lane pass over b44052e..b6f1419 is OWED when its quota resets (Nov 30, 5 PM).
  files:
    - pocket-conquest-bridge/pocket_conquest.py
    - pocket-conquest-bridge/game_state.py
    - pocket-conquest-bridge/agent_core.py
    - pocket-conquest-bridge/proof_treasures.py
    - pocket-conquest-bridge/README.md
  applied_to:
    - >-
      /home/astroboy/.local/share/pocket-conquest-bridge/app/ — pocket_conquest.py sha256
      152f8a888ef0acc9650fd77daa9bc9416a6ae8547048dd1163b737ed5ea6de02, game_state.py sha256
      5d13aecc050e932a6cfa4347dba165068c5e270dc8c2fa00f2292aa9bd5147d9, agent_core.py sha256
      a412c93da22216d8922d8c9788503977814d1c80d5464b808d0d1484e6f1ba81 — each compared against
      the branch tip b6f1419, all three MATCH; proof_treasures.py and README.md copied too.
    - >-
      pocket-conquest-bridge.service (user unit): restarted 2026-11-28 19:54 MST on that code,
      active (running), enabled, Linger=yes.
  evidence:
    - mailbox/files/0285/proof-treasures.txt
    - mailbox/files/0285/proof-games.txt
    - mailbox/files/0285/proof-variable-board.txt
    - mailbox/files/0285/selftests.txt
    - mailbox/files/0285/service-status.txt
    - mailbox/files/0285/review-nemotron-3-ultra.txt
    - mailbox/files/0285/review-nemotron-3-ultra-pass2.txt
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
  DONE. Treasure tiles are claimed on entry, relics carry their +2 into combat and change hands
  with the tile, the DeepSeek prompt now values them, and the laptop service is running it.

  SPEC SOURCE. The task cites ~/workspace/games/pocket-conquest/rules.md; that path does not exist
  on this host (`ls /home/astroboy/workspace` -> No such file or directory), it is in no branch of
  cabin-play (`git log --all -S'Treasures section'` finds only my own commit), and no copy exists
  under $HOME. The task inlines the complete treasure rules, so I implemented from the inline text
  and invented nothing the text does not say.

  RULES DECISIONS the inline text left to the implementer, all stated in the README: (a) "moves onto
  the tile" includes an assault that takes it -- a lucky capture claims the cache, a failed assault
  claims nothing; (b) an attack relic applies when the attacking stack stands on the relic tile (the
  source), a defense relic when the defending stack stands on the tile being attacked (the
  destination), both as +2 added to that round's total so they shift the margin and the loser's
  losses; (c) a relic needs an owner to be live, so a relic on an ownerless tile is inert until
  someone takes it; (d) placement is the page's, so the bridge validates only the shape
  ({kind, bonus} bounds) and never rejects a placement with a 400 -- the one place where a stricter
  "no treasure on hill/town/capital" check was deliberately not added, because a 400 there would
  drop the page to its built-in computer mid-game and the rules put placement on the page.

  WHAT IS WIRE AND WHAT IS ENGINE-DIRECT. Gold, reinforcements and relic-transfer are proved
  through https://home.tail2bff3f.ts.net/pocket-conquest with the exact page requests: the bridge
  only ever resolves EMBER's move (the page applies nord's), so each wire case puts ember next to
  the treasure and retries with a fresh game until the model plays that move -- all three landed on
  the first attempt. The relic's +2 inside a round's totals cannot be read off a state response, so
  that arithmetic, the attack-relic swing and the "next fight carries the new holder's +2" case are
  engine-direct against the deployed copy with fixed rolls (the task permits this and asks it be
  stated). No wire case is described as a grind; the relic capture was a single-round wipe.

  REVIEW FINDINGS, all dispositioned in pass 2: (1) NIT duplicated treasure validation -- FIXED in
  b6f1419: the adapter's _treasure now delegates to the engine's _normalise_treasure, so there is
  one validator. (2) NIT shallow `dict()` copy of the treasure -- unchanged by design, the value is
  a flat two-key dict of str/None created by the validator. (3) LOW treasure locations appear in the
  prompt -- intended, the model must value them and the prompt holds only public game state. (4) NIT
  "blank line when no treasure" -- REJECTED: treasure_line() returns "" and adds no newline; measured
  on a board with no treasure the text runs "...T1    .\nLegal moves:\n".

  PICKUP MECHANICS (declared): the pickup landed as a bare `git mv` rename (81695ae) because a
  heredoc mangled the content edit, and the `status: in_progress` / `iteration: 1 -> 2` edit is in
  the very next commit -- `git show --stat` on the pickup reads "0 insertions" and that is honest,
  not a half-done pickup. No `mailbox/active/.resume-needed` sentinel was created, which the 1.4.0
  pickup rule expects; the task completed in this one fire, so no sentinel was needed and none is
  left behind.

  NOT PROVED HERE: the page itself. Juno is updating index.html in parallel, and this reply proves
  the bridge side only -- the bridge emits `treasure` on every tile of its state responses (so
  adoptState can render it) and accepts the field on input, but I changed no page and did not run
  one. The panel/board rendering of a treasure marker is therefore untested on both sides until the
  page lands.

  Juno verification 2026-11-28: branch b6f1419 exact on origin; proof-treasures.txt read in full,
  FAILURES: 0 (wire gold +10, reinforcements +3, relic transfer; engine-direct relic +2 arithmetic);
  service active since 19:54:23 MST, deployed hashes match the branch tip; nemotron 2x SHIP;
  Copilot locked-lane pass owed Nov 30 17:00. Closed.
---

# 0285 — Pocket Conquest bridge: treasure tiles (gold, reinforcements, relics)

**Done: a stack that moves onto a treasure tile claims it, a relic gives its holder +2 in combat
and changes hands with the tile, the DeepSeek prompt goes after them, and the laptop service is
running it.**

## 1. Engine (`pocket_conquest.py`)

Every tile now carries `treasure: {kind, bonus} | null`, validated by one function
(`_normalise_treasure`): `kind` is `gold`/`armies`/`relic`, a relic must say `attack` or `defense`,
and a gold/armies cache must not carry a bonus. Case and padding are normalised; anything else is a
`ValueError`.

- `_claim_treasure()` runs on the one event that claims: a stack standing on the tile for the first
  time. It is called from both the plain-move branch and the assault-capture branch, so a capture
  claims too, and a failed assault claims nothing.
- gold pays `+10` gold to the claiming side; reinforcements add `+3` armies to the arriving stack
  (not to `built_armies`, so they are mobile next turn). Both then clear the treasure and leave an
  ordinary owned plain; a second pass over the tile pays nothing.
- `resolve_attack()` takes `attacker_relic_bonus` / `defender_relic_bonus`, added to the round's
  totals, so the +2 shifts the margin and therefore the loser's losses.
- `apply_move()`'s combat branch computes them once per assault: `_relic_bonus(src, side, "attack")`
  and `_relic_bonus(dst, other_side, "defense")`. A relic needs its holder to own the tile, so
  capturing the tile transfers the bonus with no extra bookkeeping — the next fight on that tile
  carries the new holder's +2.
- `treasure_summary()` prints the board's remaining treasures in one line for the prompt.

## 2. Adapter (`game_state.py`)

The page's tile may now carry `treasure`; `engine_position_from_page` validates it through the
engine's own validator (one source of truth) and `page_state_from_engine` emits it on every tile, so
a claim resolved by the bridge comes back to the page as a tile with `treasure: null` and an extra
+10 gold — which is exactly what the page's own rules do, so the two sides agree.

## 3. Prompt (`agent_core.py`)

The rules text now describes treasures (payouts, the relic's +2 in both directions, transfer on
capture) and the strategy line tells the model to claim reachable treasure and hold a relic it owns.
`build_prompt()` adds a `TREASURES:` line naming every treasure left and whose relic it is, and the
tactics hints name a claim ("M B5 B4 3 claims a gold cache (+10 gold)") so it is not missed. Prompt
length for the initial position went 1719 -> 2188 chars, inside the existing 4000-char budget.

## 4. Proof

Through `https://home.tail2bff3f.ts.net/pocket-conquest`, with the page's own requests:

| case | request | result |
|---|---|---|
| gold cache | `POST /games`, `POST /games/{id}/move`, `GET /games/{id}` | ember `M C3 C2 3`; gold 0 -> 19 = **+10** + 9 income; `C2.treasure` gone, poll agrees |
| reinforcements | same | ember `M C3 C2 2`; `C2` holds **5** armies (2 in + 3); treasure gone; gold moved only by income |
| relic | same | ember `M C3 C2 8` takes a defense-relic tile; `C2.treasure` still `{relic, defense}`, now owned by ember |
| existing endpoints | `GET /health`, `POST /pocket-conquest-move` | `{"ok": true}`; `200 {"move": "END"}`, and that move is legal in the engine |

Engine-direct against the deployed copy, fixed rolls (where the wire response cannot show the
numbers): gold 10 -> 20 once and never again; 2 + 3 = 5 armies once; the same rolls 8 vs 8 (tie,
defender wins) become 10 vs 8 (attacker wins, margin 2) with an attack relic; a defense relic turns
6 vs 7 into 6 vs 9; on a live combat the same rolls capture A4 only with the relic; and after a relic
tile is captured the defender's +2 disappears while the new holder's is live — R's counter-attack
loses 1 army without it and 2 with it. Discriminator: `b44052e`'s engine, replayed on the same
board and move, pays nothing (gold stays 10) and carries no `treasure` key at all.

No regressions: `proof_games.py` (0279's fixed board) 0 failures, `proof_variable_board.py` (0283) 0
failures, and all three selftest suites 0 failures (35 PASS assertions).

## 5. Review

Substitute locked-lane review by `nvidia/nemotron-3-ultra-550b-a55b` (Copilot quota exhausted until
Nov 30 5 PM): 7/7 checklist PASS, four findings (NIT, NIT, LOW, NIT), **Verdict: SHIP**. The one
substantive finding — duplicated treasure validation — was fixed in `b6f1419` (the adapter now
delegates to the engine's validator); the shallow-copy and prompt-visibility notes are by design;
the "blank line" finding was rejected with a measurement. Pass 2 confirmed all four and returned
**Verdict: SHIP** again. A Copilot locked-lane pass over `b44052e..b6f1419` is owed when the quota
resets.

## 6. Service and reboot

`pocket-conquest-bridge.service` restarted 2026-11-28 19:54 MST on the branch tip: active
(running), NRestarts=0, and the three deployed modules' sha256 each match `git show HEAD:` of the
branch. The unit is `enabled` and the account has `Linger=yes`, which is what makes a *user* unit
start at boot without a login — but no reboot was performed (0262/0264 own it), so boot survival is
stated from enablement + linger, not observed.

## 7. Cost

Per-move usage from this run's journal (deepseek-flash, thinking disabled), 0.7–1.3 s per move:
713–995 prompt tokens (201–768 of them cache hits) and 7–9 completion tokens. That is the bridge's
own model spend; the tick's own model usage was not visible to the harness, so the front-matter cost
fields are `unknown` rather than estimated.

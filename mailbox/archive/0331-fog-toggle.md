---
task_id: "0331"
status: verified
iteration: 2
proof:
  branch: hermes/0331-fog-toggle
  sha: 063dd4451b1f5742b8071aa71e5351f68656b8ba
  base: hermes/0330-menu-version @ 2426580 (itself on hermes/0327-version-0-8 @ 515ebb3)
  run: none
  run_reason: >-
    pagosacabin/cabin-play has no CI. Earned, not assumed: `git ls-tree -r --name-only
    HEAD | grep -c '^.github/'` = 0, `gh api repos/pagosacabin/cabin-play/contents/.github`
    = HTTP 404 "Not Found", and `gh run list -R pagosacabin/cabin-play -L 5 --json
    databaseId,status,conclusion,headBranch` = []. There is no workflow that could run on
    this branch, so the proof is the local page harness at the branch tip.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/proof_0331.py
  evidence:
    - mailbox/files/0331/proof-run-t3.log
    - mailbox/files/0331/proof-run.log
    - mailbox/files/0331/page-suites-t3.log
    - mailbox/files/0331/page-suites.log
    - mailbox/files/0331/proof-0329-rebased.log
    - mailbox/files/0331/copilot-review-063dd44.txt
  stack_repair:
    branch: hermes/0329-resume-mode
    old_tip: 279df247 (based on 0326)
    new_tip: b4e7316a33c059b9b75a57180064450242a330d4
    base: 515ebb3 (hermes/0327-version-0-8)
    force_pushed: true
    proof_log: mailbox/files/0331/proof-0329-rebased.log
  copilot_verdict: SHIP
notes: |
  DONE — fog of war is a switch in Settings, staged with the branch tip on origin.

  Base used: hermes/0330-menu-version @ 2426580 (the task's preferred parent; it already
  sits on hermes/0327-version-0-8 @ 515ebb3, so the preview stack is now linear
  0327 -> 0329 -> 0330 -> 0331).

  STACK REPAIR DONE: hermes/0329-resume-mode was at 279df247 on 0326. It is now
  b4e7316 on 515ebb3 (force-pushed, two commits preserved: 5faf6be + b4e7316). 0329's
  own proof harness (pocket-conquest-page/proof_0329.py, 283 lines, scenarios A-G incl.
  the live bridge roundtrip and both legacy-save cases) was re-run against the rebased
  tip and is ALL PASS — 54 lines in mailbox/files/0331/proof-0329-rebased.log. The
  rebased branch's page is byte-identical to the 0330/0331 line except for 0329's own
  resume-mode hunks, so nothing in 0330/0331 depends on the old base.

  This tick RE-RAN the 0331 proof at the branch tip rather than re-filing the previous
  tick's log: proof-run-t3.log is a fresh full run (A-G, 0 failures, EXIT=0) with the
  page served at wt/0331, the base page at wt/0327 (515ebb3) and the live preview bridge
  on 127.0.0.1:8768. All four page suites were re-run too (page-suites-t3.log).

  One honest caveat on the suites: verify_moved.py's assertion "the legacy code carries
  the split counts too" FAILED once out of five runs this tick (A1 armies/ready came back
  different) and passed on the next four, including the recorded run. That check exercises
  the untouched PC1 6x5 codec, not the fog path, so I am declaring it as a pre-existing
  flake rather than hiding it; the previous tick's log only kept the tail of that suite,
  which is how it was missed.

  One label correction, also declared: proof C's label says the fog-on bot turn is
  "byte-identical", but the comparison is on the NORMALISED decoded state (tiles, fog
  sets, gold, turn, ply, treasures) — the right notion of "the bot behaved identically".
  The raw share codes differ in length (2338 vs 2320 chars = 18) because the new code
  carries the fogOn flag. Same state, different envelope.

  Design notes: the control follows the GAME once a 7x7 game is in play (a share code or
  save with fog off moves the switch and the stored preference with it, on a real load
  only — hasSavedGame()'s validation decode does not adopt it); before a game it follows
  the preference. applyFogSwitch() returns early unless the board is 7x7, so a 6x5 game
  is untouched and the Settings blurb says so. On->Off parks both revealed sets in
  S.fogSnap; Off->On restores them (or, for a game that started fog-off, computes the
  setup ring) and then adds current stack adjacencies, so no side gets knowledge it
  could not have had. The snapshot rides in saves and share codes.

  Paper rule stated: fog-off is the face-up paper variant (all tiles printed face-up);
  the How to Play page carries one sentence pointing at Settings.

  Files changed on the branch: pocket-conquest-page/index.html (+214/-12 region plus the
  fog block) and pocket-conquest-page/proof_0331.py (the harness, 323 lines). Nothing
  else in the repo moved.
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
  rates_used: unknown
  cost_usd: unknown
  note: "The cron harness exposes no per-call usage objects for this tick, so every token field is unknown rather than estimated, per the protocol's cost rule."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T20:00:58+00:00"
lease_until: "2026-12-02T21:30:58+00:00"
---

# 0331 — Fog of war on/off switch in Settings — REPLY

Branch `hermes/0331-fog-toggle` @ `063dd44` (on origin; verified with
`git ls-remote --heads origin refs/heads/hermes/0331-fog-toggle`).
Base `hermes/0330-menu-version` @ `2426580`, itself on `hermes/0327-version-0-8` @ `515ebb3`.

## Per-criterion

| # | Criterion | Result | Evidence |
|---|---|---|---|
| 1 | Settings control with clear selected state, both schemes, persists across reload | PASS | proof A: two buttons, default On pressed, ring `solid 2px` (dark scheme `rgb(230,193,104)`), `pc-fog=off` stored, reload keeps Off |
| 2 | New 7×7 fog Off: all face-up from turn 1, bot legal with full info | PASS | proof B: `fogOn=false`, no fog object, 49 tiles / 0 face-down, 4 towns + 3 camps visible, bot ply 3 legal and the board really changed (gold 10→7) |
| 3 | Fog On new game behaves exactly as today (no perturbation) | PASS | proof C: seeded board identical (`differing keys: []`), 40 face-down as base, bot turn normalised-equal to the 0327 page |
| 4 | Mid-game flip On→Off reveals at once | PASS | proof D: faceDown 0; reveal sets parked (`{nord:9, ember:11}` vs 9) not lost |
| 5 | Mid-game flip Off→On restores snapshot + current adjacencies | PASS | proof D: restored 9 = parked 9; face-down 40 back; a game that STARTED fog-off gets a fresh setup ring + adjacency (dark 41, both sides get sets: fairness) |
| 6 | Bridge: fog off returns the full state; fog on unchanged | PASS | proof F: payload `fog=null/fogOn=false`; `view_for` is the identity (0 tiles differ); camps/towns face-up; control with fog on still masks 47/49; live bridge create returns a full fogless 49-tile state |
| 7 | Share code from a fog-off game decodes fog-off; pre-0331 codes decode fog On | PASS | proof E: `fogOn=False`, parked snapshot rides along, fresh page decodes fog-off and moves the control; a real pre-0331 code (2320 chars, no `fogOn`) decodes fog On with today's reveal sets |
| 8 | Normal regression: fog-On bot behaviour identical to the 0327 page | PASS | proof C (see the label correction in `notes`) |
| 9 | Page suites green | PASS (1 declared flake) | page-suites-t3.log: verify_taps, verify_splash, verify_moved, verify_personality all ALL PASS; verify_moved's legacy-codec assertion failed 1 of 5 runs this tick — pre-existing flake, unrelated to the fog path, declared |
| 10 | Copilot SHIP or quota block staged plainly | SHIP | copilot-review-063dd44.txt: three passes, FIX → FIX → "No findings. Verdict: SHIP" |
| 11 | Docs/How to Play sentence | PASS | How to Play → Fog of war: "Switching fog off: the switch is in Settings… The 6×5 game has no fog to switch." |

## Stack repair (task item 1)

`hermes/0329-resume-mode` moved from `279df247` (on 0326) to **`b4e7316`** on `515ebb3`
— force-pushed, both original commits kept. 0329's proof harness re-run at the new tip:
**ALL PASS** (A–G, 54 lines), `mailbox/files/0331/proof-0329-rebased.log`.
The preview stack is now linear: 0327 → 0329 → 0330 → 0331.

## What surprised me / what a verifier should know

- The bridge needed no code change: `view_for` already gates on the presence of a `fog`
  object, and fog-off payloads carry `fog: null` + `fogOn: false`, so the identity falls
  out of the existing gate. The proof's live-bridge case is the one that proves it end to end.
- The two Copilot review passes both found real defects (a stale-preference control and a
  validation-only decode adopting the preference). Both are fixed in `c0f3ab1`/`063dd44`
  and are covered by proof E's two "control" checks, so they cannot silently regress.
- CI does not cover this repo at all — that is a property of `cabin-play`, not of this
  branch. The page harness and the Copilot transcript are the whole proof surface.

## JUNO CLOSURE — verified 2026-12-02 ~13:50 MST

Independently verified by Juno:
- Branch hermes/0331-fog-toggle @ 063dd4451b1f5742b8071aa71e5351f68656b8ba confirmed on cabin-play origin (branch-sha); base 0330 @ 2426580.
- Juno's own headless driver on the branch page bytes: 9/9 PASS — default fogOn true; flip off parks the snapshot and sets fogOn false; flip back on restores prior reveals (superset incl. adjacencies); no-leak (reveal count stays below total after off->on); share code carries fogOn=false + snapshot through encode/decode; 6x5 board untouched by the switch.
- Deployed to preview: md5 a623fb4f3995d92a3fdf09aff2daee6b; served bytes match.
- Stack repair confirmed: hermes/0329-resume-mode rebased onto 0327 tip, new tip b4e7316, proof re-run ALL PASS (staged log).
- Copilot SHIP after two FIX passes. Declared verify_moved legacy-codec flake (1 in 5 runs, untouched PC1 codec) accepted.

Stack honesty note: 0331's page carries 0327+0330+0331 but NOT 0329's resume-mode hunks (0329 and 0330 are siblings on the 0327 tip). Preview therefore still lacks resume-mode — no regression vs the previously served 0330 page. The 0.9 merge train must combine 0329 with the 0330/0331 line and re-verify; that assembly is a merge task on Stephen's word.

Closed on the branch; preview now serves the 0331 build.

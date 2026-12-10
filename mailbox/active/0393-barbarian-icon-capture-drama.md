---
task_id: "0393"
status: in_progress
iteration: 2
proof: []
notes: "Stephen + Bethany playtest Dec 9, 2026, 17:37 MST: barbarians have no piece icon (Ember/Nordhold do — Bethany's catch); a barbarian takeover played flat with no visual drama. Stephen direction 17:41 MST: security PRs (0392) FIRST, then this task. Sequencing dependency: start after 0392 PR 1 merges (or Hermes declares no conflict with in-flight security work); presentation-only, no engine/bridge changes."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-10T11:04:39+00:00"
lease_until: "2026-12-10T12:34:39+00:00"
---

# 0393 — Barbarian piece icon + capture drama

## Assignment
- Juno: generates barbarian piece art (painted/cinematic, matching the 0374 knight-piece style); Stephen approves before integration (0379 pattern).
- Hermes: integrates icon + capture-drama presentation on the preview lineage after 0392 PR 1; Nova peer review; stage proof.
- Stephen: phone playtest gates close (barbarian takeover reads dramatically with sound off).

## Context
Barbarians act in the game (they take tiles) but have no board presence — no piece icon, and a forced tile change (barbarian takeover, opponent capture) renders as a silent color flip. Stephen watched a takeover happen and "it was about it" — no clash, no pop. The fix is presentation: give barbarians a face, and give every forced capture a visual moment.

## Task
1. **Barbarian piece.** Integrate the Stephen-approved barbarian miniature as the barbarian stack piece, same rendering rules as knight pieces (figure-only default per 0374, badge counts legible, fog-gated: barbarian pieces on unrevealed tiles must not leak through fog).
2. **Capture drama.** When a tile changes owner by combat (barbarian takeover, player capture, bot capture): a short visual clash at the tile — attacker piece pop-in / clash marker / brief tile flash — readable at every zoom level, no game information carried by the animation alone (state remains fully readable from pieces/badges after it settles). Duration short (≤600 ms), skippable by speed-play setting if one exists; respect reduced-motion where the platform exposes it.
3. **War-log emphasis.** Capture events in the war log get a distinct marker (barbarian captures called out as such) so the log matches the board moment. Keep 0391 contrast bars.
4. **No regressions.** Frame time measured before/after at full zoom; fog honesty unchanged (no hidden-tile information in animation timing or targets); paper-playability untouched (presentation only).

## Success criteria
1. Barbarian stacks render with the approved piece; fog-gated (proof screenshots fog on/off).
2. A barbarian takeover and an opponent capture both produce the visual clash; Stephen confirms on phone with sound off.
3. Frame time not worsened beyond noise; Nova SHIP; Juno verifies branch + preview md5; live 0.8 untouched.

## Constraints
- Preview only. No engine, bridge, or balance changes. Starts after 0392 PR 1 (security) merges, per Stephen's sequencing.
- Art direction: painted/cinematic miniature matching existing pieces; Juno-generated, Stephen-approved before integration.

## Proof
Branch + tip SHA, preview md5/size, screenshots (barbarian piece fog on/off, capture clash frames), frame-time numbers, Nova verdict.

## Reply format
Standard staged reply with proof pointers.

## Progress 1 — 2026-12-10 04:00 MST (not staged)

**No-conflict declaration (the sequencing escape in this task's notes).** PR 1 is
`pagosacabin/cabin-play#8` (head `0651680`, draft, unmerged — Stephen's merge). Rather than
wait, the presentation work is stacked on that branch's tip: `hermes/0393-barbarian-capture-drama`
is `0651680` + one commit, so there is no fork and no rebase of the security work. Nothing in
the diff touches the bridge, the trust boundary, the online-play code or any engine function.

**Branch:** `hermes/0393-barbarian-capture-drama` @ `9b4b7d0cc533cb4254aae11be1341f4a928e6167`
(pushed; no PR opened — this is a draft deliverable until Nova and the art land).

**What was actually wrong.** A barbarian takeover sets `owner = null`, not another side, so the
0367 capture rule (`a.owner && b.owner && a.owner !== b.owner`) could never see it: the tile
flipped with no clash at all. That is the "placed flat" moment Stephen watched.

**Changed (one file, presentation only):** `pocket-conquest-page/index.html`
- `dramaSync()` raises a new `barbTake` event on the diff shape a takeover produces (barbarians
  rose on a tile that had an owner and now has none), gated by the same `FX_TILE_KINDS` fog rule
  as every other tile effect.
- `fxPlay("barbTake")` draws wash + clash ring + `BARBARIANS TAKE <tile>` banner in crimson.
- Capture beat capped at 600 ms as criterion 2 asks: wash .45 s, banner .6 s, ring .55 s, nodes
  dropped at 660 ms. The side-vs-side capture keeps the same beat and the same cap (it was
  1.15 s/1.25 s from 0367 — declared, since criterion 2's cap applies to both captures).
- `renderLog()` marks captures by the engine's own text: barbarian takeover → class `barbcap`
  + sword glyph; player capture → class `capture`; a barbarian march → neither. `data-kind` is
  untouched, and no engine function changed (`proof_0354_undo` reports 17 engine functions
  byte-identical to the 0353 page).

**Verified** (`pocket-conquest-page/tests/proof_0393_drama.py`, 19 checks):
- takeover fires `barbTake` exactly once, no invented side capture; wash+ring+banner on the tile,
  banner names it; on screen at 300 ms, cleared by 800 ms
- computed animation durations ≤ 0.6 s for both the takeover beat and a player capture
- fog: a takeover on an unrevealed tile draws nothing and counts as `fogged` (positive control
  is the same takeover on a revealed tile, which draws)
- drama off: no node, counted as `suppressed`, and the state still changes (rules never depend
  on the show); reduced motion follows the same gate by construction (0367 Part D)
- log: `barbcap`+glyph on the takeover line, plain on a march line, `capture` on a player capture
- after the beat the tile still reads its garrison from the DOM (`b12`, aria "12 barbarians")
- frame time: plain render median 0.7–0.9 ms vs takeover 0.6–0.7 ms — no regression

Suites re-run green on the branch tip: `proof_0367_drama` 72/72 ALL PASS, `proof_0374_pieces`
79 checks 0 FAIL, `proof_0354_undo` ALL PASS. Logs and screenshots:
`mailbox/files/0393/` (`proof-0393.log`, `proof-0367-drama.log`, `proof-0374-pieces.log`,
`proof-0354-undo.log`, `barbarian-takeover-clash-120ms.png`, `-300ms.png`, `-settled.png`,
`-drama-off.png`). No vision tool in this run: the PNGs are committed for Juno/Stephen to judge,
and the aesthetic call is theirs.

**Criterion 1 is blocked and stays blocked: there is no barbarian piece art to integrate.**
Enumerated, not assumed: `git ls-tree -r --name-only` over **every** remote branch of
`cabin-play` for `barbar` → 0 files; `git log --all -- '*barbar*'` → only log-text commits;
`find` over the home tree for images newer than 2026-12-09 17:00 → only 0392/0386/0391
screenshots; `mailbox/files/` since 2026-12-09 → no art; `~/incoming`, `~/Downloads`,
`~/Pictures` for `*barbar*` → none; `crew-vault` grep `barbarian` → none; `~/workspace` does not
exist. `pocket-conquest-page/art/` carries `unit-nord.webp` / `unit-ember.webp` and no barbarian
counterpart. Juno's assignment says she generates it and Stephen approves it before integration —
so this needs the art, not a guess. I did not invent a placeholder or a generated image.

**Still open:** (a) barbarian art + Stephen's approval → then the piece integration (fog-gated,
same rendering rules as 0374); (b) Nova's review (locked lane not requested this tick); (c)
deployment to the preview + md5/size — deliberately not deployed, because the preview currently
serves PR #8's build and swapping it for an unreviewed branch would confuse Juno's independent
verification; (d) Stephen's phone playtest and Juno's verification.

**Decision owed:** whether to (i) land this beat on the preview now and let Stephen playtest
without the piece, or (ii) hold the whole task until the art arrives. If art is days away, (i)
gives him the drama he asked for; the piece is a separate, additive change.

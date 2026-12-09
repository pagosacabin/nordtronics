---
task_id: "0378"
title: "Pocket Conquest: deselect after merge + speed-play toggle"
status: in_progress
iteration: 2
filed_by: juno
filed_at: "2026-12-09T10:11:00-07:00"
expect_reply_within: 6h
proof: []
notes: "Stephen + Bethany playtest finding on 0375 (Dec 9, 2026): merged stack stays selected, confusing for new players. Stephen's pick: deselect on merge by default, speed-play toggle restores keep-selected."
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T17:15:29+00:00"
lease_until: "2026-12-09T18:45:29+00:00"
---

# 0378 — Pocket Conquest: deselect after merge + speed-play toggle

## Assignment

- **Hermes:** implement in the Pocket Conquest page, stacked on the 0375 tip (`hermes/0375-fullscreen-bottom-bar` @ `0a0dcda`), prove with harness cases, deploy to preview with back-out.
- **Nova:** peer review (GitHub-bound work) — SHIP required before staging closes.
- **Juno:** verify branch SHA, preview md5, and the staged evidence against the criteria below. Stephen's phone playtest gates close.

## Context

Stephen's 0375 playtest (Dec 9, 2026, 10:08 MST): the full-screen shell plays clean, but when he moves one stack onto another friendly stack, the merged stack stays selected/highlighted — "kind of hard and very confusing... especially if you're new to the game." Bethany noticed the same. Stephen's current workaround is a second tap to deselect. His pick: **deselect automatically on merge, with a speed-play toggle** that restores today's keep-selected behavior for fast play.

Current mechanism (Juno code read of the served 0375 page, tap handler ~line 6244): after a successful non-attack move, `ui.sel = S.tiles[id].owner === S.turn ? id : fromId;` — selection follows to the destination; if the destination stack has 0 movable armies it falls back to the source when the source still has ready armies. The manual deselect Stephen uses is the tap-toggle at ~line 6254 (`ui.sel = ui.sel === id ? null : id`).

## Task

1. **Merge detection.** A move is a *merge* when, **before** `doMove` runs, the destination tile holds friendly armies: `t.owner === S.turn && t.armies > 0`. A destination holding only town militia (`armies === 0`) is a plain move, not a merge. A destination with armies > 0 (with or without militia) is a merge. Split moves (count < movable at source) into a merge destination are merges.
2. **Default behavior (toggle off):** after a successful merge move, clear the selection — `ui.sel = null`, `ui.pendingAttack = null`, render. This is exactly the state Stephen's second tap produces today: no selected stack, no destination highlights, selection sheet closed. The movable===0 source-fallback does not apply after a merge in this mode.
3. **Plain moves unchanged:** destination with no friendly armies (empty tile, own town garrison-only, treasure, etc.) keeps today's selection-follows-to-destination behavior, including the movable===0 fallback to source.
4. **Speed-play toggle:** a Settings toggle labeled **"Keep stack selected after merge"**, default **Off**. When On, merge moves keep today's behavior exactly (selection follows to the merged stack, movable===0 fallback included). The toggle follows the standing highlight rule: the active state is highlighted, including the Off default on first load. Persist it the same way the existing settings (fog/drama/sound) persist — name the mechanism in the staged reply.
5. **Refused moves:** if `doMove` refuses the move (returns false, snapshot popped), selection stays on the source stack in both modes — a move that didn't happen never deselects. Make this explicit in code and test it; do not rely on today's incidental assignment order.
6. **Undo:** undoing a merge move restores selection to the pre-move source stack (selected, as if the move hadn't happened), in both modes. If the current snapshot mechanism doesn't carry `ui.sel`, extend it minimally and say so in the staged reply.
7. **Attack path untouched:** the `pendingAttack` staging flow and post-attack selection logic (~lines 6174–6176) do not change. A merge is a non-combat move by definition here.
8. **No wire/protocol change:** selection is local UI state. Friend/online play, the bot, and game state are unaffected. Paper rules unchanged — this is presentation/UX only, no game information moves.

## Success criteria

- Harness cases, all green, covering at minimum:
  - merge (full stack onto friendly stack), toggle off → selection cleared, no destination highlights, selection sheet closed;
  - merge, toggle on → selection on merged stack (today's behavior);
  - plain move into empty tile, both modes → selection follows to destination;
  - move onto own town with militia only (armies 0) → treated as plain move, selection kept;
  - split move merging part of a stack → deselected (toggle off), origin remainder not auto-selected;
  - refused move → selection remains on source, both modes;
  - undo after a merge move → selection restored to pre-move source stack;
  - toggle highlight correct on first load (Off highlighted) and after switching; setting persists across page reload.
- Existing suites stay green (0373 geometric hit-testing, 0374 pieces/badges, 0375 shell mapping — no control or information loss introduced).
- Nova SHIP on the final tip.
- Preview deployed with back-out saved; live 0.8 untouched (md5 `f39b193b423408d7c1c7218d82d5f3cc`).

## Constraints

- Stacks on the 0375 tip `0a0dcda`; do not rebase onto anything else.
- One deliverable: merge-selection behavior + its toggle. No balance changes, no art changes, no shell changes beyond placing the toggle with the existing settings.
- Fog honesty: deselection must not reveal or hide anything — selection state carries no hidden information; keep it that way.
- Secrets never in task files or staged replies.

## Proof

- Branch + tip SHA on origin (`pagosacabin/cabin-play`).
- Preview URL + served md5, back-out filename.
- Test counts (new cases + full suite), Nova verdict.
- Staged reply mapping each success criterion to its evidence.

## Reply format

Staged reply with front matter (`status: staged`, proof pointers), a short "what changed" list, the harness results per criterion, and any deviation named plainly.

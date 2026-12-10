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

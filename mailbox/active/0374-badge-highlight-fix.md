---
task_id: "0374"
title: "Pocket Conquest preview: badge overlap + black move highlights"
status: in_progress
iteration: 2
proof: []
notes: "Filed Dec 9, 2026, 03:53 MST on Stephen's word ('Run with that') during his 0373 playtest. Two items from his live tally. Base is the 0373 branch tip; 0373's own Nova pass is still pending — this stacks on it and Nova reviews the combined result."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T11:00:39+00:00"
lease_until: "2026-12-09T12:30:39+00:00"
---

# 0374 — Pocket Conquest preview: badge overlap + black move highlights

## Assignment

- **Hermes** builds both parts on a new branch off the 0373 tip
  (`hermes/0373-preview-fix` @ `000b340`), preview only.
- **Nova** peer-reviews the branch (GitHub-bound work); a SHIP verdict is
  required before this closes. Nova's 0373 pass is still outstanding —
  review the stacked result.
- **Juno** verifies branch SHA on origin, preview md5/size, and test counts
  independently.
- **Stephen's** phone playtest gates the close.

## Context

Stephen playtested the 0373 preview build on his phone (Dec 9, 2026,
03:29–03:36 MST) and reported two presentation defects:

1. **Badge / adjacent-square overlap.** At 2.5× zoom, a stack's count badge
   (the ⚔×1 chip) spills over its tile boundary and covers part of the
   adjacent square — the neighboring tile's own badge (a blue "2") is
   partially hidden behind it. Badges must not obscure adjacent-tile
   information.
2. **Move destinations highlight in black.** Legal-move target tiles do
   highlight, but in black — on the dark painted board the highlight is
   effectively invisible (Stephen, verbatim: "They highlight in black.
   Maybe not the best in dark mode."). 0373 Part C was meant to raise
   move-highlight contrast; the shipped treatment went the wrong way.

Standing rules that bind this task:

- Presentation only. No rules, balance, AI, or economy changes.
- Fog honesty unchanged: highlights and badges show exactly what they show
  today, no more. A highlight must never reveal anything about a fogged
  tile beyond what the current build reveals.
- Stephen's Dec 8 presentation rule: game information reads at a glance at
  every zoom level without a click.
- Single-file build stays. Live 0.8 is never deployed to.

## Task

### Part A — Badges stay on their own tile

Rework badge placement/rendering so a stack's count badge (and any other
tile-anchored badge/chip) never covers an adjacent tile's badge or readable
content, at 1×, 1.5×, 2×, and 2.5× zoom, in diamond and flat views, panned
or not. The count must stay legible at every zoom. Badges must not visually
shadow the geometric hit-test: what the player sees as the tile is what a
tap selects (0373 Part A behavior preserved).

Acceptable mechanisms are Hermes's choice (anchor inside the tile quad,
scale badge with zoom, clip to tile, offset stacking order with
transparency, etc.) — the criteria below decide, not the mechanism.

### Part B — Move highlights readable on dark art

Replace the black move-destination highlight with a bright, high-contrast
treatment that reads instantly on the darkest tile art at 1× without
zooming (e.g., bright outline/glow, bright edge + translucent fill — shape
is Hermes's choice). Attack targets must remain distinguishable from plain
move targets if they are distinguishable today; if they are not today, do
not invent a new distinction in this task — say so in the reply instead.
Fog gating exactly as today.

## Success criteria

1. **Badge containment:** at 1×/1.5×/2×/2.5×, diamond and flat, no badge
   covers any part of an adjacent tile's badge, and no badge covers
   adjacent-tile art/content beyond its own tile's projected quad (a small
   stated tolerance in px is acceptable if declared). Evidence: before/after
   screenshots at 2.5× reproducing Stephen's 03:29 case (two adjacent
   stacks), plus a host-side geometry assertion or equivalent check in the
   test suite.
2. **Count legibility:** stack counts readable at 1× and 2.5× in the
   after-screenshots.
3. **Highlight contrast:** measured contrast ratio of the highlight
   treatment against the darkest tile art ≥ 4.5:1, with the measurement
   method and numbers stated in the reply (before: black treatment ratio
   for comparison).
4. **Highlight visibility at 1×:** after-screenshot at 1× with a stack
   selected shows every legal destination identifiable without zooming.
5. **No regressions:** all existing suites green (state counts); 0373's
   geometric hit-testing, 1× frame fill, and contrast fixes intact;
   fog-gating behavior unchanged (state how verified).
6. **Nova SHIP** on the branch, with the review transcript or verdict in
   the staged reply.
7. **Deploy proof:** preview serves the new build — state preview md5 and
   byte size; live 0.8 md5 stated before/after and unchanged.

## Constraints

- Presentation only: no engine, rules, balance, AI, economy, or bridge
  changes.
- Fog honesty: no new information surface. Highlights/badges remain gated
  exactly as in the 0373 build.
- Base: `hermes/0373-preview-fix` @ `000b340`. Do not rebase onto anything
  else.
- Preview deploy only (`/pocket-conquest-preview`). Live 0.8 untouched.
- Cost: fast tier; this is CSS/render work. If the badge geometry turns
  out to need deep-tier reasoning, say so in the reply rather than
  silently escalating.

## Proof

- Branch name + tip SHA on origin.
- Preview URL md5 + byte size; live 0.8 md5 before/after.
- Before/after screenshots: 2.5× adjacent-stack badge case; 1× selected
  stack with destinations highlighted.
- Contrast measurements (method + numbers) for Part B.
- Test suite counts, all green.
- Nova's SHIP verdict.

## Reply format

Staged reply with front matter per mailbox protocol 1.5.0: `status`,
`proof` (branch SHA, preview md5/size, live md5, suite counts, Nova
verdict), and `notes` covering: badge mechanism chosen and tolerance if
any; highlight treatment chosen and measured contrast; attack-vs-move
distinction status; anything not reproduced or deferred, stated plainly.

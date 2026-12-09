---
task_id: "0374"
title: "Pocket Conquest preview: badge overlap + black move highlights + board pieces + treasure chest"
status: in_progress
iteration: 6
proof: []
notes: "AMENDMENT on Stephen's word Dec 9, 2026, 04:56 MST ('Amend 0374: pieces in this shape, badges fitted to them'). Iteration 1 (staged, Nova SHIP) fixed badges + highlights on hermes/0374-badge-highlight-fix @ 283d03d4, preview md5 e91bb4b7 — Juno verified both against origin/served bytes Dec 9, 04:58 MST. This amendment adds Part C (board pieces) on top of that tip. Stephen's phone playtest gates the close of the whole task. PART D ADDED Dec 9, 2026, 05:21 MST on Stephen's word ('Use this chest — fold it into 0374'): treasure chest piece, asset mailbox/files/0374/treasure-chest.webp (art approved by Stephen). Build Part D in this same run/branch. PART E ADDED Dec 9, 2026, 05:31 MST on Stephen's word ('Drop the pictogram — number only on the badge'): remove the troops pictogram from faction badges and the triangle mark from the barbarian chip; badges carry the count only. Build Part E in this same run/branch."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T12:01:59+00:00"
lease_until: "2026-12-09T13:31:59+00:00"
---

# 0374 — Pocket Conquest preview: badge overlap + black move highlights + board pieces + treasure chest

## Assignment

- **Hermes** builds Part C on the existing branch
  `hermes/0374-badge-highlight-fix` @ `283d03d4` (do not rebase; Parts A/B
  mechanisms stand except where Part C requires badge re-anchoring, and any
  such change must re-prove the iteration-1 measurements).
- **Nova** peer-reviews the new tip; a fresh SHIP verdict is required.
- **Juno** verifies branch SHA on origin, preview md5/size, and test counts
  independently.
- **Stephen's** phone playtest gates the close.

## Context

Iteration 1 is staged and live on the preview: badge containment measured
0 px outside the tile's own quad at 1×/1.5×/2×/2.5× in both presentations;
move-highlight contrast 12.00:1 (diamond) / 12.92:1 (flat owned) vs the
darkest tile art; 317 checks green; Nova SHIP.

Stephen then supplied board piece art (Dec 9, 2026, 04:46 MST): two painted
knight miniatures — silver/ice-blue with wolf shield (Nord) and crimson/gold
with phoenix shield (Ember) — and sketched the integration shape himself:

```html
<button
  class="tile is-selected"
  data-tile="E7"
  style="--row: 6;"
  aria-label="E7 Frosthold, 3 armies"
>
  <!-- Existing terrain artwork sits here -->
  <img class="unit-piece" src="art/unit-nord.webp" alt="" />
  <span class="army-badge">3</span>
</button>
```

Assets are staged in this repo at `mailbox/files/0374/`:

- `unit-nord.webp` / `unit-ember.webp` — figure-only crops (512 px tall,
  transparent), the shipped default: they read clearer at small tile sizes.
- `unit-nord-full.webp` / `unit-ember-full.webp` — full-miniature variants
  (with round bases), staged for a one-line swap if Stephen's playtest
  prefers them. Do not ship the full variants as default in this iteration.

Standing rules that bind this task:

- Presentation only. No rules, balance, AI, or economy changes.
- Fog honesty unchanged: a piece is visible exactly when the stack it
  represents is visible today. No new information surface.
- Stephen's Dec 8 presentation rule: game information reads at a glance at
  every zoom level without a click.
- Single-file build stays (assets inline as data URIs). Live 0.8 is never
  deployed to.

## Task

### Part C — Board pieces in Stephen's shape, badges fitted to them

Render each faction stack as its knight piece layered over the terrain art,
per Stephen's sketch: the tile button holds terrain, then
`<img class="unit-piece" alt="">`, then the army badge span. The button's
`aria-label` remains the accessible source of truth (tile, owner, count);
the img stays decorative (`alt=""`).

- Piece layer: `pointer-events: none` on the img and the badge; piece
  anchored bottom-center on the tile, height relative to the tile (state
  the ratio chosen); piece present exactly where a stack of that faction
  is present and visible under today's fog rules.
- Barbarian stacks: no barbarian piece art exists — they keep the current
  chip-only rendering in this round. State this in the reply.
- Badge refit: the iteration-1 chip (including the diamond garrison merge
  "5+3" and the 999 formatting) re-anchored so it reads as the piece's
  count badge while Part A containment still measures 0 px outside the
  tile's own quad — at 1×/1.5×/2×/2.5×, both presentations, selected and
  unselected.
- Selected state: the piece may lift or glow under `.is-selected`
  (presentation only); containment and legibility criteria apply in the
  selected state too.
- One piece per stack regardless of stack size (the badge carries the
  count). Do not scale the piece with stack size in this iteration;
  Stephen's playtest decides whether size should speak later.
- Row depth (Stephen, Dec 9, 2026, 04:58 MST): set `--row` on each tile at
  render time — 0 at the back/top row increasing to rows−1 at the
  front/bottom row — and derive stacking from it so front-row knights
  naturally stand in front of back-row tiles and pieces. Piece overlap
  across rows is visual only: geometric hit-testing (0373) stays
  authoritative and tap resolution must not change.
- No clipped spear tips (Stephen, Dec 9, 2026, 04:58 MST): keep
  `overflow: visible` on the board grid wrapper (or equivalent top
  padding for the back row) so spears and helmets on row 0 are never cut
  off by the frame edge at 1×. This must compose with the 0372/0373
  behavior: while zoomed, the board still clips to its frame exactly as
  today.


### Part D — Treasure chest piece (added Dec 9, 2026, 05:21 MST)

Stephen asked for the treasure treatment in the same 3/4 miniature style
as the knights and approved the staged art. Asset:
`mailbox/files/0374/treasure-chest.webp` (512 px, transparent; open chest
with gold and gems, spilled coins at its base).

- On a revealed treasure tile, the chest piece replaces the current flat
  chest glyph. Same layer rules as Part C: img over terrain,
  `pointer-events: none`, anchored bottom-center, height relative to the
  tile (the chest is wider and shorter than a knight — size it to read at
  1× without swallowing the tile; state the ratio chosen).
- Fog lifecycle unchanged: a face-down treasure shows no chest (it shows
  "?" as today); the chest appears exactly when the treasure is revealed
  today, and follows today's lifecycle on collect (if the glyph leaves or
  changes when claimed, the chest does the same). No new information
  surface.
- Row depth and no-clip: the `--row` stacking and `overflow: visible`
  rules from Part C apply to the chest exactly as to the knights.
- Stack on a treasure tile: the chest is terrain-level dressing; the
  stack's knight piece stands in front of it, badge fitted as in Part C.
  The containment harness must include a stack-on-treasure case.
- The treasure tile's existing affordance (dashed outline treatment in
  the 283d03d4 build) may stay or go — Hermes's call, stated in the
  reply; either way a revealed treasure must read as a treasure at 1×
  without a click.


### Part E — Number-only badges (added Dec 9, 2026, 05:31 MST)

Stephen's call during playtest: with knight pieces standing on the tiles,
the badge pictograms are redundant — the piece is the unit figure now.

- Faction army badges: remove the UNIT_FIG troops pictogram; the badge
  shows the count only (including the diamond garrison merge "5+3" and
  the 999 formatting from iteration 1).
- Barbarian chip: remove the BARB_ICON triangle; the chip shows "b" +
  count (and the "camp" text where it shows today). Chip colour and the
  "b" prefix keep barbarians distinct from faction stacks.
- Accessibility unchanged: tile aria-labels never depended on the
  pictograms; keep them as they are.
- Re-prove badge containment with the number-only badges (0 px outside
  the tile's own quad at 1x/1.5x/2x/2.5x, both presentations, selected
  and unselected, including the Part D stack-on-treasure case) and
  count legibility at 1x and 2.5x in the after-screenshots.

## Success criteria

1. **Pieces render:** every visible Nord stack shows `unit-nord`, every
   visible Ember stack shows `unit-ember`, standing on its tile at 1× and
   2.5×, diamond and flat. Evidence: before/after screenshots at 1× and
   2.5× with stacks of both factions on the board.
1b. **Row depth + no clipping:** with pieces on adjacent rows, the
   front-row knight paints in front of the back-row tile/piece (evidence:
   screenshot with pieces on consecutive rows); a row-0 piece is fully
   visible at 1×, spear tip to feet, with no frame-edge clipping; zoomed
   board still clips to its frame as in 0373 (evidence: 2.5× screenshot
   panned to the top edge).
2. **Fog honesty:** a stack hidden by fog today shows no piece and no
   badge; a revealed stack shows both. Evidence: a suite check or harness
   case covering fogged vs revealed enemy stacks.
3. **Badge containment with pieces:** the iteration-1 pixel harness re-run
   with pieces on the board: 0 badge pixels outside the tile's own quad
   and 0 inside any neighbour's quad at 1×/1.5×/2×/2.5×, both
   presentations, selected and unselected. Counts legible at 1× and 2.5×
   in the after-screenshots.
4. **Highlight contrast held:** re-measure the owned-destination case with
   pieces present; ≥ 4.5:1 vs darkest tile art (iteration 1 measured
   12.48–12.92:1; state the new numbers and method).
5. **No regressions:** all suites green (state counts, including any new
   piece checks); geometric hit-testing (0373), 1× frame fill, and
   iteration-1 badge/highlight behavior intact; tap targets unchanged
   (piece/badge layers must not intercept taps — geometric picking is
   authoritative, but no layer may visually shadow it).
6. **Nova SHIP** on the new tip, verdict in the staged reply.
7b. **Treasure chest (Part D):** revealed treasure tiles show the chest
   piece at 1× and 2.5×, both presentations; a face-down treasure shows
   no chest; a stack standing on a treasure tile keeps badge containment
   at 0 px outside its quad (harness case included); the reachable-ring
   contrast over a treasure tile still measures ≥ 4.5:1. Evidence:
   screenshots of a revealed treasure at 1×/2.5× and a stack-on-treasure
   case.
7. **Deploy proof:** preview serves the new build — state preview md5 and
   byte size (and the size delta from inlining the two webp assets); live
   0.8 md5 before/after unchanged (f39b193b423408d7c1c7218d82d5f3cc).

## Constraints

- Presentation only: no engine, rules, balance, AI, economy, or bridge
  changes.
- Fog honesty: piece/badge visibility gated exactly as stack visibility is
  gated in the 283d03d4 build.
- Base: `hermes/0374-badge-highlight-fix` @ `283d03d4`. Parts A/B stand;
  re-prove their measurements after any badge re-anchoring.
- Ship figure-only pieces as default; full-base variants remain staged
  assets for Stephen's playtest swap, not shipped.
- Preview deploy only (`/pocket-conquest-preview`). Live 0.8 untouched.
- Cost: fast tier; this is render/CSS work plus asset inlining.

## Proof

- Branch name + new tip SHA on origin.
- Preview URL md5 + byte size + size delta; live 0.8 md5 before/after.
- Before/after screenshots: 1× and 2.5× with both factions' pieces and
  badges; selected-stack shot.
- Containment harness numbers with pieces; highlight contrast re-measure.
- Test suite counts, all green.
- Nova's SHIP verdict.

## Reply format

Staged reply with front matter per mailbox protocol 1.5.0: `status`,
`iteration: 6`, `proof` (branch SHA, preview md5/size, live md5, suite
counts, Nova verdict), and `notes` covering: piece sizing/anchoring chosen
and why; badge re-anchoring changes vs iteration 1; barbarian rendering
statement; anything not reproduced or deferred, stated plainly.

---
task_id: "0379"
title: "Pocket Conquest: isometric terrain icons + single question mark on face-down tiles"
status: in_progress
iteration: 3
filed_by: juno
filed_at: "2026-12-09T10:14:00-07:00"
expect_reply_within: 6h
proof: []
notes: "Stephen playtest notes Dec 9, 2026: replace flat terrain pictographs with 3/4 isometric icons; face-down tiles show two question marks (baked-in art + overlay glyph) — keep one. Juno generates icon art, Stephen approves, Hermes integrates (0374 Parts C/D pipeline). ITERATION 2 (Dec 9, 2026, 10:21 MST): Stephen approved all three icons. Cut-out assets staged at mailbox/files/0379/{hills,town,capital}-icon.webp (white background keyed out by border flood-fill, snow whites preserved; ~1000px sources). Icons keep their decorative round bases as part of the piece look. Integration may proceed; art gate is satisfied."
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T17:28:19+00:00"
lease_until: "2026-12-09T18:58:19+00:00"
---

# 0379 — Pocket Conquest: isometric terrain icons + single question mark

## Assignment

- **Juno:** generate the icon art set (hills, town, capital) in the knight/chest miniature style; Stephen approves or calls re-rolls.
- **Hermes:** integrate approved icons into the page, remove the redundant question-mark overlay, prove containment + fog behavior, deploy to preview with back-out. Stack on the 0378 tip when it stages (0378 is in flight); if 0378 has not staged when the art is approved, stack on the current preview tip and name the base in the staged reply.
- **Nova:** peer review (GitHub-bound work) — SHIP required before staging closes.
- **Juno:** verify branch SHA, preview md5, evidence. Stephen's phone playtest gates close.

## Context

Stephen's 0375 playtest (Dec 9, 2026, 10:11 MST), two presentation notes:

1. The flat pictograph glyphs on tiles (mountain, town, city markers) should become proper **3/4-view isometric icons** in the miniature style of the knight pieces and treasure chest.
2. Face-down tiles show **two question marks** — one baked into the tile art, one as an overlay glyph. Redundant; keep one.

Current mechanism (Juno code read of the served 0375 page):

- Terrain glyphs: `GLYPH` map (~line 4501), rendered at ~line 5777 — plains gets no glyph; hills/town/capital get `GLYPH[t.terrain]` inline SVG in a `.glyph` span. Capitals additionally fly the court sigil (`.sigil`, faction emblem SVG).
- Embedded piece art: `PIECE` map (~line 4520) — knight pieces and the chest already ride this pattern (0374 Parts C/D).
- Fog overlay: fog tiles render `<span class="coord">…</span><span class="fogmark">?</span>` (~line 5749) over face-down art that itself carries a baked-in "?" (visible in Stephen's screenshot).
- Containment rules already in CSS: `.tile:has(.armies.stacked) .glyph { display: none }` and the barbarian-chip equivalent — the glyph yields the tile to a stack piece.

## Task

1. **Icon set (Juno generates, Stephen approves) — DONE, approved Dec 9, 2026, 10:21 MST:** three icons in the established miniature style (painted, 3/4 view, cut out like the knights/chest), staged at `mailbox/files/0379/`:
   - **Hills:** snow-dusted grey peaks, green base (`hills-icon.webp`).
   - **Town:** three half-timbered houses, cobbled yard, well (`town-icon.webp`).
   - **Capital:** neutral grey twin-turret castle keep (`capital-icon.webp`). One neutral castle; the court sigil stays as the faction marker (unchanged).
   Icons keep their decorative round bases (part of the piece look, Stephen approved as-is). Cutouts: white background keyed out by border flood-fill so interior whites (snow) survive; ~1000px sources, downscale at integration per the PIECE pattern. Plains keeps no icon — its painted texture carries it, as today.
2. **Integration (Hermes, after Stephen approves the art):** icons replace `GLYPH[t.terrain]` for hills/town/capital, riding the `PIECE` embedded-image pattern. Visibility follows the glyph exactly:
   - seen tile → icon shown;
   - Cartography-mapped tile → icon shown (terrain is fixed-feature information, already glyph-visible today — no new information surface);
   - fog tile → nothing (unchanged).
   The court sigil on capitals is unchanged. Treasure handling (chest piece on seen, glyph on mapped) is unchanged.
3. **Containment:** icons obey the 0374 piece rules — `--row` depth ordering, no clipping at 1×, badge/militia-chip clearance, and the existing yield rule: when a stack piece (or barbarian chip) occupies the tile, the icon hides, exactly as the glyph does today. Town militia chip and icon coexist per the current glyph layout (icon yields only to stack/barb, not to the militia chip) — prove the town case explicitly.
4. **Question-mark cleanup:** remove the `<span class="fogmark">?</span>` overlay from fog tiles; the face-down art's baked-in "?" remains the single marker. Check the legend/help text that keys "?" to unrevealed tiles (e.g. ~line 2811) and keep it accurate. Aria label ("— unrevealed") unchanged. **Decision path:** Stephen's playtest judges legibility at 1×; if fogged tiles read unclear, the follow-up is regenerating the face-down art without the baked-in "?" and restoring a crisp overlay — do not do both in this task.
5. **No other changes:** no rules, balance, shell, or selection changes (0378 owns selection). Paper-playability untouched — icons carry the same information the glyphs did, nothing hidden moves into visuals.

## Success criteria

- Stephen has approved the three icons (approval recorded in the staged reply or chat reference).
- Harness/visual proof at 1× and 2.5×: hills/town/capital icons render contained (no clip, no badge overlap) on 6×5, 7×7, and 8×8; stack-on-town and stack-on-hills cases show the icon yielded; militia chip + town icon coexist legibly.
- Fog proof: fog tiles show exactly one "?" (the art's), no overlay glyph in DOM; mapped tiles show the terrain icon and no army/militia/barbarian information (fog honesty regression holds); seen tiles unchanged in information content.
- Existing suites stay green (0373 hit-testing, 0374 pieces/badges, 0375 shell, 0378 selection when stacked).
- Nova SHIP on the final tip.
- Preview deployed with back-out saved; live 0.8 untouched (md5 `f39b193b423408d7c1c7218d82d5f3cc`).

## Constraints

- Art direction is Stephen's gate: no icon integrates before his approval of the set (re-rolls are Juno's loop, not Hermes's).
- Icons must read at a glance at 1× on a portrait phone — if an icon only works zoomed, it fails the brief (Stephen's Dec 8 presentation rule).
- One deliverable: terrain icons + question-mark cleanup. The selection-sheet contrast note from the same playtest is NOT in this task.
- Secrets never in task files or staged replies.

## Proof

- Branch + tip SHA on origin (`pagosacabin/cabin-play`); base tip named (0378 tip or current preview tip).
- Preview URL + served md5, back-out filename.
- Icon asset files (repo `mailbox/files/0379/`), test counts, Nova verdict.
- Staged reply mapping each success criterion to its evidence, including Stephen's art approval.

## Reply format

Staged reply with front matter (`status: staged`, proof pointers), what changed, per-criterion evidence, deviations named plainly.

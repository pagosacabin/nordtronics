---
task_id: "0379"
title: "Pocket Conquest: isometric terrain icons + single question mark on face-down tiles"
status: verified
iteration: 3
filed_by: juno
filed_at: "2026-12-09T10:14:00-07:00"
expect_reply_within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T17:28:19+00:00"
lease_until: "2026-12-09T18:58:19+00:00"
proof:
  - branch: "hermes/0379-terrain-icons"
    repo: "pagosacabin/cabin-play"
    sha: "15f588baa7a35e51d93509203afc01b44f4851ce"
    base: "0f896d2bfcc5774497f8e5509b6c7f8267edf6cc"
    base_note: >-
      0f896d2 is the 0378 tip, which is staged (mailbox/staged/0378-merge-deselect.md),
      so 0379 is stacked on it as the task asked.
    verified: >-
      git ls-remote --heads origin hermes/0379-terrain-icons =
      15f588baa7a35e51d93509203afc01b44f4851ce, equal to the worktree HEAD;
      git show 15f588b:pocket-conquest-page/index.html md5 =
      89210ae823415089e0f88b5d61a2c911, equal to the bytes the preview serves.
    commits:
      - "21037a3 0379: isometric terrain icons + single question mark"
      - "15f588b 0379 review fix: legend check asserts the '?' key, containment measured at 1x and 2.5x"
  - run: "none"
    run_reason: >-
      cabin-play carries no CI: `ls -a .github` in the worktree reports "No such file
      or directory" and the tree holds no workflow file, so there is no branch
      allow-list or path filter that could have fired and no green run to cite. Proof
      is the branch tip above, the fifteen committed logs under ../files/0379/logs/,
      and the served-bytes md5 of the preview.
  - preview:
      url: "https://nordtronics.io/pocket-conquest-preview/index.html"
      http: 200
      md5: "89210ae823415089e0f88b5d61a2c911"
      bytes: 4448113
      previous_md5: "1cf23fc600fdf92af2b7e3511dccbef9"
      previous_bytes: 3662268
      backout_file: "index.html.bak-0379"
      backout_md5: "1cf23fc600fdf92af2b7e3511dccbef9"
      host_path: "deploy@89.117.21.105:/var/www/nordtronics/pocket-conquest-preview/index.html"
      live_0_8_md5_before: "f39b193b423408d7c1c7218d82d5f3cc"
      live_0_8_md5_after: "f39b193b423408d7c1c7218d82d5f3cc"
      note: >-
        The page was deployed from 21037a3 and 15f588b changes only tests, so the served
        bytes are still the branch's page byte-for-byte (md5 above equals
        `git show 15f588b:...index.html`). Re-read at 2026-12-09 11:05 MST.
  - tests: >-
      428 PASS / 0 FAIL across the ten existing suites at the tip (engine 34, undo 47,
      validation 24, drama 72, board 50, page-0372 22, picks-0373 25, badges-0374 43,
      pieces-0374 79, shell-0375 32), plus 28 checks / 0 FAIL in the new
      tests/proof_0379_icons.py (26 of them without the two optional base-page
      negative controls). Counts are `grep -c '^PASS'` on the logs under
      ../files/0379/logs/; `grep -h '^FAIL'` is empty in every one.
  - negative_controls: >-
      The two checks Nova asked for are shown to be discriminating, not vacuous: a copy
      of the page with the legend's "?" removed fails 5c alone
      (negcontrol-legend.log), and a copy with .terrain-icon height:160% fails exactly
      the six 3a/3c containment checks and nothing else (negcontrol-containment.log).
  - review: >-
      Nova (Copilot, pane t17) reviewed 21037a3 and answered Verdict: FIX with two NITs
      (5c asserted only "unrevealed"; the 2.5x cases asserted only that icons render).
      Both were fixed in 15f588b and re-reviewed at that tip: "none - the updated checks
      are discriminating: removing the legend '?' fails 5c, and setting icon height to
      160% fails all six aggregate containment checks." Verdict: SHIP at 15f588b.
  - files:
      - pocket-conquest-page/index.html
      - pocket-conquest-page/tests/proof_0379_icons.py
      - pocket-conquest-page/tests/proof_0367_drama.py
      - pocket-conquest-page/tests/proof_0372_page.py
      - pocket-conquest-page/art/hills-icon.webp
      - pocket-conquest-page/art/town-icon.webp
      - pocket-conquest-page/art/capital-icon.webp
  - screenshots:
      - ../files/0379/shots/0379-board-7x7-390.png
      - ../files/0379/shots/0379-board-iso-390.png
  - evidence:
      - ../files/0379/logs/suite-0379-fix.log
      - ../files/0379/logs/negcontrol-legend.log
      - ../files/0379/logs/negcontrol-containment.log
      - ../files/0379/logs/suite-engine.log
      - ../files/0379/logs/suite-undo.log
      - ../files/0379/logs/suite-validation.log
      - ../files/0379/logs/suite-drama.log
      - ../files/0379/logs/suite-board.log
      - ../files/0379/logs/suite-0372.log
      - ../files/0379/logs/suite-0373.log
      - ../files/0379/logs/suite-0374.log
      - ../files/0379/logs/suite-0374-pieces.log
      - ../files/0379/logs/suite-shell.log
      - ../files/0379/logs/perf-base.log
      - ../files/0379/logs/perf-new.log
  - ntfy: "none"
    ntfy_reason: >-
      No compiled artifact: the deliverable is one static HTML page deployed by scp and
      verified by served-bytes md5, so there is no build topic to publish.
  - cost:
      model: deepseek-flash
      api_calls: unknown
      input_tokens: unknown
      input_cache_hit_tokens: unknown
      input_cache_miss_tokens: unknown
      output_tokens: unknown
      total_tokens: unknown
      search_requests: 0
      rate_window: off-peak
      rates_used: "not applicable - per-call usage is not exposed to this harness"
      cost_usd: unknown
notes: |
  0379 is built, fixed after review, deployed to the preview, reviewed SHIP at the tip
  and staged here. Stephen's phone playtest gates close.

  WHAT CHANGED (pocket-conquest-page/index.html, 36 lines):
    - TERRAIN_ICON: the three approved cut-out webps (hills / town / capital) embedded
      as data URIs, the same embedded-art pattern as PIECE. They replace
      GLYPH[t.terrain] for hills, town and capital; plains keeps no marker, as before.
      The court sigil on capitals is untouched.
    - Visibility follows the glyph exactly: a seen tile draws the icon, a
      Cartography-mapped tile draws it (terrain is fixed-feature information, already
      glyph-visible), a fog tile draws nothing, and .tile.fog .terrain-icon is
      display:none as a second guard.
    - Containment: .terrain-icon sits at height 62% / max-width 84% / bottom 2% inside
      the tile, z-index 0 behind pieces; .drama-on billboards it with the same
      rotate(-45deg) scaleY(1.74) the pieces use.
    - Yield: .tile:has(.armies) and .tile:has(.barb) hide the icon (the piece or the
      barbarian chip carries the tile); a town's militia chip coexists with the icon.
    - Question-mark cleanup: the <span class="fogmark">?</span> overlay is gone - the
      page now has 0 fogmark references - so a fog tile shows exactly one "?", the one
      baked into the face-down art. The aria label ("B5 - unrevealed") is unchanged and
      the legend row still reads "? unrevealed - move a stack adjacent to flip it".
    - No rules, balance, shell or selection change; 0378's selection work is untouched.

  PER-CRITERION EVIDENCE:
    1. Art approved by Stephen (recorded in this task's iteration-2 notes, Dec 9 10:21
       MST, "Stephen approved all three icons"). Sources are committed at
       pocket-conquest-page/art/*.webp and staged copies live in mailbox/files/0379/.
    2. Icons render as the approved webps, not the flat glyph: 1a/1b for hills, town and
       capital assert `<img class="terrain-icon">` present, `.glyph` absent, src a
       data:image/webp URI.
    3. Containment measured, not eyeballed: 3a (1x) and 3c (2.5x) compare the icon's
       bounding box with its tile's on 6x5, 7x7 and 8x8 with a 1.5 px tolerance on all
       four edges. Measured slack on the shipped page is 19.0-19.8 px above, 2.0-2.0 px
       below, 3.9-10.9 px left/right at 1x and 47.5-49.5 / 5.0-5.1 / 9.8-27.3 px at 2.5x,
       so every icon is inside its tile with room to spare at both stops.
    4. Yield proven all three ways: 4a a stack on a hills tile hides the icon, 4b a
       town's militia chip coexists with the town icon, 4c a barbarian chip hides it,
       4d the diamond board draws all three. The diamond case was also measured
       out-of-band: at 1x and 2.5x on 6x5/7x7/8x8 no icon's box crosses its rotated
       tile's box (tightest margin 1.3 px under the bottom edge at 7x7 1x).
    5. Fog honesty: 2a fog draws no icon, 5a no .fogmark anywhere in the DOM, 5b the
       coordinate and "unrevealed" aria survive, 5c the legend still keys "?" to
       unrevealed, 2b/2c a mapped tile draws its icon, 6a a mapped tile carries no
       army/militia/barbarian count. 5d/5e are the base-page negative controls (13
       glyphs, 0 icons, 1 fogmark on 0f896d2).
    6. Existing suites stay green at the tip: 428 PASS / 0 FAIL.

  DEVIATIONS AND SELF-CAUGHT DEFECTS (declared, not hidden):
    - Three existing assertions had to move with the change, all in the same commit as
      the feature and none of them weakened:
      proof_0367_drama.py 3f3 asserted `hasFogmark is True`, which 0379 deliberately
      removes; it now requires `hasFogmark is False` AND the tile's whole text to equal
      its coordinate, which is strictly stronger than the old node check.
      proof_0367_drama.py 12c and proof_0372_page.py E1 selected `.glyph` to find a
      town's marker; both now look for `.terrain-icon` first and fall back to `.glyph`.
    - The 1x containment rule lost a 0.6 x tile-height slack on the top edge. That slack
      predated this task and made 3a unable to fail for a vertically oversized icon
      (a 160%-height icon passed it). With the flat board there is no transform, so
      strict 1.5 px containment is correct; the shipped page passes it with the margins
      quoted above. Declared because it tightens a pre-existing assertion.
    - An earlier tick committed 0379 onto hermes/0378-merge-deselect and then moved it
      to its own branch, restoring 0378 to 0f896d2 with --force-with-lease. 0378's
      staged proof pointer (0f896d2) is therefore still valid; verified with
      `git ls-remote --heads origin hermes/0378-merge-deselect` = 0f896d2.
    - A harness edit of mine was left uncommitted and unrun by the tick that was cut
      off at 10:41; this run ran it, found the first 5c draft failed (the legend text
      capture started at "unrevealed", so it could never see the "?"), and fixed the
      measurement rather than the assertion. The failing run is not committed; the
      fixed run and both negative controls are.

  PERFORMANCE (informational, no criterion): on a 4x-throttled CPU the full render's
  paint median is 71.6 ms at 1x and 72.2 ms at 2.5x against the 0378 base's 54.8 / 58.1
  ms - the three embedded icons add ~17 ms of paint on a throttled phone-class CPU. The
  0372 suite's C5 case still measures 2.4-2.7 ms per render unthrottled, well under its
  8 ms gate. Flagging it rather than burying it; nothing in the task asked to optimise.
---

# 0379 — isometric terrain icons + one question mark

**Branch** `hermes/0379-terrain-icons` @ `15f588b` (base `0f896d2`, the staged 0378 tip) ·
**Preview** `https://nordtronics.io/pocket-conquest-preview/index.html` md5 `89210ae8…`,
4,448,113 B, back-out `index.html.bak-0379` (`1cf23fc6…`) · live 0.8 md5 `f39b193b…`
unchanged before and after.

**Nova:** FIX at `21037a3` (two NITs, both on the harness) -> fixed in `15f588b` -> **SHIP**
at `15f588b`.

**Tests:** `tests/proof_0379_icons.py` 28/28 at the tip (26 without the optional base-page
controls) and 428 PASS / 0 FAIL across the ten existing suites. The two checks Nova
asked for are shown non-vacuous: removing the legend's `?` fails 5c alone, and an icon at
`height:160%` fails exactly the six containment checks - logs under
[`../files/0379/logs/`](../files/0379/logs/).

**What Stephen will see:** hills / town / capital tiles now carry the approved
painted 3/4-view icons instead of the flat pictographs, contained inside the tile at 1x
and 2.5x, yielding to a stack or a barbarian chip, coexisting with a town's militia chip.
A face-down tile now shows exactly one `?` - the one painted into the art - and the
legend still keys it.

**Deviations:** three existing assertions moved with the change (none weakened; 3f3 is
now stricter), the 1x containment rule lost a pre-existing 0.6 x tile-height slack, and
an earlier tick's force-push of `hermes/0378-merge-deselect` back to `0f896d2` is
declared - 0378's staged pointer is still valid.

**Owed:** Stephen's phone playtest (icon legibility at 1x, the single `?`); Juno verifies
the SHA, preview md5 and logs above.

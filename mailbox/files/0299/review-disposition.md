0299 — review disposition (three passes)

Copilot was unavailable: Herdr pane t17 (`copilot-main`) is `status: error` — monthly
quota exceeded, the same refusal 0283 recorded (`hc ls`). Substitute reviewer: Newton
(Antigravity `agy`, Gemini model). Pool read before use: `agy -p '/usage'` →
"Gemini Models Weekly Limit Remaining 62%".

Pass 1 — branch 99cda8a → Verdict: FIX
  MAJOR legend contrast on the wood frame; MAJOR barbarian badge clipped at 430px;
  MINOR broken badge SVG + unused BARB_ICON; MINOR dark-mode halos; MINOR town-tile
  crowding at 430px; NIT findComment field coverage / legend glyphs.
  Fixed in 6fe206c (review pass 1).

Pass 2 — branch 6fe206c → Verdict: FIX
  Findings 1-4 RESOLVED. Still open: (5) `.tname` / `.barb` collision, (6)
  `.armies.stacked` collision on crowded tiles; NIT unused GLYPH.barb; NIT
  noteJunoComment duplicate check.
  Fixed in bf94ff1 (review pass 2, CSS-only: 100 lines, no JS).

Pass 3 — branch bf94ff1 → Verdict: SHIP  (full text in review-pass3-newton.txt)
  All three pass-2 items resolved, no new collision or clipping at 430px or 980px.
  Remaining MINOR/NIT, accepted rather than patched:
   1. MINOR — at 430px a 12-character treasure label ("Relic Atk +2") is ellipsised
      inside `.tname`'s own box. Deliberate: `text-overflow: ellipsis` is the fix that
      stops the box overflowing the tile, and the full label shows in the tile panel on tap.
   2. MINOR — a barbarian-occupied town/relic at 430px hides both the illustration and
      the name. Terrain identity still comes from the tile treatment itself (town colour
      wash / dashed gold relic border) plus the `b…` badge, and the panel on tap names it.
   3. NIT — `.tile:has(.armies.stacked) .glyph { display: none; }` sits both globally
      and inside the ≤560px media query. Harmless duplication; left in place because the
      branch tip is the reviewed SHA.

Machine checks at bf94ff1 (not the reviewer's opinion — the verifier's):
  verify_flair.py — RESULT: ALL PASS (see verify-flair.log)
  0297 rule harness — ALL ASSERTIONS PASSED (see harness-0297.log)

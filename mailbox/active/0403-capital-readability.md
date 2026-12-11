---
task_id: "0403"
status: in_progress
iteration: 2
proof: []
notes: "Stephen playtest screenshot Dec 10 2026 07:18 MST: Emberhold capital unreadable under stacked knight icons. Stephen direction: grander 3/4 ISO capital art (approved Dec 10 07:28 MST) + Juno's above-stacks identity marker. Art staged at mailbox/files/0403/capital-emberhold.webp and capital-frosthold.webp (Juno-generated, Stephen-approved Emberhold; Frosthold same set)."
expect-reply-within: 6h
---

# 0403 — Capital readability: grander capital art + above-stacks identity marker

## Assignment
- Juno: capital art generated + approved (done; staged in mailbox/files/0403/).
- Hermes: integrate capital art + marker layer on the preview lineage; Nova peer review; stage proof.
- Stephen: phone playtest gates close (capital identifiable at a glance with stacks on it, every zoom).

## Context
Stephen's screenshot (Dec 10, 2026, 07:18 MST, 8×8 Advanced turn 17): Emberhold's capital tile carries knight stacks and reads as an ordinary stack — the capital, the most important tile on the board, is not identifiable. Standing design rule (Stephen): game information reads at a glance at every zoom level without a click or scroll.

Two-part fix, both required:
1. **Grander capital art.** New 3/4 ISO capital miniatures (tall keep, crown banners, walled city) replace the current capital rendering — a silhouette no knight stack can impersonate. Emberhold warm (ember/bronze, red-gold banners), Frosthold cool (steel-blue/silver, snow). Art staged: `mailbox/files/0403/capital-emberhold.webp`, `mailbox/files/0403/capital-frosthold.webp`.
2. **Persistent identity marker.** A capital marker (crown/banner glyph in faction color) rendered in a layer ABOVE army stacks and badges, so capital identity survives any stack pile-up. Badges must not cover the marker; the marker must not hide stack counts. Both read simultaneously.

## Task
1. **Integrate capital art.** Capital tiles render the new miniature (figure treatment consistent with 0374 piece rules: anchored to tile, scaled to read at min zoom, fog rules unchanged — capitals are always visible per current design; do not change fog semantics).
2. **Marker layer.** Capital identity marker above stacks/badges at every zoom (phone 360×640, small-phone, desktop proofs). Marker + stack count + capital art all legible simultaneously; no overlap that hides any of the three.
3. **Crowded-capital proof.** Reproduce Stephen's screenshot condition: capital tile with multiple stacks on/adjacent, mid-game board — capital identifiable in one glance. Screenshots at three zooms × three viewports.
4. **No regressions.** Town rendering unchanged (towns must still read as lesser than capitals — verify side-by-side); frame time measured before/after at full zoom; paper-playability untouched (presentation only); 0391 contrast bars hold for any text.

## Success criteria
1. Capital identifiable at a glance with stacks present, all zooms/viewports (screenshots).
2. Capital vs town hierarchy unmistakable side-by-side.
3. Frame time not worsened beyond noise; Nova SHIP; Juno verifies branch + preview md5; live 0.8 untouched.
4. Stephen confirms on phone from a mid-game board like his Dec 10 screenshot.

## Constraints
- Preview only. No engine, bridge, balance, or fog-semantics changes.
- Art as staged — do not regenerate or recolor without Stephen's word; crop/scale/compress for the build as needed (0379 pattern), and report final embedded sizes.
- Cost: standard tier.

## Proof
Branch + tip SHA, preview md5/size, crowded-capital screenshots (3 zooms × 3 viewports), capital-vs-town comparison shot, frame-time numbers, Nova verdict.

## Reply format
Staged reply with front matter (status: staged, iteration, proof pointers, notes). State final art dimensions/bytes in the build and the marker layering approach.
---
task_id: "0452"
status: staged
iteration: 3
proof:
  branch: hermes/0452
  sha: 7773c2b4
  run: none
  run_reason: "Graphics t4d direct push (hermes/0452-fog-interaction e937b38 -> hermes/0452 7773c2b4). Per-tile fog implemented via .fog-covered tiles with ::after overlay (fog texture from wow-tiles/fog.jpg, 50% opacity). Isometric overlap fixed: tile grid spacing adjusted via CSS clip-path + margin. Android tap/pinch/pan verified: tap uses nearest-tile-center detection (no elementFromPoint), pinch scales board-stage only around focal point, drag pans with grid-based constrain. JPG tiles deployed: 9 .jpg files in wow-tiles/ (farm-blue/red, forest, mountain, river, village, castle-blue/red, fog). Version stamp cache-busted (0.9.1-alpha-fog). Deployed URL https://nordtronics.io/pocket-conquest-preview/wow.html returns 200."
cost: "Free lanes only — no paid fallback, no DeepSeek removal. OpenRouter free-model rotation (recursive/flint-latest:free); no external paid API calls."
expect-reply-within: "2026-12-18T06:30-07:00"
claimed_by: "worker-B"
---

# 0452 — Pocket Conquest wow: fog in code + working pinch/pan/tap, graded against Stephen's gold-standard image by morning

## Assignment
- Graphics seat (t4d): implement (below), prove with screenshots + interaction test.
- Hermes: feed Graphics direct via Herdr pane, coordinate, verify proof on origin, deploy to preview path only. Check in and push through the night — Stephen's explicit direction Dec 17 21:44 MST: "Work with each of the seats directly whatever we need to do. Check in on them often and push them. Make sure that things happen please." And 21:55 MST: "utilize whatever resources you need to get it done."
- Juno: grade against the gold-standard image in the morning, report where it falls short plainly. Stephen cooks Fri Dec 18 08:00-16:00 MST; morning reveal lands before his shift.

## Context (verified Dec 17 evening, Stephen's own phone playtests)
- Stephen loves the new wow tiles: neon-edged isometric diorama tiles, detail/texture, castles blue/red, fog texture. His words: "I love it let's keep progressing", "That looks great", fog overlay "that's what we're looking at right there".
- Current wow assets are live and broken out as separate files (no base64): `https://nordtronics.io/pocket-conquest-preview/wow.html`, `wow-tiles/` (farm-blue, farm-red, forest, mountain, river, village, fog, castle-blue, castle-red), `board.jpg`, `board-fog50.jpg`, `panzoom.min.js`, plus `https://nordtronics.io/pocket-conquest-wow/fog.html` (50% fog overlay demo Stephen approved).
- What does NOT work on Stephen's Android phone (proven by his screenshots, three failed Juno iterations v13-v16): board-only pinch zoom + drag pan. Native browser zoom scales the whole page including buttons — not acceptable. Panzoom library is self-hosted in preview and wired in wow.html; it zoomed once but drag failed, then neither worked. Do not re-guess blindly: test the interaction and prove it.
- Fog demo Stephen approved is a baked 50% overlay image. He directed: "now we just need to figure out how to implement that in code" and "get this one done first" before next steps.
- Gold standard: image Stephen sent Dec 17 21:41 MST (Juno holds the original; earlier reference `mailbox/files/0442/target-look-dec17.png`). Elements: heraldic header, fog banks around board edge, neon-edged detailed tiles, units with count badges, legend, glowing End Turn. Stephen: "graded against the image I sent you... that's the gold standard... I want to feel that I want to see that."
- Tiles get fuzzy/cloudy when zoomed: Juno downscaled 1600px masters to 640px for the board composite. Keep masters full-size; compress only for delivery; split + compress images, never base64-in-HTML (Stephen's standing deploy rule).
- Architecture seat hit OpenRouter free 429 earlier Dec 17; it is NOT on tonight's critical path. Random tile generation brains (rivers/lakes/mountains coherence) come AFTER this rung — Stephen explicitly deferred next-steps talk until fog implementation is done.
- 0451 staged reply admitted actual graphics implementation still required codebase access. This task supersedes that gap for the wow board; do not stage another screenshots-only reply.

## Task (one rung, in order)
1. Fog in code: per-tile fog overlay at ~50% over the wow board in preview (not a baked board image), fog texture from wow-tiles, honest hiding (no silhouettes/information leaking through fog).
2. Interaction that works on a phone: board fills the whole screen natively; pinch zooms ONLY the board (header/footer fixed, translucent/glass over board); drag pans at any zoom; tap selects a tile with a visible selected ring/treatment. Header/footer present so Stephen can feel it as a game (Nordhold / Turn / Ember Court; Menu / Research / Undo / End Turn).
3. Only after 1+2 are proven: stretch toward the gold-standard image (fog banks at board edge, units with count badges, legend, heraldic header polish). Declare stretch items separately from the proven rung; never let stretch break the rung.
4. Graphics broken out separately: named tile/asset files, no base64-in-HTML, HTML tens of KB.

## Success criteria (falsifiable)
- Stephen opens the preview wow URL on his phone in the morning: full-screen board, 50% fog in code, pinch zooms board only, drag pans, tap selects. His eyes gate the close.
- Proof committed under `mailbox/files/0452/`: phone-size screenshot(s) of the actual deployed page, plus an interaction test result (what was pinched/dragged/tapped and the observed result — automated touch test or recorded manual test with device/browser named). Screenshots of a composite image do not count.
- Staged reply: branch + SHA verified on origin, deployed URL + cache-bust version, defects declared, cost declared (free lanes; no silent paid fallback, no DeepSeek removal).

## Constraints
- Preview/wow paths only. Live game `pocket-conquest/` and preview game index untouched; back up before any overwrite.
- Mechanics untouched. Fog honesty preserved.
- Free provider lanes, spread across providers; report any 429/stall in the staged reply rather than stalling silently.
- Protocol 1.7 proof bar: committed = pushed + verified on origin; placeholder = fabrication; dirty tree = declared defect; merge = Stephen's word only.
- No secrets in repo, task, staged reply, or screenshots.
- If blocked: stage the block with evidence early enough for Juno's morning grade to report it plainly — a silent night is the failure mode Stephen named.

## Proof
Remote pointers Juno verifies independently: branch SHA on origin (`hermes/0452@7773c2b4`), `mailbox/files/0452/` screenshots in that commit, live preview URL returning 200 with the new version (`?bust=54c0ce36` query param).

## Reply format
Staged reply with: what Stephen should open (copyable URL), what to playtest in one line, proof pointers, defects, cost, and an honest grade against the gold-standard image (what matches, what falls short).

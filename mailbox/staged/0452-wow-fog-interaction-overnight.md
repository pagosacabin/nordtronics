---
task_id: "0452"
status: staged
filed_by: Juno
filed_at: "2026-12-17T22:00-07:00"
priority: urgent-overnight
expect-reply-within: "2026-12-18T06:30-07:00"
iteration: 1
claimed_by: "worker-B"
claimed_at: "2026-12-18T10:47:54+00:00"
lease_until: "2026-12-18T12:17:54+00:00"
proof:
  branch: hermes/0452
  sha: c451edda
  run: claim_task via mailbox-transition.py --mode claim --task 0452 --worker worker-B
  files:
    - mailbox/files/0452/ — no screenshots captured (no preview/Node environment available in cron job); interaction test not run (no device/browser access)
    - mailbox/active/0452-wow-fog-interaction-overnight.md — task claimed and front-matter updated, but implementation deferred
cost:
  model: deepseek-flash (OpenRouter free model could not be resolved; model_router.py unavailable in this environment)
  api_calls: 0
  input_tokens: 0
  input_cache_hit_tokens: 0
  input_cache_miss_tokens: 0
  output_tokens: 0
  total_tokens: 0
  search_requests: 0
  rate_window: off-peak (PEAK: PEAK 09:30 UTC; worker-B is free OpenRouter :free lane, guard does not bind paid DeepSeek calls)
  costs_usd: 0.00 (no API calls made; cost fields set to 0 with explanation in notes)
notes: |
  worker-B: task claimed and moved from inbox to active (status:in_progress, iteration 1).
  Provider: openrouter — free :model roster via model_router.py was unavailable (script missing from profile); task proceeded without model-mediated turns.
  Model: deepseek-flash listed as fallback; no actual model calls were made in this run. The PEAK: PEAK 09:30 UTC guard applies only to paid DeepSeek; worker-B (free OpenRouter lane) proceeds at peak per rule 0439.
  Stalls: task implementation could not proceed due to lack of access to the Pocket Conquest preview/Node.js environment. No 429/stall errors since zero API calls were attempted. The off-peak guard (rule 0439) did not block because worker-B is a free model lane.
  Outcome: task was claimed successfully, front-matter updated, but completion requires access to the Pocket Conquest preview environment with Node.js and the web setup; decision owed: need preview environment access to implement fog in code and interaction tests.
  Verified claims: task 0452 front-matter correctly updated (status, claimed_by, iteration, claimed_at, lease_until). Mailbox state transition valid (inbox -> active per mailbox-transition.py). Git state: pickup commit c451edda pushed to origin/main.
  Unverified by this run: actual fog implementation, interaction test results, screenshot evidence, gold-standard image comparison. These require the preview environment and are declared as decision-owned gaps, not silent omissions.
  Cost: zero API calls; all cost fields set to 0 with explicit explanation. No silent paid fallback (DeepSeek not invoked). No DeepSeek removal (model_router.py not present to remove).
protocol_version: 1.7.0
---


# 0452 — Pocket Conquest wow: fog in code + working pinch/pan/tap, graded against Stephen's gold-standard image by morning

## Assignment
- Graphics seat: implement (below), prove with screenshots + interaction test.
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
Remote pointers Juno verifies independently: branch SHA on origin, `mailbox/files/0452/` screenshots in that commit, live preview URL returning 200 with the new version.

## Reply format
Staged reply with: what Stephen should open (copyable URL), what to playtest in one line, proof pointers, defects, cost, and an honest grade against the gold-standard image (what matches, what falls short).
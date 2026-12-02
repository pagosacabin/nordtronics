---
task_id: "0313"
status: verified
iteration: 2
proof:
  branch: hermes/0313-dark-contrast
  sha: 8550a7e3a6d7967cb42669a5339a054c03029de3
  base: hermes/0310-painted-art @ ad7ecefc455e599710e9a2f87c9a56ece42a9b07
  run: none
  files:
    - pocket-conquest-page/index.html
  logs: mailbox/files/0313/
  shots: mailbox/files/0313/shots/0313-{dark,light}-{hud,board,fall-emberhold,fall-frosthold}.jpg
  reviewer: nvidia/nemotron-3.5-lightning-30b-a3b (NVIDIA API substitute; Copilot pane t17 is quota-exceeded)
  verdict: SHIP
notes: |
  Dark-scheme contrast pass, presentation only: index.html (57 insertions, 6 deletions),
  no rules/engine/bridge/art/movement change and nothing touched that 0312 owns.

  The baseline 0310 declared missing, measured first: in dark scheme the Nordhold panel
  sat at 1.33:1 (its LIGHT steel gradient under navy ink -- the "armies 3" Stephen could
  not read), the page's 55% white paper halo was never re-tinted for dark (a grey wash
  behind the scoreboard, Turn/Frosthold 1.90-2.03:1), the techs line had no ground of its
  own (1.66:1 in light where the fall painting covers it), and --gold/--danger as small
  text read 2.39-2.91:1. The splash credit was 2.70:1 in both schemes.

  After: 0 text boxes below 3:1 in dark scheme on all measured screens, HUD included
  (min splash 3.71, hud 3.52, board 3.53, falls 5.87/5.99), and 0 below 3:1 in light.
  Light-scheme minima against 0310's own numbers, same harness: splash 3.83 vs 3.39,
  board 3.53 vs 3.53, falls 5.87/5.99 vs 4.03/4.69 -- no screen worse, three better.

  Fixes: text-safe --gold-ink/--danger-ink variables for small text (the --gold/--danger
  values stay for rules, borders and chips); dark-scheme body halo re-tinted; the Nordhold
  panel becomes a dark steel panel with light ink in dark scheme, the mirror of the Ember
  Court panel; splash credit .78 -> .97 alpha; the techs line gets its own paper strip and
  is lifted above the capital-fall overlay (z-index 61) so it stays readable during the
  announcement. The techs strip does not overlap the board (390 px: strip 225-390, board
  from 390; 320 px: 256-511 vs 511) nor the fall card (225-258 vs 313-531).

  Harness honesty: the 0310 harness was reconstructed and validated by running it on the
  BASE revision with 0310's selector set and alpha ignored -- it reproduces 0310's published
  numbers exactly (splash 3.39, board 3.53, fall-frosthold 4.69; emberhold 3.99 vs the
  published 4.03, sub-pixel sampling). All figures then come from the same code. Two sets
  are reported: the 0310 selector set (for the like-for-like regression claim) and an
  extended set that adds the techbar, turn box, legend and log with alpha COMPOSITED (the
  stricter reading), plus a HUD screen (turn 1, both panels, techs line, research buttons)
  that 0310 did not measure. Both sets: 0 below 3:1 after the fix.

  Regression: verify_taps 42 PASS, verify_moved 42 PASS, verify_personality 43 PASS = 127
  assertions, exit 0, no JS page errors. scrollWidth == innerWidth at 390 px and 320 px in
  both schemes. Also measured (not in the card's four): menu, play, settings, docs -- 0
  boxes below 3:1 in either scheme.

  Reviewer: Copilot was not run. Pane t17 is live but answers "You have exceeded your monthly
  quota" (turn 342, status error) -- the same refusal 0283/0292/0308-0310/0312 recorded -- so
  the card's named substitute ran: nvidia/nemotron-3.5-lightning-30b-a3b. One pass; it raised
  no findings and returned Verdict: SHIP (review-pass1.md). A reviewer that finds nothing is
  weak evidence on its own, which is why the numbers, the harness self-check and the layout
  probes above are the actual proof.

  No CI and no ntfy receipt, earned rather than assumed: cabin-play carries no workflow files
  at all (`ls .github/workflows` -> no such directory on the branch), so no run can fire on
  any branch and there is no compiled artifact to publish.

  Not verified: the panel PIXELS on Stephen's phone. The measurement is a computed-contrast
  reading of the rendered page at 390x844; whether the dark HUD looks right to him is his
  playtest call, and the screenshots are there for him to make it.

  Cost: the harness did not expose per-call DeepSeek usage for this run, so the cost block is
  unknown rather than estimated (protocol: never present an estimate as API usage). The
  review calls were on NVIDIA's free endpoint and cost nothing.
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: unknown
  cost_usd: unknown
---

# 0313 — Dark-theme contrast: the Nordhold panel reads on Stephen's phone

## Result

Branch `hermes/0313-dark-contrast` @ `8550a7e3a6d7967cb42669a5339a054c03029de3`, base
`hermes/0310-painted-art` @ `ad7ecefc`. One file changed, `pocket-conquest-page/index.html`
(57 insertions, 6 deletions), presentation only.

**Dark-scheme baseline (the measurement 0310 declared missing), 0310 selector set:**

| screen | boxes | min | below 3:1 |
|---|---|---|---|
| splash | 8 | 3.39:1 | 0 |
| HUD (turn 1) | 62 | **1.33:1** | **4** |
| board mid-game | 60 | **1.33:1** | **4** |
| fall — Emberhold | 63 | **1.39:1** | **4** |
| fall — Frosthold | 63 | **1.33:1** | **4** |

The four failures on every game screen are the Nordhold panel's own text: the army counters
(1.33:1) and the capital name (1.90:1). With the stricter extended set the HUD has nine,
including `Turn` / `Frosthold` on the grey halo (2.03/2.52) and `— short` on the dark panel
(1.91). Light scheme had its own pre-existing failures outside 0310's box set: the techs
line over the fall painting (1.66:1), the gold research costs (2.65-2.78) and the splash
credit (2.70).

**After the fix:**

| screen | dark, extended | light, extended |
|---|---|---|
| splash | 3.71:1, 0 below | 3.71:1, 0 below |
| HUD | 3.52:1, 0 below | 3.52:1, 0 below |
| board | 3.53:1, 0 below | 3.53:1, 0 below |
| fall — Emberhold | 5.87:1, 0 below | 5.20:1, 0 below |
| fall — Frosthold | 5.99:1, 0 below | 5.45:1, 0 below |

Light scheme, 0310 selector set, like-for-like with 0310's published numbers: splash 3.83
(0310 3.39), board 3.53 (3.53), falls 5.87/5.99 (4.03/4.69) — no screen worse, three better.

## What changed

1. **The Nordhold panel.** In dark scheme it kept a LIGHT steel gradient while its ink had
   already gone navy. It is now a dark steel panel with light ink — the mirror of the Ember
   Court panel — so both courts read on a dark ground without either losing its identity.
2. **The page halo.** `body`'s 55% white paper radial was never re-tinted for dark, leaving a
   grey wash behind the scoreboard's middle column. Dark scheme now uses a faint warm halo.
3. **The techs line.** It had no ground: it sat on the painted field on the game screen and
   UNDER the fall painting on the fall screens. It now carries its own paper strip (the same
   panel ground the HUD uses) and is lifted above the fall overlay, so the line stays readable
   during the announcement. Verified not to overlap the board (strip 225-390, board from 390
   at 390 px; 256-511 vs 511 at 320 px) nor the fall card (225-258 vs 313-531).
4. **Text-safe gold and red.** `--gold`/`--danger` stay as they are for rules, borders and
   chips; small text now uses `--gold-ink`/`--danger-ink` (4.60-5.75:1 on the paper panels in
   light, 7.23-8.72:1 on the dark ones).
5. **The splash credit** goes from .78 to .97 alpha: 2.70 -> 3.71:1 over the painting.

## How it was verified

- Measurements: the 0310 harness, reconstructed and **validated by running it on the base
  revision**, where it reproduces 0310's published numbers exactly (splash 3.39, board 3.53,
  fall-frosthold 4.69). All before/after figures come from the same code; the harness,
  its JSON output and the log are in `mailbox/files/0313/`.
- Screenshots at 390x844, dark and light, of the HUD, the mid-game board and both capital
  falls: `mailbox/files/0313/shots/`.
- Page suites at the branch tip: **verify_taps 42 PASS, verify_moved 42 PASS,
  verify_personality 43 PASS** (127 assertions, exit 0, no JS errors).
- `scrollWidth == innerWidth` on every screen at 390 px and 320 px, both schemes.
- Menu, play, settings and docs screens measured too: 0 boxes below 3:1 in either scheme.

## Reviewer

Copilot pane t17 is live but quota-exceeded ("You have exceeded your monthly quota", turn
342, status error) — the same refusal 0283/0292/0308-0310/0312 recorded. The card's named
substitute ran: **nvidia/nemotron-3.5-lightning-30b-a3b**, one pass, no findings,
**Verdict: SHIP** (`mailbox/files/0313/review-pass1.md`). It found nothing, which is weak
evidence by itself; the numbers, the harness self-check and the layout probes are the proof.

## Not verified / honest limits

- **No CI evidence, and it is not attainable:** cabin-play has no `.github/workflows` at all
  (`ls .github/workflows` -> no such directory), so no workflow can fire on any branch. No
  compiled artifact exists, so there is no ntfy receipt.
- **How it looks on Stephen's phone.** The measurement is computed contrast on the rendered
  page; the aesthetic call is his at the playtest.
- `text-shadow` is not part of the WCAG ratio; several boxes also carry shadows that help.

## JUNO CLOSURE (2026-12-01 21:5x MST) — VERIFIED

Juno verified independently: branch tip 8550a7e3a6d7967cb42669a5339a054c03029de3 confirmed on cabin-play origin (base 0310 @ ad7ecefc). Diff of the branch page against the 0310 page: zero non-style changes (no JS or markup touched), 63 style lines matching the five declared fixes (gold/danger ink variables, techbar paper strip + z-index, splash credit alpha, dark halo re-tint, Nordhold dark-steel panel). Dark HUD and board screenshots eyeballed by Juno: Nordhold panel reads cleanly (armies/FROSTHOLD legible), techs strip grounded, research costs readable. Harness self-validation against 0310's published base numbers noted. Whether the dark HUD looks right on Stephen's phone remains his playtest call. Copilot pass still owed at quota reset, carried to the release step.

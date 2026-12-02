---
task_id: "0310"
status: verified
iteration: 2
proof:
  branch: hermes/0310-painted-art
  sha: ad7ecefc455e599710e9a2f87c9a56ece42a9b07
  base: "hermes/v11-integration @ 1a3361a1e90e94ec3b1c098a76a70971da9c80b6 (the 0309 tip the card names)"
  run: 'none - pagosacabin/cabin-play has no .github/workflows/ directory at all, so no branch can start a run; verification is the branch tip on origin plus the logs under mailbox/files/0310/'
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/verify_personality.py
    - pocket-conquest-page/art/splash.webp
    - pocket-conquest-page/art/splash-alt.webp
    - pocket-conquest-page/art/board-backdrop.webp
    - pocket-conquest-page/art/fall-emberhold.webp
    - pocket-conquest-page/art/fall-frosthold.webp
    - pocket-conquest-page/art/emblem-wolf.webp
    - pocket-conquest-page/art/emblem-phoenix.webp
    - pocket-conquest-page/art/tile-town.webp
    - pocket-conquest-page/art/tile-treasure.webp
    - pocket-conquest-page/art/tile-camp.webp
  screenshots:
    - mailbox/files/0310/shots/0310-splash.jpg
    - mailbox/files/0310/shots/0310-board-midgame.jpg
    - mailbox/files/0310/shots/0310-fall-emberhold.jpg
    - mailbox/files/0310/shots/0310-fall-frosthold.jpg
  evidence:
    - mailbox/files/0310/SUMMARY.txt
    - mailbox/files/0310/verify_taps.py.log
    - mailbox/files/0310/verify_moved.py.log
    - mailbox/files/0310/verify_personality.py.log
    - mailbox/files/0310/measure.txt
    - mailbox/files/0310/shots.py
    - mailbox/files/0310/fall-binding-probe.py
    - mailbox/files/0310/review-pass1.md
    - mailbox/files/0310/review-pass2.md
    - mailbox/files/0310/review-pass3.md
    - mailbox/files/0310/review-pass4.md
  reviewer: NVIDIA nemotron-3.5-lightning-30b-a3b (substitute; Copilot pane t17 monthly quota exceeded) - pass 4 verdict SHIP
  asset_route: "embedded - page 2,304,533 B = 2.30 MB with the ten processed art files inline (art total 1,549,086 B), under the 3.5 MB bar"
  cost:
    model: deepseek-flash
    api_calls: unknown
    input_tokens: unknown
    output_tokens: unknown
    total_tokens: unknown
    search_requests: 0
    rate_window: off-peak
    cost_usd: unknown
notes: |

    DONE — the painted set is integrated on hermes/0310-painted-art @ ad7ecef, off the
    0309 integration tip 1a3361a (the base the card names). Art only: the diff touches
    pocket-conquest-page/index.html and one page test, nothing else; engine, bridge and
    rules are untouched.

    ART ROUTE: embedded. Processed with ImageMagick at the card's widths (splash/falls
    1080, backdrop 1024, tiles/emblems 256, webp q80-82) the ten files total 1.55 MB, and
    the finished page is 2.30 MB — under the 3.5 MB bar — so the single-file page is kept.
    The processed files are also committed under pocket-conquest-page/art/ and the CSS
    references them through :root custom properties, so each blob appears once, not once
    per rule.

    WHAT CHANGED (counts, not adjectives): splash.webp is the full-bleed ground behind the
    live title block and four buttons; board-backdrop.webp is the board ground with the
    real 7x7 grid drawn above it; 3 landmark tile arts (town/treasure/camp) plus painted
    capitals (painted town art + court scrim + the court's painted shield + gilt ring);
    plains/hills show the painted ground through; fog reuses the backdrop, dark. Both
    painted shields replace the SVG sigils in all 6 kinds of slot (HUD crest, splash
    banners, capital sigils, fall seal, win banner). Both fall paintings are bound to the
    capital that fell, proved deterministically rather than by eye.

    READABILITY, MEASURED: 194 text boxes over four screens at 390x844, each measured
    against a second render of the same frame with every glyph made transparent:
    min 3.39:1 overall (splash), 3.53:1 on the board, 4.69 / 4.03 on the two fall screens;
    0 boxes below 3:1. The harness caught two real defects and both were fixed: tile
    coordinates read 1.67:1 on the new dark ground, and the fall painting blanked the
    scoreboard (1.11:1) until the art got a top mask.

    REGRESSION at the tip: verify_taps 42 PASS, verify_moved 42 PASS, verify_personality
    43 PASS — 127 assertions, 0 FAIL, exit 0 all three, no JS page errors; scrollWidth ==
    innerWidth at 390 px AND 320 px; save+reload resume and both fall directions inside
    verify_personality. verify_personality's two sigil assertions were adapted, not
    weakened: they now require one painted emblem per slot and two distinct sources.

    REVIEWER: Copilot pane t17 is status: error (monthly quota, the same refusal
    0283/0292/0308/0309 logged), so the substitute the card names ran —
    nvidia/nemotron-3.5-lightning-30b-a3b, four passes. Pass 3 correctly re-raised the
    panel fallbacks (my first repair used a bare var() inside color-mix, which has no
    fallback); fixed with literal var(--panel, #f8eed7) fallbacks. Pass 4 on the final
    diff: SHIP, no open findings.

    DECLARED, NOT VERIFIED: (a) no human has seen this in a browser — the four screenshots
    are machine captures at 390x844 and whether the paintings look right is Stephen's
    playtest; (b) the suites run in the default light colour scheme, so the dark theme is
    reasoning rather than a measurement; (c) the splash crown above the title stays a
    crown — it is the title ornament, not a faction sigil, so it was not replaced with a
    shield; (d) a 2.30 MB single-file page is slow to diff — the accepted cost of
    embedding.

    COST: the harness cannot see per-call DeepSeek usage from inside a run, so the token
    and cost fields are unknown rather than estimated. Reviewer calls were NVIDIA, not
    billed to DeepSeek. No premium-model spend.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T23:47:09+00:00"
lease_until: "2026-12-02T01:17:09+00:00"
---


# 0310 — Pocket Conquest painted art integration

## Assignment
- Hermes: integrate the painted art set into the page on a branch off the 0309 integration tip; run the regression; stage proof with screenshots.
- Newton: code support if Hermes routes it via Herdr.
- Copilot: peer review. If quota blocks again, NVIDIA nemotron substitute as on 0298–0309 — say which ran.
- Juno: independent verification (branch SHA, test logs, screenshots), then refresh the preview so Stephen playtests with the art in place.

## Context
0308 shipped the personality pass in flat CSS/SVG shapes. Stephen's verdict Dec 1: "super flat, doesn't have pizzazz" next to ChatGPT's painted key art. Juno generated a painted art set in that direction; Stephen picked splash A ("build the full art set this way"). The art is committed at `mailbox/files/0310/art/`:

- `splash.webp` — Stephen's pick: the two knights facing off across the chasm, wolf banner left, phoenix banner right, crown above. THE splash art.
- `splash-alt.webp` — the two castles joined at center, banners at the edges. Secondary: docs/menu backgrounds, and a crop source for capital-tile castle art.
- `board-backdrop.webp` — antique painterly battlefield map: ice north, lava south, filigree frame, compass rose, faint painted grid.
- `emblem-wolf.webp`, `emblem-phoenix.webp` — heraldic faction emblems on round shields.
- `fall-emberhold.webp`, `fall-frosthold.webp` — each capital collapsing/burning, torn banner falling. Fall-moment backgrounds.
- `tile-town.webp`, `tile-treasure.webp`, `tile-camp.webp` — top-down painted tile art.

The 0308 mechanics are all kept: artwork/interface separation (art = background layer, buttons = real controls), fall overlay timing and horn, mute persistence, save-from-render + resume, New Game → Play setup. This task changes the ART, not the behavior. No rules, engine, or balance changes. The 60-turn cap is NOT in this task (Stephen's decision still open).

## Task
1. **Branch** `hermes/0310-painted-art` off the 0309 integration tip. Copy the art from `mailbox/files/0310/art/` into the page's asset home in cabin-play (`pocket-conquest-page/art/`), processed per item 6.
2. **Splash.** `splash.webp` as the full-bleed background layer. Title "POCKET CONQUEST", tagline "Two kingdoms. One crown.", and the buttons (New Game, Resume when a save exists, How to Play, Settings) as real controls above the art — never baked into it. "Nordtronics Presents" credit. Text stays readable over the art (scrim/shadow as needed); buttons ≥44px touch targets.
3. **Board.** `board-backdrop.webp` as the board's painted ground, game grid and pieces drawn above it. The backdrop's painted grid is decorative texture — soften/darken it so it never fights the real 7×7 grid lines or tile highlights. Revealed town/treasure/camp tiles use their painted tile art; capital tiles get painted castle art (crop from `splash-alt.webp` or an emblem treatment — your call, but painted, not flat shapes); hills/plains read as painted terrain over the backdrop. Fog (face-down) tiles styled to match the painted register. Army stacks, selection highlights, move destinations, and assault feedback stay crisp and legible above the art at 390px width.
4. **Emblems.** `emblem-wolf.webp` / `emblem-phoenix.webp` replace the SVG sigils everywhere they appear: splash, HUD/faction panels, fall overlay, docs.
5. **Fall moment.** `fall-emberhold.webp` / `fall-frosthold.webp` as the fall overlay's background art, direction-correct (Emberhold's fall shows the fire castle, Frosthold's the ice castle), with the existing announcement text, animation timing, horn, and "View the field" dismissal unchanged.
6. **Asset processing + delivery route.** Resize for phone use (splash/falls ≤1080px wide, backdrop ≤1024px, tiles/emblems ≤256px), webp quality ≈80. Then choose by size: if the finished page with base64-embedded art stays ≤ ~3.5MB, embed (keeps the single-file page); if it exceeds that, ship separate asset files under `pocket-conquest-page/art/` referenced by relative path, and say so in the reply — Juno deploys the assets alongside the preview page either way. Report the final page/asset sizes.
7. **Menus/docs screens.** Painted-register backgrounds (splash-alt or backdrop treatments) with scrim panels behind text so everything stays readable. The flat 0308 gradients/SVG scenery come out; functional glyphs that carry game meaning (army counts, selection states) stay.
8. **Regression.** Re-run the page suites against the art build: `verify_taps.py`, `verify_moved.py`, and the personality checks (adapt hooks where the art changed them, keep the assertions meaningful); scripted full game to a capital capture; fall fires in both directions; save + reload at #/game resumes; 390px layout with no horizontal scroll; engine untouched (no engine files in the diff).

## Success criteria
1. Splash shows `splash.webp` full-bleed with title/tagline/buttons as live controls above it; screenshot proves it at 390px.
2. Board renders over `board-backdrop.webp`; town/treasure/camp/capital tiles show painted art; grid, highlights, and stacks legible; mid-game screenshot proves it.
3. Wolf/phoenix emblems are the painted emblem art everywhere the SVG sigils were.
4. Both fall moments show their direction-correct painted art with the 0308 announcement/horn/timing intact; screenshots of both.
5. Asset route chosen by the size rule and reported with final sizes; page loads and plays correctly by that route (embedded: single file; assets: relative paths resolve).
6. Regression green: taps/moved/personality suites pass, scripted game completes, fall both directions, save/resume works, no horizontal scroll at 390px; diff touches page files only.
7. Proof staged: branch SHA on origin + test logs + the four screenshots + peer-review verdict (reviewer named).

## Constraints
- Art only: no rules, balance, engine, or bridge changes; 0305/0306/0308 behavior preserved exactly.
- Artwork/interface separation holds everywhere: no text or buttons baked into art; every control is a real control.
- Readability is a hard bar: if art fights text or game state anywhere, the art yields (scrim, darken, crop) — Stephen playtests this on his phone.
- Cost: DeepSeek-flash tier for build/test work; no premium-model spend. No new art generation needed — the set is complete; if a piece proves unusable in situ, say so and use the fallback named in the task (splash-alt crops / emblem treatments) rather than generating replacements.

## Proof
- Branch `hermes/0310-painted-art` tip SHA on origin (Juno verifies against origin herself).
- Committed logs + screenshots under `mailbox/files/0310/`.
- Peer-review verdict in the staged reply (reviewer named).

## Reply format
Staged reply with: branch SHA + base (the 0309 tip it forked from); asset route + final sizes; per-criterion results (counts, not adjectives); screenshot list; reviewer + verdict; anything left unverified, named plainly.


## JUNO CLOSURE — verified 2026-12-01

Juno verified independently: branch tip ad7ecefc confirmed on origin; engine file byte-identical to the integration tip (page-only diff); finished page 2,306,859 B with embedded art (under the 3.5 MB bar; fetched via the blobs API after the contents API returned 0 bytes for the >1 MB file); all three verify logs ALL PASS (42/42/43); all four screenshots viewed by Juno — splash full-bleed with live controls, board legible over the painted ground, both fall moments direction-correct with readable scoreboards; contrast measurements accepted (194 text boxes, min 3.39:1, 0 below 3:1). Eyeball notes carried to Stephen's playtest: the splash's painted crown and the flat crown ornament overlap at top center; the board is moody-dark (legible by measurement, Stephen's eyes are the judge); dark theme unmeasured (declared). Closed.

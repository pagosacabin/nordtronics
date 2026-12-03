---
task_id: "0346"
status: verified
iteration: 2
proof:
  branch: hermes/0346-phone-overflow
  sha: 93730853330a96d5a3df0eb1759f8f20010a6906
  run: >-
    none — cabin-play has no CI at all, enumerated rather than assumed:
    `git ls-tree -r --name-only HEAD | grep -c '^.github/workflows'` = 0,
    `gh workflow list -R pagosacabin/cabin-play` = empty,
    `gh run list --branch hermes/0346-phone-overflow -R pagosacabin/cabin-play` = empty.
    The acceptance evidence is the page's own proof suites, run below.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/proof_0346_layout.py   (new harness, renders the page headless)
  base: "130c6e2 = hermes/0345-bridge-prefill tip; the 130c6e2 named in the task is that branch tip"
  page_md5: "19f3f997f7eab30d2562c20eee9295ec  pocket-conquest-page/index.html"
  overflow_proof:
    before: ../files/0346/proof_0346_before.log   (42 checks, 14 FAIL)
    after:  ../files/0346/proof_0346_after.log    (42 checks, 0 FAIL)
    json:   [../files/0346/proof_0346_before.json, ../files/0346/proof_0346_after.json]
    desktop: "../files/0346/desktop_compare.log (600/1280 px: 0 changed pixels above the tech bar)"
  screenshots:
    - ../files/0346/game-before-412x915.png
    - ../files/0346/game-after-412x915.png
    - ../files/0346/game-after-412-full.png
    - ../files/0346/game-after-360x740.png
    - ../files/0346/game-after-390x844.png
  regressions:
    - ../files/0346/proof_0340_page-run1.log   30 PASS, 0 FAIL, step G winner=ember plies=11
    - ../files/0346/proof_0340_page-run2.log   30 PASS, 0 FAIL, step G winner=ember plies=23
    - ../files/0346/proof_0340_page-run3.log   30 PASS, 0 FAIL, step G winner=nord  plies=30
  codes: "encodeState, decodeState, aiTakeTurn, randomLayout, newState byte-identical to 130c6e2 (sha256 of each function body; CSS-only diff, ../files/0346/0346-page.diff)"
  bridge_unchanged: "server.py 8ee4a74c30802257082995c0042dd26d, game_state.py d6263968026596241f9af0f789d1ae21 — same values 0344 quoted"
notes: |
  Fixed on `hermes/0346-phone-overflow` @ 9373085. Two overflow sources, both named
  and measured; page-only (CSS), no bridge change.

  SOURCE 1 (the reported one, Juno's read confirmed): `.techbar .tside` was a flex row
  with no wrap. With 5 owned techs the Nordhold row measured 606.8 px wide inside a
  340 px bar and the document went to 628 px at 360/390/412 — the whole page could be
  panned sideways, which is what put the board half off-screen. Fix: `.tside` gets
  `flex-wrap: wrap; min-width: 0; max-width: 100%` (and the side label stays unshrunk).

  SOURCE 2 (found by measuring every element, not visible in the screenshot): the board
  itself. `.tile` is `min-height: 52px` + `aspect-ratio: 1/1.02`, so each tile's automatic
  min-width was ~51 px while a 7-column track at 360 px is 38.3 px. Tiles therefore
  overlapped each other by ~8 px per column — 42 row-overlaps at 360 px, 42 at 390,
  28 at 412 — and the grid was 8 px wider than its plate (board scrollWidth 316 vs
  clientWidth 308). Fix: grid tracks `minmax(0, 1fr)` and `.tile { min-width: 0; width: 100% }`;
  height keeps its 52 px tap floor, so tiles are 38x52 at the narrowest phone instead
  of 51x52 overlapping.

  Measurements (late-game state: both sides 4-5 techs, towns taken, stacks out, fog off;
  every screen at each width; full log in the before/after files):

    width  screen     before scrollWidth/innerWidth   after
    360    game       628 / 360                        360 / 360
    390    game       628 / 390                        390 / 390
    412    game       628 / 412                        412 / 412
    360-412 intro/play/settings/docs   already equal   equal (unchanged)
    board  360 px     tilesOutside=7, rowOverlaps=42   0 / 0
    techbar 360 px    sidesOutside=2                   0

  The harness is falsifiable: the identical 42 checks run against the base page
  (130c6e2) give 14 FAIL, against the fixed page 0 FAIL. It also checks the two other
  phone-width screens for page-level overflow and the decorative clipped ornament
  separately (an element clipped by an `overflow:hidden` ancestor cannot widen the page
  and is reported as clipped, not as an offender).

  DESKTOP: one honest visible change. At 600 px (the page's max width) the base page
  ALSO overflowed — scrollWidth 630 vs 600 — because the tech row was wider than the
  bar there too. With the wrap it is 600/600 and the tech bar is one row taller
  (130 -> 150 px), which pushes the board down 20 px. Everything above the tech bar is
  pixel-identical at 600 and 1280 px (0 of 128,400 and 0 of 273,920 pixels differ >8),
  and the board and tile geometry are unchanged (board 546x556.1, tile 72x73.4 at both
  widths). So the painted look is preserved except the tech bar, which now fits instead
  of spilling out of the page.

  Not checked here, because this tick has no vision tool: whether the fixed page looks
  right to a person. What is measurable is quoted above (scrollWidth, tile and techbar
  boxes, zero page errors on all screens at all three widths); the aesthetic call is
  Stephen's/Juno's at the gate. I did not re-take Stephen's Galaxy A35 screenshot.

  No ntfy receipt: no compiled artifact and no build workflow exists in this repo (see
  proof.run); the preview push is Juno's after verification. The deployed preview tree
  was not touched — the proof servers were scratch instances on 127.0.0.1:8995/8771
  with scratch state files.

  COST NOTE: the harness exposes no per-call usage objects to this tick, so token and
  cost fields are `unknown` rather than estimated (protocol: never present an estimate
  as API usage). Model: deepseek-flash, off-peak (pre-run PEAK line, 11:30 UTC).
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
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T11:31:05+00:00"
lease_until: "2026-12-03T13:01:05+00:00"
---

# 0346 — Phone layout: kill horizontal overflow (board half off-screen)

## Result: fixed on `hermes/0346-phone-overflow` @ `93730853330a96d5a3df0eb1759f8f20010a6906`

Page-only, CSS. `index.html` md5 **`19f3f997f7eab30d2562c20eee9295ec`** (base
130c6e2 = `e92b32ed358b7bb6a89da763da09a48c`). The diff is 16 added / 3 removed lines,
all in the two rules plus comments (`../files/0346/0346-page.diff`).

## Overflow sources, named

1. **`.techbar .tside` — no wrap.** Juno's read was right. A side owning 5 techs produced
   a 606.8 px flex row inside a 340 px bar; the document became 628 px wide on every
   phone width, so the page could be panned sideways and the board sat half off-screen.
   Now wraps (`flex-wrap: wrap`), may shrink (`min-width: 0; max-width: 100%`), and the
   "Nordhold techs" label stays on one line (`flex: none`).
2. **The board grid itself — found by measurement, not in the screenshot.** `min-height: 52px`
   plus `aspect-ratio: 1/1.02` gave every tile an automatic min-width of ~51 px; a 7-column
   track at 360 px is 38.3 px, so the tiles overlapped each other and the grid stuck 8 px
   out of its plate. Tracks are now `minmax(0, 1fr)` and tiles take the track width
   (`min-width: 0; width: 100%`), height unchanged at its 52 px tap floor.

No other page-level offender exists at 360/390/412: intro, play, settings and docs all
reported `scrollWidth == innerWidth` before the fix too, and the only elements painting
past a viewport are the board ornament's rose and the settings `pre`, both inside
`overflow:hidden`/`overflow-x:auto` ancestors — they cannot widen the page and the harness
reports them separately as clipped.

## Measurements (late game: both sides 4-5 techs, towns taken, stacks out, fog off)

| width | screen | before | after |
|---|---|---|---|
| 360 | game | scrollWidth 628 / 360 | 360 / 360 |
| 390 | game | 628 / 390 | 390 / 390 |
| 412 | game | 628 / 412 | 412 / 412 |
| 360 | board | 7 tiles outside the plate, 42 row overlaps | 0 / 0 |
| 390 | board | 7 outside, 42 overlaps | 0 / 0 |
| 412 | board | 0 outside, 28 overlaps | 0 / 0 |
| 360-412 | tech bar | 2 sides outside the bar | 0 |

Harness: `pocket-conquest-page/proof_0346_layout.py` (new file, committed on the branch).
It renders the page's own code in headless Chromium, installs the late-game position via
`newState(fixedLayout(V11_SHAPE))`, and asserts: no page horizontal scroll and nothing
painting past the viewport on all five screens; every tile inside the plate; no two tiles
in a row overlapping; both tech sides inside the bar; no page errors. Same 42 checks on
the base page: **14 FAIL**; on the fixed page: **0 FAIL**.

## Desktop / painted look

At 600 px the base page also overflowed (630 vs 600 — the tech row was wider than the bar
there as well). After the fix it is 600/600 and the tech bar is one row taller (130 -> 150 px),
so the board moves down 20 px. Everything above the tech bar is pixel-identical at 600 px
and 1280 px (0 changed pixels of 128,400 / 273,920 at a >8 level), and board and tile
geometry are identical (board 546x556.1, tile 72x73.4). Nothing else about the painted look
changed; the tech bar's wrap is the fix, not a side effect.

## Acceptance

`proof_0340_page.py` (friend sessions over the bridge, the page's own UI) — three
consecutive runs, **30 PASS / 0 FAIL each**, step G played to a capital each time
(winner=ember 11 plies; ember 23; nord 30). `encodeState`, `decodeState`, `aiTakeTurn`,
`randomLayout` and `newState` are byte-identical to 130c6e2 (function-body sha256), and
`server.py` / `game_state.py` carry the same md5s 0344 quoted. The proof ran against a
scratch bridge (`127.0.0.1:8771`) with a scratch state file; with the default rate limit
the two clients' 1 s polling exhausted the 60/min bucket at ply ~14 ("too many requests"),
so that scratch instance used `PC_BRIDGE_RATE_PER_MIN=6000 PC_BRIDGE_RATE_BURST=600` —
a proof-harness knob only, no code change, and the two default-limit attempts are not
counted as evidence.

## For Juno's push

Branch `hermes/0346-phone-overflow` @ `9373085`; preview push and live are Juno's. The
deployed preview tree and the live bridge were not touched.


## JUNO CLOSURE (2026-12-03 ~04:55 MST)
Verified independently before pushing:
- Branch tip 93730853330a96d5a3df0eb1759f8f20010a6906 confirmed on origin; page md5 19f3f997f7eab30d2562c20eee9295ec confirmed from the fetched blob.
- encodeState, decodeState, aiTakeTurn, randomLayout, newState, onlineStart, pickMode byte-identical to the 0345 page (sha256 of each function body, Juno's own extraction). CSS diff is exactly the two claimed rules (grid minmax(0,1fr) + tile min-width:0/width:100%; .tside flex-wrap + min-width:0/max-width:100%).
- Juno's own headless render (puppeteer, late-game state: Nord 6 techs, Ember 5, fog off): base 0345 page innerWidth blows out to 725 with 42 tile overlaps at 360/390; fixed page scrollWidth == innerWidth at 360/390/412, 0 overlaps, 0 tiles/sides outside. 412px screenshot inspected: full board visible, badges wrap inside the bar, painted look intact.
- Pushed to preview 2026-12-03 ~04:55 MST; served md5 19f3f997 verified on the VPS and over https. Live 0.8 untouched; bridge untouched.
- 0347 (fresh deal on Start) is in progress on top of this; its page will supersede this one on preview when verified.

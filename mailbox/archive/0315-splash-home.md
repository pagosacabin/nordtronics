---
task_id: "0315"
status: verified
iteration: 3
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T05:01:54+00:00"
proof:
  branch: hermes/0315-splash-home
  sha: 2b1617d1e5d0314488ce28658002be2c5875c5c8
  base: hermes/0310-painted-art @ ad7ecefc, with hermes/0312-split-stack-moves, hermes/0313-dark-contrast and hermes/0314-fresh-start-after-finish merged in
  run: none
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/verify_splash.py
    - pocket-conquest-page/verify_personality.py
  logs: mailbox/files/0315/
  screenshots: mailbox/files/0315/shots/0315-{light,dark}-{splash-art-only,menu,play,settings,docs}.jpg
  reviewer: nvidia/nemotron-3.5-bolt-e4b (NVIDIA API substitute; Copilot pane t17 is quota-exceeded, and the 0298-0314 lightning substitute returned no content this time)
  verdict: "FIX — over three NIT findings only; two of them confirm the route/back-button changes as correct and the third read an explanatory comment as leftover markup. No actionable defect reported; see the declared reviewer substitution below."
notes: |
  Built on hermes/0310-painted-art @ ad7ecefc with 0312/0313/0314 merged in as the card asked
  (order 0312 -> 0313 -> 0314, all three clean auto-merges, no conflict resolution). The three
  parallel branches are now in this branch's history, so the merged behaviour is what was tested.

  TERMINOLOGY, as Stephen set it: the SPLASH is the momentary opening beat (picture only); the
  MENU is the title screen at #/intro with the buttons on it; the flat #/menu card screen is
  retired.

  WHAT THE SPLASH BEAT IS, as built: on the first arrival at the menu in a session, the painted
  picture fades 0 -> 1 over 900 ms; it holds; at 1600 ms the interface fades in over it (title,
  tagline, crest, banners, buttons, footer) at 850 ms each with a 70 ms stagger, so the last
  control lands about 2.9 s. A pointerdown/keydown/touchstart anywhere during the beat skips
  straight to the finished state (one listener set, removed the moment it finishes or skips);
  prefers-reduced-motion skips the fades entirely; returning to the menu from any screen shows
  the finished menu with no replay; a deep link that is not #/intro never starts it. While the
  beat runs the interface is inert (pointer-events: none), so a tap that skips can never also
  press an invisible button.

  NAVIGATION MAP AFTER THE CHANGE (verify_splash.py checks every row):
    #/intro  the menu (title screen) - home
    New Game            -> #/play
    Continue            -> #/game (only when a save exists; unchanged 0314 resume path)
    Settings            -> #/settings
    How to Play         -> #/docs
    Play back           -> #/intro   (was #/menu)
    Settings back       -> #/intro   (was #/menu)
    Docs back           -> #/intro   (was #/menu)
    in-game Menu        -> #/intro   (was #/menu)
    #/menu (old URL)    -> #/intro, and showScreen rewrites the hash to #/intro
    any unknown hash    -> #/intro
  The flat menu markup is gone (its five controls no longer exist in the DOM, checked); its CSS
  block is left in place because .menu-card is still restyled by the 0310 paper rule - no
  control uses it. "Back to menu"/"Back to title" labels kept as they were; both now mean the
  menu (title screen).

  PAINTED REGISTER: Play/Settings/Docs now sit on the board painting under a dark scrim
  (>= 0.80 alpha, deepening with the dark scheme), with the gilt keyline the menu carries and
  the paper cards (.panel, .opp-card, .docs) using the same paper stock + splash_alt texture as
  the menu. Shell-level text (screenhead, legend, statusline, the settings footer) takes the
  splash's ink; paper cards keep their dark ink. Content, controls and order are untouched.

  PER-CRITERION:
  1. First entry plays the splash - measured opacity of the art layer and of the play button
     through the beat: art 0 -> 1 by ~0.9 s while the buttons stay at 0; buttons reach 1 by
     ~3.0 s. Skip at 400 ms -> both at 1 within 150 ms and the menu is usable (New Game opens
     Play). Return from #/settings -> menu shows buttons at 1 within 120 ms, no replay.
     Reduced motion -> everything at 1 at 150 ms and no seq class. (verify_splash.log)
  2. Every back/home control lands on the menu; #/menu resolves and rewrites; no dead controls
     (the retired ids are absent from the DOM; every live home-flow control has a >= 44 px box).
  3. Menu actions intact: New Game -> Play, card -> board, Continue appears once a game is saved
     and resumes into the board, Settings and How to Play route to their screens.
  4. Play/Settings/Docs in the painted register - screenshots committed; no horizontal overflow
     at 390 px (scrollWidth == innerWidth on all four screens, both schemes).
  5. Contrast, measured with 0313's own measure_screens.py (computed colour over the measured
     backdrop median, per text box, both schemes). Minimum per screen:
       light: intro 3.71, play 4.87, settings 4.97, docs 5.48
       dark:  intro 3.71, play 6.83, settings 6.62, docs 6.58
     boxes under 3:1: 0 in all eight cells (measure-light.json / measure-dark.json).
     One real defect was caught and fixed by this measurement: the settings footer (--ink-soft,
     paper ink) sat straight on the new dark shell at 2.8:1; shell-level text now takes the
     splash ink (>= 4.97:1). A second reading (1.36:1) was a phantom: the settings "Turn plan
     format" <pre> is inside a closed <details>, keeps a layout box in Chromium, and the harness
     sampled the pixels under it -- the measurement now skips unrendered content
     (checkVisibility), and the pre itself is dark ink on paper stock when opened.
  6. Page suites green at the branch tip: verify_splash 0 failures (new), verify_taps ALL PASS,
     verify_moved ALL PASS, verify_personality ALL PASS. The negative control matters here:
     verify_splash against the unmodified base fails 8 checks (no beat, no skip state, in-game
     Menu lands nowhere), so the new checks discriminate.

  SCOPE EXTENSION, declared: verify_personality.py needed two edits for the new design - it now
  waits for the beat to settle before measuring the menu (3.2 s), and it no longer taps the
  retired #menuIntroBtn after a back button (the back buttons land on the menu themselves). No
  assertion was removed or weakened; it is green at the tip.
  One flake, declared: the first verify_moved.py run on this branch failed its legacy-share-code
  case because an AI turn landed between the fixture and the assertion (target tile arrived with
  3 freshly raised immobile armies); three later runs and the final run pass, the page's
  encode/decode is byte-identical to 0312's, and 0312 alone passes. Suite timing flake, not a
  page regression (verify_moved-first-run.log kept).

  REVIEWER SUBSTITUTION, declared and evidence attached: Copilot pane t17 is live but
  status: error - "You have exceeded your monthly quota" / "You've used all your Copilot Free
  chat requests for the month" (copilot-quota.txt). The card's usual substitute,
  nvidia/nemotron-3.5-lightning-30b-a3b, spent its entire completion budget on reasoning and
  returned empty content on this diff (review-lightning-a3b.md: 12,000 reasoning tokens, no
  answer); nemotron-3-ultra returned HTTP 503 and mistral-large-4-1t-a52b timed out at 9 minutes.
  nvidia/nemotron-3.5-bolt-e4b answered: three findings, all NIT - two confirm the route and
  back-button changes as correct, the third read the explanatory HTML comment as leftover markup,
  and that comment was reworded to say plainly that no flat menu markup remains. Its verdict
  stayed FIX across two passes with no actionable defect named, so the verdict is weak evidence;
  the scripted suites and the committed measurements are the proof. The aesthetic judgement stays
  with Stephen's playtest.

  No CI and no ntfy receipt, earned rather than assumed: cabin-play carries no workflow files at
  all (`ls .github` -> no such file or directory; `git ls-tree -r --name-only HEAD | grep -i
  '^\.github'` -> empty), so no run can fire on any branch, and there is no compiled artifact to
  publish.

  Not verified: nothing was exercised on a phone or a live deployment - the proofs run headless
  Chromium at 390x844 with device_scale_factor 2, which is the same harness 0308-0314 used. The
  splash's feel (fade curve, hold length) is a design judgement for Stephen's playtest; the beat
  timings are as written above.

  Cost: the harness did not expose per-call DeepSeek usage for this run, so the cost block is
  unknown rather than estimated (protocol: never present an estimate as API usage). The review
  calls were on NVIDIA endpoints and cost nothing.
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

# 0315 — A real splash, then the menu: title screen as home, home-flow screens in the painted register

## Assignment
- Hermes: build the splash→menu opening sequence, rewire home navigation so every back/home control lands on the menu (title) screen, retire the flat #/menu screen as a destination, and restyle Play/Settings/Docs in the painted register.
- Newton: code support if Hermes routes it via Herdr.
- Copilot: peer review. If quota blocks again, NVIDIA nemotron substitute as on 0298–0310 — say which ran.
- Juno: independent verification (branch SHA, navigation + sequence checks, screenshots), then refresh the preview.

## Terminology (Stephen's, use it everywhere in the reply)
- **Splash**: a momentary opening beat — the full painted picture fades in and holds briefly. No buttons.
- **Menu** (title screen, route #/intro): the painted picture with the title and the menu buttons (New Game, Continue, Settings, How to Play) over it. This is home.
- The current #/menu route's flat card screen is the old menu screen; it retires.

## Context
The page has six routes (#/intro, #/menu, #/play, #/settings, #/docs, #/game). Today the title screen shows art and buttons at once with no opening beat, and the in-game Menu button plus the Play/Settings/Docs back buttons route to #/menu — flat cards over a washed-out backdrop that Stephen calls "the old menu". His design: on entry, the splash picture fades in full-bleed, holds a moment, then the menu (title, tagline, buttons) fades into existence over it, slowly. Back-to-menu lands on the menu screen. The Play/Settings/Docs screens still wear the flat card style and need the painted register.

## Task
1. **Branch** `hermes/0315-splash-home` off `hermes/0310-painted-art` @ ad7ecefc.
2. **Splash sequence** on the title screen's first show in a session: the full splash art fades in (no buttons yet), holds briefly (~1.5–2 s total beat), then the title, tagline, and menu buttons fade in over it (a gentle stagger is welcome). Any tap/click/keypress during the sequence skips straight to the finished menu state. Returning to the menu from the game or other screens shows the menu state directly (a short fade is fine; the full sequence does not replay). `prefers-reduced-motion` skips the fades entirely (menu state immediately). The sequence must never block input longer than the skip allows, and the board must never flash behind it.
3. **Navigation**: the in-game Menu button and the Play/Settings/Docs back buttons land on the menu (title) screen. The #/menu route redirects to the title screen (old links keep working; the flat Menu screen is no longer a destination — remove or repurpose its markup cleanly, no dead controls). From the menu: New Game → Play, Continue → board (when a save exists), Settings, How to Play — all as today.
4. **Painted register for Play/Settings/Docs**: restyle to sit with the splash/menu and board — painted backdrop treatment (not washed out), cards/panels in the same material language as the menu buttons and board frame. Register pass only: same content, same controls, same order.
5. **Contrast**: every text box on the menu and restyled screens measures ≥3:1 in both colour schemes with the 0310/0313 harness method; report per-screen minima for both schemes.
6. **Proofs** (committed under `mailbox/files/0315/`): sequence checks (first load: art-only state precedes buttons; skip works; return-to-menu shows menu state without full replay; reduced-motion shows menu immediately); navigation checks (game → Menu button → menu screen; Play → back → menu; #/menu URL → menu screen; Continue resumes a save; New Game → Play → card → board); screenshots of menu (post-sequence), Play, Settings, Docs at 390×844 in both schemes; the three page suites green (verify_taps, verify_moved, verify_personality).

## Success criteria
1. First entry plays the splash: full picture fades in, menu fades in over it; skip and reduced-motion both land on the menu state immediately; returns to the menu do not replay the full sequence.
2. Every back/home control lands on the menu (title) screen; #/menu redirects there; no dead buttons in the home flow.
3. Menu actions intact: New Game, Continue (save-gated), Settings, How to Play; a saved game resumes from Continue.
4. Play/Settings/Docs read as part of the painted game in the screenshots, content and control order unchanged.
5. Contrast ≥3:1 for all measured text on menu + restyled screens, both schemes, minima reported.
6. Page suites green; proof staged with branch SHA + logs + screenshots + reviewer verdict (reviewer named).

## Constraints
- Navigation, sequence, and presentation only: no rules, engine, bridge, movement (0312), or fog changes. 0314 owns finished-game re-entry — keep Continue wired to the same resume path.
- Deep links (#/play, #/settings, #/docs, #/game, share-code URLs) keep working; a deep link straight to #/game must not be trapped behind the splash sequence.
- The splash art is the existing full splash picture (0310's embedded art); no new art generation.
- Cost: DeepSeek-flash tier; no premium-model spend.

## Proof
- Branch `hermes/0315-splash-home` tip SHA on origin (Juno verifies against origin herself).
- Committed logs + screenshots under `mailbox/files/0315/`.
- Peer-review verdict in the staged reply (reviewer named).

## Reply format
Staged reply with: branch SHA + base; the sequence timing as built (fade durations, hold, skip behaviour); the navigation map after the change (each control → destination); per-screen contrast minima both schemes; reviewer + verdict; anything left unverified, named plainly.

## Result (2026-12-02 05:00-06:00 UTC, cronrunner tick) — staged

Branch `hermes/0315-splash-home` @ `2b1617d`, base `hermes/0310-painted-art` @ `ad7ecefc` with
0312/0313/0314 merged in. Three files: `index.html`, a new `verify_splash.py`, two edits in
`verify_personality.py` (declared).

**Sequence as built.** Picture fades in over 900 ms, holds, then the interface fades in over it:
title/tagline/crest/banners/buttons/footer at 850 ms each, 70 ms stagger, last control in at
~2.9 s. A tap, click or key during the beat skips to the finished menu instantly; the interface
is inert while the beat runs so a skip tap cannot press an invisible button.
`prefers-reduced-motion` skips the fades; returning to the menu shows it directly, no replay; a
deep link anywhere but `#/intro` never starts it.

**Navigation.** The menu is the title screen. New Game -> Play, Continue -> board (save-gated,
0314's resume path), Settings, How to Play. Play/Settings/Docs back and the in-game Menu all land
on the menu (`#/intro`); an old `#/menu` URL resolves there and the hash is rewritten; the flat
menu screen's markup is gone.

**Contrast (both schemes, 0313's harness):** light — intro 3.71, play 4.87, settings 4.97,
docs 5.48; dark — intro 3.71, play 6.83, settings 6.62, docs 6.58. Zero boxes under 3:1. The
measurement caught one real defect (settings footer at 2.8:1 on the new shell) which is fixed,
and one phantom (text inside a closed `<details>`); the harness now skips unrendered content.

**Suites at the tip:** verify_splash 0 failures, verify_taps ALL PASS, verify_moved ALL PASS,
verify_personality ALL PASS. verify_splash fails 8 checks on the unmodified base, so it
discriminates. Screenshots (390x844, both schemes, art-only + menu + play + settings + docs) are
in `../files/0315/shots/`.

**Reviewer:** Copilot pane t17 is quota-exceeded, so a NVIDIA substitute ran —
`nvidia/nemotron-3.5-bolt-e4b` after the 0298-0314 lightning model returned no content on this
diff. Three findings, all NIT; two confirm the routing change, the third read an explanatory
comment as leftover markup and the comment was reworded. Its verdict stayed FIX with no
actionable defect, so the scripted suites and measurements carry the proof, not the verdict.

**Left to the human:** the splash's feel and pacing, and the look of the painted screens, are
Stephen's playtest call — the measurable parts (timing, skip, reduced motion, navigation,
overflow, contrast) are the ones checked here.

## JUNO CLOSURE (2026-12-01 22:5x MST) — VERIFIED

Juno verified independently: branch tip 2b1617d1e5d0314488ce28658002be2c5875c5c8 confirmed on cabin-play origin. Integration proven functionally on the merged page, not just by ancestry: Juno drove the 0315 page headlessly — 0312 split/merge cases PASS, 0314 fresh-start paths PASS (save refused, restart fog rings-only), 0315 splash latch PASS (sequence starts on first menu arrival, skip finishes it, return does not replay, #/menu and unknown hashes route to intro, #/game does not start the splash). Navigation map confirmed in code (LEGACY_ROUTE menu->intro, all back/home controls -> intro, Continue -> 0314 resume path, retired menu ids absent). 0313 dark CSS present in the merged page. Engine from the 0315 branch: proof_split_stacks ALL PASS, selftests 0. Screenshots eyeballed (dark menu + Play): painted register reads cleanly; the 0310 double-crown ornament overlap persists (pre-existing, Stephen's playtest call). Reviewer FIX = 3 NITs, none actionable (one comment reworded); Copilot pass still owed at quota reset, carried to release. Next: 0317 redeploys the preview bridge from this branch, then Juno swaps the preview page and verifies end-to-end; Stephen peer review + playtest, then his word on merge/deploy.

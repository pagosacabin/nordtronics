---
task_id: "0315"
status: in_progress
iteration: 3
proof: []
notes: "Filed 2026-12-01 from Stephen's playtest (Menu screenshot 18:56 MST); amended 19:00 MST with his terminology correction and splash design. Terminology (Stephen's): the screen with New Game/Continue/Settings/How to Play buttons is the MENU (title screen) — Juno had been calling it the splash. A splash is a momentary thing: the full painted picture fades in, holds briefly, then the menu fades into existence over it. His direction: (1) back-to-menu lands on the menu (title) screen, not the flat #/menu screen; (2) add a real splash sequence using the existing full splash art — picture fades in, menu fades in over it slowly; (3) the flat #/menu screen and the flat Play/Settings/Docs cards look like the old design next to the painted art. Base: hermes/0310-painted-art @ ad7ecefc. 0312/0313/0314 fork from the same tip; integrate by merge. 0313 owns dark-scheme contrast measurement — this task's restyle must keep text at or above 3:1 in both schemes, measured with the same harness."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T05:01:54+00:00"
lease_until: "2026-12-02T06:31:54+00:00"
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

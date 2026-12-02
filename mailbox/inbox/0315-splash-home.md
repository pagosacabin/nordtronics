---
task_id: "0315"
status: filed
iteration: 1
proof: []
notes: "Filed 2026-12-01 from Stephen's playtest (Menu screenshot 18:56 MST). Two findings: (1) going back to the menu lands on the flat Menu screen; Stephen wants back-to-menu to land on the painted splash/title screen ('when you say go back to menu I want to go back to that splash screen'); (2) the Menu screen still looks like the old design (flat cards over a washed-out backdrop) next to the painted splash and board. Base: hermes/0310-painted-art @ ad7ecefc. 0312/0313/0314 fork from the same tip; integrate by merge. 0313 owns dark-scheme contrast measurement — this task's restyle must keep text at or above 3:1 in both schemes, measured with the same harness."
expect-reply-within: 6h
---

# 0315 — Home is the splash: back lands on the title screen, home-flow screens in the painted register

## Assignment
- Hermes: rewire home navigation so every back/home control lands on the splash (title) screen, retire the flat Menu screen as a destination, and restyle the Play/Settings/Docs screens in the painted register.
- Newton: code support if Hermes routes it via Herdr.
- Copilot: peer review. If quota blocks again, NVIDIA nemotron substitute as on 0298–0310 — say which ran.
- Juno: independent verification (branch SHA, navigation checks, screenshots), then refresh the preview.

## Context
The page has six routes (#/intro splash, #/menu, #/play, #/settings, #/docs, #/game). The splash already carries the home actions (New Game, Continue when a save exists, Settings, How to Play). But the in-game Menu button and the Play/Settings/Docs back buttons all route to #/menu — a flat card screen Stephen calls "the old menu" — and only its "Back to title" button reaches the splash. Stephen's direction: back-to-menu should land on the splash screen. The Menu screen is then redundant as a destination, and the remaining home-flow screens (Play opponent choice, Settings, Docs) still wear the flat card style over a dimmed backdrop, out of register with the painted splash and board.

## Task
1. **Branch** `hermes/0315-splash-home` off `hermes/0310-painted-art` @ ad7ecefc.
2. **Navigation**: the in-game Menu button, and the back buttons on Play/Settings/Docs, land on the splash (#/intro). The #/menu route redirects to #/intro (old links/bookmarks keep working; the flat Menu screen is no longer a destination — remove or repurpose its markup cleanly, no dead controls). From the splash, New Game → Play, Continue → board (when a save exists), Settings, How to Play all work as today. The game's "Resume" affordance survives as the splash's Continue.
3. **Painted register for Play/Settings/Docs**: restyle these screens to sit with the splash and board — painted backdrop treatment (not washed out), cards/panels in the same material language as the splash buttons and board frame, faction accents where they already exist. This is a register pass, not a layout redesign: same content, same controls, same order.
4. **Contrast**: every text box on the restyled screens measures ≥3:1 in both colour schemes with the 0310/0313 harness method (glyph-transparent second render); report per-screen minima for both schemes.
5. **Proofs** (committed under `mailbox/files/0315/`): navigation checks (game → Menu button → splash visible; Play → back → splash; #/menu URL → splash; splash Continue resumes a saved game; New Game → Play → card → board); screenshots of splash, Play, Settings, Docs at 390×844 in both schemes; the three page suites green (verify_taps, verify_moved, verify_personality).

## Success criteria
1. Every back/home control in the game lands on the splash screen; #/menu redirects there; no dead buttons anywhere in the home flow.
2. Splash actions intact: New Game, Continue (save-gated), Settings, How to Play; a saved game resumes from Continue.
3. Play/Settings/Docs read as part of the painted game in the screenshots (backdrop present, cards in register) with identical content and control order.
4. Contrast ≥3:1 for all measured text on the restyled screens, both schemes, minima reported.
5. Page suites green; proof staged with branch SHA + logs + screenshots + reviewer verdict (reviewer named).

## Constraints
- Navigation and presentation only: no rules, engine, bridge, movement (0312), or fog changes. 0314 owns finished-game re-entry — do not change reset/resume semantics here beyond keeping Continue wired to the same resume path.
- Deep links (#/play, #/settings, #/docs, #/game, share-code URLs) keep working.
- Cost: DeepSeek-flash tier; no premium-model spend.

## Proof
- Branch `hermes/0315-splash-home` tip SHA on origin (Juno verifies against origin herself).
- Committed logs + screenshots under `mailbox/files/0315/`.
- Peer-review verdict in the staged reply (reviewer named).

## Reply format
Staged reply with: branch SHA + base; the navigation map after the change (each control → destination); per-screen contrast minima both schemes; reviewer + verdict; anything left unverified, named plainly.

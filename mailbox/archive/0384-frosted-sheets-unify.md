---
task_id: "0384"
status: superseded
iteration: 3
proof: []
superseded_by: "mailbox/staged/0384-frosted-sheets-unify.md @ 959be7a"
superseded_note: >-
  Duplicate filing. This copy was added at 14:46:49 while the worker already had
  0384 claimed (pickup 3accd60, 14:45:33); the claimed copy was staged at
  959be7a and its reply already answers every requirement here, iteration-3's
  "Build max (N)" included (commit 08659c4, 36 harness checks at 0/7/23 gold).
  Marked superseded 2026-12-09 so a later tick does not redo a staged task;
  nothing in this file was changed except this status block.
notes: "Stephen playtest Dec 9 2026 (14:43-14:44 MST, screenshot): 0383 selection sheet dark theme 'refined much better, much nicer' — but the Attack sheet still renders the old white panel (washed-out 'Assault E2 Millbrook?' heading, white card). Stephen: 'I don't know if we have any other places that lingers but we want to correct all the places.' Also Stephen asked for panel transparency with readable words; Juno recommended frosted glass (semi-transparent dark walnut + backdrop blur, contrast re-measured >=4.5:1 over brightest tiles). Iteration 2 (Stephen, 14:44 MST): refine sheet SIZE the same way as the city/selection menu — the attack sheet is 'a little bit blocky and chunky'; apply the 0383 compact treatment (content-sized, tighter padding, smaller footprint) to the attack sheet and every sheet in the audit."
expect-reply-within: 6h
---

# 0384 — Unify every sheet to the dark frosted-glass theme

## Assignment
- Hermes: audit + implement + stage proof.
- Nova: peer review (open lane, play project — generic review).
- Juno: independent verification of branch SHA, preview bytes, staged measurements/screenshots.

## Context
0383 reworked the selection/orders sheet (`sheetSel`) into a compact dark walnut panel and Stephen's phone playtest approved it (Dec 9, 2026, 14:43 MST). His next screenshot shows the **Attack sheet** still rendering the old light panel: white card, a washed-out heading ("Assault E2 Millbrook?" barely legible — a visible contrast failure), red "Begin assault" button. The served code carries sibling sheets `sheetAttack`, `sheetResearch`, `sheetMenu` plus a broadly used `.panel` style — any of them may still carry the old light treatment.

Stephen's direction: correct **all** the places, not just the attack sheet. He also wants the panels transparent with words still readable; the chosen treatment is frosted glass — semi-transparent dark walnut with backdrop blur, so board color glows through while text stays crisp against a blurred wash.

Current stack: 0383 tip `72d16d9` on `hermes/0383-compact-sheet` (cabin-play). Live 0.8 untouched. Preview: https://nordtronics.io/pocket-conquest-preview/

## Task
1. **Audit.** Enumerate every sheet/panel surface in the served page — at minimum `sheetAttack`, `sheetResearch`, `sheetMenu`, `sheetSel`, and every `.panel` / modepane / dialog surface (siege, game-over, help/rulebook, friend-session, settings, confirm dialogs — declare the full list found). For each, state its current panel styling (light/dark) in the staged reply.
2. **Unify.** Restyle every sheet/panel to the 0383 dark walnut/gold theme with the frosted-glass treatment: panel background semi-transparent dark walnut (declare opacity, target ~70%) + `backdrop-filter: blur(...)` (declare radius; plain translucency fallback where backdrop-filter is unsupported), thin gold border, cream text, faction-tinted headers where a faction context exists, gold primary actions, bronze/dark secondary actions. The attack sheet's red "Begin assault" becomes the gold primary (declare if a danger-red accent is kept for assault specifically, with its contrast ratio). The selection sheet (`sheetSel`) converts to the same frosted treatment so all sheets match.
3. **Readability bar.** Every text element on every sheet ≥4.5:1 computed contrast **measured over the brightest board backgrounds** (snow/sand/bright tiles behind the blurred panel, not just over the panel's nominal color) — state the worst-case ratio per sheet. The washed attack heading is the named failure this fixes.
4. **Compact sizing, city-menu treatment (iteration 2, Stephen Dec 9, 2026, 14:44 MST).** The attack sheet is "a little bit blocky and chunky" — apply the same compact treatment 0383 gave the selection sheet to the attack sheet and every sheet in the audit: content-sized body (no fixed tall card), tighter padding, text tightened to the essential lines (the assault explainer paragraph may shorten to its decision-relevant core — odds line, rounds rule, press-on/break-off — declare any wording change), buttons on one row where two actions exist. Height bars: attack sheet ≤35% of viewport height at 360×640 (state before/after px and %); every other sheet states before/after heights and must not grow. Zero scrollable overflow at 360×640 for every sheet; targets ≥44px.
5. **Build-count labeling (iteration 3, Stephen Dec 9, 2026, 14:46 MST).** Stephen likes the Build max button but wants the count visible: label it **"Build max (N)"** where N = armies buildable with current gold at the selected site (floor(gold ÷ army cost)), updating live as gold/site changes. Show the per-army gold cost on or beside Build 1 (e.g. "Build 1 · 5g") if it fits without growing the sheet. When N = 0, Build max disables and the count reads (0). No engine change — display only, computed from the same values the build action uses; proof: label matches an independent gold÷cost computation at three gold levels.
6. **Geometry preserved.** 0383 sheet heights and zero-scroll-overflow bars hold for `sheetSel`; 0382 full-viewport geometry and 0373 hit-testing intact. Backdrop blur must not tank frame time: state frame time at full zoom with a sheet open, before/after; if blur costs >20% frame time, reduce blur radius or panel area and declare it.

## Success criteria
Measured on the served preview at 360×640, 412×915 (or 384×832), desktop ≥1280×800:

1. Audit list complete: every sheet/panel named with before/after styling; no light panel remains anywhere (state the grep/DOM evidence).
2. Every sheet: panel computed background is the declared frosted walnut (state rgba + blur), worst-case text contrast ≥4.5:1 over brightest tiles (state per-sheet worst ratio), headings included.
3. Screenshots staged for **each** sheet at phone viewport (attack sheet over a bright board area mandatory), plus desktop spot shots.
4. 0383 bars intact: selection sheet ≤35% height at 360×640 in fullest state, zero scrollable overflow, auto-pan checks green; existing suites green (0383 compact, 0382 fullviewport, 0380 sheet checks updated for frosted sampling, engine); live 0.8 md5 unchanged.
5. Frame time with sheet open at 2.5× zoom stated before/after.

## Constraints
- Stack on 0383 tip `72d16d9`; preview deploy with back-out file kept.
- No engine/rules changes; no layout-height regressions; fog honesty untouched.
- Light theme (if a theme toggle exists) is out of scope unless it shares these panel styles — declare what the toggle does to these sheets, but do not restyle a separate light theme in this task.

## Proof
Stage with: branch name + tip SHA on origin; preview URL + md5 + byte count; the audit table (sheet, before, after); per-sheet worst-case contrast ratios; frame-time numbers; test counts (new + existing, 0 FAIL); Nova's verdict; screenshots under `mailbox/files/0384/`. Juno verifies branch SHA against origin, preview md5 by independent fetch, and staged screenshots/ratios against the criteria. Stephen's phone playtest gates close.

## Reply format
Standard staged reply: front matter with proof pointers, audit table, frosted-glass parameters declared (opacity, blur, fallback), per-sheet contrast worst cases, Nova verdict, deviations declared plainly.

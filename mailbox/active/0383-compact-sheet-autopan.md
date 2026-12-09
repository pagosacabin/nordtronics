---
task_id: "0383"
status: in_progress
iteration: 2
proof: []
notes: "Stephen playtest Dec 9 2026 (13:33 + 13:38 MST, screenshots): 0382 full-bleed PASS on his phone. Two sheet issues: (1) open selection sheet is a big white panel clashing with the dark wood/gold theme — Stephen: 'not sure I'm a fan of that white there'; (2) selecting a town/stack that can build AND move part of a stack opens a sheet covering ~half the screen, leaving a cramped board sliver to aim moves in. Stephen's pick (13:48 MST): compact sheet + auto-pan on select + dark colors, one rework."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T21:00:26+00:00"
lease_until: "2026-12-09T22:30:26+00:00"
---

# 0383 — Selection sheet rework: compact, dark, board auto-pans on select

## Assignment
- Hermes: implement + stage proof.
- Nova: peer review (open lane, play project — generic review).
- Juno: independent verification of branch SHA, preview bytes, staged measurements/screenshots.

## Context
0382 landed the board-first full-viewport layout and Stephen's phone playtest passed it (Dec 9, 2026, 13:32 MST). Two sheet problems remain, both from his screenshots:

1. **White panel.** The open selection sheet renders as a large white card ("C6 Frosthold" on white, blue Build button) over the dark walnut/gold board. It reads as a settings page pasted over the game.
2. **Sheet height.** In the fullest state (town selected: build controls + move stepper), the sheet covers roughly half the phone screen. The visible board sliver above it is mostly empty table because the view does not move with the selection — aiming a partial-stack move is cramped.

0380's wins must survive: every control visible with zero scrollable overflow, header label state-correct, targets ≥44px, contrast ≥4.5:1. 0382's geometry must survive: dock hidden when nothing selected, sheet floats as overlay above the transparent bar, board to every edge.

Current stack: 0382 tip `edf59a9` on `hermes/0382-fullviewport` (cabin-play). Live 0.8 untouched. Preview: https://nordtronics.io/pocket-conquest-preview/

## Task
Rework the selection sheet (`renderSel` / `.sheet.dock`) in three parts:

1. **Compact layout.** One info line (tile name · kind · armies ready · gold, e.g. "C6 Frosthold · Capital · 4 ready · 26 gold"). Stepper (− count +) and Build buttons (Build 1 · Build max) on a single row. The standing hint paragraph ("New armies can't move until next turn…") is dropped or reduced to a short inline note only where it prevents a real mistake — declare the choice. "Build at" row stays only when multiple build sites exist; single-site selections omit it. Tighter padding throughout. No Build/Move tabs.
2. **Auto-pan on select.** When a selection opens the sheet, pan the board so the selected tile sits centered in the board area visible above the sheet (respecting current zoom; clamp pan to existing bounds; declare instant vs animated and keep it fast — no long glides). Re-pan when the selection changes to a different tile while the sheet stays open. Closing the sheet leaves the board where it is (no snap-back). Manual pan/zoom afterward behaves as today.
3. **Dark color scheme.** Sheet panel in the game's walnut browns (frame/HUD palette), thin gold border, cream text. Build 1 is the gold primary action; Build max dark bronze. Header tinted by the selected tile's faction (Nordhold navy / Emberhold ember-brown, matching HUD cards). Stepper buttons dark with cream glyphs. All text ≥4.5:1 against its background, computed ratios stated.

## Success criteria
Measured in-page (`getBoundingClientRect()`, computed styles) at 360×640, 412×915 (or 384×832), and desktop ≥1280×800:

1. Sheet height in the fullest state (town, build + move) ≤ 35% of viewport height at 360×640 and ≤ 40% at the phone viewport; state before/after heights.
2. Zero scrollable overflow in every selection state (0380 bar preserved); all controls ≥44px targets; header label state-correct.
3. Auto-pan: after selecting a tile in each board corner region (6×5, 7×7, 8×8), the selected tile's rect lies fully inside the visible board area above the sheet (report tile rect vs sheet top); selection change re-pans; sheet close does not move the board (rect unchanged).
4. Colors: panel background is dark (state computed value), every text element ≥4.5:1 (state computed ratios); Build 1 visually primary.
5. 0382 geometry intact: frame bottom at viewport bottom (±2px), bar background alpha 0, dock hidden with nothing selected; 0373 hit-testing green; existing suites green (0380 sheet checks updated for new layout, 0382 layout checks, engine); live 0.8 md5 unchanged.
6. Screenshots staged at each viewport: town selected (sheet open, board auto-panned), stack selected, nothing selected.

## Constraints
- Stack on 0382 tip `edf59a9`; preview deploy with back-out file kept.
- No engine/rules changes. Fog honesty untouched. Merge-deselect (0378) behavior untouched — auto-pan triggers on selection, and a merge-deselect closes the sheet without a pan.
- Auto-pan must not fight the player: it fires on selection open/change only, never during a drag or zoom gesture.

## Proof
Stage with: branch name + tip SHA on origin; preview URL + md5 + byte count; before/after sheet heights; tile-vs-sheet rect measurements per viewport; computed contrast ratios; test counts (new + existing, 0 FAIL); Nova's verdict; screenshots under `mailbox/files/0383/`. Juno verifies branch SHA against origin, preview md5 by independent fetch, and staged measurements/screenshots against the criteria. Stephen's phone playtest gates close.

## Reply format
Standard staged reply: front matter with proof pointers, summary of the three changes with before/after numbers, hint-text and pan-animation choices declared, Nova verdict, deviations declared plainly.

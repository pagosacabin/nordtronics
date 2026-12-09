---
task_id: "0380"
title: "Pocket Conquest: selection sheet fits everything — no hidden build controls, full contrast"
status: in_progress
iteration: 2
filed_by: juno
filed_at: "2026-12-09T10:24:00-07:00"
expect_reply_within: 6h
proof: []
notes: "Stephen playtest Dec 9, 2026 (two screenshots): the selection sheet's pale panel scrolls with no visible cue, hiding the Build buttons below the fold — it looks like a town can only move troops. Fix: everything fits without scrolling, full-contrast text, header label matches state."
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T17:57:17+00:00"
lease_until: "2026-12-09T19:27:17+00:00"
---

# 0380 — Pocket Conquest: selection sheet fits everything

## Assignment

- **Hermes:** rework the selection dock layout + panel contrast in the Pocket Conquest page; prove no-scroll fit by measurement at real viewports; deploy to preview with back-out. Stack on the 0379 tip (0378 → 0379 → 0380 linear); if 0379 has not staged when this starts, stack on the current preview tip and name the base in the staged reply.
- **Nova:** peer review (GitHub-bound work) — SHIP required before staging closes.
- **Juno:** verify branch SHA, preview md5, measurements. Stephen's phone playtest gates close.

## Context

Stephen's 0375 playtest (Dec 9, 2026, screenshots 10:11 + 10:22 MST): the selection sheet reads as a pale, washed-out panel, and — worse — it scrolls with no visible cue. The "Armies to send" stepper is visible, but the **Build 1 army / Build max** buttons sit below the fold, so a town looks like it can only move troops. Stephen knew building was down there; a new player would not. 0375's whole point was no fumbling; the sheet must obey it too.

Current mechanism (Juno code read of the served 0375 page):

- Dock: `.sheet.dock` capped at `max-height: min(168px, 38vh)` (~line 2096); header ~42px; `.shbody` is `overflow-y: auto` (~line 2119) — content scrolls inside ~126px with no fade, chevron, or scrollbar cue on mobile.
- Content (`renderSel`, ~line 5976): selhead (tile + owner tag), info line (terrain · armies · ready · spent), optional treasure line, stepper row + "Now tap an adjacent tile…" hint, build row (Build 1 / Build max) + gold line, `strongholdChips`. In the town case (movable > 0 and buildable) the build row and chips fall below the fold.
- Washout: `.shbody .panel` paints `rgba(255,252,244,.55)` over the sheet's light gradient (~line 2125), with `--ink-soft` secondary text — pale-on-pale at phone brightness.
- Header state confusion: the dock header reads "Orders — C5 Southmere · tap to open" while the body is visibly open and scrolling (Stephen's screenshot).

## Task

1. **Everything fits, no scrolling.** In every selection state, the dock shows all of its controls without any scroll: header, tile info, stepper (when the stack can move), build buttons (when the stronghold can build), just-captured note (when applicable), treasure line (when present), and the stronghold chips. Compact the layout to make it fit — tighter rows, stepper and build controls on shared compact rows, chips inline — and let the dock height grow to fit content within the 0375 flex shell (the board frame takes the remaining space; the page still never scrolls). The idle "Field orders" state (hint + chips) fits too.
2. **Measured bar:** at 360×640 and at Stephen's phone viewport (~412×915 CSS px), in the worst case (own town selected, movable > 0, buildable, treasure line present, chips present), `.shbody` scrollHeight ≤ clientHeight — no scrollable overflow. If a state genuinely cannot fit, name it in the staged reply as a deviation with a visible scroll affordance (bottom fade + chevron) — affordance-only does not pass this task without Stephen's nod.
3. **Full contrast.** Panel body text ≥ 4.5:1 against its actual rendered background; the numbers a player acts on (armies here, ready count, gold, army cost) in full-strength ink, bold. Fix the palette at the source (solid panel background and/or darker ink), not by dimming anything else. Report computed contrast ratios per text class in the staged reply (0374 pattern). If the fix lives in shared `.panel` styling, Menu/Research sheets inherit it and get re-proven legible too.
4. **Header tells the truth.** The dock header label matches its state: when the body is open it does not say "tap to open" (use "tap to close" or chevron-only affordance); collapsed shows header only, no ghost content (keep the current `display:none` body behavior). Selecting a stack opens the dock with full controls visible — verify and keep that behavior.
5. **Touch targets stay ≥ 44px** (stepper −/+, build buttons, chips, header, close ×).
6. **Nothing else moves:** selection behavior (0378), icons (0379), shell structure, board clip/zoom, fog, and game logic untouched. No control or information from the 0375 mapping table is lost — the same controls, all visible.

## Success criteria

- DOM measurements at both viewports × states (no selection; plains stack; own town movable + buildable; capital; treasure tile; enemy tile; just-captured stronghold): shbody has no scrollable overflow in any state; every control from the 0375 mapping present and reachable without scrolling.
- Contrast ratios computed and reported: body text ≥ 4.5:1; key numbers full-ink bold.
- Header label state-correct in open and collapsed states (screenshot or DOM proof).
- Existing suites stay green (0373 hit-testing, 0374 pieces/badges, 0375 shell incl. no-page-scroll measurement, 0378 selection, 0379 icons when stacked).
- Nova SHIP on the final tip.
- Preview deployed with back-out saved; live 0.8 untouched (md5 `f39b193b423408d7c1c7218d82d5f3cc`).

## Constraints

- One deliverable: selection-dock fit + contrast + header state. No balance, art, or selection-logic changes.
- The board must not lose playability to the taller dock: board frame keeps its clip and zoom; if dock growth at 360×640 squeezes the board below usable size, name the trade-off in the staged reply with measurements rather than silently shrinking targets.
- Secrets never in task files or staged replies.

## Proof

- Branch + tip SHA on origin (`pagosacabin/cabin-play`); base tip named.
- Preview URL + served md5, back-out filename.
- Measurement table (viewport × state → scrollHeight/clientHeight), contrast ratios, test counts, Nova verdict.
- Staged reply mapping each success criterion to its evidence.

## Reply format

Staged reply with front matter (`status: staged`, proof pointers), what changed, per-criterion evidence, deviations named plainly.

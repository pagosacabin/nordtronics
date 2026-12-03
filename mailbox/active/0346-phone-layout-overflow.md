---
task_id: "0346"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-03 ~04:25 MST by Juno from Stephen's screenshot (04:17): on his phone the board sits half off-screen to the left and the tech-badge rows run off the right edge — the page scrolls horizontally. Juno's CSS read: .techbar wraps, but .techbar .tside is display:flex WITHOUT flex-wrap, so a side owning 4-5 techs (late game, exactly Stephen's screenshot: Siege/Logistics/Cartography/Fortification/Banking) overflows the bar and widens the page. Other no-wrap flex rows may contribute; find every horizontal-overflow source at phone widths."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T11:31:05+00:00"
lease_until: "2026-12-03T13:01:05+00:00"
---

# 0346 — Phone layout: kill horizontal overflow (board half off-screen)

## Assignment
- Hermes: find and fix every horizontal-overflow source at phone widths; page-only; stage with before/after screenshots.
- Copilot: open-lane review.
- Juno: verify (own headless render at phone widths with a late-game state: scrollWidth <= innerWidth; screenshot check), push to preview, report.

## Context
Stephen's screenshot (2026-12-03 04:17, Galaxy A35 portrait): board columns A–F off-screen left, G column at the left edge, tech badges (SIEGE / LOGISTICS / CARTOGRAPHY / FORTIFICATION) running off the right edge, most of the screen empty background. The page has become wider than the viewport and he is panned/scrolled sideways. CSS read by Juno: .wrap max-width 600px; .board is a 1fr grid (fits); .techbar has flex-wrap:wrap but .techbar .tside does not — a side with many owned techs overflows. Media queries exist at 560/430/360px. The overflow appears in late game (more tech badges), which matches the screenshot. Bethany plays on an iPhone — check a narrow iPhone width too (~390px).

## Task
1. Reproduce: render the page headless at 360x740, 390x844, 412x915 with a late-game state (both sides own 4+ techs, towns/armies on the board, online section visible). Measure document.documentElement.scrollWidth vs window.innerWidth and name every element whose right edge exceeds the viewport.
2. Fix at the sources (expected: flex-wrap on .tside and any sibling no-wrap rows; min-width:0 / max-width:100% where a flex child forces width; long unbroken strings get overflow-wrap). A blanket overflow-x:hidden on body is acceptable ONLY as a final guard after the sources are fixed, and only if it breaks nothing (check position:sticky / fixed elements still behave).
3. Keep the painted look and desktop layout unchanged; the board must stay fully visible and tappable at phone widths without pinch-zoom.

## Success criteria
- At 360/390/412px widths with the late-game state: scrollWidth <= innerWidth (no horizontal scroll), full board visible, tech badges wrap inside the bar.
- Before/after screenshots at 412px in the evidence dir.
- proof_0340_page ALL PASS; encodeState/decodeState byte-identical or declared; no bridge change.

## Constraints
- Branch from hermes/0345-bridge-prefill (130c6e2). Preview push is Juno's; live at the 0.9 merge on Stephen's word.
- Cost: DeepSeek flash tier.

## Proof
Branch + tip SHA; overflow measurements before/after per width; screenshots; proof log; page md5.

## Reply format
Staged reply: branch + tip; overflow sources named; measurements; page md5.

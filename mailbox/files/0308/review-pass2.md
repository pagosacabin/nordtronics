# 0308 review pass 2 — substitute reviewer

Reviewer: NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` (Copilot pane t17 is in `status: error`, monthly
quota exceeded — the same refusal 0283 and 0292 recorded). Not a Copilot review.

Input: the `713a783..2e86572` diff (index.html + the three test files) and the
task's success criteria and constraints.

Usage: 28014 in / 17790 out.

---

**Findings**

1. **MAJOR** – The `.tile .sigil { position: absolute; right: 3px; bottom: 2px; line-height: 0; opacity: .55; color: var(--nord-deep); pointer-events: none; }` rule (and `.tile.cap-ember .sigil { color: #3a1109; opacity: .6; }`) is added without a corresponding `position: relative` on `.tile`. This causes the sigil to position relative to the nearest positioned ancestor (`#board-frame`) instead of the tile itself, which can misplace ownership icons on capital tiles and break legibility of stack counts and ownership at phone width.  

2. **BLOCKER** – The `.board-ornament .rose { left: 50%; top: 50%; width: 132%; height: 132%; transform: translate(-50%, -50%); opacity: .16; }` rule makes the decorative rose extend 16 % beyond the board frame on each side. At a phone viewport of 390 px this generates horizontal scroll, violating the “no horizontal overflow at 390 px” success criterion (criterion 2) and potentially obscuring game elements.  

3. **MINOR** – The Google Fonts preconnect and stylesheet links (`<link rel="preconnect" href="https://fonts.googleapis.com" />`, `<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />`, and `<link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet" />`) are removed from the document. While this satisfies the “no external fonts” (0299) constraint, the `font-family: "Marcellus", Georgia, serif;` declarations now fall back to the system serif, rendering titles and labels in a different typeface than intended—a minor cosmetic regression.  

**Verdict: FIX**

<!-- reasoning_content present, not part of the review text -->

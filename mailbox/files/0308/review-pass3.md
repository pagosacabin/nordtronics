# 0308 review pass 3 — substitute reviewer

Reviewer: NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` (Copilot pane t17 is in `status: error`, monthly
quota exceeded — the same refusal 0283 and 0292 recorded). Not a Copilot review.

Input: the `713a783..2e86572` diff (index.html + the three test files) and the
task's success criteria and constraints.

Usage: 28468 in / 14840 out.

---

**Findings**  
1. **BLOCKER** – The `.board-ornament .rose` rule sets `width: 132%; height: 132%;` which can push the compass rose beyond the board frame and produce horizontal scroll at phone width (390 px). The diff itself notes this produced a 437 px `scrollWidth` at 390 px (review pass 2, finding 2). This violates criterion 2 (legibility at phone width) and the constraint that the page must not break on a phone.  
   *Quoted rule*: `.board-ornament .rose { left: 50%; top: 50%; width: 132%; height: 132%; transform: translate(-50%, -50%); opacity: .16; }`  

2. **MAJOR** – The title‑screen navigation flow is altered: `introPlayBtn` now routes directly to `#/play` instead of going through the Menu screen (`#/menu` → `#/play`). The diff changes the `pickMode` pairs from `["introPlayBtn", "menu"]` to `["introPlayBtn", "play"]` and updates `syncChrome` to `var started = !!ui.started || hasSavedGame();`. This violates the constraint that “Existing mechanics and navigation are preserved exactly — this is a facelift, not a rebuild.”  
   *Quoted changes*: `["introPlayBtn", "play"]` in the pairs list and the `syncChrome` function’s `started` variable.  

**Verdict: FIX**

<!-- reasoning_content present, not part of the review text -->

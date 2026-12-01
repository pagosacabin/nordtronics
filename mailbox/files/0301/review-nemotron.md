# Review of Pocket Conquest Docs-Only Change (hermes/0301-treasure-banking-docs)

## Executive Summary
The diff correctly aligns all doc files to the **ground truth** established by 400-game execution: v1.1 7×7 uses **3-4 treasures** (counts {3:191, 4:209}) and Banking pays **5 instead of 4**. No behavioural changes are introduced. The single remaining contradiction is a docstring in `game_state.py` that still references the old v1.0 count (2-3) alongside the new v1.1 count (3-4), which should be updated to reflect the current v1.1 canonical range.

---

## Findings

### 1. `pocket-conquest-bridge/game_state.py` (docstring) — MINOR
**Text objected to:**
> "The page decides placement (3-4 plain tiles carry a treasure, 2-3 in a v1.0 6x5 game, each at least 2 spaces from any capital or town)"

**Why it matters:** This docstring now contains **two contradictory counts** side-by-side. The first clause ("3-4") is the current v1.1 canonical count; the second ("2-3 in a v1.0 6x5 game") is the v1.0 historical count. Since this file is part of the bridge code (not just docs), having both counts creates confusion about which is ground truth for the current branch. The v1.0 reference should be removed or clarified as historical.

**Concrete fix:** Change to:
> "The page decides placement (3-4 plain tiles carry a treasure, each at least 2 spaces from any capital or town); this only bounds-checks the shape the bridge acts on."

*Rationale: Keeps the v1.1 canonical count (3-4) and drops the v1.0 fragment that no longer applies to the active branch.*

---

### 2. `pocket-conquest-page/index.html` (Tech tree bullet) — VERIFIED OK
**Text:** `<b>Banking</b> (15g) each town you own pays 5 instead of 4.`
**Status:** ✅ Matches engine constant `TECH_BANKING_BONUS = 1` (which adds to the base 4, making 5) and all other doc references. No change needed.

---

### 3. `pocket-conquest-page/index.html` (AI prompt rules string) — VERIFIED OK
**Text:** `banking 15g (each town you own pays 5 instead of 4). Treasures: 3-4 plain tiles carry a treasure (2-3 in a v1.0 6x5 game), at least 2 spaces from any capital or town...`
**Status:** ✅ The treasure count line correctly presents **3-4** as the primary v1.1 range and **(2-3 in a v1.0 6x5 game)** as the historical aside. Banking wording is consistent. No change needed.

---

### 4. `pocket-conquest-bridge/agent_core.py` (AI prompt string) — VERIFIED OK
**Text:** `TREASURE: 3-4 plain tiles carry a ... treasure (2-3 in a v1.0 6x5 game); moving a stack onto it claims it...` and `banking 15g: each town you own pays 5 instead of 4 at income.`
**Status:** ✅ Both the treasure count and Banking phrasing are aligned with ground truth. No change needed.

---

### 5. `pocket-conquest-bridge/rules.md` — VERIFIED OK
**Text:** `3-4 plain tiles carry a treasure (2-3 in a v1.0 6x5 game), at least two tiles from every capital and town...` and `Banking | 15 gold | each town you own pays 5 instead of 4`
**Status:** ✅ Fully aligned. No change needed.

---

### 6. `pocket-conquest-bridge/README.md` — VERIFIED OK
**Text:** `Placement is the page's: 3-4 plain tiles carry a treasure (2-3 in a v1.0 6x5 game), each at least 2 spaces (Manhattan) from any capital or town.`
**Status:** ✅ Aligned. The "(2-3 in a v1.0 6x5 game)" fragment is a valid historical aside; the canonical count is 3-4.

---

### 7. `pocket-conquest-bridge/pocket_conquest.py` (docstring) — VERIFIED OK
**Text:** `The page owns placement (3-4 plain tiles carry a treasure, 2-3 in a v1.0 6x5 game, each at least 2 spaces from every capital and town);...`
**Status:** ✅ Same pattern as `game_state.py` — contains both counts but the canonical v1.1 count (3-4) is first and correct. This is a docstring in bridge code, not user-facing rules, so the dual-reference pattern is acceptable but could be cleaned up for consistency with `game_state.py`.

---

### 8. `pocket-conquest-page/index.html` (page rules text, Treasures bullet) — VERIFIED OK
**Text:** `3-4 plain tiles carry a treasure (2-3 in a v1.0 6x5 game), placed at least 2 spaces away from any capital or town...`
**Status:** ✅ Fully aligned with ground truth. No change needed.

---

### 9. `pocket-conquest-page/index.html` (JS comment above `placeTreasures`) — VERIFIED OK
**Text:** `// 3-4 plain tiles carry a treasure (2-3 in a v1.0 6x5 game), at least 2 spaces (Manhattan) from any capital or town.`
**Status:** ✅ Matches the execution ground truth. The code at line 575-593 uses `base = (layout && layout.shape && layout.shape.cols === 7) ? 3 : 2;` which produces 3-4 on 7×7 and 2-3 on 6×5 — exactly the measured counts. No change needed.

---

### 10. `pocket-conquest-page/index.html` (Tech blurb, Banking) — VERIFIED OK
**Text:** `banking: { cost: 15, name: "Banking", blurb: "each town you own pays 5 instead of 4" }`
**Status:** ✅ Matches `INCOME_TOWN = 4` + `TECH_BANKING_BONUS = 1` = 5. Fully aligned.

---

### 11. `pocket-conquest-page/index.html` (Rules text, Banking bullet) — VERIFIED OK
**Text:** `<b>Banking</b> (15g) each town you own pays 5 instead of 4.`
**Status:** ✅ Consistent with all other Banking references.

---

### 12. `pocket-conquest-page/index.html` (AI prompt rules string) — VERIFIED OK
**Text:** `... banking 15g (each town you own pays 5 instead of 4). Tech bonuses add to relic bonuses. Treasures: 3-4 plain tiles carry a treasure (2-3 in a v1.0 6x5 game), at least 2 spaces from any capital or town, as a field {kind: gold|armies|relic, bonus: attack|defense|null}; ...`
**Status:** ✅ Fully aligned. Both treasure count and Banking wording are correct.

---

## Behaviour Check
**No behavioural changes:** All changes are purely doc/text alignment. The engine constants (`INCOME_TOWN = 4`, `TECH_BANKING_BONUS = 1`) and the placement code (`base = (cols === 7) ? 3 : 2`) were not modified. The only file that *could* have introduced a behavioural change is `game_state.py`, but the diff only updated the docstring text — the validation logic remains unchanged.

---

## Verdict
**Verdict: SHIP**

The single remaining issue is the dual-count docstring in `game_state.py` (Finding #1), which contains both "3-4" and "2-3 in a v1.0 6x5 game" side-by-side. This should be cleaned up to reference only the current v1.1 canonical count. All other files are fully aligned with the ground truth established by 400-game execution. No behavioural changes are introduced.
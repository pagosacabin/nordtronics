1. **BLOCKER — can_research engine function still blocks research after any action, contradicting the integration intent**
   - **Evidence:** `engine can_research` line 25: `if position.get("researched_this_turn"): return False, "one tech per turn"`. The function name and docstring say research is allowed "at any point in side's own turn", but the code checks `researched_this_turn` which was designed for the "first action only" rule. The integration branch (0297) explicitly removed the `actedThisTurn` check, but the `researched_this_turn` guard remains and would still prevent a second research or research after a move/build if the frontend sets this flag. This is a direct contradiction of the stated intent that research is "legal any time in your turn".
   - **Severity:** BLOCKER — the engine will incorrectly reject valid research actions after a player moves or builds, breaking the core v1.1 rule change.

2. **MAJOR — rules.md tech tree section still describes the old "first action only" ordering**
   - **Evidence:** `rules.md` section "Tech tree": "at most one research per turn and only as your first action before moving or building, cost paid at once". This text was not updated to reflect the 0297 change allowing research at any point before ending the turn. The integration branch's purpose is to serve the integrated page + 0296/0297 changes, but the rules documentation remains stale.
   - **Severity:** MAJOR — players and the AI rely on rules.md for correct play; outdated text causes confusion and incorrect strategy.

3. **MINOR — AI `aiTakeTurn` function comment still says "Research first (it must be the first action)"**
   - **Evidence:** `engine aiTakeTurn` line: `// Research first (it must be the first action): prefer the tech that pays.` The comment was not updated to reflect that research can now occur at any point in the turn. The code logic (`canResearch` then `doResearch`) is correct, but the comment is misleading.
   - **Severity:** MINOR — cosmetic/clarity issue; does not block functionality.

4. **NIT — `researchBlockedReason` engine function contains stale reference to actedThisTurn**
   - **Evidence:** `engine researchBlockedReason` line: `if (actedThisTurn(side)) return "research comes first, before moving or building";`. This function is now dead code since `actedThisTurn` was removed from the integration, but it remains in the source. It should be removed or simplified.
   - **Severity:** NIT — leftover dead code; no runtime impact but indicates an incomplete cleanup.

5. **NIT — page diff removes the "first action of the turn" hint from the research "why" line**
   - **Evidence:** Page diff line: `+      (why ? '<span class="why">' + why + '</span>' : (open.length ? '<span class="why">any time in your turn</span>' : ''))`. The old text `<span class="why">first action of the turn</span>` is gone. While this aligns with the new rule, it removes the explicit hint that research was once restricted to the first action, which could confuse players upgrading from v1.0. The new text `any time in your turn` is correct but the transition could be smoother.
   - **Severity:** NIT — user experience wording; no functional defect.

6. **NIT — `can_research` returns reason "one tech per turn" even when the only blocker is gold**
   - **Evidence:** `engine can_research` line: `if position.get("researched_this_turn"): return False, "one tech per turn"`. If a player has already researched this turn but lacks gold, the function returns "one tech per turn" before checking gold. The integration intent is that gold is the *only* remaining obstacle when `researched_this_turn` is false; the order of checks should prioritize the per-turn cap separately from gold availability.
   - **Severity:** NIT — minor logic ordering issue; the function still returns a valid boolean/true pair, just with a slightly misleading reason string.

7. **VERIFY — integration page correctly reflects the two described fixes (technology costs, board values, fog, barbarians, treasures)**
   - **Evidence:** The page diff shows only the tech button→marker conversion (0296) and the research-ordering relaxation + tech tree text update (0297). No changes to troop values, fog mechanics, barbarian behavior, or treasure placement are present. The integration page equals preview + 0296 + 0297 changes only, as stated.
   - **Severity:** NIT — confirmation that no unintended changes exist.

**Verdict: NO SHIP**
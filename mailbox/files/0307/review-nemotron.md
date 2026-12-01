# reviewer: nvidia/nemotron-3.5-lightning-30b-a3b (NVIDIA hosted API, enable_thinking=false)
# usage: {"prompt_tokens": 2300, "completion_tokens": 567, "total_tokens": 2867, "prompt_tokens_details": {"cached_tokens": 0}, "completion_tokens_details": {"reasoning_tokens": 0}}

**FINDING 1** (BLOCKER)
- **File/Line:** `pocket-conquest-bridge/pocket_conquest.py`, line 684
- **Issue:** The original predicate `if tile["owner"] not in (None, side) and tile["armies"] > 0: return True` incorrectly flagged any tile with armies and an owner different from `side` as an attack target. The subsequent militia check `if tile["town"] is not None and tile["town"]["militia"] > 0: return True` unconditionally returned `True` for any town with militia, **including the mover's own town**. This caused own militia towns to be treated as enemy fight tiles at range 1, preventing reinforcement and triggering unwanted assaults.
- **Severity:** BLOCKER — breaks the core mechanic of reinforcing one's own town.

**FINDING 2** (MAJOR)
- **File/Line:** `pocket-conquest-bridge/pocket_conquest.py`, lines 685-688
- **Issue:** The fix introduced a logic inversion in the militia check: `if owner is None or side is None or owner != side: return True`. While this correctly excludes own towns (where `owner == side`), it **re-introduces the barbarian edge-case bug** from 0305. When `side` is `None` (barbarian attack) and `owner` is a barbarian player string (e.g., `"B"`), the condition `owner != side` evaluates to `True`, causing the function to return `True` and trigger combat. Per the task rules (criteria 4), a barbarian-occupied town should still be a fight target, but the **logic must correctly distinguish** "barbarian attacker" from "barbarian-owned town under attack." The current one-liner cannot differentiate these cases without additional state.
- **Severity:** MAJOR — risks incorrect combat triggers for barbarian tiles.

**FINDING 3** (MINOR)
- **File/Line:** `pocket-conquest-bridge/pocket_conquest.py`, line 689
- **Issue:** The final `return False` is correct for the base case, but the function's structure now relies on nested `if` returns that are harder to audit for all code paths (especially the `side is None` barbarian path). A defensive `else` or explicit `return False` after the final `if` block would improve readability and reduce risk of future logic gaps.
- **Severity:** MINOR — style/maintainability, not a functional blocker.

**Verdict: FIX**

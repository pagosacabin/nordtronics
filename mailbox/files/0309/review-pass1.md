# 0309 review pass 1 — substitute reviewer

Reviewer: NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` (Copilot pane t17 is in `status: error`, monthly quota exceeded). Not a Copilot review.

Input: the integration's own delta on top of 3cdb9c80 (page) / adafc59 (bridge): merge-resolution edits, the carried items, the preview routing, the bridge-URL constant, and the research wire fix.

Usage: 6212 in / 627 out.

---

### Findings

1. **AI prompt size and completeness**: The diff shrinks the rule text and rephrases several sections. The "Pincer" and "Town Growth" / "STRATEGY" blocks are noticeably condensed / reworded. While the core mechanics are still present, the condensed text no longer explicitly mentions *every* rule from rules.md as originally stated (e.g., the original listed "Pincer (+): an adjacent stack adds its armies every round, stays put, and takes losses after the main stack" in full; the new version drops that detail and folds it into a briefer sentence. The "Town Growth" block loses the "up to 4" cap detail and the "STRATEGY" paragraph is shortened, removing the explicit "attack only with a stack that outnumbers the defender" guidance. These changes risk omitting required rules from the prompt. Severity: **MAJOR** (prompt may not carry every rule; need to verify char limit and completeness against rules.md).

2. **Preview bridge mount prefix**: The server.py change introduces `MOUNT_PREFIXES` and a loop in `_strip_mount` that tries each prefix from longest to shortest. This correctly allows both `/pocket-conquest` and `/pocket-conquest-preview` mounts without disturbing the existing mount. The comment explains the longest-prefix-stripping order. Severity: **NIL** (meets the requirement).

3. **Research in state both directions**: `game_state.py` adds `raw_techs` handling when receiving from the page (so the bridge carries techs into its position) and adds `techs` to the payload sent from engine to page. This ensures research is part of the state in both directions, preventing a tech from being bought twice. Severity: **NIL** (meets the requirement).

4. **Juno bridge URL as single constant**: `index.html` replaces the hardcoded literal `https://home.tail2bff3f.ts.net/pocket-conquest` with a `JUNO_BASE_DEFAULT` constant and `applyJunoBaseDefault()` that fills the input and all `.juno-url` spans from that constant. The old literal is removed, and there is now exactly one place the URL is defined. Severity: **NIL** (meets the requirement).

5. **No rule/balance changes**: The diff only rephrases rules text, adjusts income formulas (banking: 5 vs 4), and moves the tech cost description. No changes to win conditions, army costs, move ranges, or assault math. Severity: **NIL** (meets the requirement).

### Verdict: FIX

The prompt condensation needs to be reviewed to ensure every rule in rules.md is still explicitly carried forward (especially Pincer details, Town Growth cap, and the STRATEGY guidance). Once the prompt text is verified/fixed to be <= 4000 chars and complete, the integration can ship.

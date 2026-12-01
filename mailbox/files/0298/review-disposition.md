# 0298 — substitute review disposition

Reviewer: **NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b`** via the integrate.api.nvidia.com
chat completions API (usage at the end of this file), asked for numbered
findings with severity against the integration material (ancestry facts, the preview->integration
page diff, `can_research`, the rules.md tech text). Not a Copilot review: pane t17
(`copilot-main`) is in monthly-quota error and cannot take a turn, so the substitute is named
here and the Copilot gate stays OPEN for a real reviewer.

Raw output: `review-nemotron.md`. Verdict returned: `NO SHIP`, 7 findings. Every one is
dispositioned below against the integrated tree with an executed probe or a grep, not an opinion.

| # | Severity claimed | Disposition | Evidence |
|---|---|---|---|
| 1 | BLOCKER — `researched_this_turn` still blocks research after any action | **REFUTED** | `researched_this_turn` is a list of the techs researched *this turn* (`pocket_conquest.py:259` initialised `[]`, `:1051` appended on research, `:1033` reset at the turn handoff). Research after a move is legal and applies: `probe-research.log` — `after move M B2 B1 1 -> research legal: ['T smithing','T fortification']`, applied, `smithing owned: True`, gold 10 -> 0. Research after a build is legal too: `probe-build-research.log` — refused only `not enough gold` at 5 gold, and `(True, '')` with 20 gold, then applied in the same turn. The 23-assertion page harness does the same through the UI (`harness-integration.log`, steps B and C). |
| 2 | MAJOR — rules.md still says "first action only" | **REFUTED** | `grep -inE 'first action\|start of your turn\|before any\|before moving' rules.md agent_core.py index.html` returns one unrelated hit (rules.md:20, "militia defends it before any stack does"). No stale ordering text exists. |
| 3 | MINOR — `aiTakeTurn` comment still says "must be the first action" | **REFUTED** | same grep: the string does not exist. The comment at the research step reads "still one per turn, now legal any time in the turn". |
| 4 | NIT — `researchBlockedReason` still references `actedThisTurn` | **REFUTED** | `grep -rn actedThisTurn pocket-conquest-page/index.html pocket-conquest-bridge/*.py` returns **nothing** (exit 1). The function body is 4 lines: game over / not your turn / one tech per turn / "". |
| 5 | NIT — the "first action of the turn" hint was removed | **INTENDED** | That is 0297's whole change; the harness asserts the old wording is gone (harness step A) and that the reason reads "any time in your turn" (step B). Not a defect. |
| 6 | NIT — "one tech per turn" returned when gold is the real blocker | **REFUTED** | When `researched_this_turn` is non-empty the cap *is* the blocker regardless of gold; `probe-research.log` shows the second research in a turn refused `one tech per turn`, and the gold-only case (5 gold, cap free) refused `not enough gold` in `probe-build-research.log`. The two reasons are distinct and correct. |
| 7 | VERIFY — no behavioural change beyond the two fixes | **CONFIRMED** | `page-0292c.html` (live preview, byte-identical) -> integration differs only in the 0296 marker markup/CSS and the 0297 research wording; see `page-shas.txt` and the diff quoted in the staged reply. |

No BLOCKER or MAJOR survives disposition. The substitute's `NO SHIP` rests on findings 1-3,
each of which is contradicted by the tree it was given (it appears to have reasoned from the
diff's minus-lines rather than the resulting file). The gate is still open for a real reviewer.

Usage (NVIDIA response object): prompt 7121, completion 1067, total 8188, of which cached
prompt 6336; `reasoning_tokens: 0` with `chat_template_kwargs.enable_thinking=false`.

# 0302 — review disposition (Copilot unavailable; substitute named)

Copilot was checked first: pane `t17` (`copilot-main`) is still in monthly-quota error
(`✗ You have exceeded your monthly quota`, its own scrollback). Newton's Gemini pool is at
5 % (`agy -p '/usage'`, reset 2026-12-08), under the 20 % switch point, so the substitute
follows the 0298/0301 precedent.

Reviewer: **NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b`** (integrate.api.nvidia.com).
Prompt: `review-prompt.txt` (harness source, the task requirements, and the summary tables).
Raw output: `review-nemotron.md`. Usage: prompt 11834, completion 1149, total 12983.

Verdict returned: **FIX**, 5 findings.

| # | Severity claimed | Disposition | Evidence |
|---|---|---|---|
| 1 | MAJOR — rotating the board confounds identity with map orientation, so the seat split is uninterpretable | **REFUTED** (its premise is inverted) | The comparison it asks for is the one implemented. S keeps move order in *both* halves, and plays each half equally often, so map asymmetry cancels out of S's overall rate — that rate is the move-order effect. The per-seat split then isolates the map, because the only difference between `as-generated` and `rotated` is which half S starts in. The reviewer's objection ("S now starts in a different geographical position") is exactly the mechanism, not a defect. The report now carries this derivation explicitly rather than leaving it implicit. |
| 2 | MAJOR — the turtle is unplayable, so its 1.3 % is an artifact | **ACCEPTED as a limitation, declared** | Partly true and stated plainly in the reply: the turtle line as implemented cannot take a capital (its only win is the opponent blundering), so the 1.3 % measures *that line*, not the game. It is reported as a floor under defensive play, and no balance claim rests on it. Implementing a turtle that scouts and counter-attacks is a follow-up, not a re-run: the other four personalities' numbers do not depend on it, and turtle-vs-turtle is where nearly all the stalemates come from, which is itself the useful finding. |
| 3 | MINOR — "tech adoption" may count attempts, not adoptions | **ACCEPTED, label fixed** | The counter reads `position["techs"][side]` (techs owned), not `can_research`, so the number was adoptions; the *label* was loose. Section renamed to "games in which the tech was owned at any sampled turn" in `report.md` on the branch. |
| 4 | MINOR — treasure counts may double-count or misattribute | **REFUTED for double counting, label clarified** | A claim is counted once per tile per game: the code records it only when the tile carried a treasure before the action and does not after, with the mover as owner. A relic never clears, so relics are not in these totals at all — stated in the heading now. |
| 5 | NIT — town placement should apply the distance filters | **REFUTED** | It mirrors the page's `randomLayout`, which also picks towns from shuffled plains before treasures and camps are placed, with no distance filter at town-selection time. That is the v1.1 rule the card names, not a simplification. |

No BLOCKER survives; the one accepted defect is a scope limitation that the reply declares.
**The Copilot gate stays OPEN.** Nothing merged, nothing deployed.

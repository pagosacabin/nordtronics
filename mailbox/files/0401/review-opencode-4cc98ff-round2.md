**OpenCode peer review of PR #13 at `4cc98ff165df96b83258aeb82f525935a7ad8794` — round 2 (task 0401, iteration 2)**

Reviewer: OpenCode v2.5.1, `opencode/deepseek-v4.1-flash-free` ($0), session `ses_d898a5362ffeu1SwLZVIA38OpA`
(continued after the previous tick's run ended mid-review; same session, read-only, no tests run).
Scope: `git diff c07564b..4cc98ff` only (the round-1 fix commit for MAJOR 1 / MAJOR 2).

---
[0m
> build · deepseek-v4.1-flash-free
## Answers

**1. MAJOR 1 — resolved.** `growTownsIfDue` now pushes `id name militia` per town (01-board.js:745) and writes one `logLine` per town (01-board.js:748-750), so `LOG_TILE_RE` in `logLineFogged` sees an id and drops exactly the hidden towns; the gate already renders nothing for a dropped line, and `label()`-style id extraction can't be confused by the town name. One line per town means a hidden town cannot suppress a revealed one's note (h2 proves this: the other three towns on the 7×7 board stay hidden while farTown's line renders). No rules change: the militia increment, `armies = militia` for neutral towns, barbarian/MAX skips and the ply test are untouched, and the only caller (`02-engine.js:309`) ignores the return value.

**2. MAJOR 2 — resolved for what it named, but it leaves a new, weaker instance of the same leak.** Both the highlight (03-view.js:1708) and the tap gate (04-interaction.js:63) now use `moveDestinationsView`, and view reach ⊇ true reach, so no legal move is ever lost and highlight/gate agree. However `doMove` still gates on true reach (02-engine.js:249), so the newly highlighted range-2 destination behind a hidden defender is *refused* at tap time (04-interaction.js:88-97) with no message and no state change. Before this commit that tile was simply not highlighted and a tap selected it (it is revealed). So: highlight leak gone, but a deliberate one-tap probe now returns "path contested" — the same hidden-defender oracle, one action later. The code comment "refused by the engine's own doMove, exactly as it is for the AI" is factually wrong: after a refused view plan the AI falls through to a legal one-tile step (05-ai.js:1577-1591, the 0371 fix); the human tap is a dead end.

**3. Tests — non-vacuous, with one gap.** h1 guards `hidden` and checks both id and name (fails pre-fix, where the single line carried the name); h2 is the anti-vacuity control and additionally proves per-line granularity. i1 pins `viewHasDst && !trueHasDst && dstRevealed`, so i2's `.reachable` class on that tile can only come from the view reach (pre-fix i2 fails); both are real regression tests. Gap: neither h nor i exercises the *tap* gate, so the silent no-op above is untested.

**4. New defects.** Yes — the silent refusal (MAJOR below) and an undo hazard it makes reachable. Plus test-side nits.

**5. Earlier MINORs.** None of the ones I can still verify in the touched regions escalates to BLOCKER/MAJOR. The MAJOR below is new, not a re-classification.

## Findings

1. **MAJOR** — 04-interaction.js:62-63 with 02-engine.js:249-250: the highlighted destination (view reach) can be refused by `doMove` (true reach) when a hidden defender sits on the 2-tile path. The tap then falls into the `!moved` branch (04-interaction.js:88-97): no move, no message, selection snapped back, highlight still painted. A glowing, apparently legal destination that does nothing (pre-fix it at least selected the revealed tile), and the refusal is itself an oracle for the hidden defender — i.e. the leak MAJOR 2 named survives in probe form. The 0371 precedent (05-ai.js:1577-1591) says a view-legal plan refused by the engine must not be left standing; the human path needs the same treatment (fall through to the first step of the ordered path, or at minimum acknowledge the refused order and record the decision).
2. **MINOR** — tests/proof_0401_fog_select.py:266-314: case i has no tap, so the second half of the fix (the tap gate) has no regression test; the failure mode in finding 1 would pass the suite.
3. **MINOR** — tests/proof_0401_fog_select.py:285-295: case i picks `dst` from a randomly generated board; if every undefended tile in the 2-ring happens to be defended/occupied, it returns `{error: 'no discriminating destination'}` and i1/i2 FAIL spuriously. The rest of the file is deterministic via SETUP; this case should pin the fixture the same way.
4. **MINOR** — 04-interaction.js:92: a refused tap pops `ui.undoStack` unconditionally. `undoSnapshot` can return false (encodeState throws), in which case the pop eats an earlier, legitimate undo entry. Pre-existing, but the new gate makes refusal a routine outcome rather than a corner case.
5. **NIT** — tests/proof_0401_fog_select.py:259, 300-308: `lines`, `hi`, `hiCount` are collected and never asserted; `missing` at :307 is near-tautological (only the source and `dst` are revealed, and the source is never in the reach), so it can't fail independently of the `dstClass` check.
6. **NIT** — 01-board.js:745-751: `id + " " + (t.name || id)` duplicates `label(id)` (02-engine.js:69) and renders "C3 C3 4 militia." for an unnamed town; the `if (grown.length)` wrapper around `forEach` is redundant; and the `grown` return value silently changed shape ("Name n" → "id Name n") although no caller reads it. The per-town repetition of the full "Town growth — every third turn:" prefix also turns one log entry into four on a 7×7 board.

Verdict: FIX

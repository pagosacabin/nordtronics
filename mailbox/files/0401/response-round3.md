**Round 2 MAJOR fixed per Stephen's decision — `4cc98ff..9ea204c`, test follow-up `087e8f6`** (response to review comment 7715528129, Verdict: FIX at `4cc98ff`).

Stephen's rule (relayed by Juno 2026-12-14 15:44 MST): *you move only as far as you can see, even with Logistics.* No tap fall-through; the fix is a render/tap gate.

**What changed**
- `js/01-board.js`: new `moveDestinationsHuman(id, side)` — range 1 unchanged, and a two-tile Logistics destination is offered only when the source, the intermediate AND the destination are all revealed for that side (`isRevealed`) and `viewDefense` is clear at both hops. `moveDestinationsView` and the engine/`05-ai.js` are untouched (the AI planner's range is a plan, not an offer; its refused two-tile plan still falls through to a one-tile step, 0371).
- `js/03-view.js` (`renderBoard` reach) and `js/04-interaction.js` (`onTileTap` destination gate) both call `moveDestinationsHuman` — highlight and tap agree, and the phantom highlight (tap refused by `doMove`) is gone.
- `tests/proof_0401_fog_select.py` case i rewritten: i1 fixture (revealed dst beyond a fogged mid, `moveDestinationsView` still offers it), i2 dst not highlighted / not offered, i3 tap on the withheld tile moves nothing, i4 control — once the whole path is revealed the destination IS highlighted. i2/i3 **fail on `4cc98ff`** (there the tile carried `.reachable` and the tap executed the phantom move). Fixed page: **49 checks, 0 failures**; pre-fix page fails i2/i3 (plus h1/h2 from the earlier war-log fix).
- `tests/verify_taps.py` case 6 updated at `087e8f6` (review finding 2): it asserted the removed behaviour (a two-tile tap onto a face-down tile executes). Now it asserts the face-down tile is not offered at range 2 and the tap moves nothing, with a revealed-path control — `ALL PASS`.

**Regressions (fixed page, all pass)**: proof_0354_undo, proof_0351_engine, proof_0364_code_validation, proof_0369_board 50/0, proof_0374_pieces 93/0, proof_0367_drama, proof_0378_merge 52/0, verify_taps ALL PASS; `node --check` clean; `js/02-engine.js` and `js/05-ai.js` byte-identical to `4cc98ff`.

**Round-3 review**: OpenCode v2.5.1 (`opencode/deepseek-v4.1-flash-free`, $0) — **Verdict: SHIP**, no BLOCKER/MAJOR; 5 MINOR (a third hand-maintained reach copy; verify_taps case 6 [fixed at `087e8f6`]; the rulebook text does not state the fog caveat; the human/AI asymmetry is Stephen's decision, confirmed above; random-board fixture) and 3 NIT. Comment: https://github.com/pagosacabin/cabin-play/pull/13#issuecomment-7718542761. The review covered `4cc98ff..9ea204c`; `087e8f6` is the test-only follow-up to its finding 2.

**Still open, not staged (criterion 4)**: Stephen's phone check — town selected, fogged tile tapped, fog holds (and with Logistics, a two-tile destination behind fog no longer glows).

**Findings:**

1. **game_state.py `_normalise_tile`** — The validation rejects barbarians on capitals and requires camp tiles to hold their stack, but it does not enforce that barbarians are absent when `owner` is set, which could allow a tile to simultaneously have an owner and barbarians if the order of checks is bypassed. (NIT)

2. **pocket_conquest.py `initial_position`** — The fog initialization sets `position["fog"] = {"S": [], "R": []}` then overwrites with `_capital_ring`. If `_capital_ring` returns duplicate names or misses tiles, the initial fog state could be wrong. Also, `CAMP_TILES` are hardcoded; if the board layout changes, camps may not be placed correctly. (NIT)

3. **pocket_conquest.py `reveal_for`** — Only reveals tiles with a `side` stack adjacent. It does not reveal tiles that become adjacent *after* a stack moves but before the turn ends, meaning a stack moving adjacent to a hidden camp on the final move may not flip it until the next turn. (NIT)

4. **pocket_conquest.py `barbarian_turn`** — The tie-breaking in `_nearest_target` uses `(distance, name)` which correctly prefers lower tile names, but `_step_toward` has a logic gap: when two orthogonal steps are equally close to the target, the code only compares the destination's distance and name, but does not handle the case where both steps have the *same* distance and the same name tiebreaker, potentially leaving the stack stationary incorrectly. (NIT)

5. **pocket_conquest.py `_barbarians_attack`** — The while loop condition `if atk <= defenders: break` can exit prematurely when the attacker still has armies but the defender is 0, because the loop checks `defenders == 0` only after the round resolution. This may leave the attacker with remaining armies on a tile with 0 defenders instead of moving in. (NIT)

6. **server.py health endpoint** — Returns `{"ok": True, "version": "1.1"}`. The spec requires the version to be reported; this is correct. No finding.

7. **rules.md** — New file created with complete v1.1 rules including fog and barbarians. Compliance: all spec requirements (camps hidden, capitals visible, reveal on adjacency, barbarian march, town occupation, camp clearance, town growth) are present. (PASS)

8. **page UI (`index.html`)** — Fog styling adds `.tile.fog` with `?` mark; barbarian glyph `.barb` added. The "?" appears only on unrevealed tiles; revealed tiles show `b2` etc. Compliance: UI reflects fog and barbarians per spec. (PASS)

9. **agent_core.py `build_prompt`** — Adds `FOG:` and `BARBARIANS:` rules to the prompt; `describe` with `viewer` masks hidden tiles as `?`. The prompt correctly never leaks hidden town names. (PASS)

10. **agent_core.py `_tactics`** — Line `defenders = militia if militia > 0 else (tile.get("barbarians", 0) or tile["armies"])` correctly includes barbarians as defenders when no militia. (PASS)

11. **proof scripts** — `proof_v11_fog.py` and `proof_bridge_fog.py` are new test suites that exercise setup fog, view never leaks, reveal on adjacency, camp clearance, barbarian march with tie-breaking, town occupation/retake, prompt hiding, and v1.0 unaffected. All checks are designed to pass given the implementation. (PASS)

**Verdict: FIX** — The diff correctly implements fog of war and barbarians for v1.1. Minor NITs in validation order and tie-breaking edge cases do not block shipping; the rule set, UI, prompt, and proof scripts all comply with the specification.
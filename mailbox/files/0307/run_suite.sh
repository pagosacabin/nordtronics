#!/usr/bin/env bash
# Re-run the bridge proof suite for 0307 verification (this tick).
# Usage: run_suite.sh <workdir> <label>
set -u
dir="$1"; label="$2"
cd "$dir" || exit 1
echo "== $label ($dir)"
for t in proof_own_town_reinforce.py proof_two_tile_moves.py proof.py proof_assault.py proof_techs.py proof_treasures.py proof_games.py proof_v11_board.py proof_v11_fog.py proof_bridge_fog.py; do
  echo "--- $t"
  out=$(timeout 240 /usr/bin/python3 "pocket-conquest-bridge/$t" 2>&1)
  rc=$?
  printf '%s\n' "$out" | tail -6
  echo "   [exit $rc]"
done
echo "--- pocket_conquest.py --selftest"
/usr/bin/python3 pocket-conquest-bridge/pocket_conquest.py --selftest 2>&1 | tail -3
echo "--- game_state.py selftest"
/usr/bin/python3 pocket-conquest-bridge/game_state.py 2>&1 | tail -3

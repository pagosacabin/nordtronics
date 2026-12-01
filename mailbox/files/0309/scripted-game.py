#!/usr/bin/env python3
"""0309 criterion 3: one scripted full game to a capital capture, integrated build.

A deterministic greedy policy plays both sides from `initial_position()` on the
v1.1 board. The policy only ever chooses from `pc.legal_moves(pos)`, so every
move it makes is legal by the engine's own rules; the game ends when one side
occupies the enemy capital (rules.md: "Occupy the enemy capital ... There is no
other ending"), which is the capture being proved.

Policy, per ply:
  1. an assault that lands on the enemy capital, if one is legal (the objective);
  2. research a tech you do not own yet, while gold allows (front-loads strength);
  3. build at the capital when gold >= 2 armies' worth;
  4. move a stack on the shortest Manhattan path to the enemy capital;
  5. END.
Both sides run it, so the game is fully scripted and reproducible (no RNG beyond
the engine's dice, which are seeded).

    python3 scripted_game.py [max_plies] [seed]
"""

import sys

import pocket_conquest as pc

MAX_PLIES = int(sys.argv[1]) if len(sys.argv) > 1 else 600
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 309


def manhattan(a, b):
    return abs(ord(a[0]) - ord(b[0])) + abs(int(a[1:]) - int(b[1:]))


def capital_tile(pos, side):
    for tid, tile in pos["grid"].items():
        if tile.get("capital") == side:
            return tid
    return None


def defenders_on(pos, tid):
    tile = pos["grid"][tid]
    town = tile.get("town") or {}
    return tile.get("barbarians", 0) or (town.get("militia", 0) + tile.get("armies", 0))


def parse_move(m):
    """'M C4 D4 2 + D3 3' -> (src, dst, armies, support_armies); None if not a move."""
    toks = m.split()
    if not toks or toks[0] != "M":
        return None
    src, dst, n = toks[1], toks[2], int(toks[3])
    support = 0
    if "+" in toks:
        i = toks.index("+")
        for j in range(i + 1, len(toks) - 1, 2):
            support += int(toks[j + 1])
    return src, dst, n, support


def choose(pos):
    side = pos["side"]
    enemy = "R" if side == "S" else "S"
    target = capital_tile(pos, enemy)
    own_cap = capital_tile(pos, side)
    moves = pc.legal_moves(pos)
    if not moves:
        return None

    # 1. the objective: an assault on the enemy capital with the numbers to take it.
    #    A stack keeps fighting only while strictly outnumbering the defenders, so
    #    a 1-army poke is not an attempt at a capture.
    need = defenders_on(pos, target) + 1
    for m in moves:
        pm = parse_move(m)
        if pm and pm[1] == target and pm[2] + pm[3] >= need:
            return m

    # 2. mass at the capital: build while gold allows and the garrison is small
    builds = [m for m in moves if m.startswith("B ")]
    if builds and pos["gold"][side] >= 10:
        return max(builds, key=lambda m: int(m.split()[2]))

    # 3. march the strongest stack toward the enemy capital, keeping it whole
    hops = []
    for m in moves:
        pm = parse_move(m)
        if pm and manhattan(pm[1], target) < manhattan(pm[0], target):
            hops.append((manhattan(pm[1], target), -(pm[2] + pm[3]), m))
    if hops:
        return min(hops)[2]

    # 4. otherwise spend the rest of the gold on the next turn
    if builds:
        return max(builds, key=lambda m: int(m.split()[2]))
    return "END" if "END" in moves else moves[0]


def main():
    pos = pc.initial_position()
    start_capitals = {s: capital_tile(pos, s) for s in ("S", "R")}
    print(f"0309 scripted full game | seed {SEED} | v1.1 board | "
          f"capitals {start_capitals}")
    history = []
    import random
    rng = random.Random(SEED)
    for ply in range(MAX_PLIES):
        if pos.get("winner"):
            break
        move = choose(pos)
        if move is None:
            print(f"ply {ply}: no legal moves -- stop")
            break
        pos = pc.apply_move(pos, move, rng)
        history.append(move)
        if move.startswith("M ") and move.split()[2] in start_capitals.values():
            print(f"ply {ply}: move onto a capital tile {move!r}")
    print(f"plies played: {len(history)}  winner: {pos.get('winner')}")
    print(f"last 12 moves: {history[-12:]}")
    if pos.get("winner"):
        winner = pos["winner"]
        loser = "R" if winner == "S" else "S"
        cap = capital_tile(pos, loser)
        tile = pos["grid"][cap]
        print(f"RESULT: {winner} occupies {loser}'s capital {cap}: "
              f"owner={tile.get('owner')} armies={tile.get('armies')}")
        return 0
    print("RESULT: no capital capture within the ply cap")
    return 1


if __name__ == "__main__":
    sys.exit(main())

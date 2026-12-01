#!/usr/bin/env python3
"""0309 criterion 4: a scripted Juno-mode game through the v1.1 preview bridge.

Drives the preview bridge exactly the way the page's Juno mode does --
POST /games, then per round POST /games/{id}/move with the finished player
state and GET /games/{id} (the 4 s poll) -- against the base URL given on the
command line. That URL carries the Serve mount prefix, so the prefixed path
shape Serve forwards is what is exercised:

    python3 preview-juno-game.py http://127.0.0.1:8768/pocket-conquest-preview

Rounds are played by the engine locally for the player (nord) and by the model
for Juno (ember). Every Juno move is replayed through the engine, and the polled
state is compared against the engine replay, so "consistent both ways" is
checked rather than assumed. Exits 0 only when >= 3 rounds completed cleanly.
"""

import json
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, "/home/astroboy/.local/share/pocket-conquest-preview/app")
import pocket_conquest as pc  # noqa: E402

BASE = (sys.argv[1] if len(sys.argv) > 1 else
        "http://127.0.0.1:8768/pocket-conquest-preview").rstrip("/")
ROUNDS = int(sys.argv[2]) if len(sys.argv) > 2 else 3
ORIGIN = "https://nordtronics.io"


def call(method, path, body=None, timeout=60):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method)
    req.add_header("Content-Type", "application/json")
    req.add_header("Origin", ORIGIN)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as res:
            return res.status, json.loads(res.read().decode())
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read().decode() or "{}")


def page_payload(position, you):
    board = {}
    for name in pc.TILE_NAMES:
        tile = position["grid"][name]
        owner = {"S": "nord", "R": "ember"}.get(tile["owner"])
        armies = tile["armies"]
        immobile = armies if tile["moved"] else tile.get("built_armies", 0)
        if tile["terrain"] == "town" and tile["owner"] is None and tile["town"]:
            owner, armies, immobile = "neutral", tile["town"]["militia"], 0
        terrain = {"plain": "plains", "hill": "hills"}.get(tile["terrain"], tile["terrain"])
        board[name] = {
            "terrain": terrain,
            "name": (tile["town"]["name"] if tile["town"] else ""),
            "owner": owner, "armies": armies, "ready": max(0, armies - immobile),
        }
    return {
        "game": "pocket-conquest", "you": you, "turn": position["turn"],
        "gold": {"nord": position["gold"]["S"], "ember": position["gold"]["R"]},
        "techs": {"nord": list(position.get("techs", {}).get("S", [])),
                  "ember": list(position.get("techs", {}).get("R", []))},
        "board": board, "legal": {"note": "not used"}, "rules": "ignored",
    }


def player_turn(pos):
    """The player's turn, played locally: one legal move (or a build) then END."""
    moves = pc.legal_moves(pos)
    pick = next((m for m in moves if m.startswith("M ")), moves[0])
    pos = pc.apply_move(pos, pick)
    return pc.apply_move(pos, "END"), pick


def main():
    fails = []
    nord = pc.initial_position()
    status, created = call("POST", "/games", {
        "game": "pocket-conquest", "mode": "juno", "state": page_payload(nord, "nord")})
    print("POST %s/games -> %s %s" % (BASE, status, sorted(created)))
    if status != 200 or not created.get("id"):
        print("FAIL: create", status, created)
        return 1
    gid = created["id"]
    print("game id:", gid, "| board tiles in engine:", len(nord["grid"]))

    for rnd in range(1, ROUNDS + 1):
        nord, pick = player_turn(nord)
        print("\n== round %d: player played %r then END -> %s to move (ply %s)"
              % (rnd, pick, nord["side"], nord["turn"]))
        t0 = time.time()
        status, moved = call("POST", "/games/%s/move" % gid, {
            "game": "pocket-conquest", "state": page_payload(nord, "ember")})
        juno_move = (moved or {}).get("move")
        print("   POST /games/%s/move -> %s in %.1fs | Juno: %r | usage %s"
              % (gid, status, time.time() - t0, juno_move, (moved or {}).get("usage")))
        if status != 200 or not juno_move:
            fails.append("round %d: no Juno move (%s %s)" % (rnd, status, moved))
            break
        if not pc.is_legal(nord, juno_move):
            fails.append("round %d: Juno's move %r is illegal" % (rnd, juno_move))
            break
        replay = pc.apply_move(pc.apply_move(nord, juno_move), "END")
        status, polled = call("GET", "/games/%s" % gid)
        state = (polled or {}).get("state") or {}
        tiles = state.get("tiles") or {}
        # Compare against the SAME normalisation that was sent (page_payload):
        # a neutral town reports owner "neutral" and armies = its militia, so a
        # raw engine-field comparison would call a correct board divergent.
        expected = page_payload(replay, "nord")["board"]
        same = all(
            tiles.get(n, {}).get("owner") == expected[n]["owner"]
            and tiles.get(n, {}).get("armies") == expected[n]["armies"]
            for n in pc.TILE_NAMES
        )
        print("   GET /games/%s -> %s | turn=%s tiles=%d | polled board == engine replay: %s"
              % (gid, status, state.get("turn"), len(tiles), same))
        if status != 200 or len(tiles) != len(pc.TILE_NAMES):
            fails.append("round %d: poll incomplete (%s tiles)" % (rnd, len(tiles)))
        if not same:
            fails.append("round %d: polled board diverges from the engine replay" % rnd)
        if state.get("turn") != "nord":
            fails.append("round %d: poll did not report nord's turn" % rnd)
        polled_techs = state.get("techs") or {}
        want_techs = {"nord": list(replay["techs"]["S"]), "ember": list(replay["techs"]["R"])}
        if polled_techs != want_techs:
            fails.append("round %d: polled techs %r != replay %r"
                         % (rnd, polled_techs, want_techs))
        else:
            print("   techs carried both ways: %r" % (want_techs,))
        nord = replay

    print("\nrounds completed: %d of %d | failures: %d" % (ROUNDS, ROUNDS, len(fails)))
    for f in fails:
        print("FAIL:", f)
    print("RESULT:", "ALL PASS" if not fails and ROUNDS >= 3 else "FAIL")
    return 0 if not fails and ROUNDS >= 3 else 1


if __name__ == "__main__":
    sys.exit(main())

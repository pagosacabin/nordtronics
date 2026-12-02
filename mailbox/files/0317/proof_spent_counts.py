#!/usr/bin/env python3
"""0317: prove spent-count round-trip against the LIVE preview bridge (8768).

Run with cwd = the deployed app dir so the imports are the deployed bytes:
    cd /home/astroboy/.local/share/pocket-conquest-preview/app && python3 <this>
"""
import json
import sys
import urllib.request
import urllib.error

import pocket_conquest as pc

BASE = "http://127.0.0.1:8768"
ORIGIN = "https://nordtronics.io"


def call(method, path, body=None, origin=None, timeout=40):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method)
    req.add_header("Content-Type", "application/json")
    if origin:
        req.add_header("Origin", origin)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as res:
            return res.status, res.read().decode()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode()


def page_payload_v11(position, you):
    """Exactly index.html statePayload() on hermes/0315-splash-home."""
    tiles = {}
    for name in pc.TILE_NAMES:
        t = position["grid"][name]
        owner = {"S": "nord", "R": "ember"}.get(t["owner"])
        armies = t["armies"]
        if t["terrain"] == "town" and t["owner"] is None and t["town"]:
            owner, armies = "neutral", t["town"]["militia"]
        terrain = {"plain": "plains", "hill": "hills"}.get(t["terrain"], t["terrain"])
        immobile = 0 if (t["terrain"] == "town" and t["owner"] is None) else t.get("built_armies", 0)
        spent = 0 if (t["terrain"] == "town" and t["owner"] is None) else t.get("spent", 0)
        tiles[name] = {
            "terrain": terrain,
            "name": t["town"]["name"] if t["town"] else "",
            "owner": owner,
            "armies": armies,
            "militia": t["town"]["militia"] if t["town"] else 0,
            "immobile": immobile,
            "spent": spent,
            "ready": max(0, armies - immobile - spent),
            "treasure": ({"kind": t["treasure"]["kind"], "bonus": t["treasure"].get("bonus")}
                         if t.get("treasure") else None),
            "camp": bool(t.get("camp", False)),
            "barbarians": t.get("barbarians", 0),
        }
    return {
        "game": "pocket-conquest",
        "version": "1.1",
        "you": you,
        "turn": position["turn"],
        "gold": {"nord": position["gold"]["S"], "ember": position["gold"]["R"]},
        "techs": {"nord": list(position.get("techs", {}).get("S", [])),
                  "ember": list(position.get("techs", {}).get("R", []))},
        "fog": None,
        "board": tiles,
        "legal": {"note": "not used by the bridge"},
        "rules": "condensed rules text, ignored by the bridge",
    }


def tile(state, name):
    return (state.get("tiles") or {}).get(name)


def main():
    out = {}
    pos = pc.initial_position()
    # A stack of 5 with 3 already spent: exactly 2 fresh armies, and those 2 are
    # *not* built-this-turn, which is what the old (ready-only) model could not say.
    pos["grid"]["B2"]["armies"] = 5
    pos["grid"]["B2"]["built_armies"] = 0
    pos["grid"]["B2"]["spent"] = 3
    pos["grid"]["B2"]["moved"] = True

    payload = page_payload_v11(pos, "nord")
    out["create_request_tile_B2"] = payload["board"]["B2"]

    status, body = call("POST", "/games",
                        {"game": "pocket-conquest", "version": "1.1", "mode": "juno",
                         "state": payload})
    out["create_status"] = status
    doc = json.loads(body) if body else {}
    out["create_reply_tile_B2"] = tile(doc.get("state", {}), "B2")
    gid = doc.get("id")
    out["game_id"] = gid
    if status != 200 or not gid:
        print(json.dumps(out, indent=2))
        return 1

    # The page's own move of the 2 fresh armies, then End turn.
    moves = pc.legal_moves(pos)
    assert "M B2 B1 2" in moves, [m for m in moves if m.startswith("M B2")][:10]
    pos = pc.apply_move(pos, "M B2 B1 2")
    out["engine_after_move"] = {n: {"armies": pos["grid"][n]["armies"],
                                   "spent": pos["grid"][n]["spent"],
                                   "built": pos["grid"][n].get("built_armies")}
                                for n in ("B2", "B1")}
    pos = pc.apply_move(pos, "END")
    out["side_after_end"] = pos["side"]

    status, body = call("POST", "/games/%s/move" % gid,
                        {"game": "pocket-conquest", "state": page_payload_v11(pos, "ember")},
                        origin=ORIGIN, timeout=60)
    out["move_status"] = status
    mv = json.loads(body) if body else {}
    out["juno_move"] = mv.get("move")
    out["move_reply_tile_B2"] = tile(mv.get("state", {}) or {}, "B2")
    out["move_reply_tile_B1"] = tile(mv.get("state", {}) or {}, "B1")

    status, body = call("GET", "/games/%s" % gid, origin=ORIGIN)
    poll = json.loads(body) if body else {}
    st = poll.get("state") or {}
    out["poll_status"] = status
    out["poll_turn"] = st.get("turn")
    out["poll_winner"] = st.get("winner")
    out["poll_tile_count"] = len(st.get("tiles") or {})
    out["poll_tile_B2"] = tile(st, "B2")
    out["poll_tile_B1"] = tile(st, "B1")
    out["poll_every_tile_has_counts"] = all(
        {"armies", "immobile", "spent", "ready", "owner", "acquiredPly"} <= set(t)
        for t in (st.get("tiles") or {}).values())
    out["poll_embedded_engine_sha"] = poll.get("engine_sha")

    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

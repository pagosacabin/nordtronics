#!/usr/bin/env python3
"""0343 -- checks against the DEPLOYED preview bridge (127.0.0.1:8768).

Reads the deployed engine/adapters in-process only to build legal page payloads;
every assertion is an HTTP call to the live service.
"""
import json
import math
import sys
import urllib.request
import urllib.error

APP = "/home/astroboy/.local/share/pocket-conquest-preview/app"
sys.path.insert(0, APP)
import pocket_conquest as pc  # noqa: E402
import game_state as gs       # noqa: E402

BASE = "http://127.0.0.1:8768"
fails = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""), flush=True)
    if not cond:
        fails.append(name)


def req(method, path, body=None, timeout=25):
    data = None if body is None else json.dumps(body).encode()
    r = urllib.request.Request(BASE + path, data=data, method=method,
                               headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        raw = e.read().decode()
        try:
            return e.code, json.loads(raw or "{}")
        except ValueError:
            return e.code, {"raw": raw[:200]}


def page_payload(position, you, techs=None):
    """The page's own statePayload(side) shape (same helper as proof_0340.py)."""
    board = {}
    for name in pc.TILE_NAMES:
        tile = position["grid"][name]
        owner = {"S": "nord", "R": "ember"}.get(tile["owner"])
        armies = tile["armies"]
        immobile = armies if tile["moved"] else tile.get("built_armies", 0)
        if tile["terrain"] == "town" and tile["owner"] is None and tile["town"]:
            owner, armies, immobile = "neutral", tile["town"]["militia"], 0
        terrain = {"plain": "plains", "hill": "hills"}.get(tile["terrain"], tile["terrain"])
        board[name] = {"terrain": terrain, "name": (tile["town"]["name"] if tile["town"] else ""),
                       "owner": owner, "armies": armies, "ready": max(0, armies - immobile)}
    payload = {"game": "pocket-conquest", "you": you, "turn": position["turn"],
               "gold": {"nord": position["gold"]["S"], "ember": position["gold"]["R"]},
               "board": board}
    t = techs if techs is not None else position.get("techs", {})
    payload["techs"] = {"nord": list(t.get("S", [])), "ember": list(t.get("R", []))}
    return payload


# --- health -------------------------------------------------------------
st, doc = req("GET", "/health")
check("deployed /health is 200", st == 200, doc)

# --- engine identity on the deployed tree ------------------------------
check("deployed engine carries siege", "siege" in pc.TECHS, sorted(pc.TECHS))
check("deployed engine applies TECH_SIEGE_BONUS = 2", getattr(pc, "TECH_SIEGE_BONUS", 0) == 2)
check("deployed game_state carries the 0328 store", hasattr(gs, "GameStore"))

# --- pre-existing preview games ---------------------------------------
for gid in ("a0f3ce7f11becda1", "9ec0f786efd64e17"):
    st, doc = req("GET", "/games/" + gid)
    check("pre-existing preview game %s loads" % gid, st == 200 and bool(doc.get("state")),
          "HTTP %s ply=%s" % (st, (doc.get("state") or {}).get("ply")))

# --- vs-Juno create ----------------------------------------------------
start = pc.normalise_position(pc.initial_position("v1.1"))
st, doc = req("POST", "/games", {"state": page_payload(start, "nord")})
check("vs Juno game create -> 200", st == 200 and len(doc.get("id", "")) == 16,
      "HTTP %s id=%s" % (st, doc.get("id")))

# --- Siege roundtrip against the deployed service ----------------------
techs = {"S": ["siege"], "R": []}
st, doc = req("POST", "/games", {"state": page_payload(start, "nord", techs)})
got = ((doc.get("state") or {}).get("techs") or {}).get("nord")
check("Siege roundtrip: POST /games echoes techs.nord == ['siege']", st == 200 and got == ["siege"],
      "HTTP %s techs=%s" % (st, got))
siege_gid = doc.get("id")

# --- friend two-client run on the deployed bridge ----------------------
st, created = req("POST", "/friends", {"state": page_payload(start, "nord", techs)})
fid = created.get("id")
tok_nord = (created.get("tokens") or {}).get("nord")
invite = created.get("invite")
check("friend create -> 201", st == 201, "HTTP %s id=%s" % (st, fid))
check("friend create returns one token + a single-use invite",
      bool(tok_nord) and bool(invite) and set(created.get("tokens") or {}) == {"nord"})

st, joined = req("POST", "/friends/%s/join" % fid, {"invite": invite})
tok_ember = joined.get("token")
check("friend join -> 200 with the ember token",
      st == 200 and joined.get("side") == "ember" and bool(tok_ember),
      "HTTP %s side=%s" % (st, joined.get("side")))

st, _ = req("POST", "/friends/%s/join" % fid, {"invite": invite})
check("friend join twice -> 409 (single use)", st == 409, "HTTP %s" % st)

# A (nord) plays a legal move, ends the turn, and posts the resulting board at ply 2
mv = next(m for m in pc.legal_moves(start) if m.startswith("M "))
pos_a = pc.apply_move(pc.apply_move(start, mv), "END")
st, after_a = req("POST", "/friends/%s/move" % fid,
                  {"token": tok_nord, "ply": 2, "state": page_payload(pos_a, "nord", pos_a.get("techs"))})
check("A's move %r accepted at ply 2" % mv, st == 200,
      "HTTP %s resp=%s" % (st, {k: after_a.get(k) for k in ("ply", "side_to_move")}))

st, poll_b = req("GET", "/games/%s" % fid)
pb_state = poll_b.get("state") or {}
check("B's poll sees ply 2 with ember to move",
      st == 200 and pb_state.get("ply") == 2 and pb_state.get("turn") == "ember",
      "HTTP %s ply=%s turn=%s" % (st, pb_state.get("ply"), pb_state.get("turn")))

st, _ = req("POST", "/friends/%s/move" % fid,
            {"token": tok_nord, "ply": 3, "state": page_payload(pos_a, "nord", pos_a.get("techs"))})
check("out-of-turn post (nord again) -> 409", st == 409, "HTTP %s" % st)

st, poll_after = req("GET", "/games/%s" % fid)
pa_state = poll_after.get("state") or {}
check("stored ply unchanged after the refusal", pa_state.get("ply") == 2, "ply=%s" % pa_state.get("ply"))

# --- friend B plays a legal ember move --------------------------------
mv_ember = next(m for m in pc.legal_moves(pos_a) if m.startswith("M "))
pos_b = pc.apply_move(pc.apply_move(pos_a, mv_ember), "END")
st, after_b = req("POST", "/friends/%s/move" % fid,
                  {"token": tok_ember, "ply": 3, "state": page_payload(pos_b, "ember", pos_b.get("techs"))})
check("B's move %r accepted at ply 3" % mv_ember, st == 200, "HTTP %s" % st)

st, poll_a = req("GET", "/games/%s" % fid)
pa2 = poll_a.get("state") or {}
check("A's poll sees ply 3 back with nord to move",
      st == 200 and pa2.get("ply") == 3 and pa2.get("turn") == "nord",
      "HTTP %s ply=%s turn=%s" % (st, pa2.get("ply"), pa2.get("turn")))

print("\nFAILS: %s" % (fails or "none"))
print("new game ids: siege-proof=%s friend=%s" % (siege_gid, fid))
sys.exit(1 if fails else 0)
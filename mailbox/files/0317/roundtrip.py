#!/usr/bin/env python3
"""0317: fresh Juno-mode roundtrip against the redeployed preview bridge (8768)."""
import json
import sys
import urllib.request
import urllib.error

sys.path.insert(0, "/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0317")
import proof_spent_counts as P  # page_payload_v11, call
import pocket_conquest as pc

out = {}

status, body = P.call("GET", "/health")
out["health"] = {"status": status, "body": body.strip()}

pos = pc.initial_position()          # fresh 7x7 board, no spent counters
payload = P.page_payload_v11(pos, "nord")
out["create_board"] = {"tiles": len(payload["board"]),
                       "nord_tiles": sorted(n for n, t in payload["board"].items()
                                            if t["owner"] == "nord"),
                       "ember_tiles": sorted(n for n, t in payload["board"].items()
                                             if t["owner"] == "ember"),
                       "all_zero_spent": all(t["spent"] == 0 for t in payload["board"].values())}

status, body = P.call("POST", "/games",
                      {"game": "pocket-conquest", "version": "1.1", "mode": "juno",
                       "state": payload})
doc = json.loads(body) if body else {}
out["create"] = {"status": status, "id": doc.get("id"),
                 "state_keys": sorted(doc.get("state", {})),
                 "tiles": len((doc.get("state") or {}).get("tiles") or {}),
                 "fog_key_present": "fog" in (doc.get("state") or {})}
gid = doc.get("id")

legal = pc.legal_moves(pos)
best = legal[0]
pos = pc.apply_move(pos, best)
pos = pc.apply_move(pos, "END")
status, body = P.call("POST", "/games/%s/move" % gid,
                      {"game": "pocket-conquest", "state": P.page_payload_v11(pos, "ember")},
                      origin=P.ORIGIN, timeout=90)
mv = json.loads(body) if body else {}
juno = mv.get("move")
out["move"] = {"status": status, "local_move_sent": best, "juno_move": juno,
               "juno_move_legal_in_engine": bool(juno) and pc.is_legal(pos, juno),
               "reply_state_keys": sorted(mv.get("state") or {}),
               "reply_tiles": len((mv.get("state") or {}).get("tiles") or {})}

status, body = P.call("GET", "/games/%s" % gid, origin=P.ORIGIN)
poll = json.loads(body) if body else {}
st = poll.get("state") or {}
out["poll"] = {"status": status, "turn": st.get("turn"), "ply": st.get("ply"),
               "winner": st.get("winner"),
               "tiles": len(st.get("tiles") or {}),
               "every_tile_has_spent": all("spent" in t for t in (st.get("tiles") or {}).values()),
               "fog_key_present": "fog" in st}

status, body = P.call("POST", "/pocket-conquest-move", {
    "position": {"side": "R", "gold": {"S": 10, "R": 10}, "turn": 1,
                 "grid": pc.initial_position()["grid"]},
    "moves": []}, timeout=60)
out["legacy_move_endpoint"] = {"status": status, "body_head": body.strip()[:120]}

print(json.dumps(out, indent=2))

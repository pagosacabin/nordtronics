#!/usr/bin/env python3
"""0333 proof -- the PREVIEW bridge (8768) after its redeploy: health + one create/move roundtrip,
and its state file (mode 600) in its own StateDirectory, isolated from the live instance."""
import json, os, stat, sys, time, urllib.error, urllib.request

APP = "/home/astroboy/.local/share/pocket-conquest-preview/app"
BASE = "http://127.0.0.1:8768"
STATE_FILE = "/home/astroboy/.local/state/pocket-conquest-preview/games.json"
LIVE_STATE = "/home/astroboy/.local/state/pocket-conquest-bridge/games.json"
fails = []

def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""), flush=True)
    if not cond: fails.append(name)

sys.path.insert(0, APP)
import game_state as gs
import pocket_conquest as pc

def as_request(page_state):
    doc = dict(page_state)
    if "tiles" in doc: doc["board"] = doc.pop("tiles")
    ply = doc.get("ply")
    if isinstance(ply, int): doc["turn"] = (ply + 1) // 2
    doc.setdefault("you", "nord")
    return doc

def http(method, path, body=None, timeout=120):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method)
    req.add_header("Origin", "http://127.0.0.1")
    if data: req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode())
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode()
        try: return exc.code, json.loads(raw)
        except ValueError: return exc.code, {"raw": raw}

code, body = http("GET", "/health")
check("1 preview /health 200 ok", code == 200 and body.get("ok"), "%s %s" % (code, body))

page = as_request(gs.page_state_from_engine(pc.initial_position("v1.1")))
code, body = http("POST", "/pocket-conquest-preview/games", {"state": page})
gid = body.get("id") if code == 200 else None
check("2 preview create via its mount prefix", code == 200 and bool(gid), "%s %s" % (code, str(body)[:160]))

code2, body2 = (0, {})
for _ in range(3):
    code2, body2 = http("POST", "/pocket-conquest-preview/games/%s/move" % gid, {"state": page})
    if code2 == 200: break
    time.sleep(2)
check("3 preview move succeeds", code2 == 200, "%s %s" % (code2, str(body2)[:200]))
code3, body3 = http("GET", "/pocket-conquest-preview/games/%s" % gid)
check("4 preview GET after the move", code3 == 200 and body3.get("state") == body2.get("state"), "GET %s" % code3)

check("5 preview state file exists", os.path.exists(STATE_FILE), STATE_FILE)
if os.path.exists(STATE_FILE):
    mode = stat.S_IMODE(os.stat(STATE_FILE).st_mode)
    check("6 preview state file is mode 600", mode == 0o600, oct(mode))
    doc = json.load(open(STATE_FILE))
    check("7 preview file holds only its own game (live isolation)", gid in doc.get("games", {}), "games=%d" % len(doc.get("games", {})))
    if os.path.exists(LIVE_STATE):
        live = json.load(open(LIVE_STATE))
        check("8 the live file does not contain the preview game", gid not in live.get("games", {}),
              "live games=%d preview games=%d" % (len(live.get("games", {})), len(doc.get("games", {}))))

print("PREVIEW_GAME_ID=%s" % gid)
print("FAILS=%d %s" % (len(fails), fails))
sys.exit(0 if not fails else 1)

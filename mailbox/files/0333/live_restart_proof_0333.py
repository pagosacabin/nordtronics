#!/usr/bin/env python3
"""0333 proof -- restart-mid-game on the LIVE bridge (unit pocket-conquest-bridge, port 8767).

Creates two randomised-board v1.1 games (A = the restart-mid-game game, B = the
long-lived game Juno polls), plays a move on A, restarts the live unit, then:
  GET A -> 200 with the identical state; move A -> 200 and ply advances
  GET B -> 200 with the identical state (created before the final restart)
Also reports the state file's path and mode from the unit's StateDirectory.
"""
import json, os, stat, subprocess, sys, time, urllib.error, urllib.request

APP = "/home/astroboy/.local/share/pocket-conquest-bridge/app"
BASE = "http://127.0.0.1:8767"
UNIT = "pocket-conquest-bridge.service"
STATE_FILE = "/home/astroboy/.local/state/pocket-conquest-bridge/games.json"
fails = []

def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""), flush=True)
    if not cond:
        fails.append(name)

sys.path.insert(0, APP)
import game_state as gs
import pocket_conquest as pc

def as_request(page_state):
    doc = dict(page_state)
    if "tiles" in doc:
        doc["board"] = doc.pop("tiles")
    ply = doc.get("ply")
    if isinstance(ply, int):
        doc["turn"] = (ply + 1) // 2
    doc.setdefault("you", "nord")
    return doc

def http(method, path, body=None, timeout=120):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method)
    req.add_header("Origin", "http://127.0.0.1")
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode())
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode()
        try:
            return exc.code, json.loads(raw)
        except ValueError:
            return exc.code, {"raw": raw}

def sc(*args):
    return subprocess.run(["systemctl", "--user"] + list(args), capture_output=True, text=True)

def wait_health(limit=60):
    for _ in range(limit):
        try:
            code, body = http("GET", "/health", timeout=3)
            if code == 200 and body.get("ok"):
                return True
        except Exception:
            pass
        time.sleep(0.5)
    return False

pos = pc.initial_position("v1.1")
page = as_request(gs.page_state_from_engine(pos))
print("game payload: %d tiles, ply=%s turn=%s" % (len(page["board"]), page.get("ply"), page.get("turn")))

print("== create two games on the live bridge")
code, body = http("POST", "/pocket-conquest/games", {"state": page})
gid_a = body.get("id") if code == 200 else None
check("1 live game A created", code == 200 and bool(gid_a), "%s %s" % (code, str(body)[:160]))
code, body = http("POST", "/pocket-conquest/games", {"state": page})
gid_b = body.get("id") if code == 200 else None
check("2 live game B created (the pre-restart game Juno polls)", code == 200 and bool(gid_b), "%s %s" % (code, str(body)[:160]))
check("2b A and B are distinct", bool(gid_a) and bool(gid_b) and gid_a != gid_b, "%s / %s" % (gid_a, gid_b))

code2, body2 = (0, {})
for _ in range(3):
    code2, body2 = http("POST", "/pocket-conquest/games/%s/move" % gid_a, {"state": page})
    if code2 == 200:
        break
    time.sleep(2)
check("3 first move on A succeeds", code2 == 200, "%s %s" % (code2, str(body2)[:200]))
state_after = body2.get("state")
state_after_req = as_request(state_after) if isinstance(state_after, dict) else None
print("   A after move: ply=%s turn=%s" % ((state_after or {}).get("ply"), (state_after or {}).get("turn")))

state_b_created = body  # state returned at B's creation
code_b0, body_b0 = http("GET", "/pocket-conquest/games/%s" % gid_b)
check("4 game B readable before the restart", code_b0 == 200, str(code_b0))
b_before = body_b0.get("state")

pid1 = sc("show", UNIT, "-p", "MainPID", "--value").stdout.strip()
print("== restarting live unit (MainPID %s)" % pid1)
out = sc("restart", UNIT)
check("5a the live unit restarts", out.returncode == 0, out.stderr.strip()[:160])
check("5b /health ok after the restart", wait_health())
pid2 = sc("show", UNIT, "-p", "MainPID", "--value").stdout.strip()
check("5c the restarted service is a new process", bool(pid1) and bool(pid2) and pid1 != pid2, "%s -> %s" % (pid1, pid2))

code3, body3 = http("GET", "/pocket-conquest/games/%s" % gid_a)
check("6a game A still there after the restart (GET 200, identical state)",
      code3 == 200 and body3.get("state") == state_after, "GET %s" % code3)
code4, body4 = (0, {})
for _ in range(3):
    code4, body4 = http("POST", "/pocket-conquest/games/%s/move" % gid_a, {"state": state_after_req})
    if code4 == 200:
        break
    time.sleep(2)
check("6b the next move on A after the restart succeeds", code4 == 200, "%s %s" % (code4, str(body4)[:200]))
advanced = isinstance(body4.get("state"), dict) and body4["state"].get("ply", 0) > (state_after or {}).get("ply", 0)
check("6c A advanced rather than restarting from scratch", advanced,
      "ply %s -> %s" % ((state_after or {}).get("ply"), (body4.get("state") or {}).get("ply")))

code5, body5 = http("GET", "/pocket-conquest/games/%s" % gid_b)
check("7 game B (created before the final restart) survived identically",
      code5 == 200 and body5.get("state") == b_before, "GET %s" % code5)
code6, body6 = http("POST", "/pocket-conquest/games/%s/move" % gid_b, {"state": as_request(b_before) if isinstance(b_before, dict) else page})
check("7b game B accepts a move after the restart (still playable for Juno)", code6 == 200, "%s %s" % (code6, str(body6)[:200]))

print("== state file")
check("8a state file exists in the unit's StateDirectory", os.path.exists(STATE_FILE), STATE_FILE)
if os.path.exists(STATE_FILE):
    mode = stat.S_IMODE(os.stat(STATE_FILE).st_mode)
    check("8b state file is mode 600", mode == 0o600, oct(mode))
    doc = json.load(open(STATE_FILE))
    check("8c the file holds both live games with their capital maps",
          gid_a in doc.get("games", {}) and gid_b in doc.get("games", {})
          and bool(doc["games"][gid_a].get("capitals")) and bool(doc["games"][gid_b].get("capitals")),
          "games=%d" % len(doc.get("games", {})))

print("GAME_IDS A=%s B=%s" % (gid_a, gid_b))
print("FAILS=%d %s" % (len(fails), fails))
sys.exit(0 if not fails else 1)

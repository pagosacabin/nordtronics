#!/usr/bin/env python3
"""0322: redeploy the preview bridge (8768) from the task branch and prove it.

Steps, all in one run so the evidence is one log:
 1. snapshot the LIVE bridge (8767) unit state and file hashes (must not move)
 2. copy the nine bridge files from the branch worktree into the preview app dir
 3. write .integration-sha with the branch tip
 4. restart pocket-conquest-preview.service, wait for active
 5. verify every deployed file's sha256 equals the git blob at the tip
 6. build prompts with the DEPLOYED agent_core: SETUP sentence present, <= 4000
 7. Juno-mode roundtrip: POST /games with a fresh v1.1 page payload, POST a move,
    GET the game -- the returned state must show ember's capital at 4 armies
 8. re-snapshot the live bridge
"""
import hashlib
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request

WT = "/home/astroboy/wt/0321"
BASE = WT + "/pocket-conquest-bridge"
APP = "/home/astroboy/.local/share/pocket-conquest-preview/app"
SHA = subprocess.run(["git", "-C", WT, "rev-parse", "HEAD"], capture_output=True,
                     text=True).stdout.strip()
FILES = ["agent_core.py", "game_state.py", "hardening.py", "pocket_conquest.py",
         "README.md", "requirements.txt", "rules.md", "run.sh", "server.py"]
PREVIEW = "http://127.0.0.1:8768"
LIVE = "http://127.0.0.1:8767"
ORIGIN = "https://home.tail2bff3f.ts.net"

fails = []


def check(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"  [{detail}]" if detail != "" else ""), flush=True)
    if not cond:
        fails.append(name)


def call(url, method, path, body=None, timeout=90):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url + path, data=data, method=method,
                                 headers={"Content-Type": "application/json",
                                          "Origin": ORIGIN})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def unit_state(unit):
    out = subprocess.run(["systemctl", "--user", "show", unit, "-p", "ActiveState",
                          "-p", "MainPID", "-p", "NRestarts", "--no-pager"],
                         capture_output=True, text=True).stdout
    return dict(line.split("=", 1) for line in out.strip().split("\n") if "=" in line)


def file_hashes(root, files=None):
    import os
    if files is None:
        files = sorted(f for f in os.listdir(root) if not f.startswith(".") and os.path.isfile(os.path.join(root, f)))
    return {f: hashlib.sha256(open(root + "/" + f, "rb").read()).hexdigest() for f in files}


print("== branch tip", SHA)
live_before = {"unit": unit_state("pocket-conquest-bridge.service"),
               "files": file_hashes("/home/astroboy/.local/share/pocket-conquest-bridge/app")}
print("live 8767 before:", json.dumps(live_before["unit"]))

print("\n== deploy")
for f in FILES:
    subprocess.run(["cp", BASE + "/" + f, APP + "/" + f], check=True)
open(APP + "/.integration-sha", "w").write(SHA + "\n")
subprocess.run(["rm", "-rf", APP + "/__pycache__"], check=True)
subprocess.run(["systemctl", "--user", "restart", "pocket-conquest-preview.service"], check=True)
deadline = time.time() + 30
while time.time() < deadline:
    if unit_state("pocket-conquest-preview.service").get("ActiveState") == "active":
        break
    time.sleep(1)
st = unit_state("pocket-conquest-preview.service")
check("preview unit is active", st.get("ActiveState") == "active", json.dumps(st))

# The socket comes up a moment after systemd calls the unit active; poll it.
ready = False
deadline = time.time() + 30
while time.time() < deadline:
    try:
        code, _ = call(PREVIEW, "GET", "/health", timeout=5)
        if code == 200:
            ready = True
            break
    except Exception:
        pass
    time.sleep(1)
check("preview socket answers /health", ready)

print("\n== deployed bytes vs git blobs at the tip")
bad = []
for f in FILES:
    disk = hashlib.sha256(open(APP + "/" + f, "rb").read()).hexdigest()
    blob = subprocess.run(["git", "-C", WT, "show", SHA + ":pocket-conquest-bridge/" + f],
                          capture_output=True).stdout
    git = hashlib.sha256(blob).hexdigest()
    ok = disk == git
    if not ok:
        bad.append(f)
    print(("MATCH " if ok else "DIFFER ") + f + " " + disk)
check("every deployed file matches the branch tip", not bad, bad)
check(".integration-sha names the tip", open(APP + "/.integration-sha").read().strip() == SHA)

print("\n== deployed prompt")
sys.path.insert(0, APP)
import agent_core as ac  # noqa: E402
import pocket_conquest as pc  # noqa: E402

SENT = "Emberhold starts with 4 armies to Nordhold's 3"
pos = pc.initial_position()
p0 = ac.build_prompt(pos, pc.legal_moves(pos))
print("initial-position prompt:", len(p0), "chars; SETUP sentence:", SENT in p0)
check("deployed prompt carries the compensation sentence", SENT in p0)
check("deployed initial prompt <= 4000", len(p0) <= 4000, len(p0))

src = open(BASE + "/proof_techs.py", encoding="utf-8").read()
import types  # noqa: E402

mod = types.ModuleType("pt_fixture")
mod.__dict__["__file__"] = BASE + "/proof_techs.py"
exec(compile(src, "proof_techs.py", "exec"), mod.__dict__)
rp = mod.rich_position()
pr = ac.build_prompt(rp, pc.legal_moves(rp))
print("widest (proof_techs rich) prompt:", len(pr), "chars; SETUP sentence:", SENT in pr)
check("deployed widest prompt <= 4000", len(pr) <= 4000, len(pr))

print("\n== Juno-mode roundtrip against 8768")
sys.path.insert(0, "/home/astroboy/nordtronics/mailbox/files/0321")
import proof_spent_counts as P  # noqa: E402

P.BASE = PREVIEW

status, body = P.call("GET", "/health", origin=ORIGIN)
check("preview health ok", status == 200 and '"ok": true' in body.replace("'", '"'), (status, body[:80]))

payload = P.page_payload_v11(pos, "nord")
status, body = P.call("POST", "/games", {"game": "pocket-conquest", "version": "1.1",
                                        "mode": "juno", "state": payload}, origin=ORIGIN)
doc = json.loads(body) if body else {}
gid = doc.get("id")
st_new = doc.get("state") or {}
caps_new = {n: [t.get("owner"), t.get("armies")] for n, t in (st_new.get("tiles") or {}).items()
            if t.get("terrain") == "capital"}
print("create:", status, gid, caps_new)
check("created game state shows the 3/4 setup",
      caps_new == {"B2": ["nord", 3], "F6": ["ember", 4]}, caps_new)

legal = pc.legal_moves(pos)
best = legal[0]
pos2 = pc.apply_move(pc.apply_move(pos, best), "END")
status, body = P.call("POST", "/games/%s/move" % gid,
                      {"game": "pocket-conquest", "state": P.page_payload_v11(pos2, "ember")},
                      origin=ORIGIN, timeout=120)
mv = json.loads(body) if body else {}
juno = mv.get("move")
st_mv = mv.get("state") or {}
caps_mv = {n: [t.get("owner"), t.get("armies")] for n, t in (st_mv.get("tiles") or {}).items()
           if t.get("terrain") == "capital"}
print("move:", status, "juno move:", juno, "caps:", caps_mv)
check("juno replied with a legal move", bool(juno) and pc.is_legal(pos2, juno), juno)
check("returned state still shows ember's capital at 4", caps_mv.get("F6", [None, 0])[1] == 4, caps_mv)

status, body = P.call("GET", "/games/%s" % gid, origin=ORIGIN)
poll = json.loads(body) if body else {}
st_poll = poll.get("state") or {}
caps_poll = {n: [t.get("owner"), t.get("armies")] for n, t in (st_poll.get("tiles") or {}).items()
             if t.get("terrain") == "capital"}
print("poll:", status, caps_poll)
check("poll shows ember's capital at 4", caps_poll.get("F6", [None, 0])[1] == 4, caps_poll)

print("\n== live bridge 8767 untouched")
live_after = {"unit": unit_state("pocket-conquest-bridge.service"),
              "files": file_hashes("/home/astroboy/.local/share/pocket-conquest-bridge/app")}
print("live 8767 after:", json.dumps(live_after["unit"]))
check("live unit pid/state unchanged", live_before["unit"] == live_after["unit"], live_after["unit"])
check("live app files unchanged", live_before["files"] == live_after["files"])

print()
print(f"deploy_verify_0322 failures: {len(fails)}" + (f" {fails}" if fails else ""))
sys.exit(1 if fails else 0)

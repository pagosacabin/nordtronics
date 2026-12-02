#!/usr/bin/env python3
"""0324: redeploy the LIVE Pocket Conquest bridge (8767) from cabin-play main and prove it.

Steps, one log:
 1. snapshot the PREVIEW bridge (8768) unit + file hashes -- it must not move
 2. snapshot the live unit + files (before)
 3. copy the nine bridge files from the main worktree into the live app dir
 4. write .integration-sha with main's tip (the merge commit)
 5. restart pocket-conquest-bridge.service, wait for active + /health
 6. verify every deployed file's sha256 equals the git blob at the tip
 7. build prompts with the DEPLOYED agent_core: SETUP sentence and the
    both-defenders sentence present, widest prompt <= 4000
 8. Juno-mode roundtrip against 8767: POST /games -> 3/4 capitals, POST a move ->
    legal Juno reply, GET the game -> still 4 at ember's capital
 9. re-snapshot the preview bridge (unchanged) and the live unit (new pid, active)
"""
import hashlib
import json
import subprocess
import sys
import time

WT = "/home/astroboy/wt/0324-main"
BASE = WT + "/pocket-conquest-bridge"
APP = "/home/astroboy/.local/share/pocket-conquest-bridge/app"
PREVIEW_APP = "/home/astroboy/.local/share/pocket-conquest-preview/app"
LIVE_UNIT = "pocket-conquest-bridge.service"
PREVIEW_UNIT = "pocket-conquest-preview.service"
FILES = ["agent_core.py", "game_state.py", "hardening.py", "pocket_conquest.py",
         "README.md", "requirements.txt", "rules.md", "run.sh", "server.py"]
LIVE = "http://127.0.0.1:8767"
PREVIEW = "http://127.0.0.1:8768"
ORIGIN = "https://home.tail2bff3f.ts.net"
SETUP = "Emberhold starts with 4 armies to Nordhold's 3"
BOTH = "both must be cleared"

fails = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % (detail,) if detail != "" else ""), flush=True)
    if not cond:
        fails.append(name)


def unit_state(unit):
    out = subprocess.run(["systemctl", "--user", "show", unit, "-p", "ActiveState",
                          "-p", "MainPID", "-p", "NRestarts", "-p", "ExecMainStartTimestamp",
                          "--no-pager"], capture_output=True, text=True).stdout
    return dict(line.split("=", 1) for line in out.strip().split("\n") if "=" in line)


def file_hashes(root):
    import os
    files = sorted(f for f in os.listdir(root)
                   if not f.startswith(".") and os.path.isfile(os.path.join(root, f)))
    return {f: hashlib.sha256(open(root + "/" + f, "rb").read()).hexdigest() for f in files}


SHA = subprocess.run(["git", "-C", WT, "rev-parse", "HEAD"], capture_output=True,
                     text=True).stdout.strip()
print("== main tip", SHA)

preview_before = {"unit": unit_state(PREVIEW_UNIT), "files": file_hashes(PREVIEW_APP)}
live_before = {"unit": unit_state(LIVE_UNIT), "files": file_hashes(APP)}
print("preview 8768 before:", json.dumps(preview_before["unit"]))
print("live 8767 before:", json.dumps(live_before["unit"]))

print("\n== deploy")
for f in FILES:
    subprocess.run(["cp", BASE + "/" + f, APP + "/" + f], check=True)
open(APP + "/.integration-sha", "w").write(SHA + "\n")
subprocess.run(["rm", "-rf", APP + "/__pycache__"], check=True)
subprocess.run(["systemctl", "--user", "restart", LIVE_UNIT], check=True)
deadline = time.time() + 30
while time.time() < deadline:
    if unit_state(LIVE_UNIT).get("ActiveState") == "active":
        break
    time.sleep(1)
st = unit_state(LIVE_UNIT)
check("live unit is active after the restart", st.get("ActiveState") == "active", json.dumps(st))
check("live unit has a new pid (the restart really happened)",
      st.get("MainPID") != live_before["unit"].get("MainPID"),
      "%s -> %s" % (live_before["unit"].get("MainPID"), st.get("MainPID")))

sys.path.insert(0, APP)
sys.path.insert(0, "/home/astroboy/nordtronics/mailbox/files/0321")
import proof_spent_counts as P  # noqa: E402

P.BASE = LIVE
P.ORIGIN = ORIGIN

ready = False
deadline = time.time() + 30
while time.time() < deadline:
    try:
        code, body = P.call("GET", "/health", origin=ORIGIN, timeout=5)
        if code == 200:
            ready = True
            break
    except Exception:
        pass
    time.sleep(1)
check("live socket answers /health", ready, (code, body[:80]) if ready else "")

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
check("every deployed file matches main's blobs", not bad, bad)
check(".integration-sha names main's tip", open(APP + "/.integration-sha").read().strip() == SHA)

print("\n== deployed prompt (built from the deployed bytes)")
import agent_core as ac  # noqa: E402
import pocket_conquest as pc  # noqa: E402

print("agent_core loaded from", ac.__file__)
pos = pc.initial_position()
p0 = ac.build_prompt(pos, pc.legal_moves(pos))
print("initial-position prompt:", len(p0), "chars; SETUP:", SETUP in p0, "BOTH:", BOTH in p0)
check("deployed prompt carries the SETUP compensation sentence", SETUP in p0)
check("deployed prompt carries the both-defenders sentence", BOTH in p0)
check("deployed initial prompt <= 4000", len(p0) <= 4000, len(p0))

import types  # noqa: E402

src = open(BASE + "/proof_techs.py", encoding="utf-8").read()
mod = types.ModuleType("pt_fixture")
mod.__dict__["__file__"] = BASE + "/proof_techs.py"
exec(compile(src, "proof_techs.py", "exec"), mod.__dict__)
rp = mod.rich_position()
pr = ac.build_prompt(rp, pc.legal_moves(rp))
print("widest (proof_techs rich) prompt:", len(pr), "chars; SETUP:", SETUP in pr, "BOTH:", BOTH in pr)
check("deployed widest prompt <= 4000", len(pr) <= 4000, len(pr))
check("deployed widest prompt carries the SETUP sentence", SETUP in pr)

print("\n== Juno-mode roundtrip against the LIVE bridge 8767")
payload = P.page_payload_v11(pos, "nord")
status, body = P.call("POST", "/games", {"game": "pocket-conquest", "version": "1.1",
                                        "mode": "juno", "state": payload}, origin=ORIGIN)
doc = json.loads(body) if body else {}
gid = doc.get("id")
st_new = doc.get("state") or {}
caps_new = {n: [t.get("owner"), t.get("armies")] for n, t in (st_new.get("tiles") or {}).items()
            if t.get("terrain") == "capital"}
print("create:", status, gid, caps_new)
check("live create returns the 3/4 setup",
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
check("live Juno reply is a legal move", bool(juno) and pc.is_legal(pos2, juno), juno)
check("live reply state still shows ember's capital at 4", caps_mv.get("F6", [None, 0])[1] == 4, caps_mv)

status, body = P.call("GET", "/games/%s" % gid, origin=ORIGIN)
poll = json.loads(body) if body else {}
st_poll = poll.get("state") or {}
caps_poll = {n: [t.get("owner"), t.get("armies")] for n, t in (st_poll.get("tiles") or {}).items()
             if t.get("terrain") == "capital"}
print("poll:", status, caps_poll)
check("live poll shows ember's capital at 4", caps_poll.get("F6", [None, 0])[1] == 4, caps_poll)

writeup = {"game": gid, "created": caps_new, "move": juno, "move_caps": caps_mv, "poll_caps": caps_poll}
open("/home/astroboy/nordtronics/mailbox/files/0324/roundtrip.json", "w").write(
    json.dumps(writeup, indent=2) + "\n")

print("\n== preview bridge 8768 untouched")
preview_after = {"unit": unit_state(PREVIEW_UNIT), "files": file_hashes(PREVIEW_APP)}
print("preview 8768 after:", json.dumps(preview_after["unit"]))
check("preview unit pid/state unchanged", preview_before["unit"] == preview_after["unit"],
      preview_after["unit"])
check("preview app files unchanged", preview_before["files"] == preview_after["files"])
P.BASE = PREVIEW
code, body = P.call("GET", "/health", origin=ORIGIN, timeout=10)
check("preview still answers /health", code == 200, (code, body[:80]))

live_after = {"unit": unit_state(LIVE_UNIT), "files": file_hashes(APP)}
print("live 8767 after:", json.dumps(live_after["unit"]))
check("live unit active, pid changed once, no restart loop",
      live_after["unit"].get("ActiveState") == "active"
      and live_after["unit"].get("MainPID") == st.get("MainPID")
      and live_after["unit"].get("NRestarts") == "0", live_after["unit"])
check("live app now carries the nine bridge files", set(FILES) <= set(live_after["files"]))

print()
print("deploy_verify_0324 failures: %d %s" % (len(fails), fails if fails else ""))
sys.exit(1 if fails else 0)

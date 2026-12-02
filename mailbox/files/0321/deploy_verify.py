#!/usr/bin/env python3
"""0321: verify the deployed preview bytes vs the merged branch, and the deployed prompt."""
import hashlib, subprocess, sys
sys.path.insert(0, ".")
import agent_core as ac
import pocket_conquest as pc

APP = "/home/astroboy/.local/share/pocket-conquest-preview/app"
SHA = "4b336a537fdf1f43b70a28fc5e3f72015f920859"
FILES = ["agent_core.py","game_state.py","hardening.py","pocket_conquest.py",
         "README.md","requirements.txt","rules.md","run.sh","server.py"]

print("== deployed revision (.integration-sha)")
print(open(APP + "/.integration-sha").read().strip())

print("\n== deployed file sha256 vs git blob at " + SHA)
bad = 0
for f in FILES:
    disk = hashlib.sha256(open(APP + "/" + f, "rb").read()).hexdigest()
    blob = subprocess.run(["git","-C","/home/astroboy/wt/0321","show",SHA+":pocket-conquest-bridge/"+f],
                          capture_output=True).stdout
    git = hashlib.sha256(blob).hexdigest()
    ok = disk == git
    bad += 0 if ok else 1
    print(("MATCH " if ok else "DIFFER ") + f + " " + disk)
print("files differing:", bad)

# 0318 surfaces the same rule in three wordings: page rules string, rules.md, condensed prompt.
SENT1 = "an attacker must clear both groups to take it"          # rules.md
SENT2 = "if militia and barbarians are both present, both must be cleared to take it"  # condensed prompt
SENT_PAGE = "if militia and barbarians are ever both present, an attacker must clear both groups to take the town"
rules = open(APP + "/rules.md", encoding="utf-8").read()
print("\n== deployed rules.md")
print("carries both-defenders sentence (rules.md wording):", SENT1 in rules)
print("rules.md bytes:", len(rules.encode()))

print("\n== deployed prompt (built by the deployed agent_core)")
pos = pc.initial_position()
p0 = ac.build_prompt(pos, pc.legal_moves(pos))
print("initial-position prompt chars:", len(p0), "| carries both-defenders sentence:", SENT2 in p0)
sys.path.insert(0, "/home/astroboy/nordtronics/mailbox/files/0321")
import importlib.util
spec = importlib.util.spec_from_file_location("pt", "/home/astroboy/wt/0321/pocket-conquest-bridge/proof_techs.py")
# widest fixture is a plain function; import the module from the worktree without shadowing deployed engine
rc_src = open("/home/astroboy/wt/0321/pocket-conquest-bridge/proof_techs.py", encoding="utf-8").read()
import types
mod = types.ModuleType("pt_fixture")
exec(compile(rc_src, "proof_techs.py", "exec"), mod.__dict__)
rp = mod.rich_position()
pr = ac.build_prompt(rp, pc.legal_moves(rp))
print("widest scenario prompt chars:", len(pr), "| carries both-defenders sentence:", SENT2 in pr)
print("cap 4000 ->", "OK" if max(len(p0), len(pr)) <= 4000 else "OVER")

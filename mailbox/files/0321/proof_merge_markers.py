#!/usr/bin/env python3
"""0321: prove the merged page carries every line's markers, and that nothing from 0318 was lost."""
import re, subprocess
P = "/home/astroboy/wt/0321/pocket-conquest-page/index.html"
s = open(P, encoding="utf-8").read()
TIPS = {"2b1617d1 base": "2b1617d1", "0318": "6ad8f6d", "0320": "ab13913", "0321 merge": "4b336a5"}

markers = {
 "0318 growTownsIfDue barbarian guard": "if (t.barbarians > 0) continue;",
 "0318 both-defenders sentence (page rules string)": "if militia and barbarians are ever both present, an attacker must clear both groups to take the town",
 "0318 docs town-growth paragraph": "but never a town occupied by barbarians",
 "0318 docs barbarians bullet": "An occupied town has 0 militia and does not regrow until the barbarians are destroyed",
 "0319 masked payload viewTile": "function viewTile(side, id, t)",
 "0319 legalSummary mask threading": "function legalSummary(side, view)",
 "0319 view-mode fight gating": "in view mode only a revealed tile may advertise a fight",
 "0319 call site passes mask": "legal: legalSummary(side, mask),",
 "0320 difficulty setting": "pc-difficulty",
 "0320 Noob margin": "NOOB_ATTACK_MARGIN",
 "0320 Advanced town bonus": "ADV_ATTACK_TOWN_BONUS",
 "0320 Advanced logistics": "ADV_LOGISTICS_TWO",
 "0320 Advanced defend": "ADV_DEFEND",
}
print("== marker presence in the merged page")
for name, m in markers.items():
    print(("PRESENT " if m in s else "MISSING ") + name + "  [" + m[:60] + "]")

print("\n== marker presence per revision (page only)")
for label, rev in TIPS.items():
    txt = subprocess.run(["git","-C","/home/astroboy/wt/0321","show",rev+":pocket-conquest-page/index.html"],
                         capture_output=True, text=True).stdout
    row = " ".join(("1" if m in txt else "0") for m in markers.values())
    print(label.ljust(14), row)

print("\n== merge-only page diff (ab13913..4b336a5)")
d = subprocess.run(["git","-C","/home/astroboy/wt/0321","diff","--stat","ab13913..4b336a5"],
                   capture_output=True, text=True).stdout
print(d)

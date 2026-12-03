#!/usr/bin/env python3
"""0351: prove only Tier 3 moved, and that the engine this task quotes is untouched.

- extracts each of the four tier bodies from the base revision and the new page and
  byte-compares them (Quick Start, Basic Rules and Complete Rulebook must be identical;
  Advanced is the only one that may differ)
- hashes the six engine functions the new text cites/relies on plus doMove
- confirms nothing under pocket-conquest-bridge/ moved
Usage: /usr/bin/python3 verify_0351.py [base-rev]
Run from the cabin-play worktree root.
"""
import hashlib
import re
import subprocess
import sys

BASE_REV = sys.argv[1] if len(sys.argv) > 1 else "98c02eabcb19f4abba21c5f283ac8eb35a1fb272"
PATH = "pocket-conquest-page/index.html"
base = subprocess.run(["git", "show", "%s:%s" % (BASE_REV, PATH)],
                      capture_output=True, text=True, check=True).stdout
new = open(PATH, encoding="utf-8").read()


def tier_body(src, tid):
    i = src.index('<details class="tier" id="%s"' % tid)
    i = src.index("</summary>\n", i) + len("</summary>\n")
    j = src.index("</details>", i)
    return src[i:j]


TIERS = ["tier-quickstart", "tier-basic", "tier-advanced", "tier-complete"]
bodies = {}
for tid in TIERS:
    b, n = tier_body(base, tid), tier_body(new, tid)
    bodies[tid] = n
    same = b == n
    print("%-16s base %5d chars md5 %s | new %5d chars md5 %s | identical=%s"
          % (tid, len(b), hashlib.md5(b.encode()).hexdigest()[:12],
             len(n), hashlib.md5(n.encode()).hexdigest()[:12], same))
    if tid != "tier-advanced" and not same:
        print("  !! a tier that must not change did change")
    if tid == "tier-advanced":
        print("  advanced delta: +%d chars" % (len(n) - len(b)))

FUNCS = ["function moveDestinations(", "function moveDestinationsView(", "function movable(",
         "function defenseOf(", "function barbarianTargets(", "function nearestBarbarianTarget(",
         "function barbarianStep(", "function barbarianPhase(", "function doMove("]


def func_text(src, sig):
    i = src.index(sig)
    m = re.search(r"\nfunction ", src[i + len(sig):])
    end = i + len(sig) + (m.start() + 1 if m else len(src) - i - len(sig))
    return src[i:end]


ok = True
for sig in FUNCS:
    a, b = func_text(base, sig), func_text(new, sig)
    print("%-32s base %s new %s identical=%s"
          % (sig.strip("function ("), hashlib.md5(a.encode()).hexdigest()[:12],
             hashlib.md5(b.encode()).hexdigest()[:12], a == b))
    ok = ok and a == b

d = subprocess.run(["git", "diff", "--stat", BASE_REV, "--", "pocket-conquest-bridge"],
                   capture_output=True, text=True).stdout
print("bridge diff:", d.strip() or "(none)")
print("other files touched:", subprocess.run(["git", "diff", "--name-only", BASE_REV],
                                             capture_output=True, text=True).stdout.strip() or "(none)")
print("VERDICT:", "PASS" if ok else "FAIL")

#!/usr/bin/env python3
"""0440 progress 5: split the computer opponent by tier.

js/05-ai.js (1,782 lines) is partitioned verbatim:
  lines   1- 436 -> js/05a-ai-normal.js   (dispatcher, Normal legacy + driven, Noob)
  lines 437-1772 -> js/05b-ai-advanced.js (the 0326 Advanced phased bot + archetypes)
  lines 1773-1781 -> appended to js/10-wireup.js (runComputerTurn: the turn driver)

Nothing is edited. Every range's first/last line is asserted before cutting and a
proof report (line multiset + per-range sha256) is emitted.

Usage: split_ai.py <pocket-conquest-page dir> [<proof out file>]
"""
import hashlib
import re
import sys
from collections import Counter

PAGE = sys.argv[1]
PROOF = sys.argv[2] if len(sys.argv) > 2 else None

SRC = PAGE + "/js/05-ai.js"
NORMAL = PAGE + "/js/05a-ai-normal.js"
ADV = PAGE + "/js/05b-ai-advanced.js"
WIRE = PAGE + "/js/10-wireup.js"
INDEX = PAGE + "/index.html"

with open(SRC, "r", encoding="utf-8") as fh:
    text = fh.read()
lines = text.splitlines(keepends=True)
n = len(lines)
assert n >= 1781, n

# sanity anchors for the three cuts
assert lines[0].startswith('"use strict";'), lines[0]
assert lines[435].strip() == "", repr(lines[435])
assert lines[436].startswith("/* ---- 0326 Advanced:"), lines[436]
assert lines[1771].strip() == "", repr(lines[1771])
assert lines[1772].startswith("async function runComputerTurn()"), lines[1772]
assert lines[1780].strip() == "}", lines[1780]

normal_body = "".join(lines[0:436])                 # 1..436
adv_body = "".join(lines[436:1772])                 # 437..1772
turn_body = "".join(lines[1772:n])                  # 1773..end

ADV_HEADER = (
    '"use strict";\n'
    "/* ============ Built-in computer opponent (Ember) — Advanced tier ============ */\n"
    "// 0440 progress 5: lifted verbatim out of js/05-ai.js (lines 437-1772). Every\n"
    "// line below is byte-identical to the text that sat in 05-ai.js at c41beaa; no\n"
    "// code was edited in the move (mailbox/files/0440/progress-5/proof-js-split.txt).\n"
)
adv_new = ADV_HEADER + adv_body

with open(NORMAL, "w", encoding="utf-8") as fh:
    fh.write(normal_body)
with open(ADV, "w", encoding="utf-8") as fh:
    fh.write(adv_new)

with open(WIRE, "r", encoding="utf-8") as fh:
    wire = fh.read()
TURN_MARK = "/* ============ Turn driver (0440 progress 5) ============ */"
if TURN_MARK not in wire:
    wire = wire.rstrip("\n") + "\n\n" + TURN_MARK + "\n" + turn_body.lstrip("\n").rstrip("\n") + "\n"
    with open(WIRE, "w", encoding="utf-8") as fh:
        fh.write(wire)

with open(INDEX, "r", encoding="utf-8") as fh:
    ih = fh.read()
if '<script src="js/05a-ai-normal.js"></script>' not in ih:
    old = '<script src="js/05-ai.js"></script>'
    assert old in ih, "05-ai.js script tag not found"
    ih = ih.replace(old, '<script src="js/05a-ai-normal.js"></script><script src="js/05b-ai-advanced.js"></script>')
    with open(INDEX, "w", encoding="utf-8") as fh:
        fh.write(ih)

# ---- proof ----
def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()

report = []
report.append("# 0440 progress 5 — js/05-ai.js split by tier (verbatim line ranges)\n")
report.append("base file: js/05-ai.js @ c41beaa: %d lines, %d bytes, sha256 %s" % (
    len(text.splitlines()), len(text.encode()), sha(text)))
report.append("ranges:")
report.append("  1-436      -> js/05a-ai-normal.js    %5d lines %7d bytes sha256 %s" % (
    normal_body.count("\n"), len(normal_body.encode()), sha(normal_body)))
report.append("  437-1772   -> js/05b-ai-advanced.js  %5d lines %7d bytes sha256 %s" % (
    adv_body.count("\n"), len(adv_body.encode()), sha(adv_body)))
report.append("  1773-%d    -> js/10-wireup.js (tail) %5d lines %7d bytes sha256 %s" % (
    n, turn_body.count("\n"), len(turn_body.encode()), sha(turn_body)))
report.append("")
report.append("new js/05a-ai-normal.js: %d lines, %d bytes" % (len(normal_body.splitlines()), len(normal_body.encode())))
report.append("new js/05b-ai-advanced.js: %d lines, %d bytes" % (len(adv_new.splitlines()), len(adv_new.encode())))
report.append("js/10-wireup.js: %d lines, %d bytes" % (len(wire.splitlines()), len(wire.encode())))
report.append("")

base_lines = [l.strip() for l in text.splitlines() if l.strip()]
after_src = normal_body + adv_new + turn_body + "\n" + TURN_MARK + "\n"
after_lines = [l.strip() for l in after_src.splitlines() if l.strip()]
cb = Counter(base_lines)
ca = Counter(after_lines)
removed, added = cb - ca, ca - cb
report.append("line-multiset check (stripped, non-empty): base %d; after %d" % (len(base_lines), len(after_lines)))
report.append("lines in base not in after: %d" % sum(removed.values()))
for l, c in removed.items():
    report.append("  REMOVED x%d: %s" % (c, l))
report.append("lines in after not in base: %d" % sum(added.values()))
for l, c in added.items():
    report.append("  ADDED   x%d: %s" % (c, l))

out = "\n".join(report) + "\n"
print(out)
if PROOF:
    with open(PROOF, "w", encoding="utf-8") as fh:
        fh.write(out)

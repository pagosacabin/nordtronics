#!/usr/bin/env python3
"""0440 progress 4: lift map generation out of js/01-board.js into js/01b-mapgen.js.

Verbatim line-range move: five contiguous ranges of js/01-board.js are cut out and
placed, in their original order and with their original bytes, in the new file.
Nothing is edited. The script asserts the first and last line of every range before
cutting, and emits a proof report (block multiset comparison, per-range hashes).

Usage: split_js.py <pocket-conquest-page dir> [<proof out file>]
"""
import hashlib
import sys

PAGE = sys.argv[1]
PROOF = sys.argv[2] if len(sys.argv) > 2 else None

BOARD = PAGE + "/js/01-board.js"
NEW = PAGE + "/js/01b-mapgen.js"
INDEX = PAGE + "/index.html"

# (first_line, last_line, expected_first_prefix, expected_last_prefix) — 1-indexed
RANGES = [
    (43, 64, "var HILLS =", "var TOWN_GROWTH_MAX ="),
    (80, 200, "function hillsFor(shape) {", "function minCapitalGapFor(shape)"),
    (257, 357, "function fixedLayout(shape) {", "}"),
    (493, 521, "/* ============ Treasures ============ */", "}"),
    (687, 713, "// Three camps on plains", "}"),
]

with open(BOARD, "r", encoding="utf-8") as fh:
    text = fh.read()
lines = text.splitlines(keepends=True)
n = len(lines)

for a, b, first, last in RANGES:
    assert 1 <= a <= b <= n, (a, b, n)
    assert lines[a - 1].startswith(first), (a, lines[a - 1][:60], first)
    assert lines[b - 1].startswith(last), (b, lines[b - 1][:60], last)

moved = []
for a, b, _, _ in RANGES:
    moved.append("".join(lines[a - 1:b]))

cut = set()
for a, b, _, _ in RANGES:
    cut.update(range(a, b + 1))
kept = "".join(lines[i - 1] for i in range(1, n + 1) if i not in cut)

# collapse any accidental run of 3+ blank lines left behind by a removal
import re
kept2 = re.sub(r"\n{3,}", "\n\n", kept)
# collapse a leading blank-line run too
kept2 = kept2.lstrip("\n")

HEADER = (
    '"use strict";\n'
    "/* ============ Map generation ============ */\n"
    "// 0440 progress 4: lifted verbatim out of js/01-board.js. Every line below is\n"
    "// byte-identical to the text that sat in 01-board.js at 679f95d; no code was\n"
    "// edited in the move (see mailbox/files/0440/progress-4/proof-js-split.txt).\n"
)
new_body = HEADER + "\n".join(moved).rstrip("\n") + "\n"

with open(NEW, "w", encoding="utf-8") as fh:
    fh.write(new_body)
with open(BOARD, "w", encoding="utf-8") as fh:
    fh.write(kept2)

with open(INDEX, "r", encoding="utf-8") as fh:
    ih = fh.read()
needle = '<script src="js/01-board.js"></script>'
guard = needle + '<script src="js/02-engine.js"></script>'
if guard in ih:
    ih = ih.replace(guard, '<script src="js/01-board.js"></script><script src="js/01b-mapgen.js"></script><script src="js/02-engine.js"></script>')
elif 'js/01b-mapgen.js' not in ih:
    raise SystemExit("index.html: anchor not found")
with open(INDEX, "w", encoding="utf-8") as fh:
    fh.write(ih)

# ---- proof: content multiset (non-empty, right-stripped lines) ----
base_lines = [l.strip() for l in text.splitlines() if l.strip()]
after_lines = [l.strip() for l in kept2.splitlines() if l.strip()] + \
              [l.strip() for l in new_body.splitlines() if l.strip()]
# header lines are the only additions
report = []
report.append("# 0440 progress 4 — js/01-board.js -> js/01b-mapgen.js verbatim-range split\n")
report.append("base file: %s (%d lines, %d bytes, sha256 %s)" % (
    BOARD, len(text.splitlines()), len(text.encode()),
    hashlib.sha256(text.encode()).hexdigest()))
report.append("moved ranges into js/01b-mapgen.js (1-indexed, inclusive):")
for (a, b, first, last), chunk in zip(RANGES, moved):
    report.append("  lines %d-%d  %5d lines  %6d bytes  sha256 %s  (%s ... %s)" % (
        a, b, chunk.count("\n"), len(chunk.encode()),
        hashlib.sha256(chunk.encode()).hexdigest(), first, last))
report.append("")
report.append("new js/01-board.js: %d lines, %d bytes" % (len(kept2.splitlines()), len(kept2.encode())))
report.append("new js/01b-mapgen.js: %d lines, %d bytes" % (len(new_body.splitlines()), len(new_body.encode())))
report.append("")
report.append("line-multiset check (stripped, non-empty): base %d lines; after 01-board %d + 01b %d" % (
    len(base_lines), len([l for l in kept2.splitlines() if l.strip()]),
    len([l for l in new_body.splitlines() if l.strip()])))
from collections import Counter
cb = Counter(base_lines)
ca = Counter([l for l in kept2.splitlines() if l.strip()] + [l for l in new_body.splitlines() if l.strip()])
removed, added = cb - ca, ca - cb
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

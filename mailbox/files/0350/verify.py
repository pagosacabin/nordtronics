"""0350: prove the Complete tier carries the pre-existing docs body verbatim, and that the
engine functions this task must not change are byte-identical to the base revision."""
import re, subprocess, hashlib, sys

BASE_REV = "9995cfd"
PATH = "pocket-conquest-page/index.html"

base = subprocess.run(["git", "show", f"{BASE_REV}:{PATH}"], capture_output=True, text=True, check=True).stdout
new = open(PATH, encoding="utf-8").read()

START = '        <div class="panel docs">\n'
END = '        <div class="row backrow"><button class="btn" id="docsBackBtn">'
def body(src):
    i = src.index(START) + len(START)
    j = src.index(END)
    chunk = src[i:j]
    assert chunk.endswith('        </div>\n')
    return chunk[:-len('        </div>\n')]

old_body = body(base)
# in the new file the docs body lives inside the complete tier; take everything between the
# tier summary and the tier's closing tag
i = new.index('<details class="tier" id="tier-complete">')
i = new.index('Complete Rulebook</summary>\n', i) + len('Complete Rulebook</summary>\n')
j = new.index('          </details>\n        </div>\n        <div class="row backrow"><button class="btn" id="docsBackBtn">', i)
new_body = new[i:j]

print("old body chars:", len(old_body), "md5:", hashlib.md5(old_body.encode()).hexdigest())
print("new tier body chars:", len(new_body), "md5:", hashlib.md5(new_body.encode()).hexdigest())
print("VERBATIM:", old_body == new_body)
open('/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0350/old-docs-body.txt','w').write(old_body)
open('/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0350/new-complete-tier-body.txt','w').write(new_body)

# engine functions that must not move
FUNCS = ["function encodeState(", "function decodeState(", "function aiTakeTurn("]
def func_text(src, sig):
    i = src.index(sig)
    # take until the next top-level "function " at column 0 following it, or EOF
    m = re.search(r"\nfunction ", src[i+len(sig):])
    end = i + len(sig) + (m.start() + 1 if m else len(src) - i - len(sig))
    return src[i:end]

for sig in FUNCS:
    a, b = func_text(base, sig), func_text(new, sig)
    print(f"{sig:26s} base md5 {hashlib.md5(a.encode()).hexdigest()[:12]}  new md5 {hashlib.md5(b.encode()).hexdigest()[:12]}  identical={a==b}")

# bridge untouched: no diff under pocket-conquest-bridge
d = subprocess.run(["git", "diff", "--stat", BASE_REV, "--", "pocket-conquest-bridge"], capture_output=True, text=True).stdout
print("bridge diff:", repr(d.strip()) or "(none)")

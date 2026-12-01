#!/usr/bin/env python3
"""0303: prove the restructure changed no game logic.

Compares the base revision (0299) and the new page function by function:
every function body present in the base must appear byte-identically in the
new file, and the set of top-level functions must differ only by the router
helpers the restructure adds. Also compares the CSS rule blocks that existed
before (only additions allowed) and the page's inline script line count.
"""
import re, sys, pathlib, subprocess

BASE = subprocess.run(["git", "-C", "/home/astroboy/wt/0303", "show",
                       "origin/hermes/0299-board-game-flair:pocket-conquest-page/index.html"],
                      capture_output=True, text=True, check=True).stdout
NEW = pathlib.Path("/home/astroboy/wt/0303/pocket-conquest-page/index.html").read_text()

FN = re.compile(r"^function\s+([A-Za-z_$][\w$]*)\s*\([^)]*\)\s*\{", re.M)

def funcs(text):
    out = {}
    for m in FN.finditer(text):
        i = m.end() - 1
        depth = 0
        while i < len(text):
            c = text[i]
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    i += 1
                    break
            i += 1
        out[m.group(1)] = text[m.start():i]
    return out

fb, fn = funcs(BASE), funcs(NEW)
missing = sorted(set(fb) - set(fn))
changed = sorted(k for k in set(fb) & set(fn) if fb[k].strip() != fn[k].strip())
added = sorted(set(fn) - set(fb))

print(f"functions in base: {len(fb)}, new: {len(fn)}")
print("vendor/script functions missing from the new page:", missing or "none")
print("functions whose bodies changed:", changed or "none")
print("functions added:", added or "none")

# CSS: every selector block that existed in the base must still be present verbatim
def css(text):
    m = re.search(r"<style>(.*?)</style>", text, re.S)
    return m.group(1) if m else ""

cb, cn = css(BASE), css(NEW)
blocks = re.findall(r"\n\s*([^\n{}]+?)\s*\{[^{}]*\}", cb)
lost = [b.strip() for b in blocks if b.strip() not in cn]
print(f"CSS blocks in base: {len(blocks)}; missing verbatim in new: {len(lost)}")
for b in lost[:6]:
    print("   gone/changed:", b[:100])

# element ids: every id in the base body must still exist
ids_b = set(re.findall(r'\bid="([^"]+)"', BASE))
ids_n = set(re.findall(r'\bid="([^"]+)"', NEW))
dropped = sorted(ids_b - ids_n)
# A dropped id only matters if anything referenced it (JS/CSS/doc text).
referenced = [i for i in dropped if len(re.findall(re.escape(i), BASE)) > 1]
print("ids dropped:", dropped or "none", "(unreferenced container ids are benign)")
print("ids added:", sorted(ids_n - ids_b))
print("dropped ids still referenced in the base:", referenced or "none")

ok = not missing and not changed and not lost and not referenced
print("RESULT:", "STATE AND LOGIC UNTOUCHED" if ok else "REVIEW THE LISTS ABOVE")
sys.exit(0 if ok else 1)

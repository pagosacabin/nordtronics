#!/usr/bin/env python3
"""0310 peer-review pass via the NVIDIA substitute reviewer.

Copilot pane t17 is in `status: error` (monthly quota exceeded, the same refusal
0283/0292/0308/0309 recorded), so the substitute the card names runs:
nvidia/nemotron-3.5-lightning-30b-a3b.

    python3 review.py <pass> > review-pass<N>.md
"""
import json
import os
import sys
import urllib.request

PASS = sys.argv[1] if len(sys.argv) > 1 else "1"
KEY = ""
for line in open(os.path.expanduser("~/.hermes/.env")):
    if line.startswith("NVIDIA_API_KEY="):
        KEY = line.split("=", 1)[1].strip()
        break
assert KEY, "no NVIDIA_API_KEY"

D = "/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0310/"
diff = open(D + "review.diff").read()
measured = open(D + "measure.txt").read()

system = (
    "You are a careful peer reviewer for a single-file HTML/CSS/JS game. Review the "
    "diff against the stated criteria and report findings. Be concrete: name the "
    "selector or line, say why it is wrong, and give a severity (BLOCKER, MAJOR, "
    "MINOR, NIT). Do not restate the diff. End with a line 'Verdict: SHIP' or "
    "'Verdict: FIX'."
)

common = """Task 0310: integrate a painted art set into the Pocket Conquest page on a branch off
the 0309 integration tip. Constraints: art only — no rules, balance, engine or bridge
changes; the 0308 behavior is preserved exactly (artwork/interface separation, fall timing
and horn, mute persistence, save-from-render + resume, New Game -> Play setup); every
control stays a real control and no text is baked into the art; readability is a hard bar —
where art fights text or game state, the art yields; the page must load and play at 390 px
with no horizontal scroll; the 60-turn cap is out of scope.

ART 10 webp files were supplied by Juno. This diff replaces the flat CSS/SVG scenery with
them. The page is a single file; the art is embedded as base64 (page 2.30 MB, under the
task's 3.5 MB embed bar), with the processed sources under pocket-conquest-page/art/ and
the CSS referencing them through :root custom properties.

"""

if PASS == "1":
    user = common + """MEASUREMENTS ALREADY TAKEN (not claims to re-derive, but you may say they
are insufficient):
- 127 page assertions across verify_taps.py (42), verify_moved.py (42) and
  verify_personality.py (43): ALL PASS, exit 0, no JS page errors.
- 194 rendered text boxes at 390x844, measured against a glyph-hidden render of the same
  frame: minimum contrast ratio 3.39:1, none below 3:1.
- scrollWidth == innerWidth at 390 px and 320 px (both screens).

Review the diff for: (a) any place the art could hide or fight a control, label or game
state; (b) behaviour that could have changed even though the intent was art-only (rendering
paths, class names the JS depends on, the fall overlay's timing/dismissal); (c) the two
rewritten verify_personality assertions — do they still test something meaningful, or did
they become vacuous; (d) CSS correctness traps (specificity, custom properties, masks,
object-fit, duplicated emblems, cache/validity of data URIs in <img> and in SVG <image>);
(e) anything that breaks the light/dark themes or a 320 px phone.

DIFF:
""" + diff
else:
    user = common + """SECOND PASS. The first pass found the issues below; they have been addressed (or
argued). Audit the whole diff again with the measurements, and check the specific claims:

FINDINGS FROM PASS 1:
""" + open(sys.argv[2] if len(sys.argv) > 2 else D + "review-pass1.md").read() + """

MEASUREMENTS:
""" + measured + """

DIFF (same file as pass 1, after any fixes):
""" + diff

body = json.dumps({
    "model": "nvidia/nemotron-3.5-lightning-30b-a3b",
    "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
    "temperature": 0.2,
    "max_tokens": 20000,
}).encode()
req = urllib.request.Request("https://integrate.api.nvidia.com/v1/chat/completions", data=body,
                            headers={"Authorization": "Bearer " + KEY,
                                     "Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=600) as res:
    out = json.load(res)
print(out["choices"][0]["message"]["content"])
print("\n---\nmodel: %s | usage: %s" % (out.get("model"), out.get("usage")))

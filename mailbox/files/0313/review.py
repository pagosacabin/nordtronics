#!/usr/bin/env python3
"""0313 peer-review pass via the NVIDIA substitute reviewer.

Copilot pane t17 is live but in `status: error` (monthly quota exceeded — read
from the pane: "You have exceeded your monthly quota"), the same refusal
0283/0292/0308/0309/0310/0312 recorded. The card names the NVIDIA nemotron
substitute for exactly this case; 0298-0310 used
nvidia/nemotron-3.5-lightning-30b-a3b, so that is the reviewer named here.

    /usr/bin/python3 review.py <pass>
"""
import json
import os
import sys
import urllib.request

PASS = sys.argv[1] if len(sys.argv) > 1 else "1"
MODEL = "nvidia/nemotron-3.5-lightning-30b-a3b"
KEY = ""
for line in open(os.path.expanduser("~/.hermes/.env")):
    if line.startswith("NVIDIA_API_KEY="):
        KEY = line.split("=", 1)[1].strip()
        break
assert KEY, "no NVIDIA_API_KEY"

D = "/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0313/"
diff = open(D + "review.diff").read()
measured = open(D + "measure-summary.txt").read()

system = (
    "You are a careful peer reviewer for a single-file HTML/CSS game. Review the diff "
    "against the stated criteria and report findings. Be concrete: name the selector or "
    "line, say why it is wrong, and give a severity (BLOCKER, MAJOR, MINOR, NIT). Do not "
    "restate the diff. End with a line 'Verdict: SHIP' or 'Verdict: FIX'."
)

common = """Task 0313: dark-theme contrast for the Pocket Conquest page, on a branch off
hermes/0310-painted-art @ ad7ecefc. Constraints: presentation only — no rules, engine,
bridge, art or movement changes (0312 owns movement semantics). Stephen's phone browser
renders the page in dark mode and his playtest screenshot showed the Nordhold HUD panel
washing out (light steel panel, dark text) with 'armies 3' nearly invisible, and the
'Nordhold techs / Ember Court techs' line dim.

Criteria:
1. Dark-scheme baseline reported (the measurement 0310 declared missing).
2. After the fix: 0 text boxes below 3:1 in dark scheme across the measured screens
   (splash, HUD/game turn 1, board mid-game, both capital falls), HUD included.
3. Light scheme: 0 boxes below 3:1, no screen's minimum worse than 0310's
   (splash 3.39, board 3.53, falls 4.69/4.03).
4. Page suites green (42/42/43); diff is page presentation only.
5. Proof staged: branch SHA, measurement logs, dark screenshots, reviewer verdict.

What the diff does:
- adds --gold-ink/--danger-ink text-safe colour variables (the --gold/--danger values stay
  for rules, borders, chips) and points the small gold/danger TEXT at them;
- re-tints the page's paper halo in dark scheme (it was a 55% white radial, never overridden,
  leaving a grey wash behind the scoreboard's middle column);
- gives the Nordhold panel a dark steel ground with light ink in dark scheme (it kept a LIGHT
  gradient while its ink had already gone navy: 1.33:1 on the army counters);
- raises the splash credit from .78 to .97 alpha (2.70:1 over the painting);
- puts the techs line on its own paper strip and lifts it above the capital-fall overlay
  (the fall painting covered it: dark ink on dark art, 1.66:1 in light scheme).

"""

user = common + """MEASUREMENTS (harness: screenshot the frame, then the same frame with every glyph
transparent; each text box's median background pixel from the transparent-glyph frame vs the
element's computed colour, alpha composited; WCAG ratio). 'extended' adds techbar/turnbox/
legend/log boxes to 0310's selector set.

""" + measured + """

DIFF:
""" + diff

body = json.dumps({
    "model": MODEL,
    "temperature": 0.2,
    "max_tokens": 8000,
    "messages": [{"role": "system", "content": system},
                 {"role": "user", "content": user + ("\n\nThis is pass 2: answer the previous "
                                                     "findings and re-issue a verdict." if PASS != "1" else "")}],
}).encode()

req = urllib.request.Request("https://integrate.api.nvidia.com/v1/chat/completions",
                             data=body, headers={"Authorization": "Bearer " + KEY,
                                                 "Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=600) as r:
    out = json.load(r)
print(out["choices"][0]["message"]["content"])
print("\n---\nmodel:", out.get("model"), "usage:", out.get("usage"))

#!/usr/bin/env python3
"""0315 peer-review pass via the NVIDIA substitute reviewer.

Copilot pane t17 is live but in `status: error` — its scrollback carries
"You have exceeded your monthly quota" / "You've used all your Copilot Free
chat requests for the month" (evidence: copilot-quota.txt). The card names the
NVIDIA nemotron substitute for that case; 0298–0310 and 0312–0314 used
nvidia/nemotron-3.5-lightning-30b-a3b, so that is the reviewer named in the
staged reply.

    /usr/bin/python3 review.py <pass>
"""
import json
import os
import sys
import urllib.request

PASS = sys.argv[1] if len(sys.argv) > 1 else "1"
MODEL = os.environ.get("REVIEW_MODEL", "nvidia/nemotron-3.5-lightning-30b-a3b")
KEY = ""
for line in open(os.path.expanduser("~/.hermes/.env")):
    if line.startswith("NVIDIA_API_KEY="):
        KEY = line.split("=", 1)[1].strip()
        break
assert KEY, "no NVIDIA_API_KEY"

D = "/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0315/"
diff = open(D + "review.diff").read()

system = (
    "You are a careful peer reviewer for a single-file HTML/CSS/JS game page. Review the diff "
    "against the stated criteria and report findings. Be concrete: name the selector, function or "
    "line, say why it is wrong, and give a severity (BLOCKER, MAJOR, MINOR, NIT). Do not restate "
    "the diff. Number the findings. End with a line 'Verdict: SHIP' or 'Verdict: FIX'. "
    "Be brief: no more than 150 words of preamble, then the findings. Do not deliberate at length."
)

common = """Task 0315: on the title screen, play a real splash beat (the full painted picture fades in
and holds, then the menu/title/tagline/buttons fade in over it slowly) on first entry per session;
any tap/key skips to the finished menu state; prefers-reduced-motion skips the fades; returning to
the menu shows the menu state directly without replaying the beat; the sequence must never block
input beyond the skip and the board must never flash behind it. The MENU (title screen, #/intro) is
home: every back/home control (in-game Menu, Play/Settings/Docs back) must land there, the flat
#/menu card screen retires, and #/menu redirects to the menu with no dead controls. Play, Settings
and Docs must be restyled into the painted register (same material language as the menu buttons and
board frame) with content, controls and order unchanged, and every text box on the menu and the
restyled screens must measure >= 3:1 in both colour schemes. Deep links (#/play, #/settings, #/docs,
#/game, share codes) must keep working, and a deep link to #/game must not be trapped behind the
splash. Branch base: hermes/0310-painted-art @ ad7ecefc, with 0312/0313/0314 merged in.

Constraints: navigation, sequence and presentation only — no rules, engine, bridge, movement or fog
changes; no new art.

Evidence already run on the page (all green): verify_splash.py (beat ordering, skip, reduced
motion, return no-replay, deep link, #/menu redirect, back buttons, in-game Menu, Continue, no dead
controls, no JS errors), verify_taps.py, verify_moved.py, verify_personality.py, and
measure_screens.py per-screen contrast minima (light intro 3.71 / play 4.87 / settings 4.97 /
docs 5.48; dark intro 3.71 / play 6.83 / settings 6.62 / docs 6.58), 390x844 with no horizontal
overflow (scrollWidth == innerWidth on all four screens in both schemes).

Review the diff below for defects the evidence would not catch.
"""

if PASS == "2":
    common += """
This is a second pass. The first pass is at review-pass1.md; report whether each of its findings is
now RESOLVED, still open, or was a false alarm, then give the verdict.
"""


def ask(prompt, max_tokens=12000):
    body = {
        "model": MODEL,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}],
        "temperature": 0.2,
        "max_tokens": max_tokens,
    }
    req = urllib.request.Request(
        "https://integrate.api.nvidia.com/v1/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=900) as r:
        d = json.load(r)
    return d["choices"][0]["message"]["content"], d.get("usage", {})


prior = ""
try:
    p = os.path.join(D, f"review-pass{int(PASS)-1}.md")
    if os.path.exists(p):
        prior = "\n---\nPREVIOUS PASS REVIEW:\n" + open(p).read()[:12000]
except Exception:
    prior = ""

text, usage = ask(common + prior + "\n---\nDIFF:\n" + diff)
print(text)
print("\n---\nmodel:", MODEL, "usage:", usage)

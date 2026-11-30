#!/usr/bin/env python3
"""0292b peer review pass 3: the FULL files, not just the diff.

Passes 1 and 2 were given only the diff, and both reported defects that the
surrounding functions refute (a missing check that is present three lines below
the hunk, a second resolve_attack call that does not exist). This pass hands the
reviewer the whole engine and the whole page so a finding has to survive the
actual code. Same substitute reviewer: NVIDIA Nemotron (Copilot pane t17 is in
status: error, monthly quota exceeded).
"""
import json, pathlib, sys, urllib.request

BASE = pathlib.Path("/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0292b")
MODEL = "nvidia/nemotron-3.5-lightning-30b-a3b"
ENGINE = pathlib.Path("/home/astroboy/cabin-play/pocket-conquest-bridge/pocket_conquest.py").read_text()
PROMPT = pathlib.Path("/home/astroboy/cabin-play/pocket-conquest-bridge/agent_core.py").read_text()
PAGE = pathlib.Path("/home/astroboy/cabin-play/pocket-conquest-page/index.html").read_text()

key = None
for line in pathlib.Path("/home/astroboy/.hermes/.env").read_text().splitlines():
    if line.startswith("NVIDIA_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")
if not key:
    sys.exit("no NVIDIA_API_KEY")

SPEC = """TASK 0292b — Pocket Conquest v1.1 tech tree (engine pocket_conquest.py, bridge prompt
agent_core.py, page index.html). You are the substitute reviewer for Copilot (its pane is out
of quota), so review as strictly as a second engineer would.

Spec:
- Flat tree, four techs, no prerequisites. At the START of your turn, before any stack moves or
  any army is built, you may research at most one tech and pay its cost immediately. Both sides
  may research. You may not research after moving or building.
- Smithing 10g: your stacks +1 attack in assaults. Fortification 10g: your stacks +1 defense.
  Logistics 15g: a stack may move up to 2 tiles, and a stack that moves 2 tiles cannot attack
  that turn (a 1-tile move attacks as normal). Banking 15g: each town you own pays +1 gold.
- Tech bonuses stack with relic bonuses on a tile (relic +2 and Smithing +1 is +3).
- Tech state is per side and visible; the page shows each side's techs and a research control.
- The bridge prompt carries the FULL rules plus the tech rules and the legal research moves; a
  bridge agent can research.
- No rule outside the tech tree changes. A v1.0 6x5 share code must still load unchanged.

Read the three files below. Report AT MOST five findings. A finding must cite the exact code
(quote it) and explain the concrete sequence of moves that produces the wrong result — if you
cannot name such a sequence, it is not a finding, so do not report it. Do not report style,
naming, CSS or magic numbers. Do not report a defect that the surrounding code already prevents;
quote the guard that prevents it if you considered one. Then one line: 'Verdict: SHIP' or
'Verdict: FIX'.
"""

body = {
    "model": MODEL,
    "messages": [
        {"role": "system", "content": "You are a strict, senior code reviewer. Findings only."},
        {"role": "user", "content": SPEC + "\n\n=== pocket_conquest.py ===\n" + ENGINE
         + "\n\n=== agent_core.py ===\n" + PROMPT
         + "\n\n=== index.html ===\n" + PAGE},
    ],
    "temperature": 0.1,
    "max_tokens": 8000,
    "chat_template_kwargs": {"enable_thinking": False},
}

req = urllib.request.Request(
    "https://integrate.api.nvidia.com/v1/chat/completions",
    data=json.dumps(body).encode(),
    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
)
with urllib.request.urlopen(req, timeout=900) as r:
    data = json.load(r)
msg = data["choices"][0]["message"]["content"]
usage = data.get("usage", {})
out = BASE / "review-pass3.md"
out.write_text(
    "# 0292b review pass 3 — substitute reviewer\n\n"
    f"Reviewer: NVIDIA `{MODEL}` (Copilot pane t17 was in `status: error`, monthly quota\n"
    "exceeded). Not a Copilot review.\n\n"
    "Input: the FULL `pocket_conquest.py`, `agent_core.py` and `pocket-conquest-page/index.html`,\n"
    "not just the diff — passes 1 and 2 saw only the diff and reported checks that the\n"
    "surrounding functions already perform.\n\n"
    f"Usage: {usage.get('prompt_tokens','?')} in / {usage.get('completion_tokens','?')} out.\n\n"
    f"---\n\n{msg}\n"
)
print(msg)
print("\nUSAGE:", usage)

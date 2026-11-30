#!/usr/bin/env python3
"""0292b peer review: independent model pass over the tech-tree diff.

Copilot pane t17 is in status: error (monthly quota exceeded, the same refusal
0282/0283/0292/0292a recorded), so this is the substitute reviewer: NVIDIA
Nemotron, the same substitution those tasks used. Writes review-pass<N>.md.
"""
import json, pathlib, subprocess, sys, urllib.request

BASE = pathlib.Path("/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0292b")
PASS = int(sys.argv[1]) if len(sys.argv) > 1 else 1
MODEL = "nvidia/nemotron-3.5-lightning-30b-a3b"
DIFF = subprocess.run(
    ["git", "-C", "/home/astroboy/cabin-play", "diff", "162af6a..HEAD",
     "--", "pocket-conquest-bridge/pocket_conquest.py",
     "pocket-conquest-bridge/agent_core.py", "pocket-conquest-page/index.html"],
    capture_output=True, text=True, check=True).stdout

key = None
for line in pathlib.Path("/home/astroboy/.hermes/.env").read_text().splitlines():
    if line.startswith("NVIDIA_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")
if not key:
    sys.exit("no NVIDIA_API_KEY")

SPEC = """TASK 0292b — Pocket Conquest v1.1 tech tree (engine, bridge prompt, page UI).

Implement a flat, four-tech tree, paper-playable, one research per turn as the turn's FIRST
action (before moving or building), cost paid immediately, both sides can research.

- Smithing (10g): your stacks +1 attack in assaults.
- Fortification (10g): your stacks +1 defense.
- Logistics (15g): your stacks may move up to 2 tiles in a turn; a stack that moves 2 tiles
  cannot attack that turn; a stack that moves 1 tile attacks as normal.
- Banking (15g): each town you own produces +1 gold per turn.
- Tech state is per side and visible; the page shows each side's techs and a research control.
- The bridge prompt must include the tech rules and the legal research actions, and the bridge
  agent must be able to research in a probe game. The prompt keeps the FULL rules.
- Tech bonuses stack with relic bonuses on a tile (relic +2 and Smithing +1 is +3).
- No rule outside the tech tree changes in this task.

The page is a second, self-contained implementation of the same rules as the Python engine and
must match it. A v1.0 share code must still load unchanged.

Review the diff below as a strict code reviewer. Look for: divergence between the Python engine
and the page JS, a rule the spec states that is not implemented or is implemented wrongly, a
bypass of "one research per turn / first action only", a way research can be done without gold
or twice, movement-range bugs (a two-tile move attacking, a two-tile move through a fight),
combat-bonus bugs, income bugs, anything that breaks a v1.0 game, JavaScript bugs, and any
change outside the task's scope. Do not praise. Be specific. Number every finding with a
severity from BLOCKER, MAJOR, MINOR, NIT and cite the code (function name or quoted line).
Report AT MOST six findings. Ignore CSS, styling, naming and magic numbers.
Then one line: 'Verdict: SHIP' or 'Verdict: FIX'.
"""

body = {
    "model": MODEL,
    "messages": [
        {"role": "system", "content": "You are a strict, senior code reviewer. Findings only."},
        {"role": "user", "content": SPEC + "\n\nDIFF:\n" + DIFF},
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
with urllib.request.urlopen(req, timeout=600) as r:
    data = json.load(r)
msg = data["choices"][0]["message"]["content"]
usage = data.get("usage", {})
out = BASE / f"review-pass{PASS}.md"
out.write_text(
    f"# 0292b review pass {PASS} — substitute reviewer\n\n"
    f"Reviewer: NVIDIA `{MODEL}` (Copilot pane t17 was in `status: error`, monthly quota\n"
    f"exceeded — the same refusal 0282/0283/0292/0292a recorded). Not a Copilot review.\n\n"
    f"Input: `git diff 162af6a..HEAD` of the engine, the bridge prompt and the page ({len(DIFF)}\n"
    f"bytes of diff) plus the task's spec.\n\n"
    f"Usage: {usage.get('prompt_tokens','?')} in / {usage.get('completion_tokens','?')} out.\n\n"
    f"---\n\n{msg}\n"
)
print(msg)
print("\nUSAGE:", usage)

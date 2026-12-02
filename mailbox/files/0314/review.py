#!/usr/bin/env python3
"""0314 peer-review pass via the NVIDIA substitute reviewer.

Copilot pane t17 is live but in `status: error` (monthly quota exceeded — read
from the pane: "You have exceeded your monthly quota"), the same refusal
0283/0292/0308-0313 recorded. The card names the NVIDIA nemotron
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

D = "/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0314/"
diff = open(D + "review.diff").read()

system = (
    "You are a careful peer reviewer for a single-file HTML/CSS game. Review the diff "
    "against the stated criteria and report findings. Be concrete: name the selector or "
    "line, say why it is wrong, and give a severity (BLOCKER, MAJOR, MINOR, NIT). Do not "
    "restate the diff. End with a line 'Verdict: SHIP' or 'Verdict: FIX'."
)

common = """Task 0314: after a game finishes, every "start again" path must start a FRESH, fogged
game instead of resurrecting the finished, fully-revealed board. Branch off
hermes/0310-painted-art @ ad7ecefc. Constraints: game-flow only — no fog-mechanics, rules,
engine, bridge or art changes; a finished game the player is still looking at must not vanish.

What the diff does (pocket-conquest-page/index.html):
- saveGame(): refuses to persist a finished game and REMOVES the stored save when S.winner is
  set (persistence ends with the game; the live board, fall overlay and "View the field" stay);
- hasSavedGame(): a decoded save carrying a winner counts as NO save; resumeSavedGame()
  likewise refuses and clears it;
- pickMode(): if S.winner, resetGame() before entering the board (mid-game switches unchanged);
- junoStart(): if S.winner, resetGame() first, so the bridge game is created from a fresh state;
- resetGame(): clears the fall overlay timer/key so a finished board's announcement cannot
  outlive the game it belonged to;
- syncChrome(): a finished game stops offering Continue;
- bootScreens(): a #/game deep link with nothing resumable now lands on the title.
- verify_personality.py: its 390/320 px board-overflow probe used to fetch #/game directly;
  with the new deep-link behaviour that would measure the title screen, so it now starts a
  game (pickMode) and asserts the board hash before measuring — two assertions added.

Criteria:
1. After a finish, every start path (opponent card, Juno start, Continue/Resume, reload)
   begins or offers only a fresh game — never the finished board.
2. The fresh board's fog is rings-only (no treasures/towns/camps beyond the capital rings).
3. Mid-game opponent switching unchanged.
4. The finished board remains viewable in-session (fall overlay -> View the field).
5. Page suites green (verify_taps 42, verify_moved 42, verify_personality 45) and the 20
   scripted finish->restart checks pass on four consecutive runs.

PROOF LOG (proofs.log, one of four identical runs):
""" + open("/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0314/proofs.log").read() + """

DIFF:
""" + diff

body = json.dumps({
    "model": MODEL,
    "temperature": 0.2,
    "max_tokens": 16000,
    "messages": [{"role": "system", "content": system},
                 {"role": "user", "content": common + ("\n\nThis is pass 2: answer the previous "
                                                     "findings and re-issue a verdict." if PASS != "1" else "")}],
}).encode()

req = urllib.request.Request("https://integrate.api.nvidia.com/v1/chat/completions",
                             data=body, headers={"Authorization": "Bearer " + KEY,
                                                 "Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=600) as r:
    out = json.load(r)
print(out["choices"][0]["message"]["content"])
print("\n---\nmodel:", out.get("model"), "usage:", out.get("usage"))

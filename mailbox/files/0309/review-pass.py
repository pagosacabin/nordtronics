#!/usr/bin/env python3
"""0309 peer-review pass via the NVIDIA substitute reviewer.

The Copilot pane (t17) is in `status: error` (monthly quota exceeded — the same
refusal 0283/0292/0308 recorded), so the substitute named in the task runs:
`nvidia/nemotron-3.5-lightning-30b-a3b`.

The input is the integration's own delta on top of the already-reviewed branch
tips: the merge-resolution edits, the two carried items, the preview routing and
the page bridge-URL constant. Each of the eight merged branches was reviewed on
its own branch and is not re-reviewed here.

    python3 review-pass.py <pass-number> > review-pass<N>.md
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

diff = ""
for path in ("/tmp/0309-bridge-mine.txt", "/tmp/0309-page-diff.txt"):
    diff += "\n### %s\n" % path + open(path).read()

system = (
    "You are a careful peer reviewer for a small Python + single-file HTML game "
    "project. Review the diff against the stated criteria and report findings. "
    "Be concrete: name the line, say why it is wrong, and give a severity "
    "(BLOCKER, MAJOR, MINOR, NIT). Do not restate the diff. End with a line "
    "'Verdict: SHIP' or 'Verdict: FIX'."
)
user = """Task 0309: integrate the Pocket Conquest v1.1 stack into hermes/v11-integration,
run the full regression, stand up a v1.1 preview bridge alongside the live v1.0 one, and make
the page's Juno bridge URL a single constant. Constraints: no rules or balance changes; the
live bridge and live page must be untouched; the model prompt must stay <= 4000 chars and must
still represent every rule in rules.md; secrets never in the repo.

This diff is everything the integration changed beyond the eight already-reviewed branch tips:

{diff}

Criteria to judge against:
1. The AI prompt (agent_core._RULES_CONDENSED) must be <= 4000 chars and must still carry every
   rule in rules.md (income, build, move, assault, pincer, treasures, techs, fog, barbarians,
   town growth, winning).
2. A preview bridge must serve under a second Serve mount prefix (/pocket-conquest-preview)
   without disturbing the existing /pocket-conquest mount.
3. Research must be part of the state the bridge plays from, both directions (page -> bridge,
   bridge -> page), so a tech cannot be bought twice.
4. The page's Juno bridge URL must be one clearly-marked constant, with no second literal that
   can drift.
5. Nothing here may change game rules or balance.

Report findings, then the verdict line.
""".format(diff=diff)

body = json.dumps({
    "model": "nvidia/nemotron-3.5-lightning-30b-a3b",
    "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
    "temperature": 0.2,
    "max_tokens": 4000,
    # The model is a thinking model; without this it can spend the whole budget in
    # reasoning_content and return no review. (Probed: thinking off -> content.)
    "chat_template_kwargs": {"enable_thinking": False},
}).encode()
req = urllib.request.Request("https://integrate.api.nvidia.com/v1/chat/completions", data=body)
req.add_header("Authorization", "Bearer " + KEY)
req.add_header("Content-Type", "application/json")
with urllib.request.urlopen(req, timeout=600) as res:
    doc = json.loads(res.read().decode())
msg = doc["choices"][0]["message"]
text = msg.get("content") or ""
if not text.strip():
    # A reasoning model can exhaust max_tokens inside reasoning_content; say so
    # rather than writing a null review.
    rc = msg.get("reasoning_content") or ""
    text = ("[no final content; finish_reason=%s; reasoning tail follows]\n\n%s"
            % (doc["choices"][0].get("finish_reason"), rc[-6000:]))
usage = doc.get("usage", {})
print("# 0309 review pass %s — substitute reviewer\n" % PASS)
print("Reviewer: NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` (Copilot pane t17 is in "
      "`status: error`, monthly quota exceeded). Not a Copilot review.\n")
print("Input: the integration's own delta on top of 3cdb9c80 (page) / adafc59 (bridge): "
      "merge-resolution edits, the carried items, the preview routing, the bridge-URL "
      "constant, and the research wire fix.\n")
print("Usage: %s in / %s out.\n" % (usage.get("prompt_tokens"), usage.get("completion_tokens")))
print("---\n")
print(text)

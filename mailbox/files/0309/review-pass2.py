#!/usr/bin/env python3
"""0309 peer-review pass 2: the complete prompt against rules.md, rule by rule.

Pass 1 raised one MAJOR (the trimmed prompt may have lost rules) but it was
reviewing diff fragments, where the Pincer sentence is cut mid-line. This pass
hands the reviewer the WHOLE rendered prompt (3921 chars) and the whole of
rules.md, and asks for a rule-by-rule completeness verdict.

    python3 review-pass2.py > review-pass2.md
"""

import json
import os
import sys
import urllib.request

KEY = ""
for line in open(os.path.expanduser("~/.hermes/.env")):
    if line.startswith("NVIDIA_API_KEY="):
        KEY = line.split("=", 1)[1].strip()
        break
assert KEY, "no NVIDIA_API_KEY"

prompt = open("/tmp/0309-prompt.txt").read()
rules = open("/tmp/0309-rules.md").read()

system = (
    "You are a meticulous rules auditor for a small board game. Compare a condensed "
    "prompt against the canonical rules. Report only rules that are genuinely missing "
    "or contradicted, with the exact rule and the exact prompt text (or its absence). "
    "Do not ask for wording changes; the bar is representation, not phrasing. End with "
    "'Verdict: SHIP' or 'Verdict: FIX'."
)
user = """Task 0309 criterion: the AI prompt must be <= 4000 characters AND must still carry every
rule in rules.md (income, build, move, assault, pincer, treasures, techs, fog, barbarians, town
growth, winning). It was trimmed from 4142 to 3921 chars; every rule must remain.

Canonical rules (pocket-conquest-bridge/rules.md):

{rules}

The rendered prompt ({length} chars):

{prompt}

Audit it:
1. State the prompt length and whether it is <= 4000.
2. Go through rules.md section by section and say, for each rule, whether the prompt carries it
   (quote the prompt phrase) or does not (then quote the rule).
3. List ONLY the rules that are genuinely absent or contradicted. If there are none, say
   "No rule is missing." Barbarian-side properties that no player can choose (never builds,
   never researches, never takes income, never fights itself) count as represented by the
   engine, not by the prompt; say if you disagree.
4. Verdict line.
""".format(rules=rules, prompt=prompt, length=len(prompt))

body = json.dumps({
    "model": "nvidia/nemotron-3.5-lightning-30b-a3b",
    "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
    "temperature": 0.1,
    "max_tokens": 4000,
    "chat_template_kwargs": {"enable_thinking": False},
}).encode()
req = urllib.request.Request("https://integrate.api.nvidia.com/v1/chat/completions", data=body)
req.add_header("Authorization", "Bearer " + KEY)
req.add_header("Content-Type", "application/json")
with urllib.request.urlopen(req, timeout=600) as res:
    doc = json.loads(res.read().decode())
msg = doc["choices"][0]["message"]
text = msg.get("content") or ""
usage = doc.get("usage", {})
print("# 0309 review pass 2 — substitute reviewer, prompt vs rules.md\n")
print("Reviewer: NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` (Copilot pane t17 is in "
      "`status: error`, monthly quota exceeded). Not a Copilot review.\n")
print("Input: the whole rendered prompt (3921 chars) and the whole of rules.md; pass 1's MAJOR "
      "was raised against diff fragments, where the Pincer sentence is cut mid-line.\n")
print("Usage: %s in / %s out.\n" % (usage.get("prompt_tokens"), usage.get("completion_tokens")))
print("---\n")
print(text)

# 0303 — review disposition (Copilot unavailable; substitute named)

## Copilot lane

Copilot was asked first, as the card's Assignment names it (open lane, generic review).
It could not take a turn: herdr-core pane `t17` (`copilot-main`) is in status `error`, the
same monthly-quota refusal 0283/0292 recorded, read from `hc ls`:

```
{"address":"t17","agent":"copilot","name":"copilot-main","state":"live","status":"error","turn":342}
```

No prompt was sent to it. Newton was not used either, and that was checked live this run rather than assumed:
`agy -p '/usage'` answers one line here —

```
Gemini Models	Weekly Limit Remaining	5%	2026-12-08T10:22:56Z
```

— 5 % left is under the routing rule's 20 % switch point, and the Claude/GPT pool line did not
print at all, so the software reviewer was not a live option for a page-only diff.

## Substitute

Reviewer: **NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b`** via
`integrate.api.nvidia.com/v1/chat/completions`, `chat_template_kwargs.enable_thinking=false`,
same route 0298/0301 used for a substitute.

- Prompt: `review-prompt.txt` — the full branch diff, the card's six success criteria verbatim,
  the canonical v1.1 rules inline (so the reviewer cannot pass a docs contradiction it cannot
  see), the Playwright harness log, and the function-by-function invariance check.
- Raw output: `review-nemotron.md`. Usage object: prompt 14,421 / completion 440 /
  total 14,861, `reasoning_tokens: 0`.

Verdict returned: **SHIP**, no findings. It restated the evidence rather than finding anything,
which is weak evidence on its own — so the risk it does not cover was probed directly and is
recorded in `edge.log`: unknown hash, a direct `#/game` link, focusability of hidden screens,
ten rapid round trips, and a share-link reload. All pass. The one defect this run found and
fixed *before* the commit is declared in the staged reply's notes (a malformed share link
landed on Play with its error written into a hidden panel; there is now a visible `#shareStatus`
line on the Play screen, and the harness asserts it).

The aesthetic judgement — does it read like a game box rather than a tool — is Stephen's and
Bethany's at the playtest gate; this tick can only measure geometry (`430 px`/`360 px`: no
horizontal scroll, no clipped text, every tap target >= 36 px).

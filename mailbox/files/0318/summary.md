# 0318 — occupied towns do not grow militia; the both-defenders sentence

Branch `hermes/0318-barbarian-town-growth` off `hermes/0315-splash-home` @ `2b1617d1`.
Tip: `6ad8f6d`.

| File | What it holds |
|---|---|
| `engine-proofs.txt` | both `--selftest`s, the 0318 engine regression proof, and the existing engine proofs (`proof_techs`, `proof_v11_fog`, `proof_v11_board`, `proof_split_stacks`, `proof_treasures`) |
| `page-proofs.txt` | the 0318 page regression proof (Chromium, real page) plus `verify_taps`, `verify_moved`, `verify_personality`, `verify_splash` |
| `surfaces.txt` | the canonical sentence as written on each of the four surfaces, with the measured prompt/rules lengths |
| `proof_0318_engine.py`, `proof_0318_page.py` | the two regression harnesses |
| `copilot-review-t17.txt` | the review pane transcript (verdict SHIP; see the caveat in the reply — it read the diff and the proof scripts, not the branch files) |

Measured:

- page: held town militia 0 across ply 3/6/9 while a free town grows 2 -> 3 -> 4; after the
  barbarians are destroyed it regrows 0 -> 1 -> 2.
- engine: co-occupied town (militia 2 + barbarians 2) — 300/300 strong-attacker runs captured
  with both groups cleared, 3/300 one-army runs captured and also cleared both; no owned tile
  ever carried barbarians; `normalise_position` accepted every outcome; an occupied town stayed
  at 2 militia across three END ticks.
- prompt budget: initial-position bridge prompt 3901 chars, the widest proof scenario
  (`proof_techs.rich_position`) 3997 — both under the 4000 cap; the page's `statePayload`
  rules string measured in the browser at 2851 chars.

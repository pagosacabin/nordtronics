---
task_id: '0356'
status: verified
iteration: 2
proof:
  branch: main
  sha: 1921450ec79c86349a5688b9407b99d4b9795db1
  run: https://github.com/pagosacabin/nordtronics/actions/runs/47399570163
  files:
  - mailbox/files/0356/README.md
  - mailbox/files/0356/version-and-plugin.txt
  - mailbox/files/0356/delegation-config-show.txt
  - mailbox/files/0356/delegation-section.before.yaml
  - mailbox/files/0356/delegation-section.after.yaml
  - mailbox/files/0356/delegation-config.diff
  - mailbox/files/0356/config-comment-preservation.txt
  - mailbox/files/0356/api-key-grep.txt
  - mailbox/files/0356/route-schema.txt
  - mailbox/files/0356/configure_routes.py
  - mailbox/files/0356/fast-run.log
  - mailbox/files/0356/deep-run.log
  - mailbox/files/0356/usage-fast.json
  - mailbox/files/0356/usage-deep.json
  - mailbox/files/0356/usage-records.json
  - mailbox/files/0356/pump.py
  - mailbox/staged/0356-advanced-delegation-routes.md
  applied_to:
  - /home/astroboy/.hermes/config.yaml (delegation.backend=model_map; delegation.backends.model_map.options=[fast,deep];
    delegation.backends.model_map.default=fast)
cost:
  model: deepseek-flash
  api_calls: 82
  input_tokens: 8398887
  input_cache_hit_tokens: 8297472
  input_cache_miss_tokens: 70191
  output_tokens: 31224
  total_tokens: 8398887
  search_requests: 0
  rate_window: off-peak
  rates_used: $0.15/M input miss, $0.003/M input hit, $0.60/M output
  cost_usd: 0.054155
  delegation_spend_usd: 0.041271
  notes: worker session usage to the staging commit; delegation_spend is the two test delegations plus
    their parent one-shots (0.002428+0.003799 fast, 0.034740+0.004379 deep), billed separately from the
    worker session
notes: 'Host-only task: no repository code changed. Backend moved today (reflog a428f534 -> a6d60eda at
  08:58:12 MST by the Desktop update); Hermes v0.23.6; advanced-delegation 1.2.0 enabled. Configured delegation.backend=model_map
  with fast->deepseek-flash and deep->deepseek-v4-pro via the plugin''s own store API (no non-interactive
  CLI exists), provider: form only, comment count 46->46, diff is the one added block. Two fresh hermes
  -z delegations: trivial one ran fast/deepseek-flash ($0.002428), hard review ran deep/deepseek-v4-pro
  ($0.034740); both costs recompute exactly from the stated rates. Declared: the fast delegation picked
  no option and took the mode default; the deep one set option=deep explicitly. proof.sha is the evidence
  commit (1921450) -- the only later commit on main is this staging transition. run is the Website Check
  on 1921450: it is the only workflow that triggers on a main push and it does not exercise a config change,
  so it evidences the commit, not the deliverable.'
---

# 0356 — Advanced-delegation model routes: fast/deep, proven by usage

**Status: staged.** Host-only task: the default profile's `delegation` settings changed; no
repository code changed. Evidence in `../files/0356/` (index in its `README.md`).

## 1. Version + plugin state (reported first)

| Question | Answer | Evidence |
|---|---|---|
| Installed Hermes (CLI and backend) | **v0.23.6** (2026.9.24), stable, git install, local `a6d60eda2aa6`, Python 3.14.9 | `files/0356/version-and-plugin.txt` |
| Did the Desktop update move the backend? | **Yes.** `git reflog` shows `a428f5344f7 → a6d60eda2aa6` checked out at **2026-12-04 08:58:12 MST**, and `apps/desktop/dist` was rebuilt 08:58–09:00 the same morning. The backend had been on `a428f534` (v0.23.5 tree) since 2026-11-30. | same file |
| Plugin installed and enabled? | **Yes** — `advanced-delegation` **1.2.0**, status `enabled`, source `catalog:official@610da681`; `requires_hermes: ">=0.22.5"`, satisfied. | same file |
| Delegation config before this task | `Delegation mode: Default (delegation.backend: default)` — no routes at all, so every subagent ran the parent model (DeepSeek Flash). | `files/0356/delegation-config-show.txt`, `delegation-section.before.yaml` |

One pre-existing condition, declared and untouched: `~/.hermes/hermes-agent` has a local
modification to `tools/tts_tool.py` (unrelated to delegation; not mine, not reverted).

## 2. Configured routes (staged)

```yaml
delegation:
  backend: model_map
  backends:
    model_map:
      options:
        - name: fast
          description: 'routine work: file ops, sweeps, formatting, simple edits'
          provider: deepseek
          model: deepseek-flash
        - name: deep
          description: 'hard reasoning: debugging, design trade-offs, code review'
          provider: deepseek
          model: deepseek-v4-pro
      default: fast
```

- `hermes delegation config --show` now prints: `Delegation mode: Model routes (2), default: fast`
  with the two routes (`files/0356/delegation-config-show.txt`).
- Credentials: **`provider:` form only** — no `api_key` value anywhere in config.yaml
  (`files/0356/api-key-grep.txt`; the only `api_key` hits are `*_API_KEY` names inside comments).
- Nothing else changed: the full config diff is that one added block
  (`files/0356/delegation-config.diff`), and the comment-line count is **46 before / 46 after**
  (`files/0356/config-comment-preservation.txt`).
- The schema the model actually receives exposes exactly `enum: [fast, deep]` with those two
  descriptions (`files/0356/route-schema.txt`).
- Profile routes and Daybreak: **not configured**, as instructed.

## 3. Two delegations, two different models

Both from fresh `hermes -z` sessions in the default profile (`HERMES_HOME=~/.hermes`), each
calling the real `delegate_task` tool.

### fast — trivial (summarise a 4-line file)

The agent delegated with **no `option` field**, so the task took the mode's default route. Result:

```
route: {"backend":"model_map","label":"fast","provider":"deepseek",
        "model":"deepseek-flash","reasoning_effort":"medium","service_tier":"normal"}
model: deepseek-flash   tokens {input 30594, output 193}   cost $0.002428
```

**Declared nuance:** the agent did not *name* `fast`; it omitted the field and the default
delivered the fast route. So this proves the default resolves to Flash, not that the model reasons
its way to the cheap route on easy work. `files/0356/fast-run.log`, `usage-records.json`.

### deep — genuinely hard (correctness review of a 46-line asyncio buffer)

The agent set **`"option": "deep"`** explicitly (visible in the stored tool call). Result:

```
route: {"backend":"model_map","label":"deep","provider":"deepseek",
        "model":"deepseek-v4-pro","reasoning_effort":"medium","service_tier":"normal"}
model: deepseek-v4-pro  tokens {input 59692, output 11259}  cost $0.03474
```

The review found eight real defects in `files/0356/pump.py`, e.g. the lock held across an untimed
`await publish()` (one hung transport blocks every submitter), `except ConnectionError` missing
`TimeoutError`/`CancelledError` so a drained batch is lost uncounted, requeue appending failed
samples *behind* newer ones (FIFO break, and `deque(maxlen)` then silently evicts the new ones),
`_last` only updated on success à retry storm at the 10 ms drain cadence, and no final flush so the
tail is never published. Full text: `files/0356/deep-run.log`.

## 4. Cost per delegation

Rates used (DeepSeek off-peak USD, from `agent/usage_pricing.py` snapshot
`deepseek-pricing-2026-09-10`; every call ran 18:32–18:35 UTC Friday, outside the peak windows):

| Model | input miss /M | input hit /M | output /M |
|---|---|---|---|
| deepseek-flash | $0.15 | $0.003 | $0.60 |
| deepseek-v4-pro | $0.66 | $0.022 | $1.98 |

| Delegation | Model | miss | hit | output | USD (reported) | USD (recomputed) |
|---|---|---|---|---|---|---|
| fast | deepseek-flash | 15,106 | 15,488 | 193 | 0.002428164 | 0.002428164 |
| deep | deepseek-v4-pro | 17,452 | 42,240 | 11,259 | 0.034740420 | 0.034740420 |

Parent-session overhead (the delegating Flash session itself): fast $0.003799, deep $0.004379.
Direction as expected: **deep costs ~14x fast per delegation on these tasks**, both completed
correctly. Machine-readable records: `files/0356/usage-records.json`.

## 5. Left live — how Stephen changes it

Routes stay on. `hermes delegation config` (interactive editor: switch mode, add/edit/delete
routes) or in a chat `/delegation` to switch modes, `/delegation default` to go back to the
built-in single-model behaviour from the next session.

## 6. Declared corrections and deviations

1. **`hermes delegation config` has no non-interactive route flags** (`--help` offers only
   `--show`), so the routes were written through the plugin's own store API
   (`store.save_routes` / `store.set_mode`, i.e. Hermes `update_user_config`) — the same writer
   the CLI editor uses — with a hard assertion that the target is
   `/home/astroboy/.hermes/config.yaml` (the default profile). Script staged:
   `files/0356/configure_routes.py`.
2. **A `default` is required by the editor path**, so `default: fast` was set. Consequence:
   tasks that name no route run Flash, which is exactly what the parent already used.
3. **The "agent picks fast" expectation was met only implicitly** (see §3) — reported as data,
   not as a clean pick.
4. Both delegations were driven through `hermes -z` one-shot sessions, not an interactive chat,
   because this task ran from a cron tick. Platform is `cli`, so the daybreak/gateway session
   restrictions do not apply; no other change was made to enable it.
5. Model names were verified against the live provider before configuring:
   `GET https://api.deepseek.com/v1/models` → `['deepseek-flash', 'deepseek-v4-pro']`.
6. No new providers, keys or spending beyond the two test delegations.


## JUNO CLOSURE (2026-12-04)

Verified: config diff is the single delegation block (comments 46/46 preserved, provider: form only, no api_key value); usage records show fast/deepseek-flash $0.002428 and deep/deepseek-v4-pro $0.034740, recomputing exactly at stated rates; Website Check run 47399570163 green at proof.sha 1921450. Declared nuance accepted: the trivial delegation omitted the option and took the fast default, while the hard review explicitly set option=deep — routes resolve to different models at different costs, and the hard task drew the deep pick. Version answer accepted: v0.23.6 live; Stephen's Desktop update moved the backend at 08:58 MST (reflog a428f534->a6d60eda). Routes left live. Closed.

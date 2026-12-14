---
task_id: "0415"
status: staged
iteration: 2
expect-reply-within: 6h
proof:
  - branch: "main"
    sha: "05f6129"
    run: "none"
    why: >-
      Spike task; no repository source changed (the work ran on the laptop and on
      Kaggle). The "no run" is earned by enumeration: the repo's workflows are
      android-build.yml (push.branches: [android-toolchain-setup]),
      android-companion-v0.yml (branch allow-list + android/companion-v0/** paths),
      backend.yml (paths: backend/**), detection-sim.yml (paths: python/detection-sim/**),
      platformio.yml (paths: firmware/{tank-monitor,node-v1,wildfire-node-v1}/**,
      python/detection-sim/**) and website-check.yml (push.branches: [main], no paths
      filter). None reads mailbox/** or ~/.hermes/**, so this push starts at most
      Website Check, which validates site HTML/links and is not evidence for a Kaggle
      spike.
  - files:
      - "mailbox/files/0415/summary.txt"
      - "mailbox/files/0415/results.csv"
      - "mailbox/files/0415/pc-mirror-sim-0415.log"
      - "mailbox/files/0415/quota.txt"
    why: >-
      Verbatim outputs retrieved from the Kaggle kernel run (summary, per-game results,
      kernel log) plus the quota read-backs before and after the CPU run, quoted under
      mailbox/files/0415/ so the run is reviewable from origin without Kaggle access.
  - kernel:
      - ref: "stephennordlund/pc-mirror-sim-0415"
        url: "https://www.kaggle.com/code/stephennordlund/pc-mirror-sim-0415"
        status: "COMPLETE"
        accelerator: "none (CPU script kernel, internet disabled, private)"
    why: >-
      The proof job itself: a private Kaggle script kernel running the Pocket Conquest
      engine (inlined from cabin-play pocket-conquest-bridge/pocket_conquest.py) over
      300 mirror games, seeds 1000-1299.
notes: "STAGED 2026-12-14 by worker-B (infra lane). Provider openrouter; model_router selected liquid/lfm-3-1.7b:free (fallback=false, ledger acct-d00fe396af63:2026-12-14 at 1/1000, budget_guard reasoning_active min_max_tokens=1024). Requests: 1 model_router refresh/selection; token usage counts unknown (harness exposes no per-call usage to the worker; free tier, $0). Stalls: model_router initially failed with no OPENROUTER_API_KEY in the worker env — resolved by sourcing ~/.hermes/.env (env gap, not a roster failure). Outcome: CLI authenticated, quota read, one CPU kernel job COMPLETE with output retrieved; zero GPU/TPU quota burned. Deviations declared in the body: (a) the engine's uniform-random mirror almost never finishes a game, so the sim uses a greedy heuristic bot on both sides driving the unmodified engine; (b) the engine is inlined into the kernel script rather than mounted as a dataset. The Kaggle token was read into an env var only; it appears in no repo file, task file, staged reply, or committed log."
cost:
  model: openrouter/free
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "OpenRouter :free tier ($0); model_router selection recorded in notes"
  cost_usd: unknown
---

# 0415 — Kaggle free-compute spike: result

## Result (plain summary)

Kaggle's free compute works end-to-end from this laptop with the staged token.
`kaggle` CLI 2.2.5 authenticated, `kaggle quota` read back GPU 30.00h/week and
TPU 20.00h/week (both untouched), and a real 300-game Pocket Conquest mirror sim
ran to completion as a private CPU kernel on Kaggle with its output retrieved.
**Verdict: yes, worth wiring in as a batch crunch box for unattended CPU sims**
(and later GPU/TPU batch jobs) — its value is parallel/off-box throughput, not
speed: in this test a Kaggle CPU core ran the identical sim about 2x slower than
this laptop. No repo file was committed (this staged reply and the evidence
under `mailbox/files/0415/` are the only writes), no accelerator quota was
burned, and the token appears nowhere in this reply or the committed evidence.

## CLI and quota

- Installed: `pip3 install --upgrade 'kaggle>=1.8.0'` into the system Python
  3.14 site-packages → **Kaggle CLI 2.2.5** (kagglesdk 0.1.39). Meets the
  >= 1.8.0 requirement for the new API tokens.
- Auth: token read from `/home/astroboy/.hermes/kaggle-token.txt` into the
  `KAGGLE_API_TOKEN` environment variable only — never copied into any file,
  never printed (only its length, 37 chars, was echoed once during setup).
  `kaggle config view` confirms username `stephennordlund`, auth_method
  `ACCESS_TOKEN`.
- `kaggle quota` **before** the run (2026-12-14 ~08:58 MST):

  ```
  resource  used   remaining  total   refreshAt
  --------  -----  ---------  ------  -------------------------
  GPU       0.00h  30.00h     30.00h  2026-12-19T00:00:00+00:00
  TPU       0.00h  20.00h     20.00h  2026-12-19T00:00:00+00:00
  ```

- `kaggle quota` **after** the run: identical (GPU 0.00 used / 30.00 remaining,
  TPU 0.00 / 20.00) — the CPU kernel burned no accelerator quota, as designed.
  Both read-backs are quoted verbatim in `mailbox/files/0415/quota.txt`.

## The proof job

- Kernel: **stephennordlund/pc-mirror-sim-0415** —
  https://www.kaggle.com/code/stephennordlund/pc-mirror-sim-0415 — status
  COMPLETE. Configuration: script kernel, CPU only (`enable_gpu: false`,
  `enable_tpu: false`), private, internet disabled. Pushed with
  `kaggle kernels push`; no queue wait observed (first status poll already
  RUNNING).
- Payload: one self-contained 97,528-byte script — the cabin-play engine
  `pocket-conquest-bridge/pocket_conquest.py` inlined verbatim (its
  `__main__` guard only runs the selftest under `--selftest`, so it is inert)
  plus a thin driver. Inlining instead of a dataset mount kept it one file;
  it worked first try.
- Sim: 300 mirror games, seeds 1000–1299, 3000-ply cap, both sides driven by
  the same greedy heuristic bot over the engine's legal-move grammar
  (prefer capital capture > overwhelming attacks > favourable attacks >
  town/treasure takes > building > tech > END; random tie-break).

### Deviation (declared): greedy bot, not `random_legal`

The engine's built-in `random_legal` (uniform random legal move) was tried
first locally: 48 of 50 games hit a 2000-ply cap unfinished — random play
essentially never captures a capital, so "random vs random" produces no
balance signal. The greedy bot above (identical code both sides, so any
asymmetry is move order/setup, not strategy) finishes ~91% of games. This is
a spike-grade mirror, not a balance ruling.

### Results (verbatim from `mailbox/files/0415/summary.txt`)

```
games=300 seeds=1000..1299 max_plies=3000
S_wins=171 R_wins=103 unfinished=26
S_win_rate_decided=0.624 (171/274)
first_player_edge_pp=+24.8
avg_plies=1653.2 max_plies_seen=3000
wall_seconds=713.13 games_per_sec=0.4
```

S moves first (R's compensation is +1 starting army, 4 vs 3 per the rules
text). A +24.8pp first-player edge under identical greedy bots is big enough
to be worth a look with the real bot personalities (proof_0359 family) before
touching any compensation — flagging, not concluding.

### Timing: Kaggle vs local

| Run | Games | Wall | Rate |
|---|---|---|---|
| This laptop (local, measured n=50, seeds 1000–1049) | 50 | 56.6s | 0.88 games/s |
| Kaggle CPU kernel (full run) | 300 | 713.1s | 0.42 games/s |

Same code, same seeds (the local 50 are a subset of the Kaggle 300): Kaggle's
CPU core is ~2.1x slower per game here. Extrapolated local 300 ≈ 340s vs
Kaggle's measured 713s. Per-game results (seed, winner, plies) are in
`mailbox/files/0415/results.csv` (301 lines including header) and the kernel
log is `mailbox/files/0415/pc-mirror-sim-0415.log`.

## Friction (what would bite an unattended crew job)

1. **Auth is clean, with one trap**: `KAGGLE_API_TOKEN` env var works directly
   with the new token format — no `kaggle.json` step needed. But the worker
   env does not carry it by default (I sourced it per-command from the staged
   token file). A crew job must put the env var (not the token) in its runner
   config; never let the token land in a committed file.
2. **No queue wait, no idle surprises**: push → RUNNING immediately; a 12-minute
   CPU kernel ran start-to-finish with no session/idle behaviour in evidence
   (script kernels are batch, not interactive sessions — the 12h/9h session
   caps from the research apply to interactive notebook sessions, so a
   CPU batch job is the safe shape for unattended work).
3. **Speed: slower per core than the laptop** (~0.42 vs ~0.88 games/s). Kaggle
   wins on throughput only via parallelism (N kernels / one kernel with
   multiprocessing) and off-box availability, plus real GPU/TPU headroom for
   future jobs. Do not budget a single CPU kernel as a speed-up.
4. **Status/logs**: `kaggle kernels status` polls fine; `kaggle kernels logs`
   returned nothing usable mid-run (log landed with the output). Poll status,
   fetch output at COMPLETE — `kaggle kernels output` retrieved summary,
   results.csv and the log in ~2s.
5. **Script → notebook auto-conversion**: Kaggle wraps script kernels in a
   notebook conversion step (~7s tail, two harmless mistune SyntaxWarnings in
   the log). Cosmetic only.
6. **Inlining works**: a 97KB single-file script (engine + driver) pushed,
   ran and exited clean with internet disabled. Dataset mounts would only be
   needed for data too big to inline reasonably.
7. **Quota accounting is honest and visible**: `kaggle quota` shows used/
   remaining per accelerator with the refresh instant — easy for a crew
   runner to self-check before burning GPU/TPU hours.

## Verdict

Wire it in as the crew's batch crunch box, in this order:

1. **CPU batch sims now** — the proven path above. Best fit: balance audits,
   regression sweeps, generation audits (cf. 0420's 200-map Kaggle audit,
   filed today — this spike is its green light). Run N parallel private CPU
   kernels or one kernel using all cores; budget ~0.4 games/s/core for the
   Pocket Conquest engine, not laptop rates.
2. **GPU jobs later, deliberately** — 30h/week T4 is real money-equivalent
   compute, but this spike intentionally burned none. First GPU job should be
   a small timed probe (e.g. one kernel with `enable_gpu: true`) before any
   crew routine depends on it.
3. **TPU: skip** until Stephen does the Persona identity check (per the task
   constraints) — 20h/week sits unused until then, which costs nothing.
4. **Kaggle MCP extension for Antigravity/VS Code**: not installed (per the
   task constraint); the plain CLI path proved sufficient, so treat the MCP
   as an optional convenience layer, not a prerequisite.

## What was not done

- No TPU identity verification, no paid anything, no account changes.
- No Kaggle MCP extension installed into Antigravity (possible next step only).
- No repository code committed: the driver and kernel folder live in the
  worker scratch dir; the only durable artifacts are the kernel itself and
  the verbatim evidence under `mailbox/files/0415/`.
- The `+24.8pp` first-player figure is a greedy-bot mirror result (see the
  declared deviation) — a prompt to re-run with the real bot personalities,
  not a balance change recommendation.

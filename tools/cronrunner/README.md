# Cronrunner Split Worker Package (Task 0412)

This package splits the `cronrunner` mailbox worker into two parallel jobs so long builds on **worker-A** do not starve the queue while **worker-B** drains concurrent tasks on OpenRouter's free tool-capable model tier.

## Architecture & Worker Roles

- **worker-A (unchanged)**:
  - Existing jobs: `c0be50a686c6` (`Mailbox worker (DeepSeek) Mon-Thu`, `*/15 * * * 1-4`), `7aff6948c2c1` (`Mailbox worker (DeepSeek) Fri`, `*/15 * * * 5`), plus weekend jobs `8b1c9e1323c5` / `5c1532977f15`.
  - **Keeps `deepseek-flash`** (`provider: deepseek`, `stale_timeout_seconds: 300`).
  - Cost guard (`PEAK:` off-peak check) and wake gate (`mailbox-changed.sh`) remain completely unchanged.

- **worker-B (`jobs-worker-b.json`, id `b2e4c8a19d0b`)**:
  - Runs on the same 15-minute weekday schedule family (`*/15 * * * 1-5`), sharing `mailbox-changed.sh` (`PROTOCOL:` + `PEAK:` + `$0` wake gate) so cost guard and idle-tick behavior are identical.
  - Configured with `provider: "openrouter"` and `model: "openrouter/free"` (zero-cost dynamic bootstrap; never pins a single `:free` model as the only option).
  - Uses `claim_task.sh` for race-safe `mailbox/inbox/` -> `mailbox/active/` claiming with `index.lock` retries/backoff and automatic re-listing if another worker takes the task first.
  - Uses `model_router.py --workload worker-b` to fetch the live OpenRouter `:free` tool-capable roster at worker start, rotate deterministically per task ID across the roster, and emit a ready-to-send payload with an ordered `models` fallback array plus `provider: {require_parameters: true, data_collection: deny}`.
  - Reads the live `GET /api/v1/key` free counter (`free_model_daily_requests.remaining`) as the authority. When it reaches 0 (or the per-account UTC ledger ceiling is reached), routes to `deepseek` / `deepseek-flash` for the remainder of that UTC day and resets at the next UTC day. A failed key call keeps the last cached reading, and no path routes toward a paid model.

## OpenRouter Controls (Stephen, Dec 11 14:43 MST)

Hard rule: the **$10 account credit is never spent**. It only unlocks the 1000-request/day free tier.

- **Per-workload keys**: see the table below. Keys are never printed, logged, or persisted; if no key resolves, the CLI fails closed. The dedicated variables do not exist yet, so today every workload uses the shared `OPENROUTER_API_KEY` fallback.
- **Request shape**: `model_router.py` now returns a `request` object built by `build_request_payload()`:
  - an ordered `models` array (chosen model first, then the rest of the live `:free` roster) instead of a single `model`
  - `provider: {"require_parameters": true, "data_collection": "deny"}`
  - Pass this object straight through to the worker's OpenRouter call.
- **Live daily counter**: `GET https://openrouter.ai/api/v1/key` supplies `free_model_daily_requests.{used,limit,remaining}` and `effective_budget`. `remaining` is the authority; a 0 value routes the rest of that UTC day to `deepseek` / `deepseek-flash`. The last good reading is cached in router state, and a failed call keeps the cached state rather than moving to a paid model.
- **Never paid**: `build_request_payload()` / `assert_payload_free()` reject any model whose id is not `:free` or whose known pricing is non-zero before a payload can be sent. There is no top-up code path.

## Empty-Completion Guard (Addendum: Reasoning Models)

Live verification showed that reasoning-capable `:free` models can share identical OpenRouter metadata flags (`reasoning.default_enabled: true`, `mandatory: false`) yet behave differently under tight token limits:
- `nvidia/nemotron-3-ultra-550b-a55b:free` returned `"PRIMARY_OK"` cleanly.
- `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` spent its `max_tokens=50` budget on reasoning and returned `finish_reason=length` with empty `content`.

**Design choice — option (c) runtime empty-completion retry + option (b) metadata `budget_guard` hints (rather than option (a) blind metadata exclusion):**
- Why not (a) alone: `nvidia/nemotron-3-ultra-550b-a55b:free` itself carries `reasoning.default_enabled: true` in OpenRouter's live `/api/v1/models` metadata, so filtering out all reasoning-enabled models would wrongly drop verified working models.
- How (c) + (b) works in `model_router.py`:
  1. `select_model` attaches a `budget_guard` object derived from the model's `reasoning` metadata (`min_max_tokens: 1024`, plus `recommended_reasoning_effort` when supported) so callers reserve output budget above reasoning tokens.
  2. `is_empty_completion(response)` detects turns with empty/whitespace `content` and no `tool_calls`.
  3. `run_with_empty_retry(...)` (and CLI `--exclude <model> --max-empty-retries 2`) automatically re-selects a **different** model from the roster on an empty completion, bounded to **2 retries** (max 3 attempts, falling back to `deepseek`/`deepseek-flash` if exhausted), and **counts every attempt** in the per-account UTC daily ledger.

## Files

- `tools/cronrunner/model_router.py` — per-workload API-key resolution, live OpenRouter `:free` + `tools` roster fetcher, paid-model guard, `models`-array request builder, deterministic per-task rotation with persisted cursor/counts, live `/api/v1/key` free-counter authority plus per-account UTC ledger, with `deepseek` / `deepseek-flash` fallback.
- `tools/cronrunner/claim_task.sh` — race-safe `git mv` + pathspec `git commit` claimer with `index.lock` retry/backoff and candidate re-listing.
- `tools/cronrunner/jobs-worker-b.json` — `cronrunner` job definition for `worker-B`.
- `tools/cronrunner/test_cronrunner.py` — standalone `python3` test suite (stdlib only, no pip installs).

## Per-Workload API Keys (OpenRouter Controls Addendum, Dec 11 2026)

`model_router.py` resolves the API key per workload via a new `--workload` argument:

| `--workload` value | Primary env var                  | Fallback             |
|--------------------|----------------------------------|----------------------|
| `interactive`      | `OPENROUTER_API_KEY_INTERACTIVE` | `OPENROUTER_API_KEY` |
| `worker-b`         | `OPENROUTER_API_KEY_WORKER_B`    | `OPENROUTER_API_KEY` |
| `opencode`         | `OPENROUTER_API_KEY_OPENCODE`    | `OPENROUTER_API_KEY` |
| `default`          | —                                | `OPENROUTER_API_KEY` |

- Keys are **never printed, logged, or persisted**.
- If no key resolves, the router **fails closed** with a clear error.
- The dedicated per-workload keys (`*_INTERACTIVE`, `*_WORKER_B`, `*_OPENCODE`) do not exist yet; they must be created in the OpenRouter dashboard with a **$0 limit**. The code works correctly today with only the single shared `OPENROUTER_API_KEY`.

## Exact Install Steps (for Hermes)

Prerequisites:
- `OPENROUTER_API_KEY` is already present in `~/.hermes/profiles/cronrunner/.env` (no new logins or key files needed).
- For workload isolation, optionally create `OPENROUTER_API_KEY_WORKER_B` (and `*_INTERACTIVE`, `*_OPENCODE`) in the OpenRouter dashboard with a **$0 limit** and add to the `.env` file.
- `cronrunner` `config.yaml` already sets `providers.deepseek.deepseek-flash.stale_timeout_seconds: 300`.
- Do **not** disturb any active worker run (e.g. `wt/0392pc02`).

1. Verify `tools/cronrunner/` is on `main` (or copy from the accepted `hermes/0412-worker-split` branch) and smoke-test the router against the live OpenRouter roster:
   ```bash
   cd /home/astroboy/nordtronics
   python3 tools/cronrunner/model_router.py --refresh-only --workload worker-b
   ```
   Confirm exit 0 and a non-empty list of `:free` models supporting `tools`.

2. Ensure the `cronrunner` state directory exists:
   ```bash
   mkdir -p ~/.hermes/profiles/cronrunner/state
   ```

3. Back up the live `cronrunner` `jobs.json` before installing `worker-B`:
   ```bash
   cp ~/.hermes/profiles/cronrunner/cron/jobs.json \
      ~/.hermes/profiles/cronrunner/cron/jobs.json.bak-0412
   ```

4. Install `jobs-worker-b.json` into `~/.hermes/profiles/cronrunner/cron/jobs.json` (preserving all existing jobs and scheduler state, updating in place if `b2e4c8a19d0b` already exists):
   ```bash
   python3 - <<'PY'
   import json
   from datetime import datetime, timezone
   from pathlib import Path

   jobs_path = Path.home() / ".hermes/profiles/cronrunner/cron/jobs.json"
   worker_b_path = Path("/home/astroboy/nordtronics/tools/cronrunner/jobs-worker-b.json")

   store = json.loads(jobs_path.read_text(encoding="utf-8"))
   worker_b = json.loads(worker_b_path.read_text(encoding="utf-8"))
   now = datetime.now(timezone.utc).isoformat()
   worker_b.setdefault("created_at", now)
   worker_b.setdefault("next_run_at", None)
   worker_b.setdefault("last_run_at", None)
   worker_b.setdefault("last_status", None)
   worker_b.setdefault("last_error", None)
   worker_b.setdefault("failure_streak", 0)

   jobs = [j for j in store["jobs"] if j.get("id") != worker_b["id"]]
   jobs.append(worker_b)
   store["jobs"] = jobs
   store["updated_at"] = now

   tmp = jobs_path.with_suffix(".json.tmp")
   tmp.write_text(json.dumps(store, indent=2) + "\n", encoding="utf-8")
   tmp.replace(jobs_path)
   print(f"Installed {worker_b['id']} ({worker_b['name']}) into {jobs_path}")
   PY
   ```

5. Validate the cron store and verify both worker-A and worker-B appear:
   ```bash
   hermes -p cronrunner cron doctor
   hermes -p cronrunner cron list
   ```

6. Verify `worker-A` is untouched:
   - `c0be50a686c6` (`Mailbox worker (DeepSeek) Mon-Thu`) and `7aff6948c2c1` (`Mailbox worker (DeepSeek) Fri`) remain `model: "deepseek-flash"`, `provider: "deepseek"`.

## Proof Recipe (Two-Task Concurrent Claim & Run)

Follow these steps to produce the staged proof required by task `0412`:

1. **Precondition**: Confirm at least **two** unclaimed `status: inbox` tasks exist in `mailbox/inbox/` on `main` (and verify UTC time is `PEAK: OFF-PEAK` so the cost guard permits work).
2. **Trigger both workers concurrently**:
   Wait for the next 15-minute cron tick (`*/15`), or queue both jobs together for the next scheduler tick:
   ```bash
   hermes -p cronrunner cron run 7aff6948c2c1   # (or c0be50a686c6 Mon-Thu)
   hermes -p cronrunner cron run b2e4c8a19d0b   # worker-B
   ```
   (Use `hermes -p cronrunner cron tick` if testing manually outside the daemon.)
3. **Inspect execution logs & session IDs**:
   ```bash
   hermes -p cronrunner cron runs 7aff6948c2c1 --limit 5
   hermes -p cronrunner cron runs b2e4c8a19d0b --limit 5
   ```
   Check `~/.hermes/profiles/cronrunner/cron/executions.db` and `git -C /home/astroboy/nordtronics log -n 10 --stat` to capture:
   - **Overlapping timestamps**: `worker-A` and `worker-B` start/finish intervals overlap.
   - **Different session IDs**: distinct execution/session IDs in `cron runs` / `executions.db`.
   - **Different tasks claimed**: `worker-A` and `worker-B` each `git mv`'d a different `NNNN-*.md` file into `mailbox/active/`.
   - **No double-claim**: neither file was claimed by both workers; `git log` shows two distinct atomic pickup commits, and both tasks stage normally to `mailbox/staged/`.
4. **Verify test suite locally**:
   ```bash
   python3 /home/astroboy/nordtronics/tools/cronrunner/test_cronrunner.py
   ```

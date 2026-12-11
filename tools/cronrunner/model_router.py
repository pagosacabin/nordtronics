#!/usr/bin/env python3
"""OpenRouter free-model router for cronrunner worker-B (nordtronics task 0412).

Selects a model for a mailbox worker run:
1. Fetches the live OpenRouter model roster (GET https://openrouter.ai/api/v1/models)
   at worker start (--refresh), keeping only models whose id ends with ':free'
   and whose supported_parameters include 'tools'.
2. Rotates across the filtered roster using a persisted rotation cursor and
   per-task assignments so selection is deterministic per task id (retries reuse
   the same model while that model remains in the roster) and evenly spread
   across tasks. Persisted state in JSON requires no network to rotate.
3. Guards against empty completions from reasoning models (0412 addendum):
   - Exposes a metadata-derived `budget_guard` hint (recommending >=1024
     max_tokens / disabling optional reasoning where supported) so reasoning
     cannot consume the entire completion budget.
   - Provides `is_empty_completion()` and `run_with_empty_retry()` (plus CLI
     `--exclude` / `--max-empty-retries`) to detect empty completions (empty/
     whitespace content with no tool_calls, e.g. finish_reason=length) and
     retry on a DIFFERENT model from the roster, bounded (default max 2
     retries), counting every attempt in the per-account UTC daily ledger.
4. Tracks a per-account UTC daily request ledger across all free models. When
   requests for the current UTC day reach or exceed the ceiling (default 1000),
   routes to deepseek / deepseek-flash for the remainder of that UTC day and
   resets automatically on the next UTC day.
5. Prints machine-readable JSON (containing provider and model) to stdout and
   diagnostics to stderr. Never logs or persists API keys.
"""

from __future__ import annotations

import argparse
import contextlib
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import sys
from typing import Any, Callable, Iterable, Iterator
import urllib.error
import urllib.request

DEFAULT_MODELS_URL = os.environ.get(
    "OPENROUTER_MODELS_URL",
    "https://openrouter.ai/api/v1/models",
)
DEFAULT_STATE_DIR = os.environ.get(
    "MODEL_ROUTER_STATE_DIR",
    "/home/astroboy/.hermes/profiles/cronrunner/state",
)
STATE_FILENAME = "model_router_state.json"
LOCK_FILENAME = "model_router_state.lock"
DEFAULT_DAILY_CEILING = int(os.environ.get("OPENROUTER_DAILY_CEILING", "1000"))
DEFAULT_MAX_EMPTY_RETRIES = 2
DEFAULT_REASONING_MIN_MAX_TOKENS = 1024

FALLBACK_PROVIDER = "deepseek"
FALLBACK_MODEL = "deepseek-flash"
PRIMARY_PROVIDER = "openrouter"

MAX_LEDGER_DAYS = 30
MAX_TASK_HISTORY = 500


class EmptyCompletionError(RuntimeError):
    """Raised when all bounded retry attempts return empty completions."""


def log_diag(msg: str) -> None:
    """Emit diagnostic information to stderr only."""
    print(f"[model_router] {msg}", file=sys.stderr)


def _extract_roster_and_meta(payload: dict[str, Any]) -> tuple[list[str], dict[str, dict[str, Any]]]:
    """Return sorted ':free' tool-capable model ids and their reasoning metadata."""
    data = payload.get("data")
    if not isinstance(data, list):
        raise ValueError("OpenRouter models payload missing 'data' list")

    selected: set[str] = set()
    meta: dict[str, dict[str, Any]] = {}
    for entry in data:
        if not isinstance(entry, dict):
            continue
        model_id = entry.get("id")
        if not isinstance(model_id, str) or not model_id.endswith(":free"):
            continue
        params = entry.get("supported_parameters") or []
        if isinstance(params, list) and "tools" in params:
            selected.add(model_id)
            reasoning = entry.get("reasoning")
            meta[model_id] = {
                "reasoning": reasoning if isinstance(reasoning, dict) else None,
            }
    return sorted(selected), meta


def filter_free_tool_models(payload: dict[str, Any]) -> list[str]:
    """Extract sorted model ids ending ':free' that support 'tools'."""
    roster, _ = _extract_roster_and_meta(payload)
    return roster


def fetch_live_roster_with_meta(
    models_url: str = DEFAULT_MODELS_URL,
    api_key: str | None = None,
    timeout: float = 15.0,
) -> tuple[list[str], dict[str, dict[str, Any]]]:
    """Fetch and filter the live OpenRouter model roster plus metadata."""
    headers = {
        "Accept": "application/json",
        "User-Agent": "nordtronics-cronrunner-model-router/1.0",
    }
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    req = urllib.request.Request(models_url, headers=headers, method="GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8")
    payload = json.loads(raw)
    return _extract_roster_and_meta(payload)


def fetch_live_roster(
    models_url: str = DEFAULT_MODELS_URL,
    api_key: str | None = None,
    timeout: float = 15.0,
) -> list[str]:
    """Fetch and filter the live OpenRouter model roster."""
    roster, _ = fetch_live_roster_with_meta(
        models_url=models_url,
        api_key=api_key,
        timeout=timeout,
    )
    return roster


def build_budget_guard(model_meta: dict[str, Any] | None) -> dict[str, Any]:
    """Build output budget guard hints from model reasoning metadata."""
    reasoning = (model_meta or {}).get("reasoning")
    if not isinstance(reasoning, dict):
        return {"reasoning_active": False}

    mandatory = bool(reasoning.get("mandatory"))
    default_enabled = bool(reasoning.get("default_enabled"))
    if not (mandatory or default_enabled):
        return {"reasoning_active": False}

    guard: dict[str, Any] = {
        "reasoning_active": True,
        "mandatory": mandatory,
        "min_max_tokens": DEFAULT_REASONING_MIN_MAX_TOKENS,
    }
    efforts = reasoning.get("supported_efforts")
    if isinstance(efforts, list):
        if "none" in efforts and not mandatory:
            guard["recommended_reasoning_effort"] = "none"
        elif "minimal" in efforts:
            guard["recommended_reasoning_effort"] = "minimal"
        elif "low" in efforts:
            guard["recommended_reasoning_effort"] = "low"
    return guard


def is_empty_completion(response: dict[str, Any]) -> bool:
    """Return True if an OpenAI/OpenRouter chat completion produced no usable turn.

    A turn is empty when the first choice has neither non-whitespace `content`
    nor non-empty `tool_calls` (for example when a reasoning model hits
    `finish_reason == "length"` after spending all tokens on reasoning).
    """
    if not isinstance(response, dict):
        return True
    choices = response.get("choices")
    if not isinstance(choices, list) or not choices:
        return True
    first = choices[0]
    if not isinstance(first, dict):
        return True
    msg = first.get("message")
    if not isinstance(msg, dict):
        msg = {}
    tool_calls = msg.get("tool_calls")
    if isinstance(tool_calls, list) and len(tool_calls) > 0:
        return False
    content = msg.get("content")
    if isinstance(content, str) and content.strip():
        return False
    return True


def derive_account_id(account: str | None = None, api_key: str | None = None) -> str:
    """Return a non-secret account identifier for the per-account daily ledger."""
    if account and account.strip():
        return account.strip()
    if api_key and api_key.strip():
        digest = hashlib.sha256(api_key.strip().encode("utf-8")).hexdigest()[:12]
        return f"acct-{digest}"
    return "default"


def utc_day_string(now_utc: datetime | None = None, utc_date: str | None = None) -> str:
    """Return YYYY-MM-DD in UTC."""
    if utc_date:
        datetime.strptime(utc_date, "%Y-%m-%d")
        return utc_date
    dt = now_utc or datetime.now(timezone.utc)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    else:
        dt = dt.astimezone(timezone.utc)
    return dt.strftime("%Y-%m-%d")


def account_day_key(
    account_id: str,
    now_utc: datetime | None = None,
    utc_date: str | None = None,
) -> str:
    """Build the account-day (UTC) ledger key."""
    return f"{account_id}:{utc_day_string(now_utc=now_utc, utc_date=utc_date)}"


def _default_state() -> dict[str, Any]:
    return {
        "version": 1,
        "roster": [],
        "roster_meta": {},
        "roster_updated_at": None,
        "cursor": 0,
        "model_counts": {},
        "empty_completion_counts": {},
        "task_assignments": {},
        "daily_ledger": {},
        "fallback_counts": {},
    }


def _normalize_state(raw: Any) -> dict[str, Any]:
    state = _default_state()
    if not isinstance(raw, dict):
        return state
    if isinstance(raw.get("roster"), list):
        state["roster"] = [str(m) for m in raw["roster"] if isinstance(m, str) and m]
    if isinstance(raw.get("roster_updated_at"), str) or raw.get("roster_updated_at") is None:
        state["roster_updated_at"] = raw.get("roster_updated_at")
    if isinstance(raw.get("cursor"), int) and raw["cursor"] >= 0:
        state["cursor"] = raw["cursor"]
    for dict_key in (
        "roster_meta",
        "model_counts",
        "empty_completion_counts",
        "task_assignments",
        "daily_ledger",
        "fallback_counts",
    ):
        val = raw.get(dict_key)
        if isinstance(val, dict):
            state[dict_key] = dict(val)
    return state


@contextlib.contextmanager
def _state_lock(state_dir: Path) -> Iterator[None]:
    state_dir.mkdir(parents=True, exist_ok=True)
    lock_path = state_dir / LOCK_FILENAME
    with open(lock_path, "a+", encoding="utf-8") as fh:
        fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh.fileno(), fcntl.LOCK_UN)


def _read_state_unlocked(state_path: Path) -> dict[str, Any]:
    if not state_path.exists():
        return _default_state()
    try:
        with open(state_path, "r", encoding="utf-8") as fh:
            return _normalize_state(json.load(fh))
    except (OSError, json.JSONDecodeError) as exc:
        log_diag(f"warning: resetting unreadable state file {state_path}: {exc}")
        return _default_state()


def _prune_state(state: dict[str, Any]) -> None:
    """Keep task_assignments and daily ledger history bounded."""
    assignments = state.get("task_assignments", {})
    if len(assignments) > MAX_TASK_HISTORY:
        excess = len(assignments) - MAX_TASK_HISTORY
        for old_key in list(assignments.keys())[:excess]:
            del assignments[old_key]

    for ledger_key in ("daily_ledger", "fallback_counts"):
        ledger = state.get(ledger_key, {})
        if len(ledger) > MAX_LEDGER_DAYS * 4:
            sorted_keys = sorted(ledger.keys(), key=lambda k: k.rsplit(":", 1)[-1])
            for old_key in sorted_keys[: len(sorted_keys) - MAX_LEDGER_DAYS * 2]:
                del ledger[old_key]


def _write_state_unlocked(state_path: Path, state: dict[str, Any]) -> None:
    _prune_state(state)
    tmp_path = state_path.with_suffix(".json.tmp")
    with open(tmp_path, "w", encoding="utf-8") as fh:
        json.dump(state, fh, indent=2, sort_keys=True)
        fh.write("\n")
    os.replace(tmp_path, state_path)


def refresh_roster(
    state_dir: Path | str = DEFAULT_STATE_DIR,
    models_url: str = DEFAULT_MODELS_URL,
    api_key: str | None = None,
    timeout: float = 15.0,
) -> list[str]:
    """Fetch the live OpenRouter free tool-capable roster and persist it."""
    state_path = Path(state_dir) / STATE_FILENAME
    roster, roster_meta = fetch_live_roster_with_meta(
        models_url=models_url,
        api_key=api_key,
        timeout=timeout,
    )
    with _state_lock(Path(state_dir)):
        state = _read_state_unlocked(state_path)
        state["roster"] = roster
        state["roster_meta"] = roster_meta
        state["roster_updated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
        if roster:
            state["cursor"] = state["cursor"] % len(roster)
        else:
            state["cursor"] = 0
        _write_state_unlocked(state_path, state)
    log_diag(f"refreshed live roster: {len(roster)} free tool-capable models")
    return roster


def _fallback_result(
    reason: str,
    task_id: str,
    day_key: str,
    used_today: int,
    ceiling: int,
) -> dict[str, Any]:
    return {
        "provider": FALLBACK_PROVIDER,
        "model": FALLBACK_MODEL,
        "fallback": True,
        "reason": reason,
        "task_id": task_id,
        "account_day": day_key,
        "daily_requests": used_today,
        "daily_ceiling": ceiling,
        "budget_guard": {"reasoning_active": False},
    }


def select_model(
    task_id: str,
    *,
    state_dir: Path | str = DEFAULT_STATE_DIR,
    refresh: bool = False,
    no_network: bool = False,
    strict_refresh: bool = False,
    ceiling: int = DEFAULT_DAILY_CEILING,
    increment: int = 1,
    exclude_models: Iterable[str] | None = None,
    max_empty_retries: int = DEFAULT_MAX_EMPTY_RETRIES,
    account: str | None = None,
    api_key: str | None = None,
    models_url: str = DEFAULT_MODELS_URL,
    now_utc: datetime | None = None,
    utc_date: str | None = None,
    timeout: float = 15.0,
) -> dict[str, Any]:
    """Choose the (provider, model) pair for a task and update persisted router state."""
    norm_task = str(task_id).strip()
    if not norm_task:
        raise ValueError("task_id must be non-empty")
    if ceiling < 0:
        raise ValueError("ceiling must be >= 0")
    if increment < 0:
        raise ValueError("increment must be >= 0")
    if max_empty_retries < 0:
        raise ValueError("max_empty_retries must be >= 0")

    excluded = {str(m).strip() for m in (exclude_models or ()) if str(m).strip()}
    state_dir_path = Path(state_dir)
    state_path = state_dir_path / STATE_FILENAME
    acct = derive_account_id(account=account, api_key=api_key)
    day_key = account_day_key(acct, now_utc=now_utc, utc_date=utc_date)

    with _state_lock(state_dir_path):
        state = _read_state_unlocked(state_path)
        roster: list[str] = list(state.get("roster") or [])
        roster_meta: dict[str, dict[str, Any]] = dict(state.get("roster_meta") or {})

        should_fetch = (refresh or not roster) and not no_network
        if should_fetch:
            try:
                roster, roster_meta = fetch_live_roster_with_meta(
                    models_url=models_url,
                    api_key=api_key,
                    timeout=timeout,
                )
                state["roster"] = roster
                state["roster_meta"] = roster_meta
                state["roster_updated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
                if roster:
                    state["cursor"] = state["cursor"] % len(roster)
                log_diag(f"refreshed live roster: {len(roster)} free tool-capable models")
            except (urllib.error.URLError, TimeoutError, OSError, ValueError, json.JSONDecodeError) as exc:
                if strict_refresh or not roster:
                    if strict_refresh:
                        raise
                    log_diag(f"warning: roster fetch failed with empty cache ({exc}); falling back")
                else:
                    log_diag(f"warning: roster fetch failed ({exc}); using cached roster ({len(roster)} models)")

        used_today = int(state["daily_ledger"].get(day_key, 0))
        if used_today >= ceiling:
            state["fallback_counts"][day_key] = int(state["fallback_counts"].get(day_key, 0)) + 1
            _write_state_unlocked(state_path, state)
            log_diag(
                f"daily ceiling reached for {day_key} ({used_today}/{ceiling}); "
                f"routing task={norm_task} to {FALLBACK_PROVIDER}/{FALLBACK_MODEL}"
            )
            return _fallback_result("daily_ceiling_reached", norm_task, day_key, used_today, ceiling)

        if len(excluded) > max_empty_retries:
            state["fallback_counts"][day_key] = int(state["fallback_counts"].get(day_key, 0)) + 1
            _write_state_unlocked(state_path, state)
            log_diag(
                f"empty-completion retry cap ({max_empty_retries}) exceeded for task={norm_task}; "
                f"routing to {FALLBACK_PROVIDER}/{FALLBACK_MODEL}"
            )
            return _fallback_result("empty_retry_limit_reached", norm_task, day_key, used_today, ceiling)

        if not roster:
            state["fallback_counts"][day_key] = int(state["fallback_counts"].get(day_key, 0)) + 1
            _write_state_unlocked(state_path, state)
            log_diag(
                f"empty free tool-capable roster for task={norm_task}; "
                f"falling back to {FALLBACK_PROVIDER}/{FALLBACK_MODEL}"
            )
            return _fallback_result("empty_roster", norm_task, day_key, used_today, ceiling)

        assignments: dict[str, str] = state["task_assignments"]
        existing = assignments.get(norm_task)
        if isinstance(existing, str) and existing in roster and existing not in excluded:
            chosen = existing
            reused = True
        else:
            start_cursor = int(state.get("cursor", 0)) % len(roster)
            ordered = [roster[(start_cursor + offset) % len(roster)] for offset in range(len(roster))]
            eligible = [m for m in ordered if m not in excluded]
            if not eligible:
                state["fallback_counts"][day_key] = int(state["fallback_counts"].get(day_key, 0)) + 1
                _write_state_unlocked(state_path, state)
                log_diag(
                    f"no remaining non-excluded roster models for task={norm_task}; "
                    f"falling back to {FALLBACK_PROVIDER}/{FALLBACK_MODEL}"
                )
                return _fallback_result("no_non_excluded_roster_models", norm_task, day_key, used_today, ceiling)
            chosen = eligible[0]
            state["cursor"] = (roster.index(chosen) + 1) % len(roster)
            assignments[norm_task] = chosen
            reused = False

        if increment > 0:
            counts = state["model_counts"]
            counts[chosen] = int(counts.get(chosen, 0)) + increment
            used_today += increment
            state["daily_ledger"][day_key] = used_today

        _write_state_unlocked(state_path, state)

    guard = build_budget_guard(roster_meta.get(chosen))
    log_diag(
        f"task={norm_task} provider={PRIMARY_PROVIDER} model={chosen} "
        f"reused={reused} cursor={state['cursor']}/{len(roster)} "
        f"ledger={day_key}:{used_today}/{ceiling}"
    )
    result: dict[str, Any] = {
        "provider": PRIMARY_PROVIDER,
        "model": chosen,
        "fallback": False,
        "reused": reused,
        "task_id": norm_task,
        "account_day": day_key,
        "daily_requests": used_today,
        "daily_ceiling": ceiling,
        "budget_guard": guard,
    }
    if excluded:
        result["excluded_models"] = sorted(excluded)
    return result


def record_empty_completion(
    model: str,
    *,
    state_dir: Path | str = DEFAULT_STATE_DIR,
) -> int:
    """Increment empty-completion counter for `model` and return the new count."""
    state_dir_path = Path(state_dir)
    state_path = state_dir_path / STATE_FILENAME
    with _state_lock(state_dir_path):
        state = _read_state_unlocked(state_path)
        counts = state["empty_completion_counts"]
        new_count = int(counts.get(model, 0)) + 1
        counts[model] = new_count
        _write_state_unlocked(state_path, state)
    return new_count


def run_with_empty_retry(
    task_id: str,
    call_fn: Callable[[str, str, dict[str, Any]], dict[str, Any]],
    *,
    max_retries: int = DEFAULT_MAX_EMPTY_RETRIES,
    fallback_on_exhausted: bool = False,
    state_dir: Path | str = DEFAULT_STATE_DIR,
    refresh: bool = False,
    no_network: bool = False,
    ceiling: int = DEFAULT_DAILY_CEILING,
    account: str | None = None,
    api_key: str | None = None,
    models_url: str = DEFAULT_MODELS_URL,
    now_utc: datetime | None = None,
    utc_date: str | None = None,
) -> dict[str, Any]:
    """Select a model, invoke `call_fn`, and retry on a different model if completion is empty.

    Each attempt (initial + each retry) is counted in the per-account UTC daily ledger.
    Retries are bounded by `max_retries` (default 2).
    """
    if max_retries < 0:
        raise ValueError("max_retries must be >= 0")

    excluded: list[str] = []
    tried_models: list[str] = []
    attempts = 0

    for retry_num in range(max_retries + 1):
        selection = select_model(
            task_id,
            state_dir=state_dir,
            refresh=refresh if retry_num == 0 else False,
            no_network=no_network if retry_num == 0 else True,
            ceiling=ceiling,
            increment=1,
            exclude_models=excluded,
            max_empty_retries=max_retries,
            account=account,
            api_key=api_key,
            models_url=models_url,
            now_utc=now_utc,
            utc_date=utc_date,
        )
        attempts += 1
        provider = selection["provider"]
        model = selection["model"]
        tried_models.append(model)

        response = call_fn(provider, model, selection)
        if not is_empty_completion(response):
            return {
                "selection": selection,
                "response": response,
                "attempts": attempts,
                "tried_models": tried_models,
            }

        finish_reason = None
        if isinstance(response, dict) and isinstance(response.get("choices"), list) and response["choices"]:
            finish_reason = response["choices"][0].get("finish_reason")
        record_empty_completion(model, state_dir=state_dir)
        log_diag(
            f"empty completion from {provider}/{model} (finish_reason={finish_reason}); "
            f"attempt {attempts}/{max_retries + 1}"
        )

        if provider != PRIMARY_PROVIDER:
            break
        excluded.append(model)

    if fallback_on_exhausted:
        fb = select_model(
            task_id,
            state_dir=state_dir,
            no_network=True,
            ceiling=ceiling,
            increment=0,
            exclude_models=excluded,
            max_empty_retries=max_retries,
            account=account,
            api_key=api_key,
            now_utc=now_utc,
            utc_date=utc_date,
        )
        fb_resp = call_fn(fb["provider"], fb["model"], fb)
        attempts += 1
        tried_models.append(fb["model"])
        if not is_empty_completion(fb_resp):
            return {
                "selection": fb,
                "response": fb_resp,
                "attempts": attempts,
                "tried_models": tried_models,
            }

    raise EmptyCompletionError(
        f"empty completion after {attempts} attempt(s) on task={task_id}: tried={tried_models}"
    )


def record_requests(
    requests: int,
    *,
    model: str | None = None,
    state_dir: Path | str = DEFAULT_STATE_DIR,
    account: str | None = None,
    api_key: str | None = None,
    now_utc: datetime | None = None,
    utc_date: str | None = None,
) -> dict[str, Any]:
    """Record additional API request count against the UTC account-day ledger."""
    if requests < 0:
        raise ValueError("requests must be >= 0")

    state_dir_path = Path(state_dir)
    state_path = state_dir_path / STATE_FILENAME
    acct = derive_account_id(account=account, api_key=api_key)
    day_key = account_day_key(acct, now_utc=now_utc, utc_date=utc_date)

    with _state_lock(state_dir_path):
        state = _read_state_unlocked(state_path)
        new_total = int(state["daily_ledger"].get(day_key, 0)) + requests
        state["daily_ledger"][day_key] = new_total
        if model and requests > 0:
            state["model_counts"][model] = int(state["model_counts"].get(model, 0)) + requests
        _write_state_unlocked(state_path, state)

    log_diag(f"recorded +{requests} request(s) for {day_key} (total={new_total})")
    return {"account_day": day_key, "daily_requests": new_total, "model": model}


def show_state(state_dir: Path | str = DEFAULT_STATE_DIR) -> dict[str, Any]:
    """Return persisted state (safe to print; contains no secrets)."""
    state_dir_path = Path(state_dir)
    state_path = state_dir_path / STATE_FILENAME
    with _state_lock(state_dir_path):
        return _read_state_unlocked(state_path)


def _build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description="Select a free OpenRouter tool-capable model with UTC daily ceiling fallback to deepseek-flash."
    )
    ap.add_argument("--task", help="Task identifier (e.g. 0412) for deterministic selection")
    ap.add_argument("--state-dir", default=DEFAULT_STATE_DIR, help="Directory for router state JSON")
    ap.add_argument("--refresh", action="store_true", help="Refresh live OpenRouter roster before selecting")
    ap.add_argument("--refresh-only", action="store_true", help="Refresh live roster and exit")
    ap.add_argument("--no-network", action="store_true", help="Rotate strictly from persisted state without network")
    ap.add_argument("--strict-refresh", action="store_true", help="Fail if live roster fetch errors")
    ap.add_argument("--ceiling", type=int, default=DEFAULT_DAILY_CEILING, help="Daily free request ceiling per account (UTC)")
    ap.add_argument("--increment", type=int, default=1, help="Request count to debit on free-model selection")
    ap.add_argument("--exclude", action="append", default=[], help="Model id to exclude (e.g. after empty completion; repeatable)")
    ap.add_argument("--max-empty-retries", type=int, default=DEFAULT_MAX_EMPTY_RETRIES, help="Max empty-completion retries before deepseek-flash fallback")
    ap.add_argument("--record-requests", type=int, default=None, help="Record N requests into the UTC daily ledger")
    ap.add_argument("--model", default=None, help="Model name to credit when using --record-requests")
    ap.add_argument("--account", default=None, help="Optional account label for daily ledger key")
    ap.add_argument("--utc-date", default=None, help="Override UTC date (YYYY-MM-DD) for testing/backfill")
    ap.add_argument("--models-url", default=DEFAULT_MODELS_URL, help="Override OpenRouter models endpoint URL")
    ap.add_argument("--format", choices=["json", "shell"], default="json", help="Stdout output format")
    ap.add_argument("--show", action="store_true", help="Print persisted router state JSON and exit")
    return ap


def main(argv: list[str] | None = None) -> int:
    ap = _build_parser()
    args = ap.parse_args(argv)
    api_key = os.environ.get("OPENROUTER_API_KEY")

    try:
        if args.show:
            print(json.dumps(show_state(args.state_dir), indent=2, sort_keys=True))
            return 0

        if args.refresh_only:
            roster = refresh_roster(
                state_dir=args.state_dir,
                models_url=args.models_url,
                api_key=api_key,
            )
            print(json.dumps({"roster_count": len(roster), "roster": roster}))
            return 0

        if args.record_requests is not None:
            res = record_requests(
                args.record_requests,
                model=args.model,
                state_dir=args.state_dir,
                account=args.account,
                api_key=api_key,
                utc_date=args.utc_date,
            )
            print(json.dumps(res))
            return 0

        if not args.task:
            ap.error("--task is required unless using --refresh-only, --record-requests, or --show")

        result = select_model(
            args.task,
            state_dir=args.state_dir,
            refresh=args.refresh,
            no_network=args.no_network,
            strict_refresh=args.strict_refresh,
            ceiling=args.ceiling,
            increment=args.increment,
            exclude_models=args.exclude,
            max_empty_retries=args.max_empty_retries,
            account=args.account,
            api_key=api_key,
            models_url=args.models_url,
            utc_date=args.utc_date,
        )
        if args.format == "shell":
            print(f"PROVIDER={result['provider']}")
            print(f"MODEL={result['model']}")
        else:
            print(json.dumps(result))
        return 0
    except Exception as exc:
        log_diag(f"error: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Standalone stdlib-only tests for tools/cronrunner (task 0412).

Run with:
  python3 tools/cronrunner/test_cronrunner.py
"""

from __future__ import annotations

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import model_router  # noqa: E402

CLAIM_SCRIPT = HERE / "claim_task.sh"
MODEL_ROUTER_SCRIPT = HERE / "model_router.py"
JOBS_WORKER_B_JSON = HERE / "jobs-worker-b.json"


def start_mock_openrouter(models_payload: dict) -> tuple[HTTPServer, str]:
    body = json.dumps(models_payload).encode("utf-8")

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path != "/api/v1/models":
                self.send_response(404)
                self.end_headers()
                return
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format, *args):
            return

    server = HTTPServer(("127.0.0.1", 0), Handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, f"http://127.0.0.1:{port}/api/v1/models"


def start_mock_api(models_payload: dict, key_handler=None) -> tuple[HTTPServer, str, str]:
    """Mock /api/v1/models plus /api/v1/key; key_handler returns (status, payload)."""
    models_body = json.dumps(models_payload).encode("utf-8")

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == "/api/v1/models":
                status, body = 200, models_body
            elif self.path == "/api/v1/key" and key_handler is not None:
                try:
                    status, payload = key_handler()
                    body = json.dumps(payload).encode("utf-8")
                except Exception:
                    status, body = 500, b'{"error":"key endpoint unavailable"}'
            else:
                status, body = 404, b""

            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format, *args):
            return

    server = HTTPServer(("127.0.0.1", 0), Handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{port}/api/v1"
    return server, f"{base}/models", f"{base}/key"


def git_run(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
    )


def init_fixture_repo(root: Path, tasks: list[tuple[str, str]]) -> Path:
    repo = root / "repo"
    (repo / "mailbox" / "inbox").mkdir(parents=True)
    (repo / "mailbox" / "active").mkdir(parents=True)
    git_run(repo, "init")
    git_run(repo, "config", "user.email", "test@nordtronics.local")
    git_run(repo, "config", "user.name", "Test Runner")
    for name, content in tasks:
        (repo / "mailbox" / "inbox" / name).write_text(content, encoding="utf-8")
    git_run(repo, "add", ".")
    git_run(repo, "commit", "-m", "fixture inbox")
    return repo


class TestModelRouter(unittest.TestCase):
    SAMPLE_PAYLOAD = {
        "data": [
            {
                "id": "nvidia/nemotron-3-ultra-550b-a55b:free",
                "supported_parameters": ["tools", "temperature", "max_tokens"],
            },
            {
                "id": "google/gemma-4-26b-a4b-it:free",
                "supported_parameters": ["reasoning", "tools"],
            },
            {
                "id": "meta/muse-ember-1.1:free",
                "supported_parameters": ["tools", "seed"],
            },
            {
                "id": "no-tools/chat-only:free",
                "supported_parameters": ["temperature", "max_tokens"],
            },
            {
                "id": "null-params/model:free",
                "supported_parameters": None,
            },
            {
                "id": "openai/gpt-5",
                "supported_parameters": ["tools", "temperature"],
            },
        ]
    }

    def test_roster_filtering_requires_free_and_tools(self):
        filtered = model_router.filter_free_tool_models(self.SAMPLE_PAYLOAD)
        self.assertEqual(
            filtered,
            [
                "google/gemma-4-26b-a4b-it:free",
                "meta/muse-ember-1.1:free",
                "nvidia/nemotron-3-ultra-550b-a55b:free",
            ],
        )

    def test_rotation_determinism_and_spread_without_network(self):
        server, url = start_mock_openrouter(self.SAMPLE_PAYLOAD)
        with tempfile.TemporaryDirectory() as tmp:
            state_dir = Path(tmp) / "state"
            try:
                roster = model_router.refresh_roster(state_dir=state_dir, models_url=url)
            finally:
                server.shutdown()
                server.server_close()

            self.assertEqual(len(roster), 3)

            # Rotate across N=9 distinct tasks with zero network access
            picks = {}
            for i in range(1, 10):
                tid = f"050{i}"
                res = model_router.select_model(
                    tid,
                    state_dir=state_dir,
                    no_network=True,
                    utc_date="2026-12-11",
                )
                self.assertEqual(res["provider"], "openrouter")
                self.assertFalse(res["fallback"])
                self.assertIn(res["model"], roster)
                picks[tid] = res["model"]

            # Even spread: 9 tasks across 3 models => 3 tasks each
            counts_by_model = {m: 0 for m in roster}
            for chosen in picks.values():
                counts_by_model[chosen] += 1
            self.assertEqual(counts_by_model, {m: 3 for m in roster})

            # Determinism on retry: re-selecting every task returns the exact same model
            for tid, expected_model in picks.items():
                retry = model_router.select_model(
                    tid,
                    state_dir=state_dir,
                    no_network=True,
                    utc_date="2026-12-11",
                )
                self.assertEqual(retry["model"], expected_model)
                self.assertTrue(retry["reused"])

            persisted = model_router.show_state(state_dir)
            self.assertEqual(persisted["daily_ledger"]["default:2026-12-11"], 18)
            self.assertEqual(persisted["model_counts"], {m: 6 for m in roster})

    def test_ceiling_triggers_deepseek_and_resets_next_utc_day(self):
        server, url = start_mock_openrouter(self.SAMPLE_PAYLOAD)
        with tempfile.TemporaryDirectory() as tmp:
            state_dir = Path(tmp) / "state"
            try:
                model_router.refresh_roster(state_dir=state_dir, models_url=url)
            finally:
                server.shutdown()
                server.server_close()

            secret_key = "sk-or-v1-super-secret-do-not-leak"
            # Ceiling of 3 across all free models for this account on 2026-12-11
            used_models = []
            for tid in ("0601", "0602", "0603"):
                res = model_router.select_model(
                    tid,
                    state_dir=state_dir,
                    no_network=True,
                    ceiling=3,
                    api_key=secret_key,
                    utc_date="2026-12-11",
                )
                self.assertEqual(res["provider"], "openrouter")
                self.assertFalse(res["fallback"])
                used_models.append(res["model"])

            # Distinct free models were hit before ceiling
            self.assertEqual(len(set(used_models)), 3)

            # 4th call on same UTC day hits ceiling => deepseek / deepseek-flash
            over = model_router.select_model(
                "0604",
                state_dir=state_dir,
                no_network=True,
                ceiling=3,
                api_key=secret_key,
                utc_date="2026-12-11",
            )
            self.assertEqual(over["provider"], "deepseek")
            self.assertEqual(over["model"], "deepseek-flash")
            self.assertTrue(over["fallback"])
            self.assertEqual(over["reason"], "daily_ceiling_reached")

            # Retry of earlier task on same UTC day also gets deepseek-flash
            retry_over = model_router.select_model(
                "0601",
                state_dir=state_dir,
                no_network=True,
                ceiling=3,
                api_key=secret_key,
                utc_date="2026-12-11",
            )
            self.assertEqual(retry_over["provider"], "deepseek")
            self.assertEqual(retry_over["model"], "deepseek-flash")

            # Next UTC day resets budget back to free rotation
            next_day = model_router.select_model(
                "0605",
                state_dir=state_dir,
                no_network=True,
                ceiling=3,
                api_key=secret_key,
                utc_date="2026-12-12",
            )
            self.assertEqual(next_day["provider"], "openrouter")
            self.assertFalse(next_day["fallback"])
            self.assertEqual(next_day["daily_requests"], 1)

            # Verify CLI output + no secret key anywhere on disk or stdout/stderr
            env = dict(os.environ, OPENROUTER_API_KEY=secret_key)
            cp = subprocess.run(
                [
                    sys.executable,
                    str(MODEL_ROUTER_SCRIPT),
                    "--state-dir",
                    str(state_dir),
                    "--no-network",
                    "--ceiling",
                    "3",
                    "--utc-date",
                    "2026-12-11",
                    "--task",
                    "0606",
                ],
                env=env,
                capture_output=True,
                text=True,
                check=True,
            )
            parsed = json.loads(cp.stdout.strip())
            self.assertEqual(parsed["provider"], "deepseek")
            self.assertEqual(parsed["model"], "deepseek-flash")
            self.assertNotIn(secret_key, cp.stdout)
            self.assertNotIn(secret_key, cp.stderr)
            raw_state = (state_dir / model_router.STATE_FILENAME).read_text(encoding="utf-8")
            self.assertNotIn(secret_key, raw_state)

    def test_workload_key_resolution_order_and_fail_closed(self):
        full_env = {
            "OPENROUTER_API_KEY_INTERACTIVE": "interactive-key",
            "OPENROUTER_API_KEY_WORKER_B": "worker-b-key",
            "OPENROUTER_API_KEY_OPENCODE": "opencode-key",
            "OPENROUTER_API_KEY": "shared-key",
        }
        self.assertEqual(
            model_router.resolve_api_key("interactive", full_env),
            "interactive-key",
        )
        self.assertEqual(
            model_router.resolve_api_key("worker-b", full_env),
            "worker-b-key",
        )
        self.assertEqual(
            model_router.resolve_api_key("opencode", full_env),
            "opencode-key",
        )
        self.assertEqual(
            model_router.resolve_api_key("default", full_env),
            "shared-key",
        )

        # A missing/misnamed workload key falls back to the shared key, never
        # to another workload's key.
        self.assertEqual(
            model_router.resolve_api_key(
                "interactive",
                {
                    "OPENROUTER_API_KEY_WORKER_B": "worker-b-key",
                    "OPENROUTER_API_KEY": "shared-key",
                },
            ),
            "shared-key",
        )
        self.assertEqual(
            model_router.resolve_api_key(
                "worker-b", {"OPENROUTER_API_KEY": "shared-key"}
            ),
            "shared-key",
        )

        # Fail closed when nothing resolves.
        with self.assertRaises(model_router.MissingApiKeyError):
            model_router.resolve_api_key("worker-b", {})
        with self.assertRaises(model_router.MissingApiKeyError):
            model_router.resolve_api_key(
                "interactive", {"OPENROUTER_API_KEY_WORKER_B": "wrong-workload"}
            )

        # CLI must fail closed with a clear error and must not print any key.
        clean_env = {
            key: value
            for key, value in os.environ.items()
            if key
            not in {
                "OPENROUTER_API_KEY",
                "OPENROUTER_API_KEY_INTERACTIVE",
                "OPENROUTER_API_KEY_WORKER_B",
                "OPENROUTER_API_KEY_OPENCODE",
            }
        }
        with tempfile.TemporaryDirectory() as tmp:
            cp = subprocess.run(
                [
                    sys.executable,
                    str(MODEL_ROUTER_SCRIPT),
                    "--state-dir",
                    str(Path(tmp) / "state"),
                    "--no-network",
                    "--task",
                    "0999",
                ],
                env=clean_env,
                capture_output=True,
                text=True,
            )
        self.assertNotEqual(cp.returncode, 0)
        self.assertIn("no OpenRouter API key", cp.stderr)
        self.assertNotIn("shared-key", cp.stdout)
        self.assertNotIn("shared-key", cp.stderr)

    def test_request_payload_shape_uses_models_array_and_provider_rules(self):
        payload = model_router.build_request_payload(
            ["a/model:free", "b/model:free", "a/model:free"]
        )
        self.assertEqual(
            payload,
            {
                "models": ["a/model:free", "b/model:free"],
                "provider": {
                    "require_parameters": True,
                    "data_collection": "deny",
                },
            },
        )
        self.assertNotIn("model", payload)

        server, url = start_mock_openrouter(self.SAMPLE_PAYLOAD)
        with tempfile.TemporaryDirectory() as tmp:
            state_dir = Path(tmp) / "state"
            try:
                model_router.refresh_roster(state_dir=state_dir, models_url=url)
            finally:
                server.shutdown()
                server.server_close()

            selected = model_router.select_model(
                "0800",
                state_dir=state_dir,
                no_network=True,
                utc_date="2026-12-11",
            )

        request = selected["request"]
        self.assertEqual(request["models"][0], selected["model"])
        self.assertEqual(selected["models"], request["models"])
        self.assertEqual(
            request["provider"],
            {"require_parameters": True, "data_collection": "deny"},
        )
        self.assertTrue(all(m.endswith(":free") for m in request["models"]))

    def test_live_daily_remaining_zero_routes_deepseek_then_resets_next_day(self):
        key_reads = {"count": 0}

        def key_handler():
            key_reads["count"] += 1
            remaining = 0 if key_reads["count"] == 1 else 1000
            return 200, {
                "free_model_daily_requests": {
                    "used": 1000 - remaining,
                    "limit": 1000,
                    "remaining": remaining,
                },
                "effective_budget": {
                    "limit_usd": 10,
                    "spend_usd": 0.1211,
                    "remaining_usd": 9.8789,
                },
            }

        server, models_url, key_url = start_mock_api(self.SAMPLE_PAYLOAD, key_handler)
        with tempfile.TemporaryDirectory() as tmp:
            state_dir = Path(tmp) / "state"
            try:
                model_router.refresh_roster(
                    state_dir=state_dir,
                    models_url=models_url,
                    api_key="test-key",
                )

                exhausted = model_router.select_model(
                    "0801",
                    state_dir=state_dir,
                    account="acct-test",
                    api_key="test-key",
                    models_url=models_url,
                    key_url=key_url,
                    utc_date="2026-12-11",
                )
                self.assertEqual(exhausted["provider"], "deepseek")
                self.assertEqual(exhausted["model"], "deepseek-flash")
                self.assertTrue(exhausted["fallback"])
                self.assertEqual(
                    exhausted["reason"], "free_daily_remaining_exhausted"
                )

                # A retry later the same UTC day stays on deepseek even without
                # another network call.
                retry = model_router.select_model(
                    "0802",
                    state_dir=state_dir,
                    account="acct-test",
                    no_network=True,
                    utc_date="2026-12-11",
                )
                self.assertEqual(retry["provider"], "deepseek")
                self.assertEqual(retry["model"], "deepseek-flash")

                # The cached zero from yesterday must not leak into the new UTC
                # day: the free tier resets even if /api/v1/key is unreachable.
                reset = model_router.select_model(
                    "0803",
                    state_dir=state_dir,
                    account="acct-test",
                    no_network=True,
                    utc_date="2026-12-12",
                )
                self.assertEqual(reset["provider"], "openrouter")
                self.assertFalse(reset["fallback"])

                # A fresh live reading on the next UTC day also returns to free.
                live_next_day = model_router.select_model(
                    "0804",
                    state_dir=state_dir,
                    account="acct-test",
                    api_key="test-key",
                    models_url=models_url,
                    key_url=key_url,
                    utc_date="2026-12-12",
                )
                self.assertEqual(live_next_day["provider"], "openrouter")
                self.assertFalse(live_next_day["fallback"])
            finally:
                server.shutdown()
                server.server_close()

    def test_failed_key_call_uses_cached_reading_not_paid(self):
        mode = {"fail": False}

        def key_handler():
            if mode["fail"]:
                return 503, {"error": "temporarily unavailable"}
            return 200, {
                "free_model_daily_requests": {
                    "used": 60,
                    "limit": 1000,
                    "remaining": 940,
                },
                "effective_budget": {
                    "limit_usd": 10,
                    "spend_usd": 0.1211,
                    "remaining_usd": 9.8789,
                },
            }

        server, models_url, key_url = start_mock_api(self.SAMPLE_PAYLOAD, key_handler)
        with tempfile.TemporaryDirectory() as tmp:
            state_dir = Path(tmp) / "state"
            try:
                model_router.refresh_roster(
                    state_dir=state_dir,
                    models_url=models_url,
                    api_key="test-key",
                )
                first = model_router.select_model(
                    "0901",
                    state_dir=state_dir,
                    account="acct-test",
                    api_key="test-key",
                    models_url=models_url,
                    key_url=key_url,
                    utc_date="2026-12-11",
                )
                self.assertEqual(first["provider"], "openrouter")
                self.assertFalse(first["fallback"])

                mode["fail"] = True
                cached = model_router.select_model(
                    "0902",
                    state_dir=state_dir,
                    account="acct-test",
                    api_key="test-key",
                    models_url=models_url,
                    key_url=key_url,
                    utc_date="2026-12-11",
                )
                self.assertEqual(cached["provider"], "openrouter")
                self.assertFalse(cached["fallback"])
                self.assertIn("request", cached)

                persisted = model_router.show_state(state_dir)
                cached_entry = persisted["key_status"]["acct-test:2026-12-11"]
                self.assertEqual(cached_entry["remaining"], 940)
            finally:
                server.shutdown()
                server.server_close()

    def test_paid_model_payload_rejected_before_send(self):
        paid_pricing = {
            "openai/paid-model": {"prompt": "0.000001", "completion": "0.000002"},
        }
        with self.assertRaises(model_router.PaidModelError):
            model_router.build_request_payload(
                ["openai/paid-model"],
                pricing_by_model=paid_pricing,
            )
        with self.assertRaises(model_router.PaidModelError):
            model_router.build_request_payload(
                ["a/model:free", "openai/paid-model"],
                pricing_by_model=paid_pricing,
            )
        # A ':free' id with non-zero pricing is also rejected.
        with self.assertRaises(model_router.PaidModelError):
            model_router.build_request_payload(
                ["weird/model:free"],
                pricing_by_model={
                    "weird/model:free": {"prompt": "0.01", "completion": "0"},
                },
            )
        with self.assertRaises(model_router.PaidModelError):
            model_router.assert_payload_free(
                {"models": ["openai/gpt-5"]},
                {"openai/gpt-5": {"prompt": "0.000001"}},
            )

        allowed = model_router.build_request_payload(
            ["free/model:free"],
            pricing_by_model={
                "free/model:free": {
                    "prompt": "0",
                    "completion": "0",
                    "request": "0",
                }
            },
        )
        self.assertEqual(allowed["models"], ["free/model:free"])

    def test_empty_completion_retries_different_model_and_counts_both_attempts(self):
        reasoning_payload = {
            "data": [
                {
                    "id": "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
                    "supported_parameters": ["tools", "reasoning"],
                    "reasoning": {"mandatory": False, "default_enabled": True},
                },
                {
                    "id": "nvidia/nemotron-3-ultra-550b-a55b:free",
                    "supported_parameters": ["tools", "reasoning", "reasoning_effort"],
                    "reasoning": {
                        "mandatory": False,
                        "default_enabled": True,
                        "supported_efforts": ["high", "medium", "none"],
                        "default_effort": "high",
                    },
                },
                {
                    "id": "google/gemma-4-26b-a4b-it:free",
                    "supported_parameters": ["tools", "reasoning"],
                    "reasoning": {"mandatory": False, "default_enabled": False},
                },
            ]
        }
        server, url = start_mock_openrouter(reasoning_payload)
        with tempfile.TemporaryDirectory() as tmp:
            state_dir = Path(tmp) / "state"
            try:
                model_router.refresh_roster(state_dir=state_dir, models_url=url)
            finally:
                server.shutdown()
                server.server_close()

            # Force cursor to pick nemotron-3-nano-omni-30b-a3b-reasoning:free first (index 1)
            # by selecting one unrelated task first.
            pre = model_router.select_model(
                "0700",
                state_dir=state_dir,
                no_network=True,
                utc_date="2026-12-11",
            )
            self.assertEqual(pre["model"], "google/gemma-4-26b-a4b-it:free")
            self.assertFalse(pre["budget_guard"]["reasoning_active"])

            seen_calls = []

            def simulated_completion(provider: str, model: str, selection: dict) -> dict:
                seen_calls.append((provider, model, selection["budget_guard"]))
                if model == "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free":
                    # Simulate observed live failure: reasoning consumed max_tokens=50
                    return {
                        "choices": [
                            {
                                "finish_reason": "length",
                                "message": {
                                    "role": "assistant",
                                    "content": "",
                                    "reasoning": "long chain of thought truncated...",
                                },
                            }
                        ]
                    }
                return {
                    "choices": [
                        {
                            "finish_reason": "stop",
                            "message": {"role": "assistant", "content": "PRIMARY_OK"},
                        }
                    ]
                }

            outcome = model_router.run_with_empty_retry(
                "0701",
                simulated_completion,
                max_retries=2,
                state_dir=state_dir,
                no_network=True,
                utc_date="2026-12-11",
            )

            self.assertEqual(outcome["attempts"], 2)
            self.assertEqual(
                outcome["tried_models"],
                [
                    "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
                    "nvidia/nemotron-3-ultra-550b-a55b:free",
                ],
            )
            self.assertEqual(
                outcome["response"]["choices"][0]["message"]["content"],
                "PRIMARY_OK",
            )
            # Both reasoning models received budget_guard hints
            self.assertTrue(seen_calls[0][2]["reasoning_active"])
            self.assertGreaterEqual(seen_calls[0][2]["min_max_tokens"], 1024)
            self.assertEqual(seen_calls[1][2].get("recommended_reasoning_effort"), "none")

            # Ledger counted initial pre-call (1) + both retry-loop attempts (2) = 3 total
            persisted = model_router.show_state(state_dir)
            self.assertEqual(persisted["daily_ledger"]["default:2026-12-11"], 3)
            self.assertEqual(
                persisted["model_counts"]["nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"],
                1,
            )
            self.assertEqual(
                persisted["model_counts"]["nvidia/nemotron-3-ultra-550b-a55b:free"],
                1,
            )
            self.assertEqual(
                persisted["empty_completion_counts"]["nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"],
                1,
            )
            # Subsequent retry of 0701 sticks to the working model (ultra)
            sticky = model_router.select_model(
                "0701",
                state_dir=state_dir,
                no_network=True,
                utc_date="2026-12-11",
            )
            self.assertEqual(sticky["model"], "nvidia/nemotron-3-ultra-550b-a55b:free")
            self.assertTrue(sticky["reused"])

    def test_empty_completion_bounded_retries_and_tool_calls_not_empty(self):
        # Tool call with empty content must NOT be treated as empty completion
        self.assertFalse(
            model_router.is_empty_completion(
                {
                    "choices": [
                        {
                            "finish_reason": "tool_calls",
                            "message": {
                                "role": "assistant",
                                "content": "",
                                "tool_calls": [{"id": "call_1", "type": "function"}],
                            },
                        }
                    ]
                }
            )
        )
        self.assertTrue(
            model_router.is_empty_completion(
                {"choices": [{"finish_reason": "length", "message": {"content": "   "}}]}
            )
        )

        server, url = start_mock_openrouter(self.SAMPLE_PAYLOAD)
        with tempfile.TemporaryDirectory() as tmp:
            state_dir = Path(tmp) / "state"
            try:
                model_router.refresh_roster(state_dir=state_dir, models_url=url)
            finally:
                server.shutdown()
                server.server_close()

            always_empty = lambda p, m, s: {
                "choices": [{"finish_reason": "length", "message": {"content": ""}}]
            }
            with self.assertRaises(model_router.EmptyCompletionError):
                model_router.run_with_empty_retry(
                    "0702",
                    always_empty,
                    max_retries=2,
                    state_dir=state_dir,
                    no_network=True,
                    utc_date="2026-12-11",
                )
            persisted = model_router.show_state(state_dir)
            # 1 initial + 2 bounded retries = 3 attempts logged
            self.assertEqual(persisted["daily_ledger"]["default:2026-12-11"], 3)


class TestClaimTaskAndJobDefinition(unittest.TestCase):
    def test_concurrent_claim_race_claims_each_task_once(self):
        # Run multiple concurrent trials to exercise real parallel git races
        for trial in range(4):
            with tempfile.TemporaryDirectory() as tmp:
                repo = init_fixture_repo(
                    Path(tmp),
                    [
                        ("0100-superseded.md", "---\ntask_id: \"0100\"\nstatus: superseded\niteration: 0\n---\n"),
                        ("0101-first.md", "---\ntask_id: \"0101\"\nstatus: inbox\niteration: 0\n---\n"),
                        ("0102-second.md", "---\ntask_id: \"0102\"\nstatus: inbox\niteration: 0\n---\n"),
                        ("0103-held.md", "---\ntask_id: \"0103\"\nstatus: inbox\nhold_until: 2099-01-01\n---\n"),
                    ],
                )

                env_a = dict(os.environ, CLAIM_WORKER_ID="worker-A")
                env_b = dict(os.environ, CLAIM_WORKER_ID="worker-B")

                p_a = subprocess.Popen(
                    ["bash", str(CLAIM_SCRIPT), "--repo", str(repo), "--worker", "worker-A"],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    env=env_a,
                )
                p_b = subprocess.Popen(
                    ["bash", str(CLAIM_SCRIPT), "--repo", str(repo), "--worker", "worker-B"],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    env=env_b,
                )

                out_a, err_a = p_a.communicate(timeout=20)
                out_b, err_b = p_b.communicate(timeout=20)

                self.assertEqual(p_a.returncode, 0, f"trial {trial} worker-A failed: {err_a}")
                self.assertEqual(p_b.returncode, 0, f"trial {trial} worker-B failed: {err_b}")

                path_a = out_a.strip()
                path_b = out_b.strip()
                self.assertNotEqual(path_a, path_b, f"double-claimed {path_a} on trial {trial}")
                self.assertEqual(
                    {path_a, path_b},
                    {"mailbox/active/0101-first.md", "mailbox/active/0102-second.md"},
                )

                # Both tasks are in active/, neither remains in inbox/
                for rel in (path_a, path_b):
                    self.assertTrue((repo / rel).is_file())
                    text = (repo / rel).read_text(encoding="utf-8")
                    self.assertIn("status: in_progress", text)
                    self.assertIn("iteration: 1", text)
                self.assertFalse((repo / "mailbox/inbox/0101-first.md").exists())
                self.assertFalse((repo / "mailbox/inbox/0102-second.md").exists())

                # Non-actionable tasks remained untouched in inbox/
                self.assertTrue((repo / "mailbox/inbox/0100-superseded.md").is_file())
                self.assertTrue((repo / "mailbox/inbox/0103-held.md").is_file())

                # 3rd claimer finds empty actionable queue and exits non-zero (1)
                p_c = subprocess.run(
                    ["bash", str(CLAIM_SCRIPT), "--repo", str(repo), "--worker", "worker-C"],
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(p_c.returncode, 1)

                # Working tree is completely clean and history has 2 claim commits + 1 init
                status = git_run(repo, "status", "--short").stdout.strip()
                self.assertEqual(status, "")
                log_lines = git_run(repo, "log", "--oneline").stdout.strip().splitlines()
                self.assertEqual(len(log_lines), 3)

    def test_index_lock_contention_retries_and_succeeds(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = init_fixture_repo(
                Path(tmp),
                [("0201-locked.md", "---\ntask_id: \"0201\"\nstatus: inbox\niteration: 0\n---\n")],
            )
            lock_file = repo / ".git" / "index.lock"
            lock_file.write_text("simulated lock", encoding="utf-8")

            def release_lock():
                time.sleep(0.25)
                if lock_file.exists():
                    lock_file.unlink()

            releaser = threading.Thread(target=release_lock, daemon=True)
            releaser.start()
            cp = subprocess.run(
                ["bash", str(CLAIM_SCRIPT), "--repo", str(repo), "--worker", "worker-B"],
                capture_output=True,
                text=True,
                timeout=15,
            )
            releaser.join(timeout=2)

            self.assertEqual(cp.returncode, 0, cp.stderr)
            self.assertEqual(cp.stdout.strip(), "mailbox/active/0201-locked.md")
            self.assertIn("lock contention", cp.stderr)

    def test_broken_repo_exits_nonzero(self):
        with tempfile.TemporaryDirectory() as tmp:
            cp = subprocess.run(
                ["bash", str(CLAIM_SCRIPT), "--repo", tmp],
                capture_output=True,
                text=True,
            )
            self.assertEqual(cp.returncode, 2)

    def test_soft_lane_preference_and_resume_marker(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = init_fixture_repo(
                Path(tmp),
                [
                    ("0301-game-fog.md", "---\ntask_id: \"0301\"\nstatus: inbox\niteration: 0\n---\nPocket Conquest fog\n"),
                    ("0302-propane-lel.md", "---\ntask_id: \"0302\"\nstatus: inbox\niteration: 0\n---\nPropane LEL sensor\n"),
                ],
            )
            # Prefer infra => picks 0302 first even though 0301 has lower number
            cp1 = subprocess.run(
                ["bash", str(CLAIM_SCRIPT), "--repo", str(repo), "--prefer", "infra", "--resume-marker"],
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertEqual(cp1.stdout.strip(), "mailbox/active/0302-propane-lel.md")
            self.assertTrue((repo / "mailbox/active/.resume-needed").exists())

            # Prefer infra again when only game remains => falls back to 0301
            cp2 = subprocess.run(
                ["bash", str(CLAIM_SCRIPT), "--repo", str(repo), "--prefer", "infra", "--resume-marker"],
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertEqual(cp2.stdout.strip(), "mailbox/active/0301-game-fog.md")
            self.assertEqual(git_run(repo, "status", "--short").stdout.strip(), "")

    def test_depends_on_unmet_task_is_skipped_until_dependency_closes(self):
        # Task 0445: a task whose depends-on ids are not all closed stays in inbox
        with tempfile.TemporaryDirectory() as tmp:
            repo = init_fixture_repo(
                Path(tmp),
                [
                    ("0401-blocked.md", "---\ntask_id: \"0401\"\nstatus: inbox\niteration: 0\ndepends-on: [0501, 0502]\n---\n"),
                    ("0402-free.md", "---\ntask_id: \"0402\"\nstatus: inbox\niteration: 0\ndepends-on: []\n---\n"),
                ],
            )
            (repo / "mailbox" / "staged").mkdir()
            (repo / "mailbox" / "staged" / "0501-first.md").write_text(
                "---\ntask_id: \"0501\"\nstatus: staged\niteration: 1\n---\n", encoding="utf-8"
            )
            (repo / "mailbox" / "archive").mkdir()
            git_run(repo, "add", "mailbox/staged/0501-first.md")
            git_run(repo, "commit", "-m", "stage 0501")

            # 0502 is still open -> 0401 skipped, 0402 claimed
            cp = subprocess.run(
                ["bash", str(CLAIM_SCRIPT), "--repo", str(repo), "--worker", "worker-B"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(cp.returncode, 0, cp.stderr)
            self.assertEqual(cp.stdout.strip(), "mailbox/active/0402-free.md")
            self.assertIn("depends-on unmet", cp.stderr)
            self.assertTrue((repo / "mailbox/inbox/0401-blocked.md").is_file())

            # control: close the last dependency in archive/ -> 0401 becomes claimable
            (repo / "mailbox" / "archive" / "0502-second.md").write_text(
                "---\ntask_id: \"0502\"\nstatus: verified\niteration: 1\n---\n", encoding="utf-8"
            )
            git_run(repo, "add", "mailbox/archive/0502-second.md")
            git_run(repo, "commit", "-m", "archive 0502")
            cp2 = subprocess.run(
                ["bash", str(CLAIM_SCRIPT), "--repo", str(repo), "--worker", "worker-B"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(cp2.returncode, 0, cp2.stderr)
            self.assertEqual(cp2.stdout.strip(), "mailbox/active/0401-blocked.md")

    def test_jobs_worker_b_json_valid(self):
        job = json.loads(JOBS_WORKER_B_JSON.read_text(encoding="utf-8"))
        self.assertIn("worker-B", job["name"])
        self.assertEqual(job["provider"], "openrouter")
        self.assertEqual(job["model"], "openrouter/free")
        self.assertEqual(job["script"], "mailbox-changed.sh")
        self.assertEqual(job["schedule"]["expr"], "*/15 * * * 1-5")
        self.assertIn("claim_task.sh", job["prompt"])
        self.assertIn("model_router.py", job["prompt"])
        self.assertIn("deepseek-flash", job["prompt"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

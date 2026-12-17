#!/usr/bin/env python3
"""mailbox-transition.py — claim/stage a Juno<->Hermes mailbox task.

Implements the transition primitive designed in nordtronics task 0198 (Step 1 of
the parallel-worker design) and wired up by task 0203:

  * an optimistic CAS on refs/heads/main: fetch -> reset -> test -> commit -> push,
    retried with backoff (6 attempts). The push is NEVER forced; a rejected push
    means another writer won the race, so we re-fetch and retry from the new tip.
  * `--mode claim` moves mailbox/inbox/NNNN-*.md -> mailbox/active/NNNN-*.md,
    sets status: in_progress, bumps iteration, writes claimed_by / claimed_at /
    lease_until, and creates the empty resume marker mailbox/active/.resume-needed
    (the wake gate keys on it, so a tick that dies mid-task is wake-visible).
  * `--mode stage` moves mailbox/active/NNNN-*.md -> mailbox/staged/NNNN-*.md,
    sets status: staged (or failed), and deletes .resume-needed in the SAME commit.
    An optional --body-file replaces the staged file's content (the reply body).
  * `--mode release` puts a claimed task back: active -> inbox, status: inbox,
    iteration restored (used when a run cannot start the work at all).

Front-matter is edited textually, so comments, key order and the body survive.

Usage:
  mailbox-transition.py --mode claim --task 0203 --worker cronrunner/c0be50a686c6
  mailbox-transition.py --mode stage --task 0203 --status staged --body-file reply.md
  mailbox-transition.py --mode claim --task 0203 --dry-run

Exit codes: 0 ok, 2 usage/precondition, 3 gave up after N attempts, 4 worktree dirty,
5 claim refused: depends-on unmet (task stays in mailbox/inbox/).
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import shutil
import subprocess
import sys
import time

DEFAULT_REPO = "/home/astroboy/nordtronics"
STATE_DIRS = ("inbox", "active", "staged", "archive")
SENTINEL = "mailbox/active/.resume-needed"
LEASE_MINUTES = 90
MAX_ATTEMPTS = 6


# --------------------------------------------------------------------------- git
def git(repo: str, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    cp = subprocess.run(
        ["git", "-C", repo, *args], capture_output=True, text=True
    )
    if check and cp.returncode != 0:
        raise RuntimeError(
            f"git {' '.join(args)} failed ({cp.returncode}): "
            f"{(cp.stderr or cp.stdout).strip()}"
        )
    return cp


def find_task(repo: str, where: str, task_id: str) -> str | None:
    d = os.path.join(repo, "mailbox", where)
    if not os.path.isdir(d):
        return None
    for name in sorted(os.listdir(d)):
        if re.match(rf"^{re.escape(task_id)}-.*\.md$", name):
            return os.path.join("mailbox", where, name)
    return None


# ------------------------------------------------------------------- frontmatter
FM_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def split_fm(text: str) -> tuple[str, str]:
    m = FM_RE.match(text)
    if not m:
        return "", text
    return m.group(1), text[m.end():]


def fm_get(fm: str, key: str) -> str | None:
    for line in fm.splitlines():
        if line.startswith(f"{key}:"):
            return line.split(":", 1)[1].strip().strip('"').strip("'")
    return None


def fm_list(fm: str, key: str) -> list[str]:
    """Flow list or bare scalar front-matter value -> list of stripped tokens.

    `depends-on: [0440, 0444]`, `depends-on: ["0440", "0444"]` and a bare
    `depends-on: 0440` all parse; an absent or empty field yields [].
    """
    raw = fm_get(fm, key)
    if not raw:
        return []
    raw = raw.strip().strip("[]")
    return [t.strip().strip('"').strip("'") for t in raw.split(",") if t.strip()]


def fm_set(fm: str, key: str, value, quote: bool = False) -> str:
    rendered = f'"{value}"' if quote else str(value)
    lines = fm.splitlines() if fm else []
    out, done = [], False
    for line in lines:
        if line.startswith(f"{key}:") and not done:
            out.append(f"{key}: {rendered}")
            done = True
        else:
            out.append(line)
    if not done:
        # insert before a block-scalar `notes:` so the YAML stays valid
        idx = next(
            (i for i, l in enumerate(out) if re.match(r"^notes:\s*[|>]", l)), len(out)
        )
        out.insert(idx, f"{key}: {rendered}")
    return "\n".join(out)


def write_task(path: str, text: str, updates: dict) -> None:
    fm, body = split_fm(text)
    for key, (value, quote) in updates.items():
        fm = fm_set(fm, key, value, quote)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(f"---\n{fm}\n---\n{body}")


# ----------------------------------------------------------------------- actions
def preconditions(repo: str, allow_dirty: bool) -> None:
    cp = git(repo, "status", "--porcelain", "--untracked-files=no")
    if cp.stdout.strip() and not allow_dirty:
        print(
            "refusing: tracked modifications in the worktree (rule 17 debris must be "
            "backed up and discarded, not committed):\n" + cp.stdout,
            file=sys.stderr,
        )
        raise SystemExit(4)


def sync(repo: str) -> None:
    git(repo, "fetch", "--quiet", "origin", "main")
    head = git(repo, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if head != "main":
        git(repo, "checkout", "-q", "main")
    git(repo, "reset", "--hard", "-q", "origin/main")


def push(repo: str) -> None:
    # never force: a non-fast-forward rejection is the CAS losing the race
    git(repo, "push", "origin", "main")


def now_utc() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def task_closed(repo: str, dep: str) -> bool:
    """A dependency is closed when it sits in mailbox/staged/ or mailbox/archive/."""
    return any(find_task(repo, where, dep) for where in ("staged", "archive"))


def do_claim(repo, task_id, worker, dry_run, allow_dirty):
    preconditions(repo, allow_dirty)
    sync(repo)
    src = find_task(repo, "inbox", task_id)
    if src is None:
        if find_task(repo, "active", task_id):
            print(f"already claimed: {task_id} is in mailbox/active/ — nothing to do")
            return 0
        print(f"error: no mailbox/inbox/{task_id}-*.md at origin/main", file=sys.stderr)
        return 2
    dst = src.replace("mailbox/inbox/", "mailbox/active/", 1)
    with open(os.path.join(repo, src), encoding="utf-8") as fh:
        text = fh.read()
    fm, _ = split_fm(text)
    # Dependency gate (task 0445): a task whose depends-on ids are not all closed
    # stays in inbox and is never claimed.
    unmet = [d for d in fm_list(fm, "depends-on") if not task_closed(repo, d)]
    if unmet:
        print(
            f"blocked: {task_id} depends-on unmet: {', '.join(unmet)} "
            f"(not in mailbox/staged/ or mailbox/archive/) — leaving in inbox",
            file=sys.stderr,
        )
        return 5
    iteration = int(fm_get(fm, "iteration") or 0) + 1
    claimed_at = now_utc()
    lease_until = claimed_at + dt.timedelta(minutes=LEASE_MINUTES)
    print(f"claim {task_id}: {src} -> {dst}")
    print(f"  status=in_progress iteration={iteration} worker={worker}")
    print(f"  claimed_at={claimed_at.isoformat()} lease_until={lease_until.isoformat()}")
    print(f"  sentinel: {SENTINEL}")
    if dry_run:
        return 0
    git(repo, "mv", src, dst)
    write_task(
        os.path.join(repo, dst),
        text,
        {
            "status": ("in_progress", False),
            "iteration": (iteration, False),
            "claimed_by": (worker, True),
            "claimed_at": (claimed_at.isoformat(), True),
            "lease_until": (lease_until.isoformat(), True),
        },
    )
    sentinel = os.path.join(repo, SENTINEL)
    os.makedirs(os.path.dirname(sentinel), exist_ok=True)
    open(sentinel, "w").close()
    git(repo, "add", dst, SENTINEL)
    git(repo, "commit", "-q", "-m", f"Pickup {task_id}: claim (status in_progress, iteration {iteration})")
    push(repo)
    print("committed + pushed: " + git(repo, "log", "--oneline", "-1").stdout.strip())
    return 0


def do_stage(repo, task_id, status, body_file, dry_run, allow_dirty):
    preconditions(repo, allow_dirty)
    sync(repo)
    src = find_task(repo, "active", task_id)
    if src is None:
        if find_task(repo, "staged", task_id):
            print(f"already staged: {task_id} is in mailbox/staged/ — nothing to do")
            return 0
        print(f"error: no mailbox/active/{task_id}-*.md at origin/main", file=sys.stderr)
        return 2
    dst = src.replace("mailbox/active/", "mailbox/staged/", 1)
    print(f"stage {task_id}: {src} -> {dst} (status={status})")
    if body_file:
        print(f"  reply body from {body_file} ({os.path.getsize(body_file)} bytes)")
    sentinel = os.path.join(repo, SENTINEL)
    print(f"  sentinel deleted in the same commit: {os.path.exists(sentinel)}")
    if dry_run:
        return 0
    os.makedirs(os.path.join(repo, "mailbox", "staged"), exist_ok=True)
    git(repo, "mv", src, dst)
    target = os.path.join(repo, dst)
    if body_file:
        with open(body_file, encoding="utf-8") as fh:
            text = fh.read()
    else:
        with open(target, encoding="utf-8") as fh:
            text = fh.read()
    write_task(target, text, {"status": (status, False)})
    if os.path.exists(sentinel):
        os.remove(sentinel)
    git(repo, "add", dst)
    git(repo, "add", "-A", "mailbox/active")
    git(repo, "commit", "-q", "-m", f"Stage {task_id}: {status}")
    push(repo)
    print("committed + pushed: " + git(repo, "log", "--oneline", "-1").stdout.strip())
    return 0


def do_release(repo, task_id, dry_run, allow_dirty):
    preconditions(repo, allow_dirty)
    sync(repo)
    src = find_task(repo, "active", task_id)
    if src is None:
        print(f"error: no mailbox/active/{task_id}-*.md", file=sys.stderr)
        return 2
    dst = src.replace("mailbox/active/", "mailbox/inbox/", 1)
    os.makedirs(os.path.join(repo, "mailbox", "inbox"), exist_ok=True)
    with open(os.path.join(repo, src), encoding="utf-8") as fh:
        text = fh.read()
    fm, _ = split_fm(text)
    iteration = max(0, int(fm_get(fm, "iteration") or 1) - 1)
    print(f"release {task_id}: {src} -> {dst} (status=inbox, iteration={iteration})")
    if dry_run:
        return 0
    git(repo, "mv", src, dst)
    write_task(
        os.path.join(repo, dst),
        text,
        {"status": ("inbox", False), "iteration": (iteration, False)},
    )
    sentinel = os.path.join(repo, SENTINEL)
    if os.path.exists(sentinel):
        os.remove(sentinel)
    git(repo, "add", "-A", "mailbox/active")
    git(repo, "add", dst)
    git(repo, "commit", "-q", "-m", f"Release {task_id}: back to inbox")
    push(repo)
    print("committed + pushed: " + git(repo, "log", "--oneline", "-1").stdout.strip())
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Claim/stage/release a mailbox task with fetch-reset-test-commit-push retry "
        "(never force-pushing). Designed for the drain-mode worker (task 0198/0203)."
    )
    ap.add_argument("--mode", required=True, choices=["claim", "stage", "release"])
    ap.add_argument("--task", required=True, help="task id, e.g. 0203")
    ap.add_argument("--worker", default=None, help="worker id for claimed_by (claim mode)")
    ap.add_argument("--status", default="staged", choices=["staged", "failed"],
                    help="staged status (stage mode, default staged)")
    ap.add_argument("--body-file", default=None,
                    help="file whose content replaces the task file (stage mode)")
    ap.add_argument("--repo", default=os.environ.get("MAILBOX_REPO", DEFAULT_REPO))
    ap.add_argument("--attempts", type=int, default=MAX_ATTEMPTS)
    ap.add_argument("--dry-run", action="store_true", help="print the transition, change nothing")
    ap.add_argument("--allow-dirty", action="store_true",
                    help="proceed despite tracked worktree edits (refused by default)")
    a = ap.parse_args(argv)

    if a.mode == "claim" and not a.worker:
        if not a.dry_run:
            ap.error("--worker is required for --mode claim")

    last = None
    for attempt in range(1, a.attempts + 1):
        try:
            if a.mode == "claim":
                return do_claim(a.repo, a.task, a.worker, a.dry_run, a.allow_dirty)
            if a.mode == "stage":
                return do_stage(a.repo, a.task, a.status, a.body_file, a.dry_run, a.allow_dirty)
            return do_release(a.repo, a.task, a.dry_run, a.allow_dirty)
        except RuntimeError as exc:
            last = exc
            msg = str(exc)
            # only a racing push is worth retrying; anything else is a real fault
            if "non-fast-forward" not in msg and "rejected" not in msg and "fetch" not in msg:
                raise
            backoff = min(2 ** attempt, 32)
            print(f"attempt {attempt}/{a.attempts} lost the race ({msg.splitlines()[0]}); "
                  f"retrying in {backoff}s", file=sys.stderr)
            if attempt < a.attempts:
                time.sleep(backoff)
    print(f"gave up after {a.attempts} attempts: {last}", file=sys.stderr)
    return 3


if __name__ == "__main__":
    sys.exit(main())

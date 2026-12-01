"""Post-hoc LSP sweep for edits Hermes did not make itself (task 0304, Newton gap).

Hermes's edit-time diagnostics only see edits that go through its own write_file /
patch tools. A sub-agent that edits directly (Newton through Herdr, a human in an
editor) bypasses them, because the language server lives in the Hermes process.

This script closes that gap as a workflow step: run it in a checkout after such an
edit and it asks the same servers for diagnostics on every changed file.

    HERMES_HOME=~/.hermes/profiles/cronrunner \
      ~/.hermes/hermes-agent/venv/bin/python lsp_sweep.py [--git] [--root DIR] [paths...]

    --git        take the paths from `git diff --name-only HEAD` (+ untracked md/py/
                 ts/js/c/cpp/h/yaml/sh files) in --root
    --root DIR   repository root to run git in (default: cwd)

Exit status: 0 when no diagnostics were found, 1 when any file reported one,
2 on a usage/service error. Read-only: it opens files, never writes them.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, "/home/astroboy/.hermes/hermes-agent")

SWEEP_SUFFIXES = {
    ".py", ".pyi", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".mts", ".cts",
    ".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx",
    ".sh", ".bash", ".zsh", ".ksh", ".yaml", ".yml",
}


def changed_paths(root: Path) -> list[Path]:
    out = subprocess.run(
        ["git", "-C", str(root), "diff", "--name-only", "HEAD"],
        capture_output=True, text=True, check=False,
    )
    names = [line.strip() for line in out.stdout.splitlines() if line.strip()]
    untracked = subprocess.run(
        ["git", "-C", str(root), "ls-files", "--others", "--exclude-standard"],
        capture_output=True, text=True, check=False,
    )
    names += [line.strip() for line in untracked.stdout.splitlines() if line.strip()]
    seen: list[Path] = []
    for name in names:
        path = (root / name).resolve()
        if path.suffix in SWEEP_SUFFIXES and path.is_file() and path not in seen:
            seen.append(path)
    return seen


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--git", action="store_true")
    ap.add_argument("--root", default=".")
    ap.add_argument("paths", nargs="*")
    args = ap.parse_args()

    from agent.lsp.manager import LSPService

    svc = LSPService.create_from_config()
    if svc is None:
        print("lsp: service unavailable (disabled or unbuildable from config)")
        return 2

    root = Path(args.root).resolve()
    targets = [Path(p).resolve() for p in args.paths]
    if args.git:
        targets += changed_paths(root)

    if not targets:
        print("lsp sweep: nothing to check")
        svc.shutdown()
        return 0

    total = 0
    for path in targets:
        diags = svc.get_diagnostics_sync(str(path), delta=False, timeout=30.0)
        print(f"{path}: {len(diags)} diagnostic(s)")
        for d in diags:
            start = (d.get("range") or {}).get("start") or {}
            print(
                "  [{line}:{col}] {msg} [{code}] ({source})".format(
                    line=start.get("line", -1) + 1,
                    col=start.get("character", -1) + 1,
                    msg=d.get("message", ""),
                    code=d.get("code", ""),
                    source=d.get("source", ""),
                )
            )
        total += len(diags)
    print(f"lsp sweep: {total} diagnostic(s) across {len(targets)} file(s)")
    svc.shutdown()
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())

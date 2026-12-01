"""Reproducible LSP diagnostics probe for mailbox task 0304.

Run with the cronrunner profile's HERMES_HOME so the service is built from that
profile's config:

    HERMES_HOME=/home/astroboy/.hermes/profiles/cronrunner \
        /home/astroboy/.hermes/hermes-agent/venv/bin/python \
        ~/.hermes/profiles/cronrunner/cache/scratch/0304/lsp_probe.py <file>

Prints the resolved trusted_workspaces, whether LSP is enabled for the file, and
every diagnostic the server returns for it. Read-only: opens the file, never writes.
"""
import json
import sys

sys.path.insert(0, "/home/astroboy/.hermes/hermes-agent")

from agent.lsp.manager import LSPService  # noqa: E402


def main(path: str) -> int:
    svc = LSPService.create_from_config()
    if svc is None:
        print("service: None (lsp disabled or unbuildable from config)")
        return 2
    status = svc.get_status()
    print("enabled:", status.get("enabled"))
    print("trusted_workspaces:", json.dumps(status.get("trusted_workspaces")))
    print("untrusted_skipped:", json.dumps(status.get("untrusted_skipped")))
    print("handles/at:", svc.enabled_for(path))

    # Trust matrix: what the gate says with the configured list vs. with no list
    # (the pre-0304 state), from this process's own cwd anchor.
    import os

    from agent.lsp.workspace import (
        is_trusted_workspace,
        normalize_path,
        operator_workspace_roots,
    )

    root = normalize_path("/home/astroboy/nordtronics")
    ops = operator_workspace_roots()
    print("cwd:", os.getcwd())
    print("operator_workspace_roots:", json.dumps(sorted(ops)))
    print("trusted  now       :", is_trusted_workspace(root, status.get("trusted_workspaces") or [], ops))
    print("trusted  no-config :", is_trusted_workspace(root, [], ops))

    diags = svc.get_diagnostics_sync(path, delta=False, timeout=30.0)
    print("diagnostics:", len(diags))
    for d in diags:
        rng = d.get("range") or {}
        start = rng.get("start") or {}
        print(
            "  [{line}:{col}] {msg} [{code}] ({source})".format(
                line=start.get("line", -1) + 1,
                col=start.get("character", -1) + 1,
                msg=d.get("message", ""),
                code=d.get("code", ""),
                source=d.get("source", ""),
            )
        )
    svc.shutdown()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))

"""Mechanism probe for task 0304: what lsp.trusted_workspaces actually changes.

Two questions, answered against the live registry in the cronrunner profile:

1. For a server that runs project code (gopls), is the workspace denied when it is
   not trusted, and allowed when it is? (manager._untrusted_denied)
2. For pyright (an UNTRUSTED_SAFE_SERVER), what interpreter does it get? Trusted
   workspaces hand pyright the project's own .venv/venv; untrusted ones get the
   pinned Hermes python. A repo that actually has a venv is used as the witness.

Read-only: imports the registry, computes, never writes or spawns.
"""
import json
import sys

sys.path.insert(0, "/home/astroboy/.hermes/hermes-agent")

from agent.lsp.manager import LSPService  # noqa: E402
from agent.lsp.servers import SERVERS, _detect_python  # noqa: E402
from agent.lsp.workspace import operator_workspace_roots  # noqa: E402

TRUSTED_ROOT = "/home/astroboy/nordtronics"
VENV_REPO = "/home/astroboy/.hermes/hermes-agent"  # has venv/, not in trusted_workspaces


def main() -> int:
    svc = LSPService.create_from_config()
    if svc is None:
        print("service: None")
        return 2
    status = svc.get_status()
    trusted_list = status.get("trusted_workspaces") or []
    ops = operator_workspace_roots()
    print("trusted_workspaces:", json.dumps(trusted_list))
    print("operator_workspace_roots:", json.dumps(sorted(ops)))
    print()

    print("=== 1. gate for a server that runs project code (gopls) ===")
    gopls = next(s for s in SERVERS if s.server_id == "gopls")
    for trusted in (False, True):
        denied = svc._untrusted_denied(gopls, TRUSTED_ROOT, TRUSTED_ROOT + "/x.go", trusted)
        print(f"  trusted={trusted!s:5s} -> denied={denied}")
    print()

    print("=== 2. pyright interpreter, trusted vs untrusted ===")
    print("  untrusted (root=None)          :", _detect_python(None))
    print("  trusted   (nordtronics)        :", _detect_python(TRUSTED_ROOT))
    print("  trusted   (hermes-agent, venv) :", _detect_python(VENV_REPO))
    svc.shutdown()
    return 0


if __name__ == "__main__":
    sys.exit(main())

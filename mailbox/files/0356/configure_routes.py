import sys, json
sys.path.insert(0, "/home/astroboy/.hermes/hermes-agent")
sys.path.insert(0, "/home/astroboy/.hermes/plugins/advanced-delegation")

routes = [
    {
        "name": "fast",
        "description": "routine work: file ops, sweeps, formatting, simple edits",
        "provider": "deepseek",
        "model": "deepseek-flash",
    },
    {
        "name": "deep",
        "description": "hard reasoning: debugging, design trade-offs, code review",
        "provider": "deepseek",
        "model": "deepseek-v4-pro",
    },
]

import store
from hermes_cli import config as hconfig
_path = str(hconfig.get_config_path())
assert _path == "/home/astroboy/.hermes/config.yaml", _path
print("writing to:", _path)

problems = []
for i, r in enumerate(routes):
    others = [o for j, o in enumerate(routes) if j != i]
    p = store.validate_route(r, others)
    print(f"validate {r['name']}: {p or 'OK'}")
    problems.extend(p)
if problems:
    raise SystemExit("refusing to save: " + "; ".join(problems))

store.save_routes(routes, default="fast")
store.set_mode("model_map")
print("--- after ---")
sec = store.delegation_section()
print("mode:", store.current_mode(sec))
print("default:", store.route_default(sec))
for r in store.routes(sec):
    print(" route:", json.dumps(r, sort_keys=True))

#!/usr/bin/env python3
"""0317: old-engine vs new-engine discriminators, same request, side by side.

8799 = the backup of the 0309 install (what the preview bridge ran before this
task); 8768 = the redeployed install from hermes/0315-splash-home @ 2b1617d1.
Both run the SAME server.py, so /health says "1.1" on both -- the version
marker cannot tell them apart. These two probes can.
"""
import json
import sys
import urllib.request
import urllib.error

sys.path.insert(0, "/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0317")
import proof_spent_counts as P
import pocket_conquest as pc

BASES = [("old (0309 install, port 8799)", "http://127.0.0.1:8799"),
         ("new (2b1617d1, port 8768)", "http://127.0.0.1:8768")]


def post(base, path, body):
    req = urllib.request.Request(base + path, data=json.dumps(body).encode(), method="POST")
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def health(base):
    with urllib.request.urlopen(base + "/health", timeout=10) as r:
        return r.read().decode()


print("== health on each (same marker: the deploy cannot be identified from it)")
for label, base in BASES:
    print("   %-32s %s" % (label, health(base).strip()))

print()
print("== probe A: create with a 5-army stack carrying spent=3 (2 fresh armies)")
pos = pc.initial_position()
pos["grid"]["B2"].update({"armies": 5, "built_armies": 0, "spent": 3, "moved": True})
payload = P.page_payload_v11(pos, "nord")
print("   request tile B2: %s" % json.dumps(payload["board"]["B2"]))
for label, base in BASES:
    st, body = post(base, "/games", {"game": "pocket-conquest", "version": "1.1",
                                     "mode": "juno", "state": payload})
    tile = (json.loads(body).get("state", {}).get("tiles", {}) or {}).get("B2", {})
    print("   %-32s status=%s reply B2=%s" % (
        label, st, json.dumps({k: tile.get(k) for k in ("armies", "immobile", "spent")})))

print()
print("== probe B: create with immobile 3 + spent 3 on a 5-army stack (6 > 5, illegal)")
pos2 = pc.initial_position()
pos2["grid"]["B2"].update({"armies": 5, "built_armies": 3, "spent": 3, "moved": True})
payload2 = P.page_payload_v11(pos2, "nord")
print("   request tile B2: %s" % json.dumps(payload2["board"]["B2"]))
for label, base in BASES:
    st, body = post(base, "/games", {"game": "pocket-conquest", "version": "1.1",
                                     "mode": "juno", "state": payload2})
    print("   %-32s status=%s body=%s" % (label, st, body.strip()[:120]))

#!/usr/bin/env python3
"""0395 re-verifier: HA cadence + entity liveness for propane-bench-test-32.

Reads HASS_URL / HASS_TOKEN from ~/.hermes/.env, asks the recorder for the last
N minutes of the five throttled entities and prints each one's median gap,
sample count and rows/day, plus the device entity table and any unavailable
entity. Exit 0 when every throttled entity has a median gap in 8..12 s and no
entity is `unavailable`.

    /usr/bin/python3 mailbox/files/0395/verify-0395.py [minutes]
"""
import datetime
import json
import os
import statistics
import subprocess
import sys
import urllib.request

ENTITIES = [
    "sensor.propane_bench_test_32_ads_a0",
    "sensor.propane_bench_test_32_a0_averaged",
    "sensor.propane_bench_test_32_mq_6_sensor_volts",
    "sensor.propane_bench_test_32_mq_6_rs",
    "sensor.propane_bench_test_32_rs_over_r0",
]


def env():
    out = subprocess.run(
        ["bash", "-lc", "set -a; . ~/.hermes/.env; set +a; "
         'printf "%s\\n%s\\n" "$HASS_URL" "$HASS_TOKEN"'],
        capture_output=True, text=True, check=True).stdout.splitlines()
    return out[0].rstrip("/"), out[1]


def get(url, token, path):
    req = urllib.request.Request(url + path, headers={"Authorization": "Bearer " + token})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8", "replace"), strict=False)


def main():
    minutes = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    url, token = env()
    start = (datetime.datetime.now(datetime.timezone.utc)
             - datetime.timedelta(minutes=minutes)).strftime("%Y-%m-%dT%H:%M:%SZ")
    ok = True
    hist = get(url, token, f"/api/history/period/{start}?filter_entity_id="
                             + ",".join(ENTITIES) + "&minimal_response")
    print(f"# cadence over the last {minutes} min (recorder history)")
    for series in hist:
        if not series:
            continue
        eid = series[0]["entity_id"]
        ts = [datetime.datetime.fromisoformat(s.get("last_updated") or s.get("last_changed"))
              for s in series]
        gaps = [(b - a).total_seconds() for a, b in zip(ts, ts[1:])]
        if len(gaps) < 5:
            print(f"{eid:55s} too few samples ({len(gaps)})")
            ok = False
            continue
        med = statistics.median(gaps)
        span = (ts[-1] - ts[0]).total_seconds()
        rows = round(len(ts) / span * 86400)
        good = 8.0 <= med <= 12.0
        ok = ok and good
        print(f"{eid:55s} n={len(ts):4d} median={med:5.2f}s rows/day={rows:6d} "
              f"{'OK' if good else 'FAIL'}")

    states = get(url, token, "/api/states")
    ents = [s for s in states if "propane_bench_test_32" in s["entity_id"]]
    bad = [s["entity_id"] for s in ents if s["state"] == "unavailable"]
    print(f"\n# device entities: {len(ents)} total, {len(bad)} unavailable"
          + (f" -> {bad}" if bad else ""))
    ok = ok and len(ents) == 26 and not bad
    print("\nRESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

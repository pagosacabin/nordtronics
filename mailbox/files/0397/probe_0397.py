#!/usr/bin/env python3
"""0397 — read-only HA sensor-outage layer diagnostic.

Reads only: REST /api/states, /api/history; websocket registry/repairs/system_log/
statistics; LAN ping + neighbour table + mDNS browse.

Takes NO state-changing action against HA, the broker, or any node.
Credentials come from ~/.hermes/.env (HASS_URL, HASS_TOKEN) and are never written out.

Usage: python3 probe_0397.py [outdir]
"""
import asyncio, json, os, re, subprocess, sys, urllib.parse, urllib.request
import datetime as dt

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)

TARGETS = {
    "sensor.pump_house_temperature": "Pump house temp",
    "sensor.pump_house_humidity": "Pump house RH",
    "sensor.bathroom_temperature": "Bathroom temp",
    "sensor.bathroom_humidity": "Bathroom RH",
    "binary_sensor.c4002_presence_presence": "Presence",
    "sensor.jk_bms_jk_bms_state_of_charge": "Battery SOC",
}
TANKS = [f"sensor.fill_level" if i == 1 else f"sensor.fill_level_{i}" for i in range(1, 8)]


def load_env():
    env = {}
    for line in open(os.path.expanduser("~/.hermes/.env")):
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.strip().split("=", 1)
            env[k] = v.strip().strip('"').strip("'")
    return env


ENV = load_env()
BASE, TOK = ENV["HASS_URL"], ENV["HASS_TOKEN"]
WS_URL = BASE.replace("http://", "ws://").replace("https://", "wss://") + "/api/websocket"


def api(path):
    r = urllib.request.Request(BASE + path, headers={"Authorization": "Bearer " + TOK})
    return json.load(urllib.request.urlopen(r, timeout=90))


def iso_local(t):
    if isinstance(t, (int, float)):
        secs = t / 1000.0 if t > 1e11 else float(t)   # statistics 'start' arrives in ms
        d = dt.datetime.fromtimestamp(secs, dt.timezone.utc)
    else:
        d = dt.datetime.fromisoformat(str(t).replace("Z", "+00:00"))
    return d.astimezone(dt.timezone(dt.timedelta(hours=-7))).strftime("%Y-%m-%d %H:%M MST")


class Sock:
    def __init__(self, ws):
        self.ws, self.i = ws, 0

    async def cmd(self, typ, data=None, timeout=90):
        self.i += 1
        msg = {"id": self.i, "type": typ}
        if data:
            msg.update(data)
        await self.ws.send(json.dumps(msg))
        while True:
            r = json.loads(await asyncio.wait_for(self.ws.recv(), timeout=timeout))
            if r.get("id") == self.i:
                return r


async def collect_ws():
    import websockets
    out = {}
    async with websockets.connect(WS_URL, max_size=64 * 1024 * 1024) as ws:
        await ws.recv()
        await ws.send(json.dumps({"type": "auth", "access_token": TOK}))
        await ws.recv()
        s = Sock(ws)
        for name, cmd, payload in [
            ("entity_registry", "config/entity_registry/list", None),
            ("device_registry", "config/device_registry/list", None),
            ("config_entries", "config_entries/get", None),
            ("repairs", "repairs/list_issues", None),
            ("system_log", "system_log/list", None),
            ("statistics", "recorder/statistics_during_period", {
                "start_time": "2026-09-01T00:00:00+00:00",
                "end_time": dt.datetime.now(dt.timezone.utc).isoformat(),
                "statistic_ids": list(TARGETS) + TANKS,
                "period": "hour", "types": ["mean", "min", "max"]}),
        ]:
            try:
                r = await s.cmd(cmd, payload)
                out[name] = r.get("result") if r.get("success") else {"error": r.get("error")}
            except Exception as e:
                out[name] = {"error": repr(e)}
    return out


def lan_probe():
    """Read-only LAN evidence: neighbour table, ping of known/derived IPs, mDNS browse."""
    res = {}
    macs = {"c4002": "9c:cc:01:d0:64:6c", "jk_bms": "80:f1:b2:a7:bc:88"}
    try:
        # bounded sweep to populate the ARP cache, then read it
        for i in range(1, 255):
            subprocess.Popen(["ping", "-c1", "-W1", f"192.168.1.{i}"],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["sleep", "8"])
        neigh = subprocess.run(["ip", "neigh"], capture_output=True, text=True).stdout
        res["ip_neigh"] = neigh
        res["mac_present"] = {k: (v.lower() in neigh.lower()) for k, v in macs.items()}
        res["ping"] = {}
        for ip in ["192.168.1.72", "192.168.1.132", "192.168.1.234"]:
            rc = subprocess.run(["ping", "-c1", "-W1", ip],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode
            res["ping"][ip] = "responds" if rc == 0 else "no-response"
        try:
            res["mdns_esphome"] = subprocess.run(
                ["timeout", "7", "avahi-browse", "-rpt", "_esphomelib._tcp"],
                capture_output=True, text=True).stdout
        except Exception as e:
            res["mdns_esphome"] = repr(e)
    except Exception as e:
        res["error"] = repr(e)
    return res


def main():
    env_info = {"hass_url_host": urllib.parse.urlparse(BASE).hostname,
                "probe_started": dt.datetime.now(dt.timezone.utc).isoformat()}
    cfg = api("/api/config")
    states = api("/api/states")
    ws_data = asyncio.run(collect_ws())

    unavailable = [{"entity_id": s["entity_id"],
                    "friendly_name": s["attributes"].get("friendly_name"),
                    "state": s["state"],
                    "last_changed": s["last_changed"],
                    "last_updated": s["last_updated"]}
                   for s in states if s["state"] == "unavailable"]

    # last real value per target, from long-term statistics (survives recorder purge)
    stats = ws_data.get("statistics") or {}
    last_seen = {}
    for eid in list(TARGETS) + TANKS:
        pts = stats.get(eid) or []
        if pts:
            last_seen[eid] = {"last_hour": pts[-1]["start"],
                              "last_local": iso_local(pts[-1]["start"]),
                              "mean": pts[-1].get("mean"), "min": pts[-1].get("min"),
                              "max": pts[-1].get("max"), "points": len(pts)}
        else:
            last_seen[eid] = {"points": 0, "note": "no long-term statistics for this id"}

    # state history (note: recorder state table begins 2026-12-06T23:44Z — DB reset/restore)
    hist = {}
    for eid in list(TARGETS) + TANKS:
        try:
            start = urllib.parse.quote("2026-11-01T00:00:00+00:00", safe="")
            h = api(f"/api/history/period/{start}?" + urllib.parse.urlencode(
                {"filter_entity_id": eid, "no_attributes": "", "minimal_response": "",
                 "end_time": dt.datetime.now(dt.timezone.utc).isoformat()}))
            ser = h[0] if h else []
            hist[eid] = [{"t": x.get("last_changed"), "state": x.get("state")} for x in ser]
        except Exception as e:
            hist[eid] = [{"error": repr(e)}]

    lan = lan_probe()

    artifacts = {
        "run.json": {"env": env_info, "core": {k: cfg.get(k) for k in
                     ("version", "location_name", "time_zone", "state")}},
        "states-unavailable.json": unavailable,
        "registry.json": {k: ws_data.get(k) for k in
                          ("entity_registry", "device_registry", "config_entries")},
        "repairs.json": ws_data.get("repairs"),
        "system-log.json": ws_data.get("system_log"),
        "statistics-last.json": last_seen,
        "history.json": hist,
        "lan.json": lan,
    }
    for name, body in artifacts.items():
        with open(os.path.join(OUT, name), "w") as f:
            json.dump(body, f, indent=1, sort_keys=True)

    print(f"HA {cfg.get('version')} state={cfg.get('state')} entities={len(states)} "
          f"unavailable={len(unavailable)}")
    print(f"artifacts written to {OUT}")
    for eid, v in last_seen.items():
        print(f"  {eid:42s} last_stats={v.get('last_local','-'):22s} mean={v.get('mean')}")
    print("LAN mac_present:", lan.get("mac_present"), "ping:", lan.get("ping"))


if __name__ == "__main__":
    main()

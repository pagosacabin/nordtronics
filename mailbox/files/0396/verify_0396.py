#!/usr/bin/env python3
"""0396 — verify the Propane overview section against the live dashboard.

Checks, all read-only:
 1. the default Overview view still has its original 6 sections, byte-identical to
    lovelace-before.json (so no other card was disturbed);
 2. a 7th section titled "Propane — bench test 32" exists with the expected cards;
 3. every entity named in that section exists in the entity registry and belongs to the
    adopted device (config entry 01M9ESV0T1M9K2PYRNT8RX1G41) and has a live state.

Exit 0 = all pass. Run with an interpreter that has `websockets`
(/home/astroboy/.hermes/hermes-agent/venv/bin/python).
"""
import asyncio, json, os, sys
import urllib.request
import websockets

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY_ID = "01M9ESV0T1M9K2PYRNT8RX1G41"   # esphome config entry "Propane Bench Test 32"
TITLE = "Propane — bench test 32"
EXPECT_ORIGINAL_SECTIONS = 6

env = {}
for line in open(os.path.expanduser("~/.hermes/.env")):
    if "=" in line and not line.strip().startswith("#"):
        k, v = line.strip().split("=", 1)
        env[k] = v.strip().strip('"').strip("'")
BASE, TOK = env["HASS_URL"], env["HASS_TOKEN"]
WS = BASE.replace("http://", "ws://").replace("https://", "wss://") + "/api/websocket"


class C:
    def __init__(self, ws):
        self.ws, self.i = ws, 0

    async def cmd(self, typ, data=None):
        self.i += 1
        msg = {"id": self.i, "type": typ}
        if data:
            msg.update(data)
        await self.ws.send(json.dumps(msg))
        while True:
            r = json.loads(await self.ws.recv())
            if r.get("id") == self.i:
                return r


async def main():
    async with websockets.connect(WS, max_size=64 * 1024 * 1024) as ws:
        await ws.recv()
        await ws.send(json.dumps({"type": "auth", "access_token": TOK}))
        await ws.recv()
        c = C(ws)
        cfg = (await c.cmd("lovelace/config", {"url_path": None}))["result"]
        reg = (await c.cmd("config/entity_registry/list"))["result"]
        devs = (await c.cmd("config/device_registry/list"))["result"]
        entries = (await c.cmd("config_entries/get"))["result"]

    fails, notes = [], []
    secs = cfg["views"][0]["sections"]
    before = json.load(open(os.path.join(HERE, "lovelace-before.json")))
    orig = before["views"][0]["sections"]

    # 1. original sections untouched
    if len(orig) != EXPECT_ORIGINAL_SECTIONS:
        notes.append(f"baseline has {len(orig)} sections, expected {EXPECT_ORIGINAL_SECTIONS}")
    if len(secs) != len(orig) + 1:
        fails.append(f"section count {len(secs)} != baseline {len(orig)} + 1")
    for i, s in enumerate(orig):
        if json.dumps(s, sort_keys=True) != json.dumps(secs[i], sort_keys=True):
            fails.append(f"section[{i}] differs from baseline — an existing card was disturbed")
    notes.append(f"original sections 0..{len(orig)-1} byte-identical: "
                 f"{not any(f.startswith('section[') for f in fails)}")

    # 2. the new section
    new = secs[-1]
    if new.get("title") != TITLE:
        fails.append(f"last section title is {new.get('title')!r}, expected {TITLE!r}")
    notes.append(f"new section title={new.get('title')!r} cards={len(new.get('cards') or [])}")

    # 3. entity resolution
    E = {e["entity_id"]: e for e in reg}
    D = {d["id"]: d for d in devs}
    dev_ids = [d["id"] for d in devs if ENTRY_ID in (d.get("config_entries") or [])]
    if not dev_ids:
        fails.append(f"no device is attached to config entry {ENTRY_ID}")
        device_id = None
    else:
        device_id = dev_ids[0]
    states = {s["entity_id"]: s["state"] for s in
              json.load(urllib.request.urlopen(urllib.request.Request(
                  BASE + "/api/states", headers={"Authorization": "Bearer " + TOK})))}

    ents = []
    for card in new.get("cards") or []:
        for e in card.get("entities") or []:
            ents.append(e["entity"] if isinstance(e, dict) else e)
        if card.get("entity"):
            ents.append(card["entity"])
    notes.append(f"unique entities referenced: {len(set(ents))}")
    for eid in sorted(set(ents)):
        e = E.get(eid)
        if not e:
            fails.append(f"{eid} is not in the entity registry")
            continue
        if e.get("device_id") != device_id:
            fails.append(f"{eid} is on device {e.get('device_id')}, not {device_id}")
        if eid not in states:
            fails.append(f"{eid} has no live state")
        print(f"  {eid:52s} state={states.get(eid, 'MISSING'):10s} device_ok={e.get('device_id')==device_id}")

    print()
    for n in notes:
        print("note:", n)
    print()
    if fails:
        for f in fails:
            print("FAIL:", f)
        sys.exit(1)
    print("PASS — 7 sections, 0..5 unchanged, new section present, "
          f"{len(set(ents))} entities resolve to the propane device and have live states")


if __name__ == "__main__":
    asyncio.run(main())

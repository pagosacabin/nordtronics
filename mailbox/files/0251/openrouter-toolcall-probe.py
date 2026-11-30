
import json, urllib.request, time
KEY = open("/home/astroboy/.hermes/openrouter-api-key.txt").read().strip()
def post(payload, timeout=240):
    h = {"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"}
    r = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(payload).encode(), headers=h)
    t0=time.time()
    try:
        with urllib.request.urlopen(r, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode()), time.time()-t0
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode(), time.time()-t0
TOOLS=[{"type":"function","function":{"name":"ping","description":"ping","parameters":{"type":"object","properties":{},"required":[]}}}]
s,d,dt = post({"model":"nvidia/nemotron-3-ultra-550b-a55b:free",
 "messages":[{"role":"user","content":"Call the ping tool once. Nothing else."}],
 "tools":TOOLS,"tool_choice":"auto","max_tokens":600,"reasoning":{"effort":"minimal"}})
print("HTTP",s,f"{dt:.1f}s")
if s==200:
    m=d["choices"][0]["message"]
    print("model:", d.get("model"), "provider:", d.get("provider"))
    print("content:", repr(m.get("content"))[:200])
    print("tool_calls:", json.dumps(m.get("tool_calls"))[:400])
    print("usage:", d.get("usage"))
else:
    print(str(d)[:400])

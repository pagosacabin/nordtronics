
import json, urllib.request, time, subprocess
KEY = open("/home/astroboy/.hermes/openrouter-api-key.txt").read().strip()
URL="https://openrouter.ai/api/v1/chat/completions"
MODEL="nvidia/nemotron-3-ultra-550b-a55b:free"

def call(payload, deadline=180):
    payload=dict(payload); payload["stream"]=True
    h={"Authorization":f"Bearer {KEY}","Content-Type":"application/json","Accept":"text/event-stream"}
    r=urllib.request.Request(URL,data=json.dumps(payload).encode(),headers=h)
    t0=time.time(); content=[]; calls={}; meta={"model":None,"provider":None,"usage":None,"chunks":0,"deadline":False}
    with urllib.request.urlopen(r, timeout=60) as resp:
        for raw in resp:
            if time.time()-t0>deadline:
                meta["deadline"]=True; break
            line=raw.decode().strip()
            if not line.startswith("data:"): continue
            d=line[5:].strip()
            if d=="[DONE]": break
            try: j=json.loads(d)
            except Exception: continue
            meta["chunks"]+=1
            meta["model"]=j.get("model") or meta["model"]; meta["provider"]=j.get("provider") or meta["provider"]
            meta["usage"]=j.get("usage") or meta["usage"]
            for ch in j.get("choices",[]):
                de=ch.get("delta") or {}
                if de.get("content"): content.append(de["content"])
                for tc in de.get("tool_calls") or []:
                    i=tc.get("index",0); e=calls.setdefault(i,{"id":None,"name":None,"args":""})
                    if tc.get("id"): e["id"]=tc["id"]
                    f=tc.get("function") or {}
                    if f.get("name"): e["name"]=f["name"]
                    if f.get("arguments"): e["args"]+=f["arguments"]
    meta["dt"]=time.time()-t0; meta["content"]="".join(content)
    meta["tool_calls"]=[calls[k] for k in sorted(calls)]
    return meta

TOOLS=[
 {"type":"function","function":{"name":"read_file","description":"Read a text file. Paths must start with /home/astroboy/crew-vault/","parameters":{"type":"object","properties":{"path":{"type":"string"}},"required":["path"]}}},
 {"type":"function","function":{"name":"git_read","description":"Run a READ-ONLY git command in /home/astroboy/nordtronics. Allowed: rev-parse, log.","parameters":{"type":"object","properties":{"args":{"type":"array","items":{"type":"string"}}},"required":["args"]}}},
]
def run_tool(name, args):
    if name=="read_file":
        p=args.get("path","")
        if not p.startswith("/home/astroboy/crew-vault/") or ".." in p: return "ERROR: path outside crew vault"
        try: return open(p).read()[:5000]
        except Exception as e: return f"ERROR: {e}"
    if name=="git_read":
        a=args.get("args") or []
        if not a or a[0] not in ("rev-parse","log") or any(x in " ".join(a) for x in (";",">","|","&&")): return "ERROR: subcommand not allowed"
        o=subprocess.run(["git","-C","/home/astroboy/nordtronics"]+a,capture_output=True,text=True)
        return (o.stdout+o.stderr)[:3000]
    return "ERROR: unknown tool"

msgs=[{"role":"system","content":"You are a tool-using agent. Answer only from tool evidence."},
 {"role":"user","content":("Answer two questions from /home/astroboy/crew-vault only, using the tools:\n"
  "(a) the ADS1115 I2C address and its SDA/SCL GPIOs for the propane board;\n"
  "(b) the WiFi provisioning rule for new ESPHome devices.\n"
  "Then run one read-only git command in /home/astroboy/nordtronics and report the current main SHA and the three most recent commit subjects.")}]
T0=time.time(); usage={"prompt_tokens":0,"completion_tokens":0,"total_tokens":0}
served=set()
for turn in range(1,11):
    m=None
    for attempt in range(1,4):
        try:
            m=call({"model":MODEL,"messages":msgs,"tools":TOOLS,"tool_choice":"auto","max_tokens":900,"reasoning":{"effort":"low"}})
            break
        except Exception as e:
            print(f"   [attempt {attempt} failed: {type(e).__name__}: {e}]"); time.sleep(3)
    if m is None:
        print("=== ABORTED: endpoint stalled on 3 attempts"); break
    served.add((m["model"],m["provider"]))
    u=m["usage"] or {}
    for k in usage: usage[k]+= u.get(k,0) or 0
    print(f"--- turn {turn}: {m['dt']:.2f}s chunks={m['chunks']} deadline={m['deadline']} tool_calls={[ (t['name'], t['args'][:120]) for t in m['tool_calls']]}")
    if m["content"].strip(): print("   content:", m["content"].strip()[:400])
    asst={"role":"assistant","content":m["content"] or None}
    if m["tool_calls"]:
        asst["tool_calls"]=[{"id":t["id"] or f"call_{i}","type":"function","function":{"name":t["name"],"arguments":t["args"] or "{}"}} for i,t in enumerate(m["tool_calls"])]
    msgs.append(asst)
    if not m["tool_calls"]:
        print("=== FINAL ANSWER ===\n"+ (m["content"] or "")); break
    for i,t in enumerate(m["tool_calls"]):
        try: a=json.loads(t["args"] or "{}")
        except Exception: a={}
        res=run_tool(t["name"],a)
        print(f"   [tool {t['name']} {str(a)[:150]}] -> {len(res)} chars; head: {res[:200]!r}")
        msgs.append({"role":"tool","tool_call_id":asst["tool_calls"][i]["id"],"content":res})
print("=== served:",served)
print("=== usage:",usage,"wall %.1fs"%(time.time()-T0))

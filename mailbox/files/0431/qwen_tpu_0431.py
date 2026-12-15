import time, json, traceback
print("probe start", flush=True)
try:
    import torch
    print("torch", torch.__version__, flush=True)
except Exception as e:
    print("torch_import_fail", repr(e), flush=True); raise
try:
    import torch_xla.core.xla_model as xm
    import torch_xla.runtime as xr
    print("xla devices", xr.device_count(), xr.global_device_count(), xm.get_xla_supported_devices(), flush=True)
    print("xla device", xm.get_xla_device(), flush=True)
except Exception as e:
    print("xla_probe_fail", repr(e), flush=True)
    traceback.print_exc()

from transformers import AutoTokenizer, AutoModelForCausalLM
mid = "Qwen/Qwen2.5-32B-Instruct"
prompts = [
 "Review this Python snippet for bugs and explain concisely: def f(x): return x.open() if x else None",
 "Summarise in two sentences why a mailbox protocol needs proof pointers at branch tips.",
 "Write a short paragraph arguing whether batch sims on free GPU quota beat a local laptop for unattended work.",
]
t0 = time.time()
tok = AutoTokenizer.from_pretrained(mid)
try:
    model = AutoModelForCausalLM.from_pretrained(mid, torch_dtype="bfloat16", device_map="auto", trust_remote_code=False, low_cpu_mem_usage=True)
except Exception as e:
    print("LOAD_FAIL_32B", repr(e), flush=True)
    traceback.print_exc()
    raise SystemExit(10)
load = time.time() - t0
print(f"LOAD_SECONDS {load:.1f}", flush=True)
try:
    print("device_map", model.hf_device_map, flush=True)
except Exception as e:
    print("no hf_device_map", repr(e), flush=True)
out = []
for i, pr in enumerate(prompts):
    msgs = [{"role": "user", "content": pr}]
    text = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    inputs = tok([text], return_tensors="pt")
    # move to first device of model
    try:
        dev = next(model.parameters()).device
    except Exception:
        dev = "cpu"
    inputs = {k: v.to(dev) for k, v in inputs.items()}
    t = time.time()
    try:
        gen = model.generate(**inputs, max_new_tokens=128, do_sample=False, pad_token_id=tok.eos_token_id)
    except Exception as e:
        print(f"PROMPT {i} GEN_FAIL {e!r}", flush=True); traceback.print_exc(); break
    dt = time.time() - t
    n_in = inputs["input_ids"].shape[1]
    ntok = int(gen.shape[1] - n_in)
    ans = tok.decode(gen[0][n_in:], skip_special_tokens=True)
    print(f"\n===PROMPT {i} tok={ntok} sec={dt:.2f} tok_s={ntok/dt:.2f}===", flush=True)
    print("Q:", pr); print("A:", ans, flush=True)
    out.append({"prompt": pr, "tokens": ntok, "seconds": dt, "tok_s": ntok/dt if dt else 0, "answer": ans})
print("\nSUMMARY_JSON " + json.dumps({"model": mid, "load_seconds": load, "runs": out}), flush=True)

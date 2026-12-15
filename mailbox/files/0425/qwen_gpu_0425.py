import time, json, torch
print("torch", torch.__version__, "cuda", torch.cuda.is_available())
if torch.cuda.is_available():
    print("device", torch.cuda.get_device_name(0), "count", torch.cuda.device_count())
    p=torch.cuda.get_device_properties(0); print("vram_total_bytes", p.total_memory)
from transformers import AutoTokenizer, AutoModelForCausalLM
mid="Qwen/Qwen2.5-1.5B-Instruct"
t0=time.time()
tok=AutoTokenizer.from_pretrained(mid)
model=AutoModelForCausalLM.from_pretrained(mid, torch_dtype=torch.float16, device_map="cuda")
load=time.time()-t0
print(f"LOAD_SECONDS {load:.1f}")
prompts=[
 "Review this Python snippet for bugs and explain concisely: def f(x): return x.open() if x else None",
 "Summarise in two sentences why a mailbox protocol needs proof pointers at branch tips.",
 "Write a short paragraph arguing whether batch sims on free GPU quota beat a local laptop for unattended work.",
]
out=[]
for i,pr in enumerate(prompts):
    msgs=[{"role":"user","content":pr}]
    text=tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    inputs=tok([text], return_tensors="pt").to("cuda")
    t=time.time()
    gen=model.generate(**inputs, max_new_tokens=128, do_sample=False, pad_token_id=tok.eos_token_id)
    dt=time.time()-t
    ntok=int(gen.shape[1]-inputs["input_ids"].shape[1])
    ans=tok.decode(gen[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True)
    print(f"\n===PROMPT {i} tok={ntok} sec={dt:.2f} tok_s={ntok/dt:.2f} finish_len={ntok}===")
    print("Q:", pr); print("A:", ans)
    out.append({"prompt":pr,"tokens":ntok,"seconds":dt,"tok_s":ntok/dt,"answer":ans})
    if torch.cuda.is_available(): print("vram_alloc_bytes", torch.cuda.memory_allocated())
print("\nSUMMARY_JSON "+json.dumps({"model":mid,"load_seconds":load,"runs":out}))

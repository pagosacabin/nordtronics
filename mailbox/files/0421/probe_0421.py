import json, os, sys, urllib.request
sys.path.insert(0, '/home/astroboy/nordtronics/tools/cronrunner')
import yaml

CONFIGS = ['/home/astroboy/.hermes/config.yaml',
           '/home/astroboy/.hermes/profiles/cronrunner/config.yaml',
           '/home/astroboy/.hermes/profiles/tim/config.yaml',
           '/home/astroboy/.hermes/profiles/jobsearch/config.yaml']

def walk(node, path, hits):
    if isinstance(node, dict):
        if node.get('provider') == 'openrouter' and 'model' in node:
            hits.append((path, str(node['model'])))
        for k, v in node.items():
            walk(v, f'{path}.{k}', hits)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            walk(v, f'{path}[{i}]', hits)

bad = []
for cfg in CONFIGS:
    hits = []
    walk(yaml.safe_load(open(cfg)), cfg, hits)
    for path, model in hits:
        ok = model == 'openrouter/free' or model.endswith(':free')
        print(f"{'OK ' if ok else 'PAID'} {path} -> openrouter/{model}")
        if not ok:
            bad.append((path, model))
print('PAID_OPENROUTER_PATHS:', len(bad))

import model_router
try:
    model_router.build_request_payload(['deepseek/deepseek-v4.1-flash'])
    print('ROUTER_GUARD: FAIL (paid payload built!)')
except Exception as e:
    print('ROUTER_GUARD: paid model rejected ->', type(e).__name__, str(e)[:120])
p = model_router.build_request_payload(['meta/muse-ember-1.1:free'])
print('ROUTER_GUARD: free payload built OK ->', p['models'])

k = os.environ.get('OPENROUTER_API_KEY', '')
req = urllib.request.Request('https://openrouter.ai/api/v1/credits', headers={'Authorization': f'Bearer {k}'})
d = json.load(urllib.request.urlopen(req, timeout=20))['data']
print(f"BALANCE total_credits={d['total_credits']} total_usage={d['total_usage']}")

print('--- NEGATIVE CONTROL on pre-fix backups ---')
for cfg in ['/home/astroboy/.hermes/backups/0421/config-default.yaml',
            '/home/astroboy/.hermes/backups/0421/config-cronrunner.yaml']:
    hits = []
    walk(yaml.safe_load(open(cfg)), cfg, hits)
    bad2 = [(p, m) for p, m in hits if not (m == 'openrouter/free' or m.endswith(':free'))]
    print(cfg, 'PAID paths pre-fix:', len(bad2))
    for p, m in bad2:
        print('  PRE-FIX PAID', p, '-> openrouter/' + m)
print('--- model.default sweep (post-fix) ---')
for cfg in CONFIGS:
    d = yaml.safe_load(open(cfg))
    m = d.get('model', {})
    print(cfg.split('profiles/')[-1], '->', m.get('provider'), '/', m.get('default'))

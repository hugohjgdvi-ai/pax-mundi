#!/usr/bin/env python3
# Phase 6 : comment les donnees regions/provinces sont integrees dans index.html
import re, json
src = open('index.html', encoding='utf-8').read()
out = {}
for kw in ['PROVS', 'REG', 'prov_flat', 'regions', 'WORLDDATA', 'COUNTRIES', 'buildWorld', 'provs=']:
    idxs = [m.start() for m in re.finditer(re.escape(kw), src)][:6]
    out[kw] = idxs
samples = []
for kw, pos in out.items():
    if pos:
        samples.append({'kw': kw, 'ctx': src[max(0,pos[0]-120):pos[0]+400]})
old = json.load(open('tools/patch_report.json', encoding='utf-8'))
old['phase6'] = out
old['phase6_samples'] = samples
json.dump(old, open('tools/patch_report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('PHASE6', {k: len(v) for k, v in out.items()})

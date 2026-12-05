#!/usr/bin/env python3
# Phase 8 : rendu des regions (fill/stroke) + structure PROVDATA v12.4
import re, json
src = open('index.html', encoding='utf-8').read()
out = {'size': len(src)}
samples = []
for kw in ['fill(p.path)', 'c2.fill', '.fill()', 'Path2D', 'provBuild', 'PROVDATA=', 'const WD', 'drawProvs', 'function drawMap', 'requestAnimationFrame']:
    idxs = [m.start() for m in re.finditer(re.escape(kw), src)][:8]
    out[kw] = idxs
    if idxs:
        samples.append({'kw': kw, 'n': len(idxs), 'ctx': [src[max(0,i-250):i+350] for i in idxs[:3]]})
old = {}
try:
    old = json.load(open('tools/patch_report.json', encoding='utf-8'))
except Exception:
    pass
old['phase8'] = out
old['phase8_samples'] = samples
json.dump(old, open('tools/patch_report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('PHASE8', {k: len(v) for k, v in out.items()})

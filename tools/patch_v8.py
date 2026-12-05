#!/usr/bin/env python3
# Phase 8 : rendu des regions (fill/stroke) + structure donnees v12.4
import re, json
src = open('index.html', encoding='utf-8').read()
out = {'size': len(src)}
samples = []
for kw in ['fill(p.path)', 'c2.fill', '.fill()', 'Path2D', 'provBuild', 'PROVDATA=', 'drawProvs', 'function drawMap']:
    idxs = [m.start() for m in re.finditer(re.escape(kw), src)][:8]
    out[kw] = idxs
    if idxs:
        samples.append({'kw': kw, 'n': len(idxs), 'ctx': [src[max(0,i-250):i+400] for i in idxs[:3]]})
json.dump(out, open('tools/patch_report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open('tools/phase8_samples.json', 'w', encoding='utf-8').write(json.dumps(samples, ensure_ascii=False, indent=1))
print('PHASE8', {k: len(v) for k, v in out.items()})

# relance

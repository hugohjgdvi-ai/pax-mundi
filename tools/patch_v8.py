#!/usr/bin/env python3
# Phase 7 : verification des regions proportionnelles dans index.html
import re, json
src = open('index.html', encoding='utf-8').read()
i = src.find('const PROVDATA=')
assert i >= 0
start = i + len('const PROVDATA=')
end = start
while True:
    end = src.find(';', end)
    try:
        data = json.loads(src[start:end]); break
    except Exception:
        end += 1
wd = json.loads(re.search(r'const WORLDDATA=(\{.*?\});\n', src, re.S).group(1)) if False else None
# stats
counts = [len(c) for c in data]
total = sum(counts)
# noms des pays depuis WORLDDATA (simple: chercher "n":"..." dans l'ordre)
names = re.findall(r'"n": "([^"]+)"', src[:src.find('const PROVDATA=')])
names = names[:len(data)]
sel = {}
for want in ['France', 'Espagne', 'États-Unis', 'Allemagne', 'Russie', 'Chine', 'Brésil', 'Belgique', 'Portugal', 'Maroc', 'Algérie', 'Inde', 'Australie']:
    if want in names:
        sel[want] = counts[names.index(want)]
old = json.load(open('tools/patch_report.json', encoding='utf-8'))
old['phase7'] = {'total_regions': total, 'nb_pays': len(data), 'min': min(counts), 'max': max(counts), 'selection': sel, 'index_size': len(src)}
json.dump(old, open('tools/patch_report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('PHASE7', total, sel)

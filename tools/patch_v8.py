#!/usr/bin/env python3
# Phase 1 : diagnostic de index.html (taille, images, couleurs, decoupage regions)
import re, json
src = open('index.html', encoding='utf-8').read()
rep = {'size': len(src)}

# Images
imgs = re.findall(r'<img[^>]{0,200}', src)
rep['img_count'] = len(imgs)
rep['img_samples'] = [i[:180] for i in imgs[:40]]
# classes utilisees
rep['img_class_counts'] = {}
for m in re.finditer(r'<img[^>]*class="([^"]*)"', src):
    for c in m.group(1).split():
        rep['img_class_counts'][c] = rep['img_class_counts'].get(c, 0) + 1

# CSS variables / couleurs
rep['root_css'] = re.findall(r':root\{[^}]*\}', src)[:3]

# Decoupage regions : mots-cles
kws = ['AIRE_CIBLE', '1200', 'kmeans', 'REGMAP', 'nbReg', 'regions', 'provinces', 'area']
rep['kw'] = {}
for kw in kws:
    idxs = [m.start() for m in re.finditer(re.escape(kw), src)]
    rep['kw'][kw] = {'count': len(idxs), 'first': idxs[:8]}
# extraits autour des mots-cles interessants
def around(pos, n=600):
    return src[max(0,pos-300):pos+300]
extra = []
for kw in ['kmeans', 'REGMAP', 'nbReg', 'AIRE_CIBLE']:
    if rep['kw'][kw]['count']:
        extra.append({'kw': kw, 'pos': rep['kw'][kw]['first'][0], 'ctx': around(rep['kw'][kw]['first'][0])})
rep['ctx'] = extra

# fin du fichier (structure)
rep['tail'] = src[-3000:]

json.dump(rep, open('tools/patch_report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('OK', rep['size'], rep['img_count'])

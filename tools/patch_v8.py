#!/usr/bin/env python3
# Phase 4 : theme parchemin COMPLET (feuille de style remplacee) + extraction couleurs canvas
import re, json
src = open('index.html', encoding='utf-8').read()
rep = {}

m = re.search(r'<style>(.*?)</style>', src, re.S)
style = m.group(1)

# --- mappings sombre -> parchemin (couleurs de fond/panneaux/texte) ---
pairs = [
 ('#0b1620','#e8e2d5'),('#141f2b','#f3ecd9'),('#1b2836','#efe6cf'),('#1c2a38','#f0e7d0'),
 ('#22303e','#eee4cb'),('#2a3a4a','#e6dabb'),('#33465a','#e2d5b0'),('#1c2a3a','#d9c99f'),
 ('#3a4f63','#b5a888'),('#16222e','#f5eedb'),('#263542','#c9bb97'),('#121b25','#efe6cf'),
 ('#2c333d','#bdb093'),('#0f1822','#efe6cf'),('#0d151d','#e3d8bc'),('#0d151f','#e3d8bc'),
 ('#1e2c3a','#e9decb'),('#222f3d','#e6dcc2'),('#1a2531','#d8cba8'),('#2c3e4d','#c2b28c'),
 ('#3d5568','#cdbd97'),('#33475c','#e2d5b0'),('#33414f','#b5a888'),('#4a5560','#b0a486'),
 ('#39434d','#a3987a'),('#222e3a','#ddd1b4'),
 ('#dfe8f1','#3a2f1d'),('#e8e4d8','#3a2f1d'),('#b9c4cf','#5a4d33'),('#c6cfd8','#5a4d33'),
 ('#aebccb','#6b5d3f'),('#7b8b9a','#8a7a55'),('#8a97a5','#8a7a55'),('#c9d6e2','#6b5d3f'),
 ('#8fa3b5','#7a6a45'),('#9fb2c0','#7a6a45'),('#5b7183','#8a7a55'),('#44586b','#b5a888'),
 ('rgba(20,31,43,.95)','rgba(243,236,217,.97)'),('#f4e29a','#6b4f1d'),
 ('rgba(8,14,20,.86)','rgba(232,226,213,.9)'),('#0d1520','#b8c7d1'),
]
for a,b in pairs:
    style = style.replace(a,b)

src = src[:m.start(1)] + style + src[m.end(1):]

# --- bump version pour verification du chargement ---
nver = src.count('v12.1')
src = src.replace('v12.1', 'v12.2-PARCH')
rep['ver_replaced'] = nver

open('index.html','w',encoding='utf-8').write(src)

# --- diagnostic canvas : contexte autour de chaque fillStyle/strokeStyle ---
ctxs = []
for mm in re.finditer(r'(fillStyle|strokeStyle)\s*=\s*([^;\n]{0,60})', src):
    ctxs.append({'kind': mm.group(1), 'val': mm.group(2).strip(), 'ctx': src[max(0,mm.start()-150):mm.start()+120]})
rep['canvas_ctx'] = ctxs[:80]

# --- recherche couleur mer ---
sea_hits = []
for kw in ["'sea'",'"sea"','ocean','#0d1b2a','#0d1520','#0a1420','#0d1622','clearRect']:
    idxs = [mm.start() for mm in re.finditer(re.escape(kw), src)][:5]
    if idxs: sea_hits.append({'kw':kw,'pos':idxs,'ctx':src[max(0,idxs[0]-150):idxs[0]+200]})
rep['sea_hits'] = sea_hits

old = json.load(open('tools/patch_report.json',encoding='utf-8')) if __import__('os').path.exists('tools/patch_report.json') else {}
old['phase4'] = {'ver': nver, 'style_len': len(style)}
old['canvas_ctx'] = ctxs[:80]
old['sea_hits'] = sea_hits
json.dump(old, open('tools/patch_report.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('PHASE4 ok, ver:', nver)

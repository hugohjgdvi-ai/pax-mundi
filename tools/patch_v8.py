#!/usr/bin/env python3
# Phase 5 : mer + traits du canvas en tons parchemin
import re, json
src = open('index.html', encoding='utf-8').read()
log = {}

# mer : degradé sombre -> bleu-gris clair parchemin
a = "g.addColorStop(0,'#0d2b45');g.addColorStop(0.5,'#0a2036');g.addColorStop(1,'#0c2438');"
b = "g.addColorStop(0,'#cbd8e0');g.addColorStop(0.5,'#b8c7d1');g.addColorStop(1,'#bfd0da');"
log['sea'] = src.count(a); src = src.replace(a, b)

# grille sur la mer
a = "c2.strokeStyle='rgba(90,140,190,0.07)';"
b = "c2.strokeStyle='rgba(58,47,29,0.10)';"
log['grid'] = src.count(a); src = src.replace(a, b)

# contours de cotes : blanc cassé -> brun pour rester lisibles sur mer claire
a = "c2.strokeStyle='rgba(232,228,216,0.55)';"
b = "c2.strokeStyle='rgba(58,47,29,0.55)';"
log['coast'] = src.count(a); src = src.replace(a, b)

# bordures de provinces fines
a = "c2.strokeStyle='rgba(10,20,30,0.4)';"
b = "c2.strokeStyle='rgba(58,47,29,0.45)';"
log['provb'] = src.count(a); src = src.replace(a, b)

# barre de vie fond sombre -> parchment sombre doux
a = "ctx.fillStyle='#222f3d';ctx.fillRect(px-w/2,py-h/2-4,w,3);"
b = "ctx.fillStyle='rgba(58,47,29,0.35)';ctx.fillRect(px-w/2,py-h/2-4,w,3);"
log['hpbar'] = src.count(a); src = src.replace(a, b)

open('index.html','w',encoding='utf-8').write(src)
old = json.load(open('tools/patch_report.json',encoding='utf-8'))
old['phase5'] = log
json.dump(old, open('tools/patch_report.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('PHASE5', log)

#!/usr/bin/env python3
# Phase 2 : fond parchemin + vignette photo -> SVG
import re, json, shutil
shutil.copy('index.html', 'index.html.bak')
src = open('index.html', encoding='utf-8').read()
orig = src
log = {}

# 1) Palette parchemin : remplacement des variables CSS racine
old_root = ':root{--bg:#0b1620;--pan:#141f2b;--pan2:#1b2836;--gold:#d8b45a;--gold2:#f0d693;--line:#3a4b5c;--txt:#e8e4d8;--red:#c8442e;--grn:#3f9d55;}'
new_root = ':root{--bg:#e8e2d5;--pan:#f3ecd9;--pan2:#efe6cf;--gold:#8a6d2b;--gold2:#6b4f1d;--line:#b5a888;--txt:#3a2f1d;--red:#c8442e;--grn:#3f9d55;}'
if old_root in src:
    src = src.replace(old_root, new_root, 1)
    log['root'] = 'ok'
else:
    log['root'] = 'INTROUVABLE'

# 2) Bloc CSS parchemin ajoute a la fin du premier <style>
extra = '''
/* ===== V8 : fond parchemin ===== */
html,body{background:#e8e2d5!important}
#mapwrap,#map{background:#b8c7d1!important}
.bcard{background:#f5eedb!important;border-color:#c9bb97!important}
.bcard.locked{background:#efe6cf!important;border-color:#bdb093!important}
.bicon,.imgp{background:#efe6cf!important;border-color:#c9bb97!important}
#startov,#provbar,.micon,#flagrow,#menuicons,#resbar,#mktrow,#dayrow{background:#f3ecd9!important}
.ptab{color:#6b5d3f}.ptab.on{color:#6b4f1d!important}
'''
i = src.find('</style>')
if i >= 0:
    src = src[:i] + extra + src[i:]
    log['style'] = 'ok'
else:
    log['style'] = 'INTROUVABLE'

# 3) Vignette photo .imgp -> SVG direct (force l'erreur -> fallback SVG deja present)
pat = '<img class="imgp" src="'
n = src.count(pat)
src = src.replace(pat + "'+u+'\"", pat + "'/x'\"")
log['imgp_forced'] = n

open('index.html', 'w', encoding='utf-8').write(src)
log['changed'] = len(src) != len(orig)
rep = json.load(open('tools/patch_report.json', encoding='utf-8')) if __import__('os').path.exists('tools/patch_report.json') else {}
rep['phase2'] = log
json.dump(rep, open('tools/patch_report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('PHASE2', log)

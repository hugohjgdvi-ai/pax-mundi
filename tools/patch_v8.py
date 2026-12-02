#!/usr/bin/env python3
# Phase 3 : extraction complete du <style> + couleurs du canvas
import re, json
src = open('index.html', encoding='utf-8').read()
rep = {}

m = re.search(r'<style>(.*?)</style>', src, re.S)
style = m.group(1) if m else ''
open('tools/style_extract.css', 'w', encoding='utf-8').write(style)
rep['style_len'] = len(style)
rep['style_count'] = len(re.findall(r'<style>', src))

# couleurs du canvas
fs = re.findall(r'fillStyle\s*=\s*["\']?(#[0-9a-fA-F]{3,8})', src)
ss = re.findall(r'strokeStyle\s*=\s*["\']?(#[0-9a-fA-F]{3,8})', src)
from collections import Counter
rep['fillStyle_counts'] = dict(Counter(fs).most_common(40))
rep['strokeStyle_counts'] = dict(Counter(ss).most_common(40))
# fillStyle avec variables ou rgb
rep['fillStyle_vars'] = list(dict.fromkeys(re.findall(r'fillStyle\s*=\s*[^;\n]{0,80}', src)))[:60]
rep['strokeStyle_vars'] = list(dict.fromkeys(re.findall(r'strokeStyle\s*=\s*[^;\n]{0,80}', src)))[:60]

json.dump(rep, open('tools/patch_report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('PHASE3', rep['style_len'], rep['style_count'])

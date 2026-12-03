#!/usr/bin/env python3
# Injecte le nouveau PROVDATA (regions proportionnelles) dans index.html
import json
prov = open('/tmp/prov_flat.json', encoding='utf-8').read()
json.loads(prov)  # validation
src = open('index.html', encoding='utf-8').read()
key = 'const PROVDATA='
i = src.find(key)
assert i >= 0, 'marqueur PROVDATA introuvable'
start = i + len(key)
end = start
while True:
    end = src.find(';', end)
    assert end > start, 'fin de PROVDATA introuvable'
    try:
        json.loads(src[start:end]); break
    except Exception:
        end += 1
new = src[:start] + prov + src[end:]
new = new.replace('v12.2-PARCH', 'v12.3-REG').replace('v12.1', 'v12.3-REG')
open('index.html', 'w', encoding='utf-8').write(new)
old_n = end - start
print('PROVDATA remplace: ancien', old_n // 1024, 'Ko -> nouveau', len(prov) // 1024, 'Ko')

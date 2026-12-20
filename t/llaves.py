#!/usr/bin/env python3
# SOLO LECTURA: fecha, IP y llave de cada ingreso. No cambia nada.
import re, glob, gzip, collections
lines = []
for f in sorted(glob.glob('/var/log/auth.log*')):
    try:
        op = gzip.open if f.endswith('.gz') else open
        with op(f, 'rt', errors='replace') as h: lines += h.readlines()
    except Exception: pass
names = {'Dq0dnfiT':'MIRTHA','SsKiA6jD':'LUIS-laptop','02JgP/fo':'LUIS-macmini'}
print('== Ingresos a "ubuntu" que NO son de Casa Mirtha (200.229.6.137) ==')
for l in lines:
    m = re.search(r'Accepted publickey for ubuntu from (\S+).*SHA256:(\S+)', l)
    if m and m.group(1) != '200.229.6.137':
        k = names.get(m.group(2)[:8], m.group(2)[:12])
        print(l[:15], m.group(1), k)
print('\n== Ingresos a "git" por IP y llave ==')
c = collections.Counter()
for l in lines:
    m = re.search(r'Accepted publickey for git from (\S+).*SHA256:(\S+)', l)
    if m: c[(m.group(1), names.get(m.group(2)[:8], m.group(2)[:12]))] += 1
for (ip, k), n in c.most_common(): print(ip, k, n)
print('\nLISTO (no se cambio nada)')

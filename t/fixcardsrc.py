#!/usr/bin/env python3
# Property cards show src="<other property>/p.gif" with the right photo only in data-src.
# This sets src to the card's own animated photo (the data-src) when they point to
# different property folders. Backup of every changed page. Use --test to only list.
import os, re, time, shutil, sys
W = '/var/www/propertiesincostarica.com/web/'
TEST = '--test' in sys.argv
RX = re.compile(r'(<img\s+src=")([^"]+?\.gif)("\s+data-src=")([^"]+?\.gif)(")')
def folder(u):
    m = re.search(r'Images/([^/]+)/', u)
    return m.group(1) if m else None
B = '/root/respaldos/fixcardsrc-' + time.strftime('%Y%m%d%H%M') + '/'
pages = cards = 0
for root, dirs, files in os.walk(W):
    dirs[:] = [d for d in dirs if d not in ('.git', 'Images', 'blog')]
    for fn in files:
        if not re.search(r'\.(html?|php)$', fn): continue
        f = os.path.join(root, fn)
        try: t = open(f, encoding='utf-8', errors='surrogateescape').read()
        except Exception: continue
        if 'data-src=' not in t: continue
        found = []
        def fix(m):
            a, b = folder(m.group(2)), folder(m.group(4))
            if a and b and a != b:
                found.append('%s -> %s' % (a, b))
                return m.group(1) + m.group(4) + m.group(3) + m.group(4) + m.group(5)
            return m.group(0)
        nt = RX.sub(fix, t)
        if not found: continue
        rel = f[len(W):]
        pages += 1; cards += len(found)
        print('%s: %s' % (rel, ', '.join(found)))
        if not TEST:
            os.makedirs(B, exist_ok=True)
            shutil.copy2(f, B + rel.replace('/', '_'))
            open(f, 'w', encoding='utf-8', errors='surrogateescape').write(nt)
print('\nPaginas: %d | tarjetas corregidas: %d%s' % (pages, cards, ' (PRUEBA, no se guardo nada)' if TEST else ''))
if not TEST and pages:
    print('Respaldo: ' + B)
    os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('LISTO')

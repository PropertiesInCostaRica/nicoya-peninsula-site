#!/usr/bin/env python3
# ID 4227 (freehold.html): spreads the 24 photos in rows of 3 between the sections,
# like Whale Bay Villa and the other new design pages. Text and photos stay the same.
# Backup first. Use --test to only show the result without saving.
import re, sys, os, shutil, time
P = '/var/www/propertiesincostarica.com/web/properties/caribe/for-sale/freehold.html'
if len(sys.argv) > 1 and sys.argv[1].endswith('.html'):
    P = sys.argv[1]
TEST = '--test' in sys.argv
t = open(P, encoding='utf-8', errors='surrogateescape').read()
s = t.index('<!-- InstanceBeginEditable name="content" -->') + len('<!-- InstanceBeginEditable name="content" -->')
e = t.index('<!-- InstanceEndEditable -->', s)
c = t[s:e]
blocks = re.findall(r'<p class="photo">.*?</p>', c, re.S)
links = []
for b in blocks:
    links += re.findall(r'<a href="[^"]+"><img [^>]+></a>', re.sub(r'\s*\n\s*', '', b))
if len(links) != 24:
    print('ERROR: esperaba 24 fotos y encontre %d. No cambie nada.' % len(links)); raise SystemExit
alt = 'Turnkey home with pool, guest studio, Playa Chiquita, Puerto Viejo, Caribbean, Costa Rica'
links = [re.sub(r'alt="[^"]*"', 'alt="%s"' % alt, l) for l in links]
for b in blocks:
    c = c.replace(b, '')
c = re.sub(r'\n{3,}', '\n\n', c)
# after these paragraphs, one row of 3 photos each (8 rows = 24 photos)
ANCHORS = ['one of the most walkable areas', 'Architecture &amp; Living Concept', 'Bedrooms &amp; Guest Studio',
           'It includes:', 'Land &amp; Privacy', 'Infrastructure &amp; Utilities', 'Location &amp; Accessibility',
           'Turnkey Sale']
pos = 0
for k, a in enumerate(ANCHORS):
    i = c.find(a, pos)
    if i < 0:
        print('ERROR: no encontre la seccion "%s". No cambie nada.' % a); raise SystemExit
    j = c.index('</p>', i) + 4
    row = links[k * 3:k * 3 + 3]
    blk = '\n<p class="photo">\n  ' + ''.join(row) + ('\n  <span class="to_enlarge">Click on the pictures to enlarge</span>' if k == 0 else '') + '\n</p>\n'
    c = c[:j] + blk + c[j:]
    pos = j + len(blk)
new = t[:s] + c + t[e:]
n = len(re.findall(r'<p class="photo">', new))
print('Filas de fotos: %d | fotos: %d' % (n, new.count('/freehold/opt/thumbs/photo-')))
if TEST:
    print('PRUEBA: no se guardo nada'); raise SystemExit
B = '/root/respaldos/freehold-' + time.strftime('%Y%m%d%H%M') + '.html'
os.makedirs('/root/respaldos', exist_ok=True)
shutil.copy2(P, B)
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(new)
print('Respaldo: ' + B)
print('Para deshacer: cp %s %s' % (B, P))
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('Revisar: https://www.propertiesincostarica.com/properties/caribe/for-sale/freehold.html')
print('LISTO')

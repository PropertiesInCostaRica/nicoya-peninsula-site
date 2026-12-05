#!/usr/bin/env python3
# PUBLISH the 6 area previews made by areas6.py. Backup of each live page first.
import re, os, shutil, time, sys
W = '/var/www/propertiesincostarica.com/web/'
B = '/root/respaldos/'
os.makedirs(B, exist_ok=True)
st = time.strftime('%Y%m%d%H%M')
PAGES = ['catalinas_real_estate.html', 'conchal.html', 'manuel_antonio_real_estate.html',
         'nosara_real_estate.html', 'samara_real_estate.html', 'ojochal_real_estate.html']
ONLY = [a for a in sys.argv[1:]]
def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
for rel in PAGES:
    if ONLY and not any(o in rel for o in ONLY):
        continue
    new = W + rel.rsplit('.', 1)[0] + '-nuevo.html'
    if not os.path.exists(new):
        print('Sin vista previa, no publicada: ' + rel); continue
    s = rd(new)
    if 'sp-hero' not in s:
        print('La vista previa no tiene el diseno nuevo, no publicada: ' + rel); continue
    shutil.copy2(W + rel, B + rel + '.' + st)
    s = re.sub(r'<meta name="robots" content="noindex, nofollow">\s*', '', s)
    open(W + rel, 'w', encoding='utf-8', errors='surrogateescape').write(s)
    os.remove(new)
    print('Publicado: https://www.propertiesincostarica.com/' + rel)
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('Respaldos en ' + B + ' (terminan en .' + st + ')')
print('LISTO')

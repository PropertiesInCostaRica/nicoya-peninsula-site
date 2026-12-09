#!/usr/bin/env python3
# Marca una propiedad como VENDIDA: en su pagina y en todas las secciones (la tarjeta pasa al grupo de vendidas).
# Uso: python3 sold.py properties/hacienda_pinilla/for_sale/turnkey-beach-villa.html
import re, sys, os, glob, shutil, time
W = '/var/www/propertiesincostarica.com/web/'
rel = sys.argv[1].replace('https://www.propertiesincostarica.com/', '').lstrip('/')
P = W + rel
B = '/root/respaldos/sold-' + time.strftime('%Y%m%d%H%M') + '/'
def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
def save(p, t):
    d = B + p.replace(W, ''); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(p, d)
    open(p, 'w', encoding='utf-8', errors='surrogateescape').write(t)
SOLDLI = '<li><div class="sold">Sold! Looking for similar properties? <a href="/contact.html">Contact Us</a></div></li>'
DASH = [('resort community — rental', 'resort community. Rental'), (' — ', ', ')]
# 1. pagina de la propiedad
t = rd(P); o = t
t = re.sub(r'(<!-- InstanceBeginEditable name="price" -->)(.*?)(<!-- InstanceEndEditable -->)',
           r'\1<span class="sold">SOLD!</span> Looking for similar properties? <a href="/contact.html">Contact Us</a>\3', t, count=1, flags=re.S)
for a, b in DASH: t = t.replace(a, b)
if t != o: save(P, t); print('Pagina marcada SOLD:', rel)
# 2. secciones
href = '/' + rel
files = [f for f in glob.glob(W + '**/*.htm*', recursive=True) if '/properties/' not in f.replace(W, '/') and '/respaldos' not in f and 'OLD' not in f]
for f in files:
    try: t = rd(f)
    except Exception: continue
    if href not in t or 'class="listing"' not in t: continue
    arts = list(re.finditer(r'<article class="listing">.*?</article>', t, re.S))
    mine = [m for m in arts if href in m.group(0)]
    if not mine: continue
    m = mine[0]; card = m.group(0)
    if 'class="sold"' in card: continue
    new = re.sub(r'<li>[^<]*(?:Price|Precio)[^\n]*?</li>', SOLDLI, card, count=1, flags=re.I)
    if new == card: new = card.replace('</ul>', '  ' + SOLDLI + '\n    </ul>', 1)
    for a, b in DASH: new = new.replace(a, b)
    rest = t[:m.start()] + t[m.end():]
    soldm = [x for x in re.finditer(r'<article class="listing">.*?</article>', rest, re.S) if 'class="sold"' in x.group(0)]
    if soldm:
        i = soldm[0].start(); rest = rest[:i] + new + '\n' + rest[i:]
    else:
        rest = t[:m.start()] + new + t[m.end():]
    save(f, rest); print('Seccion actualizada:', f.replace(W, ''))
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('Respaldo:', B)
print('LISTO')

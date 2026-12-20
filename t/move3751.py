#!/usr/bin/env python3
# #3751 (abundance.html): pasa la tarjeta a la primera posicion despues de las propiedades destacadas
# en Beach, Homes, Luxury, Invest, Golf, Tambor y Nicoya. Quita el nombre de Klaudia de la pagina. Respaldos primero.
import re, os, shutil, time
W = '/var/www/propertiesincostarica.com/web/'
B = '/root/respaldos/move3751-' + time.strftime('%Y%m%d%H%M') + '/'; os.makedirs(B, exist_ok=True)
KEY = 'for_sale/abundance.html'
R = re.compile(r'(?:<!--#+INI#+-->\s*)?<article\b[^>]*>.*?</article>(?:\s*<!--#+FIN#+-->)?', re.S)
for f in ['beach.html','homes.html','luxury_estates_in_costa_rica.html','invest.html','golf_marina.html','tambor_real_estate.html','nicoya_peninsula_real_estate.html']:
    p = W + f; s = open(p, encoding='utf-8', errors='surrogateescape').read()
    i = s.find('featured_listing'); fend = s.find('</section>', i) if i >= 0 else -1
    blocks = [m for m in R.finditer(s) if KEY in m.group(0) and (fend < 0 or m.start() > fend)]
    if not blocks: print(f, ': no esta en la lista (o solo en destacadas)'); continue
    first = R.search(s, fend if fend >= 0 else 0)
    if first and first.start() == blocks[0].start(): print(f, ': ya estaba primera'); continue
    shutil.copy2(p, B + f)
    blk = blocks[0].group(0)
    s = s[:blocks[0].start()] + s[blocks[0].end():]
    first = R.search(s, fend if fend >= 0 else 0)
    s = s[:first.start()] + blk + '\n' + s[first.start():]
    open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s)
    print(f, ': MOVIDA a la primera posicion despues de destacadas' if fend >= 0 else ': MOVIDA a la primera posicion')
P = W + 'properties/nicoya_peninsula/for_sale/abundance.html'
s = open(P, encoding='utf-8', errors='surrogateescape').read(); shutil.copy2(P, B + 'abundance.html')
s2 = re.sub(r'contact\s+Klaudia\s+Nabialek', 'contact Properties in Costa Rica', s)
if s2 != s: open(P, 'w', encoding='utf-8', errors='surrogateescape').write(s2); print('Pagina: "contact Klaudia Nabialek" cambiado a "contact Properties in Costa Rica"')
rest = [s2[max(0,m.start()-60):m.end()+40].replace('\n',' ') for m in re.finditer(r'Klaudia|Nabialek', s2)]
print('Otras menciones de Klaudia en la pagina:', len(rest)); [print('  ...', r) for r in rest[:5]]
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('LISTO. Respaldos en', B)

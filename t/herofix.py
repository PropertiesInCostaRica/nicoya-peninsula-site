#!/usr/bin/env python3
# Corrige la foto grande y la frase de arriba (hero) de paginas pasadas al diseno nuevo con la base del Caribe.
import re, os, shutil, time, urllib.request, ssl
W = '/var/www/propertiesincostarica.com/web/'
C = 'https://cdn.propertiesincostarica.com/properties/Images/'
PAGES = {
 'san-ramon-real-estate.html': ("Homes, farms, lots and mountain estates in San Ramón, Piedades, Berlín and the cool highlands of Alajuela.",
                                C + 'mountain-sanctuary/opt/photo-79.jpg', 'Valley views from a mountain estate in San Ramon, Costa Rica'),
 'pinilla_real_estate.html':   ("Homes, villas, condos and lots in Hacienda Pinilla and Playa Avellanas, on the Gold Coast of Guanacaste.", None, 'Hacienda Pinilla, Guanacaste, Costa Rica'),
 'golf_residences.htm':        ("Homes and condos on or near the golf course in Santa Ana, Los Sueños, Hacienda Pinilla, Reserva Conchal and other communities in Costa Rica.", None, 'Golf residence in Costa Rica'),
 'homes/sea_side_homes.html':  ("Homes a short walk from the beach on both coasts of Costa Rica, from Guanacaste and the Nicoya Peninsula to the Southern Zone.", None, 'Sea side home in Costa Rica'),
}
ctx = ssl._create_unverified_context()
def ok(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, method='HEAD', headers={'User-Agent': 'Mozilla/5.0'}), context=ctx, timeout=15)
        return r.status == 200
    except Exception: return False
B = '/root/respaldos/herofix-' + time.strftime('%Y%m%d%H%M') + '/'
for rel, (sub, img, alt) in PAGES.items():
    p = W + rel
    if not os.path.exists(p): continue
    t = open(p, encoding='utf-8', errors='surrogateescape').read()
    if 'hd--v2' not in t: print('Aun no esta en diseno nuevo:', rel); continue
    m = re.search(r'<section class="sp-hero".*?</section>', t, re.S)
    if not m: print('Sin hero:', rel); continue
    if not img:
        for a in re.findall(r'<article class="listing">.*?</article>', t, re.S):
            if 'class="sold"' in a: continue
            s = re.search(r'/properties/Images/([^/"]+)/', a)
            if not s: continue
            for f in ('opt/photo-1.jpg', 'opt/1.jpg'):
                if ok(C + s.group(1) + '/' + f): img = C + s.group(1) + '/' + f; break
            if img: break
    h = m.group(0)
    h2 = re.sub(r'(<div class="sp-hero-in">.*?</h1>\s*)<p>.*?</p>', lambda x: x.group(1) + '<p>' + sub + '</p>', h, count=1, flags=re.S)
    if img: h2 = re.sub(r'<img src="[^"]+" alt="[^"]*"', '<img src="%s" alt="%s"' % (img, alt), h2, count=1)
    if h2 != h:
        d = B + rel; os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(p, d)
        open(p, 'w', encoding='utf-8', errors='surrogateescape').write(t.replace(h, h2, 1))
        print('Corregido:', rel, '| foto:', (img or 'sin cambio').replace(C, ''))
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('Respaldo:', B); print('LISTO')

# Solo lectura: muestra como esta hoy la pagina del ID 4116 (Oasis Playa Negra)
# para comparar con lo que dice Jacqui (Disponible, US$485,000).
# No cambia nada. Uso: python3 chk4116.py
import os, re
W = '/var/www/propertiesincostarica.com/web/'
P = 'properties/playa-negra/for-sale/oasis-playa-negra.html'
f = W + P
if not os.path.exists(f):
    print('NO EXISTE la pagina: https://www.propertiesincostarica.com/' + P)
    raise SystemExit
t = open(f, encoding='utf-8', errors='replace').read()
def txt(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip()
m = re.search(r'<title>(.*?)</title>', t, re.S | re.I)
print('Titulo:', txt(m.group(1)) if m else '?')
print('Precios en la pagina:', sorted(set(re.findall(r'US?\$\s?[\d,]{4,}', t))))
print('ID CODE:', sorted(set(re.findall(r'ID CODE:?\s*#?\s*(\d{3,5})', t, re.I))))
for w in ['SOLD', 'Sold', 'Under Contract', 'UNDER CONTRACT', 'Rented', 'Not Available']:
    if w in t:
        print('Aparece la palabra:', w)
for w in ['Cynthia', 'Engel', 'Volkers', 'Völkers', 'maps.google', 'google.com/maps', 'iframe']:
    if w in t:
        print('OJO aparece:', w)
# tarjetas que apuntan a la pagina
n = 0
for root, dirs, files in os.walk(W):
    if '/.git' in root or root.startswith(W + 'properties/Images'):
        continue
    for fn in files:
        if not re.search(r'\.(html?|php)$', fn):
            continue
        g = os.path.join(root, fn)
        if g == f:
            continue
        try:
            s = open(g, encoding='utf-8', errors='replace').read()
        except Exception:
            continue
        if 'oasis-playa-negra.html' in s:
            n += 1
            for a in re.findall(r'<article class="listing"(?:(?!</article>).)*?oasis-playa-negra\.html.*?</article>', s, re.S):
                pr = re.findall(r'US?\$\s?[\d,]{4,}', a)
                print('Tarjeta en https://www.propertiesincostarica.com/' + g[len(W):], pr)
print('Paginas con enlace:', n)
print('LISTO (no se cambio nada)')

#!/usr/bin/env python3
# #4126 Casa Blanca, Las Catalinas (vacation rental): new rental price "From US$800 to US$2,200 per night"
# (pedido de Jacqui 17 dic 2026, "ID 4126 - corregir precio").
# Changes the price line on the property page and the price line on every listing card that links to it.
# Shows (does not change) any other "per night" price written inside the description text.
#
#   python3 rent4126.py            -> preview only, changes nothing
#   python3 rent4126.py --aplicar  -> applies (backups in /root/respaldos)
#
# Python 3.5 compatible.
import os, re, sys, shutil, time
W = '/var/www/propertiesincostarica.com/web/'
REL = 'properties/catalinas/for_rent/catalinasvilla.html'
PAGE = W + REL
KEY = 'catalinasvilla.html'
NEW = 'From US$800 to US$2,200 per night'
AP = '--aplicar' in sys.argv
B = '/root/respaldos/rent4126-' + time.strftime('%Y%m%d%H%M') + '/'
LI = '<li><strong>Rental Price: ' + NEW + '</strong></li>'

def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
def wr(p, s): open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s)
def save(p, s):
    if not AP: return
    os.makedirs(B, exist_ok=True)
    shutil.copy2(p, B + p[len(W):].replace('/', '_'))
    wr(p, s)
def short(x): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x)).strip()[:160]

if not os.path.exists(PAGE):
    raise SystemExit('No encuentro ' + REL + '. No cambie nada.')

# 1. Property page
s = rd(PAGE)
if '4126' not in s:
    raise SystemExit('OJO: la pagina no dice 4126. No cambie nada.')
print('Pagina: https://www.propertiesincostarica.com/' + REL)
m = re.search(r'(<!-- InstanceBeginEditable name="price" -->)(.*?)(<!-- InstanceEndEditable -->)', s, re.S)
t = s
if m:
    print('  precio actual: ' + short(m.group(2)))
    if NEW in m.group(2):
        print('  ya dice ' + NEW)
    else:
        t = s[:m.start(2)] + 'Rental Price: ' + NEW + s[m.end(2):]
else:
    print('  OJO: no encontre la zona de precio (price) en la pagina; no la toco')
for x in re.finditer(r'[^<>]{0,80}(?:US)?\$\s*[\d,]+[^<>]{0,40}(?:per night|/night|a night|nightly)[^<>]{0,40}', t, re.I):
    if NEW in x.group(0): continue
    print('  AVISO, en el texto dice: "' + short(x.group(0)) + '" (no lo toco)')
if t != s:
    save(PAGE, t)
    print('  precio ' + ('cambiado a ' if AP else 'se cambiaria a ') + NEW)

# 2. Listing cards
n = 0
for root, dirs, files in os.walk(W):
    dirs[:] = [d for d in dirs if d not in ('.git', 'blog', 'Images', 'images', 'cgi-bin', 'css', 'js', 'properties', 'emails')]
    for fn in files:
        if not re.search(r'\.html?$', fn): continue
        f = os.path.join(root, fn)
        if 'respaldo' in f: continue
        try: x = rd(f)
        except Exception: continue
        if KEY not in x or 'class="listing"' not in x: continue
        def fix(mm):
            card = mm.group(0)
            if KEY not in card or NEW in card or 'class="sold"' in card: return card
            old = re.search(r'<li>(?:(?!</li>).)*?(?:Price|Precio|night)(?:(?!</li>).)*?</li>', card, re.S | re.I)
            if old:
                print('  tarjeta en ' + f[len(W):] + ': "' + short(old.group(0)) + '"')
                return card[:old.start()] + LI + card[old.end():]
            return card.replace('</ul>', LI + '\n</ul>', 1)
        y = re.sub(r'<article class="listing".*?</article>', fix, x, flags=re.S)
        if y != x:
            save(f, y); n += 1
            print('Tarjeta ' + ('actualizada' if AP else 'se actualizaria') + ': https://www.propertiesincostarica.com/' + f[len(W):])
print('%d paginas con tarjeta' % n)

if AP:
    os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
    print('LISTO. Respaldos en ' + B)
else:
    print('Vista previa, no se cambio nada. Para aplicar agregue --aplicar')

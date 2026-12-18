#!/usr/bin/env python3
# #4166 Villa 567, Los Delfines (half-villa): Klaudia asked for a different main photo "just to change the look of it"
# (correo "PRICE ADJSUTMENT #4166", 17 dic 2026).
# It swaps the current main photo with another photo of the same listing: on the property page the two photos
# trade places, and every listing card that links to the page shows the new photo.
#
#   python3 photo4166.py                       -> preview: lists the photos and shows which one would become main
#   python3 photo4166.py 7.jpg                 -> preview using photo 7.jpg as the new main photo
#   python3 photo4166.py --aplicar             -> applies with the second photo of the page as the new main photo
#   python3 photo4166.py 7.jpg --aplicar       -> applies with 7.jpg (backups in /root/respaldos)
#
# Python 3.5 compatible.
import os, re, sys, shutil, time
W = '/var/www/propertiesincostarica.com/web/'
REL = 'properties/paquera/for-sale/half-villa.html'
PAGE = W + REL
KEY = 'half-villa.html'
AP = '--aplicar' in sys.argv
args = [a for a in sys.argv[1:] if not a.startswith('--')]
B = '/root/respaldos/photo4166-' + time.strftime('%Y%m%d%H%M') + '/'

def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
def wr(p, s): open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s)
def save(p, s):
    if not AP: return
    os.makedirs(B, exist_ok=True)
    shutil.copy2(p, B + p[len(W):].replace('/', '_'))
    wr(p, s)

if not os.path.exists(PAGE):
    raise SystemExit('No encuentro ' + REL + '. No cambie nada.')
s = rd(PAGE)
if '4166' not in s:
    raise SystemExit('OJO: la pagina no dice 4166. No cambie nada.')

# photo folder and photo order as used on the page
fold = re.findall(r'/properties/Images/([^/"\']+)/(?:opt|thumbs)/', s)
if not fold:
    raise SystemExit('No encontre fotos de la propiedad en la pagina. No cambie nada.')
F = max(set(fold), key=fold.count)
seq = []
for x in re.findall(r'/properties/Images/' + re.escape(F) + r'/(?:opt|thumbs)/([^"\'\s?)]+\.(?:jpe?g|png|webp))', s, re.I):
    if x not in seq: seq.append(x)
print('Pagina: https://www.propertiesincostarica.com/' + REL)
print('Carpeta de fotos: ' + F)
print('Fotos en orden (%d): %s' % (len(seq), ', '.join(seq)))
if len(seq) < 2:
    raise SystemExit('Hay menos de 2 fotos, no hay con que cambiar. No cambie nada.')
A = seq[0]
Bn = args[0] if args else seq[1]
if Bn not in seq:
    raise SystemExit('La foto ' + Bn + ' no esta en la pagina. Use una de la lista. No cambie nada.')
if Bn == A:
    raise SystemExit(Bn + ' ya es la foto principal. No cambie nada.')
print('Foto principal actual: ' + A + '  ->  nueva foto principal: ' + Bn)
print('Ver la nueva: https://cdn.propertiesincostarica.com/properties/Images/' + F + '/opt/' + Bn)

TMP = '@@SWAP4166@@'
def swap(x):
    pa = '/' + F + '/'
    x = re.sub(r'(' + re.escape(pa) + r'(?:opt|thumbs)/)' + re.escape(A) + r'\b', r'\g<1>' + TMP, x)
    x = re.sub(r'(' + re.escape(pa) + r'(?:opt|thumbs)/)' + re.escape(Bn) + r'\b', r'\g<1>' + A, x)
    return x.replace(TMP, Bn)

# 1. Property page: the two photos trade places
t = swap(s)
if t != s:
    save(PAGE, t); print('Pagina ' + ('actualizada' if AP else 'se actualizaria'))

# 2. Listing cards: show the new main photo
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
            c = mm.group(0)
            if KEY not in c: return c
            return re.sub(r'(/' + re.escape(F) + r'/(?:opt|thumbs)/)' + re.escape(A) + r'\b', r'\g<1>' + Bn, c)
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

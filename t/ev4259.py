#!/usr/bin/env python3
# New shared exclusive #4259: Courtyard Pool Villa with Private Casita in a Gated Community, Playa Grande (D73)
#   python3 ev4259.py            -> vista previa, no cambia nada
#   python3 ev4259.py --aplicar  -> baja las fotos del Drive compartido, crea la pagina y pone las tarjetas
# Respalda cada pagina antes de tocarla en /root/respaldos. No sobreescribe nada. Python 3.5 compatible.
# Reglas de exclusivas compartidas: sin nombre del agente ni de la agencia, sin comunidad, sin mapa, sin ubicacion exacta.
import os, re, shutil, subprocess, sys, time
W = '/var/www/propertiesincostarica.com/web/'
SRC = W + 'properties/puntarenas/for_sale/whale-bay-villa.html'
APPLY = '--aplicar' in sys.argv
CODE = '4259'
SLUG = 'courtyard-pool-villa-playa-grande'
REL = 'properties/guanacaste/for_sale/%s.html' % SLUG
PAGE = W + REL
URL = 'https://www.propertiesincostarica.com/' + REL
IMGD = W + 'properties/Images/%s/opt/' % SLUG
CDN = 'https://cdn.propertiesincostarica.com/properties/Images/%s/opt/' % SLUG
B = '/root/respaldos/ev4259-' + time.strftime('%Y%m%d%H%M') + '/'
TMP = '/root/ev4259/'
EVOLD = ['modern-tropical-pool-home', 'tamarindo-pool-home', 'modern-home-casita-tamarindo', 'ocean-view-estate-flamingo',
         'courtyard-home-playa-grande', 'golf-view-residence-conchal', 'beach-villa-avellanas', 'golf-villa-conchal',
         'contemporary-pool-home-playa-grande', 'beachfront-estate-pinilla', 'investment-home-playa-grande']
FIRST_OK = ['tamarindo-real-estate.html']
INI = '<!--###################INI#####################-->'
FIN = '<!--###################FIN#####################-->'
def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
def wr(p, s): open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s)

TITLE = 'Courtyard Pool Villa with Private Casita in a Gated Community, Playa Grande'
PRICE = 'US$1,229,000'
ALT = 'Villa for sale with pool and guest casita, gated community, Playa Grande, Guanacaste, Costa Rica'
DESC = 'Modern 4 bedroom, 4 bathroom villa around a private pool courtyard, with a detached guest casita, in a gated community in Playa Grande, Guanacaste. ' + PRICE + '.'
FEATURES = ['Construction: 389 m2 (4,187 sq.ft.)', 'Land: 660 m2 (7,104 sq.ft.)', 'Bedrooms: 4 | Bathrooms: 4', 'Pool | Guest Casita | Gated Community']
CARDLINE = 'Land: 660 m2 | 4 Bedrooms | 4 Bathrooms | Pool | Guest Casita'
CARDTEXT = 'Modern villa built around a sunny pool courtyard, with two primary bedrooms and a detached guest casita, inside a gated community within walking distance of the beach in Playa Grande.'
PAGES = ['beach.html', 'homes.html', 'tamarindo-real-estate.html', 'gated_communities.html', 'luxury_estates_in_costa_rica.html', 'homes/sea_side_homes.html']
# Fotos del Drive compartido (carpeta D73). Se dejan fuera el portón principal y la vista aerea de la casa (pueden mostrar la ubicacion).
PH = {'pool': '165OdyxQl_Xncf8vpTr9OA_kSj5HX88ez', 'living_door': '14V9szzarkRQ3Z_Psx3WyMe0zw-gLSVa2',
      'kitchen': '1l6BaK1ASzlh1F3PFMvyWYYfvYlSPywMC', 'living_pov': '136h7v3gbqRYZtN7R5uY1StPnsr2R_QM8',
      'hall': '1tVlgmc2G1o0O1SLUQWGo8zoFOY1dYmsx', 'main_room': '1YurxY-pB0kpLpvrj4MnxP0hq95t2KJf8',
      'primary_bath': '1IKTZUDJzV6UkMtUFxor7Zyzb7xH-Xmj8', 'bath': '1CyvTHxK9RrdWx9iFsOj9br4VmYKszhsa',
      'entrance': '1-b6smfrX6ePUEJuyOE8aRxvYKv_IS_Q6', 'facade': '1FyDZyt8MEf3MFJVu6PjYoAO-DetwU4i2',
      'outside_primary': '149TUxC0UTyMCsvAJrk44RRnsbtwlAXh-', 'living_tv': '1vXhZT-3PoWliKLqsv5uAKVCq9RJ2QJdy',
      'primary_bed': '1cq2qvVt9VmP4OPnG46-8TwWIvv7WwkSd', 'pool_aerial': '121G7dvAlxZVeXjaXihMTCrd5VlFU80Jc'}
BLOCKS = [
 ('p', 'This modern villa in Playa Grande, Guanacaste, is built around its own private courtyard, where a large sunlit pool sits at the center of daily life. With 4 bedrooms, 4 bathrooms and a detached guest casita, all inside a gated community within walking distance of the beach, it works equally well as a family home, a winter base or a rental property.'),
 ('ph', [['pool', 'facade', 'entrance']]),
 ('h2', 'Life Around the Pool Courtyard'),
 ('p', 'The main rooms open onto the courtyard, so the pool, the barbecue area and the covered lounges are always a few steps away. The layout keeps the shared spaces open and bright while the tropical landscaping and the gated entry give the whole home a private, sheltered feel.'),
 ('ph', [['living_door', 'living_pov', 'kitchen'], ['living_tv', 'hall', 'pool_aerial']]),
 ('h2', 'Two Primary Bedrooms and a Private Casita'),
 ('p', 'The villa has two primary bedrooms plus comfortable guest bedrooms, which makes it easy to share with family or friends. The fully detached casita has its own entrance, a full bathroom and a kitchenette. Use it for visiting guests, a quiet home office or extra rental income.'),
 ('ph', [['primary_bed', 'outside_primary', 'main_room'], ['primary_bath', 'bath']]),
 ('h2', 'Easy Care in the Tropics'),
 ('p', 'The home was designed for the Costa Rican climate, with shaded outdoor living areas, a carport and an irrigation system that keeps the gardens green all year. It is a low maintenance property, ready to enjoy from the day you arrive.'),
 ('h2', 'Playa Grande'),
 ('p', 'Playa Grande is a quiet beach town known for its surf, its white sand and its protected natural areas, with excellent bird watching and hiking close by. Day to day needs are covered by a good grocery store, cafes, boutique shops and chef run restaurants, and Tamarindo is a short drive away for hospitals, banks and schools.'),
 ('ul', ['Modern villa in a gated community in Playa Grande, Guanacaste',
         '4 bedrooms and 4 bathrooms, including two primary bedrooms',
         'Construction of 389 m2 (4,187 sq.ft.) on a 660 m2 lot (7,104 sq.ft.)',
         'Central courtyard with a large pool, barbecue area and covered lounges',
         'Detached guest casita with its own entrance, full bathroom and kitchenette',
         'Carport, irrigation system and tropical landscaping',
         'Within walking distance of the beach']),
 ('p', 'Offered at US$1,229,000, ID CODE #4259. Contact Properties in Costa Rica for more information or to arrange a private showing.'),
]

print('=== #%s %s | %s' % (CODE, TITLE, PRICE))
print('Pagina: ' + URL)
if os.path.exists(PAGE): raise SystemExit('Ya existe ' + PAGE + ' (no se cambio nada)')
used = subprocess.run("grep -rl --include=*.htm* 'ID CODE: #%s' . | head -3" % CODE, shell=True, stdout=subprocess.PIPE, universal_newlines=True, cwd=W).stdout.strip()
if used: raise SystemExit('OJO: el ID #%s ya existe en: %s  (no se cambio nada)' % (CODE, used))
for pg in PAGES: print('  tarjeta ira en ' + pg + ('' if os.path.exists(W + pg) else '  (NO EXISTE, se salta)'))
print('  fotos: %d del Drive compartido' % len(PH))
if not APPLY:
    print('Vista previa. Para publicar: python3 ev4259.py --aplicar'); raise SystemExit

from PIL import Image
try:
    from PIL import ImageOps
except ImportError:
    ImageOps = None
for d in (B, TMP, IMGD + 'thumbs'): os.makedirs(d, exist_ok=True)
def get(fid):
    p = TMP + fid + '.jpg'
    if os.path.exists(p) and os.path.getsize(p) > 10000: return p
    for u in ('https://drive.google.com/thumbnail?id=%s&sz=w2000' % fid,
              'https://drive.usercontent.google.com/download?id=%s&export=download&confirm=t' % fid):
        for cmd in (['wget', '-q', '-U', 'Mozilla/5.0', '-O', p, u], ['curl', '-sL', '-A', 'Mozilla/5.0', '-o', p, u]):
            try:
                if subprocess.call(cmd) == 0 and os.path.getsize(p) > 10000:
                    try:
                        Image.open(p).verify(); return p
                    except Exception: pass
            except Exception: pass
    print('AVISO: no pude bajar la foto ' + fid + ', la salto'); return None
def conv(fid, k):
    p = get(fid)
    if not p: return False
    try:
        im = Image.open(p); im.load()
    except Exception:
        print('AVISO: foto no valida ' + fid); return False
    if ImageOps and hasattr(ImageOps, 'exif_transpose'):
        try: im = ImageOps.exif_transpose(im)
        except Exception: pass
    im = im.convert('RGB')  # se guarda sin EXIF (sin datos GPS)
    if im.width > 1600: im = im.resize((1600, int(im.height * 1600.0 / im.width)), Image.LANCZOS)
    im.save(IMGD + '%d.jpg' % k, quality=84, optimize=True, progressive=True)
    tw, th = 500, 374
    r = max(float(tw) / im.width, float(th) / im.height)
    t = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    x = (t.width - tw) // 2; y = (t.height - th) // 2
    t.crop((x, y, x + tw, y + th)).save(IMGD + 'thumbs/%d.jpg' % k, quality=82, optimize=True)
    return True

k = 0; html = []; first = True
for kind, val in BLOCKS:
    if kind == 'p': html.append('<p>%s</p>' % val)
    elif kind == 'h2': html.append('<h2>%s</h2>' % val)
    elif kind == 'ul': html.append('<p><strong>Property Highlights</strong></p>\n<ul>\n' + '\n'.join('<li>%s</li>' % x for x in val) + '\n</ul>')
    else:
        for row in val:
            a = ''
            for n in row:
                if not conv(PH[n], k + 1): continue
                k += 1
                a += '<a href="%s%d.jpg"><img src="%sthumbs/%d.jpg" alt="%s" width="250" height="187"></a>' % (CDN, k, CDN, k, ALT)
            if not a: continue
            if first:
                a += '\n<span class="to_enlarge">Click on the pictures to enlarge</span>'; first = False
            html.append('<p class="photo">\n' + a + '\n</p>')
print('  %d fotos listas (sin datos GPS)' % k)
if k == 0: raise SystemExit('ERROR: sin fotos, no creo la pagina')
shutil.copy(IMGD + 'thumbs/1.jpg', IMGD + '../p.jpg')
R = {
 'doctitle': '\n<meta property="og:title" content="%s, ID CODE: #%s">\n<meta property="og:description" content="%s">\n<meta property="og:image" content="%s1.jpg">\n<meta property="og:url" content="%s">\n<link rel="canonical" href="%s">\n<title>%s, ID CODE: #%s</title>\n<meta name="description" content="%s">\n<meta name="keywords" content="%s">\n' % (TITLE, CODE, DESC, CDN, URL, URL, TITLE, CODE, DESC, ALT),
 'title': TITLE, 'code': 'ID CODE: #' + CODE, 'price': 'Sales Price: ' + PRICE,
 'features': '\n<ul id="data_table">\n' + ''.join('<li><strong>%s</strong></li>\n' % f for f in FEATURES) + '</ul>\n',
 'content': '\n' + '\n'.join(html) + '\n',
 'hidden': '\n<input type="hidden" name="CODE" value="%s">\n<input name="interested_in" type="hidden" id="interested_in" value="%s">\n' % (CODE, TITLE),
}
s = rd(SRC)
for name, val in R.items():
    s, n = re.subn(r'(<!-- InstanceBeginEditable name="%s" -->).*?(<!-- InstanceEndEditable -->)' % name, lambda m: m.group(1) + val + m.group(2), s, count=1, flags=re.S)
    if n != 1: raise SystemExit('ERROR region ' + name + ' (no se creo la pagina)')
for bad in ('whale-bay-villa', 'Whale Bay', '4241'):
    if bad in s: print('  AVISO: quedo texto de la plantilla: ' + bad)
os.makedirs(os.path.dirname(PAGE), exist_ok=True)
wr(PAGE, s)
print('  Pagina nueva: ' + URL)

CARD = ('%s\n<article class="listing">\n<div class="listing_img"> <a href="/%s"> <img src="/images/spacer.gif" data-src="https://cdn.propertiesincostarica.com/properties/Images/%s/p.jpg" alt="%s" border="0" /> </a> <span class="idcodes">ID CODE: #%s</span></div>\n<div class="listing_data">\n<h3><a href="/%s">%s</a></h3>\n<ul>\n<li>%s</li>\n<li>Sales Price: %s</li>\n</ul>\n<div class="listing_content">%s <a href="/%s"> More Information... </a> </div>\n</div>\n</article>\n%s\n'
        % (INI, REL, SLUG, TITLE, CODE, REL, TITLE, CARDLINE, PRICE, CARDTEXT, REL, FIN))
def place(page):
    p = W + page
    if not os.path.exists(p): print('  no existe ' + page); return
    t = rd(p)
    if ('href="/' + REL + '"') in t: print('  ya estaba en ' + page); return
    pos = -1
    for ev in EVOLD:  # va con las otras exclusivas compartidas, despues de las de PCR
        j = t.rfind('href="/properties/guanacaste/for_sale/' + ev + '.html"')
        if j >= 0:
            e = t.find(FIN, j)
            if e >= 0: pos = max(pos, e + len(FIN))
    if pos < 0:
        fs = re.search(r'<section class="featured_listing_of.*?</section>\s*', t, re.S)
        start = fs.end() if fs else t.find(INI)
        if page in FIRST_OK: pos = start
        else:
            for m in re.finditer(re.escape(INI) + r'.*?' + re.escape(FIN), t[start:], re.S):
                c = m.group(0); idm = re.search(r'#(\d+)', c)
                if 'Sold!' in c or re.search(r'Off the Market|Under Contract|RENTED', c, re.I) or (idm and int(idm.group(1)) < 2000):
                    pos = start + m.start(); break  # antes de vendidas y alquiladas
            if pos < 0:
                last = t.rfind(FIN); pos = last + len(FIN) if last > 0 else start
    shutil.copy2(p, B + page.replace('/', '_'))
    wr(p, t[:pos] + '\n' + CARD + t[pos:])
    print('  tarjeta en ' + page)
for pg in PAGES: place(pg)
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('LISTO. Respaldos en ' + B)

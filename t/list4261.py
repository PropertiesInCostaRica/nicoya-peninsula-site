#!/usr/bin/env python3
# New listing #4261: Azul del Mar Condo #8, Los Delfines Golf & Country Club, Playa Tambor (Listing System 588)
# Preview: python3 list4261.py        Apply: python3 list4261.py --aplicar
import os, re, shutil, subprocess, sys, time, glob
W = '/var/www/propertiesincostarica.com/web/'
SRC = W + 'properties/puntarenas/for_sale/whale-bay-villa.html'
SLUG = 'azul-del-mar-condo-8'
REL = 'properties/paquera/for-sale/%s.html' % SLUG
PAGE = W + REL
IMGD = W + 'properties/Images/%s/' % SLUG
CDN = 'https://cdn.propertiesincostarica.com/properties/Images/%s/opt/' % SLUG
URL = 'https://www.propertiesincostarica.com/' + REL
GET = 'https://www.properties-in-costa-rica.com/t/i588/'
APPLY = '--aplicar' in sys.argv
B = '/root/respaldos/list4261-' + time.strftime('%Y%m%d%H%M') + '/'
if os.path.exists(PAGE): raise SystemExit('Ya existe ' + PAGE)
CODE = '4261'
used = subprocess.run("grep -rl --include=*.htm* 'ID CODE: #%s' %s properties | head -3" % (CODE, W), shell=True, stdout=subprocess.PIPE, universal_newlines=True, cwd=W).stdout.strip()
if used: raise SystemExit('OJO: el ID #%s ya existe en: %s  (no se cambio nada)' % (CODE, used))
TITLE = 'Azul del Mar Condo #8 in Los Delfines, Playa Tambor'
PRICE = 'US$179,000'
ALT = 'Condo for sale, Azul del Mar 8, Los Delfines Golf and Country Club, Playa Tambor, Nicoya Peninsula, Costa Rica, ground floor 2 bedroom condo with garden patio and pool'
DESC = 'Ground floor 2 bedroom, 2 bath condo with its own garden patio and a pool steps away in gated Los Delfines Golf & Country Club, Playa Tambor. ' + PRICE + '.'
ORDER = [14, 1, 15, 4, 3, 5, 6, 7, 12, 11, 13, 8, 9, 10, 16, 23, 24, 2, 20, 21, 19, 18, 22, 17]
PH = list(range(1, len(ORDER) + 1))
def rows(n):
    r = list(range(1, n + 1)); out = []
    for i in range(0, n, 6):
        c = r[i:i + 6]; out.append([c[:3], c[3:]] if len(c) > 3 else [c])
    return out
G = rows(len(ORDER))
def g(i): return G[i] if i < len(G) else []
BLOCKS = [
 ('p', '<strong>A ground floor condo in Playa Tambor with its own garden patio and the pool just steps away.</strong> Azul del Mar unit 8 is a 2 bedroom, 2 bathroom home in Los Delfines Golf &amp; Country Club, a gated beach and golf community on the southern Nicoya Peninsula. It works just as well as a place to retire by the coast as it does as an easy care rental.'),
 ('ph', g(0)),
 ('h2', 'Your Own Garden Patio'),
 ('p', 'Both the living room and the primary bedroom open through large sliding doors onto a private garden patio. Artificial turf keeps the yard looking green with almost no upkeep, and there is room for a table, loungers and friends over for sundowners. The garden also has its own access from the street, handy when you come back from the beach.'),
 ('p', 'Inside, the open kitchen and living area share a breakfast bar, so cooking and conversation happen in the same space. The primary bedroom has two closets, and one can be locked for your own things when the condo is rented.'),
 ('ph', g(1)),
 ('h2', 'Life in Los Delfines'),
 ('p', 'The Azul community pool and social area are a short walk from your door, and the community has 24 hour security. Each unit has a parking space for a car or a golf cart, with charging stations for golf carts in the community.'),
 ('p', 'Mornings can start with an espresso at Fire Bean Beach Cafe and a walk along Tambor Bay. Later there is lunch at Rancho Beach Restaurant, nine holes of golf, tennis or pickleball, and neighbors who organize dog meetups, Zumba and Latin dance. A new commercial area is planned inside Los Delfines, and a new medical clinic is being developed in nearby Cobano.'),
 ('ph', g(2)),
 ('h2', 'Getting Here and Monthly Costs'),
 ('p', 'Cobano Airport (ACO) is about 10 km and 15 minutes away, with short domestic flights from San Jose (SJO). By car or private shuttle, the trip from San Jose takes about 3 to 3.5 hours.'),
 ('p', 'The Los Delfines HOA is US$98 per month and the Azul administration fee is US$120 per month, US$218 in total when paid monthly. Owners who prepay the Azul fee for the year (US$1,080 in January) pay the equivalent of US$188 per month combined.'),
 ('ph', [r for i in range(3, len(G)) for r in G[i]]),
 ('ul', ['Ground floor 2 bedroom, 2 bathroom condo, about 65 m2 (700 sq.ft.)',
         'Private garden patio with artificial turf and street side access',
         'Two walkouts, from the living room and the primary bedroom',
         'Azul community pool and social area steps away',
         'Parking space for a car or golf cart, golf cart charging stations',
         'Gated Los Delfines Golf & Country Club with 24 hour security, beach, 9 hole golf, tennis and pickleball',
         'Monthly fees US$218, or US$188 with the annual Azul prepayment']),
 ('p', 'Offered at US$179,000. Contact Properties in Costa Rica to schedule a private showing of Azul 8.'),
]
print('Pagina: ' + URL)
print('Titulo: ' + TITLE + ' | ID ' + CODE + ' | ' + PRICE)
if not APPLY:
    print('Vista previa. Para publicar: python3 list4261.py --aplicar'); raise SystemExit
for d in (IMGD + 'opt/thumbs', B): os.makedirs(d, exist_ok=True)
def dl(src, dst):
    if subprocess.call(['wget', '-q', '-O', dst, GET + src]) != 0 or os.path.getsize(dst) < 2000:
        raise SystemExit('No pude bajar ' + src)
for n in PH:
    k = ORDER[n - 1]
    dl('opt/photo-%d.jpg' % k, IMGD + 'opt/%d.jpg' % n)
    dl('thumbs/photo-%d.jpg' % k, IMGD + 'opt/thumbs/%d.jpg' % n)
dl('p.gif', IMGD + 'p.gif')
print('%d fotos bajadas' % len(PH))
html = []; first = True
for kind, val in BLOCKS:
    if kind == 'p': html.append('<p>%s</p>' % val)
    elif kind == 'h2': html.append('<h2>%s</h2>' % val)
    elif kind == 'ul': html.append('<p><strong>Property Highlights</strong></p>\n<ul>\n' + '\n'.join('<li>%s</li>' % x for x in val) + '\n</ul>')
    else:
        for row in val:
            a = ''.join('<a href="%s%d.jpg"><img src="%sthumbs/%d.jpg" alt="%s" width="250" height="187"></a>' % (CDN, k, CDN, k, ALT) for k in row)
            if first:
                a += '\n<span class="to_enlarge">Click on the pictures to enlarge</span>'; first = False
            html.append('<p class="photo">\n' + a + '\n</p>')
R = {
 'doctitle': '\n<meta property="og:title" content="%s, ID CODE: #%s">\n<meta property="og:description" content="%s">\n<meta property="og:image" content="%s1.jpg">\n<meta property="og:url" content="%s">\n<link rel="canonical" href="%s">\n<title>%s, ID CODE: #%s</title>\n<meta name="description" content="%s">\n<meta name="keywords" content="%s">\n' % (TITLE, CODE, DESC, CDN, URL, URL, TITLE, CODE, DESC, ALT),
 'title': TITLE,
 'code': 'ID CODE: #' + CODE,
 'price': 'Sales Price: ' + PRICE,
 'features': '\n<ul id="data_table">\n<li><strong>Construction size: 65 m2 (700 sq.ft.)</strong></li>\n<li><strong>Bedrooms: 2 | Bathrooms: 2</strong></li>\n<li><strong>Ground Floor | Garden Patio | Community Pool | Gated Golf &amp; Beach Community</strong></li>\n</ul>\n',
 'content': '\n' + '\n'.join(html) + '\n',
 'hidden': '\n<input type="hidden" name="CODE" value="%s">\n<input name="interested_in" type="hidden" id="interested_in" value="%s">\n' % (CODE, TITLE),
}
s = open(SRC, encoding='utf-8', errors='surrogateescape').read()
for name, val in R.items():
    s, n = re.subn(r'(<!-- InstanceBeginEditable name="%s" -->).*?(<!-- InstanceEndEditable -->)' % name, lambda m: m.group(1) + val + m.group(2), s, count=1, flags=re.S)
    if n != 1: raise SystemExit('ERROR region ' + name)
for bad in ('whale-bay-villa', 'Whale Bay', '4241', 'Klaudia', 'condo-24'):
    if bad in s: print('AVISO: quedo texto de la plantilla: ' + bad)
os.makedirs(os.path.dirname(PAGE), exist_ok=True)
open(PAGE, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('Pagina nueva: ' + URL)
CARD = ('<!--###################INI#####################-->\n<article class="listing">\n<div class="listing_img"> <a href="/%s"> <img src="/images/spacer.gif" data-src="https://cdn.propertiesincostarica.com/properties/Images/%s/p.gif" alt="%s" border="0" /> </a> <span class="idcodes">ID CODE: #%s</span></div>\n<div class="listing_data">\n<h3><a href="/%s">%s</a></h3>\n<ul>\n<li><strong>Construction: 65 m2 (700 sq.ft.)</strong></li>\n<li><strong>2 Beds / 2 Baths / Garden Patio / Pool</strong></li>\n<li><strong>Sales Price: %s</strong></li>\n</ul>\n<div class="listing_content">Ground floor condo in Los Delfines Golf &amp; Country Club, Playa Tambor, with a private garden patio, two walkouts and the Azul pool steps away. <a href="/%s"> More Information... </a> </div>\n</div>\n</article>\n<!--###################FIN#####################-->\n'
        % (REL, SLUG, TITLE, CODE, REL, TITLE, PRICE, REL))
for f in ('beach.html', 'condos.html', 'tambor_real_estate.html', 'nicoya_peninsula_real_estate.html', 'golf_marina.html'):
    p = W + f
    t = open(p, encoding='utf-8', errors='surrogateescape').read()
    if REL in t: print('ya estaba en ' + f); continue
    i = t.find('featured_listing_of')
    if i >= 0: j = t.find('</section>', i) + len('</section>')
    else: j = t.find('<!--###################INI')
    if j < len('</section>'): print('OJO: no encontre la lista en ' + f); continue
    shutil.copy2(p, B + f.replace('/', '_'))
    open(p, 'w', encoding='utf-8', errors='surrogateescape').write(t[:j] + '\n' + CARD + t[j:])
    print('Tarjeta agregada en ' + f)
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('LISTO. Respaldos en ' + B)

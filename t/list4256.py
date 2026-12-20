#!/usr/bin/env python3
# New listing #4256: Azul del Mar Condo #24, Los Delfines Golf & Country Club, Playa Tambor (Listing System 583)
# Preview: python3 list4256.py        Apply: python3 list4256.py --aplicar
import os, re, shutil, subprocess, sys, time, glob
W = '/var/www/propertiesincostarica.com/web/'
SRC = W + 'properties/puntarenas/for_sale/whale-bay-villa.html'
SLUG = 'azul-del-mar-condo-24'
REL = 'properties/paquera/for-sale/%s.html' % SLUG
PAGE = W + REL
IMGD = W + 'properties/Images/%s/' % SLUG
CDN = 'https://cdn.propertiesincostarica.com/properties/Images/%s/opt/' % SLUG
URL = 'https://www.propertiesincostarica.com/' + REL
GET = 'https://www.properties-in-costa-rica.com/t/i583/'
APPLY = '--aplicar' in sys.argv
B = '/root/respaldos/list4256-' + time.strftime('%Y%m%d%H%M') + '/'
if os.path.exists(PAGE): raise SystemExit('Ya existe ' + PAGE)
CODE = '4256'
used = subprocess.run("grep -rl --include=*.htm* 'ID CODE: #%s' %s properties | head -3" % (CODE, W), shell=True, stdout=subprocess.PIPE, universal_newlines=True, cwd=W).stdout.strip()
if used: raise SystemExit('OJO: el ID #%s ya existe en: %s  (no se cambio nada)' % (CODE, used))
TITLE = 'Azul del Mar Condo #24 in Los Delfines, Playa Tambor'
PRICE = 'US$208,000'
ALT = 'Condo for sale, Azul del Mar, Los Delfines Golf and Country Club, Playa Tambor, Nicoya Peninsula, Costa Rica, furnished 2 bedroom condo with pool'
DESC = 'Furnished 2 bedroom, 2 bath ground floor condo with a private owners pool in Los Delfines Golf & Country Club, steps from Playa Tambor. Rentals allowed. ' + PRICE + '.'
# site photo number -> Listing System photo number (best first)
ORDER = [18, 3, 1, 2, 12, 11, 13, 14, 5, 7, 6, 4, 8, 9, 17, 21, 20, 19, 22, 16, 15, 28, 29, 23, 24, 25, 26, 27, 10]
PH = list(range(1, len(ORDER) + 1))
BLOCKS = [
 ('p', '<strong>Coffee with the macaws, a swim just steps from your door and barefoot walks on Playa Tambor.</strong> This fully furnished 2 bedroom, 2 bathroom ground floor condo in Los Delfines Golf &amp; Country Club opens onto a quiet, forest facing patio, with a private swimming pool for Azul condo owners only a few steps away. Come for a few weeks, stay for the season, or rent it out while you are away: short and long term rentals are permitted, with no rental blackout dates.'),
 ('p', '<strong>Condo fees are US$188 per month including water when prepaid annually</strong> (US$218 with monthly payments).'),
 ('ph', [[1, 2, 3], [4, 5, 6]]),
 ('h2', 'Two Walkouts to a Shaded Backyard'),
 ('p', 'Slide open the oversized living room doors and take breakfast outside. The primary bedroom has its own patio walkout, so you can step out with your morning coffee while everyone else sleeps.'),
 ('p', 'The patio faces the greenery of the golf course, where a seasonal river flows during the heaviest rains. Unlike many similar condos, this patio enjoys full shade for most of the year, a comfortable outdoor retreat even in the warmer months. In the dry season you may spot deer at the forest edge, scarlet macaws overhead or monkeys moving through the trees. With a BBQ, loungers and upgraded ceramic tile, the patio is ready for slow mornings and dinners outdoors.'),
 ('ph', [[7, 8, 9], [10, 11, 12]]),
 ('h2', 'Unpack and Head to the Pool'),
 ('p', 'Fully furnished and move in ready, this bright condo has high ceilings, large windows and solid concrete construction. The open concept living room and kitchen make it easy to cook and catch up around the four seat breakfast bar. The kitchen has modern cabinetry and an electric cooktop, and ceramic floors run throughout.'),
 ('p', 'You also have fiber optic high speed internet, air conditioning in the living area and both bedrooms, a TV in the living room and a separate laundry room. The condo is beside the staircase of the low rise building and comes with an assigned parking space. The primary bedroom has two closets, so you can lock one for your belongings and leave the other for guests.'),
 ('ph', [[13, 14, 15], [16, 17, 18]]),
 ('h2', 'Beach, Golf and Friendly Neighbors'),
 ('p', 'Los Delfines is a gated beach and golf community with 24 hour security. Walk to the beach, play the 9 hole golf course, stop by the pro shop, or join a game of pickleball or tennis. Golf carts can be rented, with charging stations in the community, and the grocery store is steps away.'),
 ('p', 'Neighbors make it easy to settle in, with volunteer led yoga, Pilates and dance classes, card games and volleyball. Start the day at Fire Bean Cafe with coffee and a home baked treat, then head to the beachfront Rancho for lunch, dinner or a karaoke night.'),
 ('ph', [[19, 20, 21], [22, 23, 24]]),
 ('h2', 'The Southern Nicoya Peninsula'),
 ('p', 'Playa Tambor sits on the southern Nicoya Peninsula, home to Costa Rica\'s Blue Zone, a region known for longevity and for traditions built around everyday movement, local food and close community ties. From San Jose International Airport (SJO) a short domestic flight lands in Cobano (ACO), a few minutes away by taxi or private transfer. Private shuttles also run from San Jose or Liberia (LIR); the San Jose route can include the Puntarenas to Paquera ferry, while the Liberia route is all by road.'),
 ('ph', [[25, 26, 27], [28, 29]]),
 ('ul', ['Fully furnished 2 bedroom, 2 bathroom ground floor condo, about 65 m2 (700 sq.ft.)',
         'Private swimming pool for Azul condo owners, steps from the door',
         'Shaded patio facing the golf course greenery, with two walkouts',
         'Air conditioning in the living area and both bedrooms, fiber optic internet',
         'Laundry room, assigned parking, solid concrete construction',
         'Short and long term rentals allowed, no blackout dates',
         'Condo fees US$188 per month including water (prepaid annually)',
         'Gated Los Delfines Golf & Country Club with 24 hour security, beach, 9 hole golf, tennis and pickleball']),
 ('p', 'Offered at US$208,000. Whether you are looking for a retirement home, a winter base or a furnished rental property in Costa Rica, contact Properties in Costa Rica to schedule a private showing or to ask about the rental setup and monthly ownership costs.'),
 ('p', '<em>Select listing photos have been digitally styled for decor purposes.</em>'),
]
print('Pagina: ' + URL)
print('Titulo: ' + TITLE + ' | ID ' + CODE + ' | ' + PRICE)
if not APPLY:
    print('Vista previa. Para publicar: python3 list4256.py --aplicar'); raise SystemExit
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
 'features': '\n<ul id="data_table">\n<li><strong>Construction size: 65 m2 (700 sq.ft.)</strong></li>\n<li><strong>Bedrooms: 2 | Bathrooms: 2</strong></li>\n<li><strong>Fully Furnished | Owners Pool | Rentals Allowed | Gated Golf &amp; Beach Community</strong></li>\n</ul>\n',
 'content': '\n' + '\n'.join(html) + '\n',
 'hidden': '\n<input type="hidden" name="CODE" value="%s">\n<input name="interested_in" type="hidden" id="interested_in" value="%s">\n' % (CODE, TITLE),
}
s = open(SRC, encoding='utf-8', errors='surrogateescape').read()
for name, val in R.items():
    s, n = re.subn(r'(<!-- InstanceBeginEditable name="%s" -->).*?(<!-- InstanceEndEditable -->)' % name, lambda m: m.group(1) + val + m.group(2), s, count=1, flags=re.S)
    if n != 1: raise SystemExit('ERROR region ' + name)
for bad in ('whale-bay-villa', 'Whale Bay', '4241', 'Klaudia'):
    if bad in s: print('AVISO: quedo texto de la plantilla: ' + bad)
os.makedirs(os.path.dirname(PAGE), exist_ok=True)
open(PAGE, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('Pagina nueva: ' + URL)
CARD = ('<!--###################INI#####################-->\n<article class="listing">\n<div class="listing_img"> <a href="/%s"> <img src="/images/spacer.gif" data-src="https://cdn.propertiesincostarica.com/properties/Images/%s/p.gif" alt="%s" border="0" /> </a> <span class="idcodes">ID CODE: #%s</span></div>\n<div class="listing_data">\n<h3><a href="/%s">%s</a></h3>\n<ul>\n<li><strong>Construction: 65 m2 (700 sq.ft.)</strong></li>\n<li><strong>2 Beds / 2 Baths / Furnished / Owners Pool</strong></li>\n<li><strong>Sales Price: %s</strong></li>\n</ul>\n<div class="listing_content">Fully furnished ground floor condo in Los Delfines Golf &amp; Country Club, Playa Tambor, steps from a pool for Azul owners only, with a shaded patio facing the golf course. Short and long term rentals allowed. <a href="/%s"> More Information... </a> </div>\n</div>\n</article>\n<!--###################FIN#####################-->\n'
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

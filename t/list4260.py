#!/usr/bin/env python3
# New listing #4260: 57 acres of hillside land with ocean views, Panica de Paquera (Listing System 587)
# Preview: python3 list4260.py        Apply: python3 list4260.py --aplicar
import os, re, shutil, subprocess, sys, time, glob
W = '/var/www/propertiesincostarica.com/web/'
SRC = W + 'properties/puntarenas/for_sale/whale-bay-villa.html'
SLUG = 'panica-ocean-view-land'
REL = 'properties/paquera/for-sale/%s.html' % SLUG
PAGE = W + REL
IMGD = W + 'properties/Images/%s/' % SLUG
CDN = 'https://cdn.propertiesincostarica.com/properties/Images/%s/opt/' % SLUG
URL = 'https://www.propertiesincostarica.com/' + REL
GET = 'https://www.properties-in-costa-rica.com/t/i587/'
APPLY = '--aplicar' in sys.argv
B = '/root/respaldos/list4260-' + time.strftime('%Y%m%d%H%M') + '/'
if os.path.exists(PAGE): raise SystemExit('Ya existe ' + PAGE)
CODE = '4260'
used = subprocess.run("grep -rl --include=*.htm* 'ID CODE: #%s' %s properties | head -3" % (CODE, W), shell=True, stdout=subprocess.PIPE, universal_newlines=True, cwd=W).stdout.strip()
if used: raise SystemExit('OJO: el ID #%s ya existe en: %s  (no se cambio nada)' % (CODE, used))
TITLE = '57 Acres of Ocean View Hillside Land in Panica, Paquera'
PRICE = 'US$420,000'
ALT = 'Land for sale, 57 acres with ocean views, Panica, Paquera, southern Nicoya Peninsula, Costa Rica, hillside property near Tambor'
DESC = 'About 57 acres (23 hectares) of private hillside land with ocean views in Panica de Paquera, southern Nicoya Peninsula, near Tambor. Residential land use approved, electricity at the road. ' + PRICE + '.'
ORDER = [3, 10, 2, 5, 1, 16, 8, 11, 9, 13, 14, 7, 15, 17, 4, 12, 6, 22, 23, 18, 19, 21, 20]
PH = list(range(1, len(ORDER) + 1))
BLOCKS = [
 ('p', '<strong>Close to 57 acres of rolling hillside in Panica, with ocean views from the top of the land.</strong> This large private property on the southern Nicoya Peninsula climbs from a cleared and fenced lower section to wooded hilltops that border Tambor Hills. From the upper ridge, at about 400 meters above sea level, the view opens out to the ocean.'),
 ('ph', [[1, 2, 3], [4, 5, 6]]),
 ('h2', 'Room for a Home, an Orchard and Your Own Trails'),
 ('p', 'The open lower section is ready for ideas: a fruit orchard, a vegetable garden or the start of a small homestead. A seasonal stream runs along one boundary, and big shade trees give privacy as you walk uphill. On the ridge, there is space for a home designed around the ocean view, with a wide covered terrace for long afternoons outdoors.'),
 ('p', 'Much of the land is wooded, and wildlife is part of daily life here. Howler monkeys move through the canopy, scarlet macaws fly overhead and deer come out at the edge of the trees. With this much space, you can open walking trails and still keep most of the forest as it is.'),
 ('ph', [[7, 8, 9], [10, 11, 12]]),
 ('h2', 'Life in Panica'),
 ('p', 'Panica is a small, friendly Costa Rican village near Paquera. Have lunch at the local soda, practice your Spanish with the neighbors and spend your weekends on the beaches of Tambor, Curu or Montezuma. The property fronts a public road about 800 meters north of the village school. Cobano, with shops, banks and the CCSS clinic, is a short drive away, and Cobano airport has domestic flights to San Jose.'),
 ('ph', [[13, 14, 15], [16, 17, 18]]),
 ('h2', 'Permits and Services'),
 ('p', 'The Paquera Municipal District Council issued a land use letter (Uso de Suelo) on April 11, 2026 that allows residential construction, with a maximum lot coverage of 75% and a front setback of 9 meters from the center of the public road. Electricity is available at the road. Water will require a well, subject to studies and permits. The seasonal stream needs an official INVU alignment to define its setback.'),
 ('p', 'With 23 hectares, the land also offers room to grow: a future owner may explore subdividing into separate parcels, or harvesting eligible trees for timber, both subject to municipal and forestry approvals.'),
 ('ph', [[19, 20, 21], [22, 23]]),
 ('ul', ['About 57 acres (230,537.73 m2 / 23.05 hectares) of private land',
         'Ocean views from the upper ridge, about 400 meters above sea level',
         'Cleared and fenced lower section, wooded hilltops bordering Tambor Hills',
         'Residential land use letter (Uso de Suelo) from April 2026',
         'Public road frontage, electricity at the road',
         'Seasonal stream, abundant wildlife',
         'Potential to subdivide, subject to approvals',
         'Near Paquera, Tambor, Cobano and Montezuma on the southern Nicoya Peninsula']),
 ('p', 'Offered at US$420,000. Contact Properties in Costa Rica to schedule a private visit and walk the land.'),
]
print('Pagina: ' + URL)
print('Titulo: ' + TITLE + ' | ID ' + CODE + ' | ' + PRICE)
if not APPLY:
    print('Vista previa. Para publicar: python3 list4260.py --aplicar'); raise SystemExit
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
 'features': '\n<ul id="data_table">\n<li><strong>Land size: 230,537.73 m2 (23.05 hectares / about 57 acres)</strong></li>\n<li><strong>Ocean Views | Residential Land Use | Electricity at the Road</strong></li>\n<li><strong>Panica de Paquera | Southern Nicoya Peninsula | Near Tambor</strong></li>\n</ul>\n',
 'content': '\n' + '\n'.join(html) + '\n',
 'hidden': '\n<input type="hidden" name="CODE" value="%s">\n<input name="interested_in" type="hidden" id="interested_in" value="%s">\n' % (CODE, TITLE),
}
s = open(SRC, encoding='utf-8', errors='surrogateescape').read()
for name, val in R.items():
    s, n = re.subn(r'(<!-- InstanceBeginEditable name="%s" -->).*?(<!-- InstanceEndEditable -->)' % name, lambda m: m.group(1) + val + m.group(2), s, count=1, flags=re.S)
    if n != 1: raise SystemExit('ERROR region ' + name)
for bad in ('whale-bay-villa', 'Whale Bay', '4241', 'Klaudia', 'Azul'):
    if bad in s: print('AVISO: quedo texto de la plantilla: ' + bad)
os.makedirs(os.path.dirname(PAGE), exist_ok=True)
open(PAGE, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('Pagina nueva: ' + URL)
CARD = ('<!--###################INI#####################-->\n<article class="listing">\n<div class="listing_img"> <a href="/%s"> <img src="/images/spacer.gif" data-src="https://cdn.propertiesincostarica.com/properties/Images/%s/p.gif" alt="%s" border="0" /> </a> <span class="idcodes">ID CODE: #%s</span></div>\n<div class="listing_data">\n<h3><a href="/%s">%s</a></h3>\n<ul>\n<li><strong>Land size: 23.05 hectares (about 57 acres)</strong></li>\n<li><strong>Ocean Views | Panica, Paquera</strong></li>\n<li><strong>Sales Price: %s</strong></li>\n</ul>\n<div class="listing_content">Close to 57 acres of private hillside land in Panica, near Tambor, rising from a cleared lower section to wooded hilltops with ocean views. Residential land use approved, electricity at the road. <a href="/%s"> More Information... </a> </div>\n</div>\n</article>\n<!--###################FIN#####################-->\n'
        % (REL, SLUG, TITLE, CODE, REL, TITLE, PRICE, REL))
for f in ('tambor_real_estate.html', 'nicoya_peninsula_real_estate.html', 'residential_lots.html', 'invest.html'):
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

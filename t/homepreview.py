# Crea /index-preview.html (vista previa, noindex) a partir del index.html actual.
# No cambia index.html. Uso: python3 homepreview.py [ruta_index] [ruta_salida]
import sys, re
W = '/var/www/propertiesincostarica.com/web'
SRC = sys.argv[1] if len(sys.argv) > 1 else W + '/index.html'
OUT = sys.argv[2] if len(sys.argv) > 2 else W + '/index-preview.html'
S = 'https://www.propertiesincostarica.com/'
C = 'https://cdn.propertiesincostarica.com/properties/Images/'
s = open(SRC, encoding='utf-8').read()

CSS = '''<style>
/* preview: browse + price + contact strip */
.brw{background:#f5f7f9;padding:46px 20px 40px}
.brw-in{max-width:1200px;margin:0 auto}
.brw h2{font-family:var(--oswald);font-weight:400;font-size:28px;letter-spacing:1px;margin:0 0 18px;color:var(--ink-2);text-align:center}
.brw h3{font-family:var(--oswald);font-weight:400;font-size:20px;letter-spacing:1px;margin:30px 0 14px;color:var(--ink-2);text-align:center}
.type-grid{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px}
.type-card{position:relative;display:block;height:150px;overflow:hidden;color:#fff;text-decoration:none;background:#cfd8dc}
.type-card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .5s ease}
.type-card:hover img{transform:scale(1.05)}
.type-card span{position:absolute;inset:0;display:flex;align-items:flex-end;padding:12px 14px;background:linear-gradient(180deg,rgba(0,0,0,0) 35%,rgba(0,0,0,.7) 100%);font-family:var(--oswald);font-size:18px;letter-spacing:1px;color:#fff}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:10px}
.chips a{display:inline-flex;align-items:center;height:44px;padding:0 20px;border:1px solid var(--blue);background:#fff;color:var(--blue);font-family:var(--oswald);font-size:16px;letter-spacing:1px;text-decoration:none}
.chips a:hover{background:var(--blue);color:#fff}
.ask{background:var(--blue);color:#fff;padding:40px 20px;text-align:center}
.ask h2{font-family:var(--oswald);font-weight:400;font-size:28px;margin:0 0 8px;color:#fff}
.ask p{margin:0 auto 20px;max-width:640px;font-size:16px;line-height:1.6}
.ask .row{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}
.ask a{display:inline-flex;align-items:center;gap:8px;height:48px;padding:0 26px;font-family:var(--oswald);font-size:16px;letter-spacing:1px;text-decoration:none;border:1px solid #fff}
.ask a.wa{background:#25D366;border-color:#25D366;color:#fff}
.ask a.mail{background:#fff;color:var(--blue)}
.about-more.is-collapsed{display:none}
.about-toggle:not([hidden]){display:inline-block!important}
@media (max-width:991.98px){.type-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:560px){.type-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.type-card{height:120px}.chips a{flex:1 1 45%;justify-content:center;padding:0 10px}}
</style>
</head>'''

def tile(href, img, label):
    return ('      <a class="type-card" href="%s%s"><img src="%s" alt="%s in Costa Rica" loading="lazy" decoding="async"><span>%s</span></a>\n'
            % (S, href, img, label, label))

def search(lo, hi):
    return S + 'a/search/?status=2&sales_price=US%%24%s+-+US%%24%s&rental_price=US%%240+-+US%%2410%%2C000' % (lo, hi)

BROWSE = ('<section class="brw" aria-labelledby="brw-h">\n  <div class="brw-in">\n'
  '    <h2 id="brw-h">BROWSE BY TYPE</h2>\n    <div class="type-grid">\n'
  + tile('beach_front_properties_only.htm', C + 'ocean-setting/opt2/photo-1.jpg', 'Beachfront')
  + tile('ocean_view_properties.htm', C + 'whale-bay-villa-2/opt/photo-1.jpg', 'Ocean View')
  + tile('homes.html', C + 'family-estate/opt/20.jpg', 'Homes')
  + tile('residential_lots.html', C + 'paquera-lot/opt/1.jpg', 'Land &amp; Lots')
  + tile('mountain.html', C + 'mountain-sanctuary/opt/photo-1.jpg', 'Farms &amp; Mountain')
  + tile('long_term_rentals.html', C + 'investment-villa/opt/photo-2.jpg', 'Rentals')
  + '    </div>\n'
  '    <h3>BROWSE BY LOCATION</h3>\n    <div class="chips">\n'
  '      <a href="' + S + 'central-valley.html">Central Valley</a>\n'
  '      <a href="' + S + 'region_and_price/central_pacific/">Central Pacific</a>\n'
  '      <a href="' + S + 'region_and_price/north_pacific/">Guanacaste</a>\n'
  '      <a href="' + S + 'nicoya_peninsula_real_estate.html">Southern Nicoya</a>\n'
  '      <a href="' + S + 'region_and_price/south_pacific/">South Pacific</a>\n'
  '      <a href="' + S + 'caribbean.html">Caribbean</a>\n'
  '    </div>\n'
  '    <h3>BROWSE BY PRICE</h3>\n    <div class="chips">\n'
  '      <a href="' + search('0', '300%2C000') + '">Under US$300K</a>\n'
  '      <a href="' + search('300%2C000', '600%2C000') + '">US$300K to 600K</a>\n'
  '      <a href="' + search('600%2C000', '1%2C000%2C000') + '">US$600K to 1M</a>\n'
  '      <a href="' + search('1%2C000%2C000', '10MM%2B') + '">Over US$1M</a>\n'
  '    </div>\n  </div>\n</section>\n\n')

def card(href, img, alt, loc, ttl, det, prc):
    return ('      <a class="feat-card" href="%s%s">\n        <img src="%s" alt="%s" loading="lazy" decoding="async">\n'
            '        <span class="shade"></span>\n        <span class="cap"><span class="loc">%s</span><span class="ttl">%s</span>'
            '<span class="det">%s</span><span class="prc">%s</span></span>\n      </a>\n') % (S, href, img, alt, loc, ttl, det, prc)

MORE = (card('properties/puntarenas/for_sale/whale-bay-villa.html', C + 'whale-bay-villa-2/opt/photo-1.jpg', 'Whale Bay Villa, ocean view home in Villas del Mar',
             'VILLAS DEL MAR, TANGO MAR · ID #4241', 'Whale Bay Villa', '3 BR · 3.5 BA · Pool · Guest casita', 'US$499,000')
      + card('properties/puntarenas/for_sale/self-sufficient.html', C + 'self-sufficient/opt/photo-20.jpg', 'Sol y Mar Sunrise Retreat, ocean view home near Dominical',
             'SAVEGRE, QUEPOS · ID #4231', 'Sol y Mar Sunrise Retreat', '4 BR · 5 BA · Infinity pool · 2.49 acres', 'US$595,000')
      + card('properties/nicoya_peninsula/for_sale/abundance.html', C + 'turn-key-ocean-view-estate/new/1.jpg', 'Ocean view estate in Tango Mar',
             'TANGO MAR · ID #3751', 'Ocean View Estate', '5 BR · 4 BA · Pool · Guesthouse', 'US$1,200,000')
      + card('properties/atenas/for_sale/mountain-views.html', C + 'family-estate/opt/20.jpg', 'Mountain view home with pool in Atenas',
             'ATENAS · ID #3902', 'Mountain View Home', '4 BR · 3.5 BA · Pool · Tennis court', 'US$1,200,000')
      + card('properties/paquera/for-sale/peaceful-coastal-retreat.html', C + 'peaceful-coastal-retreat/opt/photo-19.jpg', 'Modern tropical home with saltwater pool in Bellevue',
             'BELLEVUE, PAQUERA · ID #4171', 'Casa Picaflor', '2 BR · 1.5 BA · Saltwater pool', 'US$425,000')
      + card('properties/paquera/for-sale/paquera-lot.html', C + 'paquera-lot/opt/1.jpg', 'Building lot in Vainilla, Paquera',
             'VAINILLA, PAQUERA · ID #4250', 'Building Lot, 2 Acres', '8,444 m2 · Room for a home or retreat', 'US$89,000'))

ASK = ('<section class="ask" aria-labelledby="ask-h">\n  <h2 id="ask-h">TELL US WHAT YOU ARE LOOKING FOR</h2>\n'
       '  <p>Not every property is online. Tell us your budget and the area you like, and we will send you options that match.</p>\n'
       '  <div class="row">\n'
       '    <a class="wa" href="https://wa.me/50688225061?text=Hi%2C%20I%27m%20looking%20for%20a%20property%20in%20Costa%20Rica" target="_blank" rel="noopener">WHATSAPP US</a>\n'
       '    <a class="mail" href="' + S + 'contact.html">SEND US A MESSAGE</a>\n'
       '  </div>\n</section>\n\n')

n = 0
s, k = re.subn(r'</head>', lambda m: CSS, s, count=1); n += k
s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex,nofollow">', 1)
i = s.find('<section class="feat"')
s = s[:i] + BROWSE + s[i:]; n += 1
j = s.find('    </div>\n    <div class="feat-foot">')
assert j > 0, 'feat-foot'
s = s[:j] + MORE + s[j:]; n += 1
s = s.replace('<span class="det">8.9-acre mountain sanctuary', '<span class="det">8.9 acre mountain sanctuary', 1)
a = s.find('<div class="about-more" id="about-more">')
b = s.find('<div class="stats">', a)
c = s.rfind('</div>', a, b)
c = s.rfind('</div>', a, c)
s = s[:c] + '</div>\n        <button type="button" class="about-toggle" aria-expanded="false" aria-controls="about-more" hidden>Read more +</button>\n      ' + s[c + 6:]; n += 1
t = s.find('<section class="testi"')
t = s.rfind('<!--', 0, t)
s = s[:t] + ASK + s[t:]; n += 1
open(OUT, 'w', encoding='utf-8').write(s)
print('Vista previa creada (%d cambios): https://www.propertiesincostarica.com/index-preview.html' % n)

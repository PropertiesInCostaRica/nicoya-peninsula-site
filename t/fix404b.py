#!/usr/bin/env python3
# Search Console: fixes the remaining 298 "Not found (404)" pages with 301 redirects.
# Only redirects addresses that do NOT exist as files. Backs up .htaccess and undoes itself if the site stops answering.
import os, re, shutil, subprocess, time
W = '/var/www/propertiesincostarica.com/web/'
HT = W + '.htaccess'
B = '/root/respaldos/htaccess_fix404b_' + time.strftime('%Y%m%d%H%M')
os.makedirs('/root/respaldos', exist_ok=True)
shutil.copy2(HT, B)
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
def ex(p): return os.path.exists(W + p.lstrip('/'))
def pick(*c):
    for x in c:
        if ex(x if not x.endswith('/') else x + 'index.html') or x in ('/', '/blog/'): return x
    return '/listings.html' if ex('/listings.html') else '/'
AREA = [('tamarindo', ['/tamarindo-real-estate.html']), ('conchal', ['/conchal.html']), ('jaco', ['/jaco_real_estate.html']),
        ('pavones', ['/pavones_real_estate.htm', '/pavones-real-estate.html', '/southern_pacific.html']),
        ('atenas', ['/atenas_real_estate.html']), ('heredia', ['/heredia_real_estate.html', '/heredia.html']),
        ('roble', ['/heredia_real_estate.html']), ('escazu', ['/escazu_real_estate.html', '/escazu.html']),
        ('san-ramon', ['/san_ramon_real_estate.html', '/san-ramon-real-estate.html']), ('tambor', ['/tambor_real_estate.html', '/tambor-real-estate.html']),
        ('alajuela', ['/alajuela_real_estate.html', '/homes.html']), ('palmares', ['/palmares_real_estate.html', '/homes.html']),
        ('montana', ['/farms.html', '/homes.html']), ('lago', ['/lake_properties.html', '/homes.html']),
        ('for_rent', ['/rentals.html', '/rentals/index.html']), ('alquiler', ['/rentals.html']), ('residencial', ['/homes.html']),
        ('lot', ['/land.html', '/lots.html']), ('condo', ['/condos.html', '/homes.html']), ('contac', ['/contact.html']),
        ('ocean', ['/beach.html']), ('beach', ['/beach.html'])]
LEFT = '''/properties/v.html
/properties/puntarenas/for_sale/dreams-at-sea.ht
/ultimate-guide-to-buying-a-property-in-costa-rica
/pavones_real_estate.html
/contac.html
/contact0_esp.html
/properties/escazu/five_star_exclusive_properties.htm
/properties/escazu/jaco_real_estate.html
/click
/properties/colonial.html
/propiedades-exclusivas.html
/info.html
/pavones.html
/propiedades-de-lago.html
/properties/escazu/residential_lots.html
/properties/tamarindo/for_rent/luxury-tropical-heaven-for-rent.html
/properties/escazu/tamarindo-real-estate.html
/properties/tamarindo/for_rent/exotic-six-bedroom-beachfront-home.html
/alquileres.html
/properties/escazu/for_sale/prestigious-residence
/hi-res.htm
/properties/playa-conchal/for_sale/luxury-residence.html
/properties/tamarindo/for_rent/luxury-penthouse-for-rent.html
/properties/affordable-country-home.html
/properties/san-ramon/for-sale/chalet-style-home
/properties/breath_taking_oceanview_lot.html
/properties/skoolies.html
/contact.com
/montana.html
/demo_palmares-real-estate.html
/properties/special.html
/properties/heredia/belen/contact.html
/properties/BH2contemporarystylebrandnewloftsforsaleandrent.html
/properties/unique-property-great-for-investment.html
/atenas_real_estate.htm
/properties/tamarindo/for_sale/designer-home-in-the-coast.html
/residenciales.html
/properties/tambor/for_sale/ultimate-estate.html
/properties/luxurious_beachfront_tower_with_condo_units_in_jaco.html
/properties/tamarindo/for_sale/highend.html
/properties/breathtaking-ocean-views-house.html
/properties/guanacaste/conchal/for_sale/home.html
/properties/oceanview_penthouse_centrally_located.html
/properties/tamarindo/for_rent/modern-marvel-with-ocean-view.html
/properties/alajuela/for_sale/amazing-mountain-views-property.html
/cycle
/properties/exceptional-landscaping-condo-across-from-the-beach.html
/properties/maximize-ocean-views.html
/properties/roble_heredia.html
/properties/tamarindo/for_sale/path.html'''.split()
rules = []
done = set()
for u in LEFT:
    if ex(u) or u in done: continue
    done.add(u)
    if u == '/atenas_real_estate.htm': t = pick('/atenas_real_estate.html')
    elif u == '/ultimate-guide-to-buying-a-property-in-costa-rica': t = '/blog/'
    else:
        low = u.lower(); t = None
        for k, c in AREA:
            if k in low: t = pick(*c); break
        if not t: t = pick('/listings.html')
    if t.rstrip('/') == u.rstrip('/'): continue
    rules.append('RedirectMatch 301 ^%s$ https://www.propertiesincostarica.com%s' % (re.escape(u).replace('\\/', '/'), t))
# patterns (mod_alias works in /blog too)
rules += [
 'RedirectMatch 301 ^/blog/(.+/)?join_email_list\\.html$ https://www.propertiesincostarica.com/join_newsletter.html',
 'RedirectMatch 301 ^/blog/guide-to-investor-residency/?$ https://www.propertiesincostarica.com/blog/',
 'RedirectMatch 301 ^/properties/[^/]+/big/.*$ https://www.propertiesincostarica.com/listings.html',
 'RedirectMatch 301 ^/region_and_price/costa_rica/price_range/properties/.*$ https://www.propertiesincostarica.com/listings.html',
 'RedirectMatch 301 ^/costa-rica-real-estate/properties/.*$ https://www.propertiesincostarica.com/listings.html',
 'RedirectMatch 301 ^/properties/tamarindo/for_sale/beachfront-condos-in-the-healthiest-pla.*$ https://www.propertiesincostarica.com/tamarindo-real-estate.html',
 'RedirectMatch 301 ^/properties/fully_furnished_home_for_rent_in_ciudad_colon\\.html.+$ https://www.propertiesincostarica.com/properties/fully_furnished_home_for_rent_in_ciudad_colon.html',
]
# only-if-missing rules (file check) for whole old folders
rw = ['RewriteEngine On',
 'RewriteCond %{REQUEST_FILENAME} !-f', 'RewriteRule ^properties/forms/ https://www.propertiesincostarica.com/contact.html [R=301,L]',
 'RewriteCond %{REQUEST_FILENAME} !-f', 'RewriteRule ^properties/[^/]+/(for_sale/|for-sale/)?region_and_price/index\\.html$ https://www.propertiesincostarica.com/listings.html [R=301,L]',
 'RewriteCond %{REQUEST_FILENAME} !-f', 'RewriteRule ^properties/gallery/[^/]+/region_and_price/ https://www.propertiesincostarica.com/listings.html [R=301,L]',
 'RewriteCond %{REQUEST_FILENAME} !-f', 'RewriteCond %{REQUEST_FILENAME} !-d', 'RewriteRule ^espanol/ https://www.propertiesincostarica.com/ [R=301,L]']
s = open(HT, encoding='utf-8', errors='surrogateescape').read()
s = re.sub(r'\n# fix404b \(Claude\) start.*?# fix404b \(Claude\) end\n', '\n', s, flags=re.S)
block = '\n# fix404b (Claude) start\n' + '\n'.join(rules + rw) + '\n# fix404b (Claude) end\n'
open(HT, 'w', encoding='utf-8', errors='surrogateescape').write(s.rstrip('\n') + '\n' + block)
print('%d redirecciones nuevas' % (len(rules) + 4))
time.sleep(1)
def code(p): return sh("curl -s -o /dev/null -w '%%{http_code}' -H 'Host: www.propertiesincostarica.com' 'http://127.0.0.1%s'" % p)
home = code('/')
if home not in ('200', '301', '302'):
    shutil.copy2(B, HT); print('ERROR: la portada respondio %s, deshice el cambio' % home); raise SystemExit(1)
for p in ('/properties/forms/form_condo_in_upscale_escazu.html', '/blog/crocodile-bridge/join_email_list.html', '/espanol/condos.html', '/contac.html', '/beach.html', '/contact.html'):
    print('  %s -> %s' % (p, code(p)))
print('Respaldo: ' + B)
print('LISTO')

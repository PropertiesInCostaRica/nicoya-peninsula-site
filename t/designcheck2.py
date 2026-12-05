#!/usr/bin/env python3
# READ ONLY. For each page the homepage links to that still looks old, looks for a
# new-design version of it elsewhere (preview "-nuevo" file, other file name, redirect).
import os, re, glob, time
W = '/var/www/propertiesincostarica.com/web/'
MARK = ('sp-hero', 'featured_listing_of')
OLD = ['naranjo.html', 'ojochal_real_estate.html', 'manuel_antonio_real_estate.html', 'conchal.html',
       'catalinas_real_estate.html', 'samara_real_estate.html', 'nosara_real_estate.html',
       'naranjo_real_estate.html', 'homes/lake_homes.html', 'get-personalized-services.html',
       'our.html', 'testimonials.html', 'inforequest.html', 'costa_rica_map.html',
       'lake_properties_in_costa_rica.html']

def rd(p):
    try:
        return open(p, encoding='utf-8', errors='replace').read()
    except Exception:
        return ''

ht = rd(W + '.htaccess')
allhtml = [p for p in glob.glob(W + '**/*.htm*', recursive=True) if os.path.isfile(p) and '/blog/' not in p]
for page in OLD:
    f = W + page
    base = os.path.basename(page).split('.')[0]
    key = re.sub(r'_real_estate|-real-estate|_in_costa_rica', '', base).replace('_', '').replace('-', '')
    print('\n-- ' + page)
    if os.path.isfile(f):
        t = rd(f)
        print('   archivo: %d bytes, modificado %s, nuevo=%s' % (len(t), time.strftime('%Y-%m-%d', time.localtime(os.path.getmtime(f))), any(m in t for m in MARK)))
    for line in ht.split('\n'):
        if base in line and ('Redirect' in line or 'Rewrite' in line):
            print('   redireccion: ' + line.strip()[:150])
    hits = []
    for p in allhtml:
        n = os.path.basename(p).lower().replace('_', '').replace('-', '')
        if key and key in n and p != f:
            t = rd(p)
            hits.append('%s (nuevo=%s, %s)' % (p.replace(W, ''), any(m in t for m in MARK), time.strftime('%Y-%m-%d', time.localtime(os.path.getmtime(p)))))
    for h in hits[:6]:
        print('   otro archivo: ' + h)
print('\nLISTO (no cambie nada)')

#!/usr/bin/env python3
# READ ONLY. Lists every page linked from the homepage menu and footer and says
# whether it already has the new design (NUEVO) or still the old one (VIEJO).
import os, re
W = '/var/www/propertiesincostarica.com/web/'
MARK = ('sp-hero', 'featured_listing_of')

def rd(p):
    return open(p, encoding='utf-8', errors='replace').read()

home = rd(W + 'index.html')
links = re.findall(r'href=["\']([^"\'#?]+)', home)
pages = []
for l in links:
    l = re.sub(r'^https?://(www\.)?propertiesincostarica\.com', '', l)
    if l.startswith(('http', 'mailto', 'tel', 'javascript', '//')) or '/blog' in l:
        continue
    if not re.search(r'\.html?$|/$', l):
        continue
    p = l.lstrip('/')
    if p.endswith('/') or p == '':
        p += 'index.html'
    if p not in pages:
        pages.append(p)

new, old, missing = [], [], []
for p in pages:
    f = W + p
    if not os.path.isfile(f):
        missing.append(p); continue
    t = rd(f)
    (new if any(m in t for m in MARK) else old).append(p)

print('Pagina de inicio (index.html): ' + ('NUEVO' if any(m in home for m in MARK) else 'VIEJO'))
print('\n=== YA CON DISENO NUEVO (%d)' % len(new))
for p in new: print('   ' + p)
print('\n=== TODAVIA CON DISENO VIEJO (%d)' % len(old))
for p in old: print('   ' + p)
print('\n=== ENLACES QUE NO EXISTEN (%d)' % len(missing))
for p in missing: print('   ' + p)
print('\nLISTO (no cambie nada)')

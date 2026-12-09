#!/usr/bin/env python3
# Agrega The Zenith Rancho (#4175) como 4ta foto grande (FEATURED ESTATE) en la portada y corrige "14-acre" a "8.9-acre".
import shutil, time, re
P = '/var/www/propertiesincostarica.com/web/index.html'
t = open(P, encoding='utf-8', errors='surrogateescape').read(); o = t
if 'ID #4175</div>' in t and 'FEATURED ESTATE · ID #4175' in t:
    print('Ya estaba en las fotos grandes.')
else:
    SL = '''  <article class="hero-slide" aria-roledescription="slide" aria-label="4 of 4" aria-hidden="true">
    <img src="https://cdn.propertiesincostarica.com/properties/Images/mountain-sanctuary/opt/photo-79.jpg" width="1200" height="675" alt="The Zenith Rancho, valley views from the terrace in Berlin, San Ramon" loading="lazy" decoding="async">
    <div class="hero-shade"></div>
    <div class="hero-cap">
      <div class="hero-eyebrow">FEATURED ESTATE · ID #4175</div>
      <p class="hero-title">The Zenith Rancho</p>
      <div class="hero-place">Berlín, San Ramón · 8.9 acres · 3 bedrooms · Valley views</div>
      <div class="hero-price">US$729,000</div>
      <a class="hero-cta" href="https://www.propertiesincostarica.com/properties/san-ramon/for-sale/mountain-sanctuary.html" tabindex="-1">VIEW PROPERTY</a>
    </div>
  </article>
'''
    k = '\n  <button type="button" class="hero-arrow hero-arrow--prev"'
    if k not in t: raise SystemExit('No encontre el lugar de las fotos grandes. No cambie nada.')
    t = t.replace(k, '\n' + SL + k.lstrip('\n') if False else SL + k, 1)
    t = re.sub(r'aria-label="(\d) of 3"', r'aria-label="\1 of 4"', t)
    d = '    <button type="button" class="hero-dot" aria-label="Show slide 3" aria-current="false"><span></span></button>\n'
    t = t.replace(d, d + d.replace('slide 3', 'slide 4'), 1)
t = t.replace('14-acre mountain sanctuary', '8.9-acre mountain sanctuary')
if t != o:
    B = '/root/respaldos/index-' + time.strftime('%Y%m%d%H%M') + '.html'
    shutil.copy2(P, B); open(P, 'w', encoding='utf-8', errors='surrogateescape').write(t)
    print('Respaldo:', B); print('Listo: Zenith Rancho en las fotos grandes de la portada')
print('Fotos grandes ahora:', t.count('class="hero-slide'), '| puntos:', t.count('class="hero-dot"'))
print('LISTO')

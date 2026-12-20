#!/usr/bin/env python3
# #4194 The Ultimate Event Beachfront Estate (Palacio Musical): agrega el gimnasio (Gym) a la pagina. Respaldo primero.
import shutil, time, os
P = '/var/www/propertiesincostarica.com/web/properties/tambor/for_rent/ultimate-estate.html'
s = open(P, encoding='utf-8', errors='surrogateescape').read()
if 'Private Gym' in s or 'Private gym' in s: raise SystemExit('Ya dice Gym, no se cambio nada')
R = [
 ('<li><strong>Sleeps 18</strong></li>', '<li><strong>Sleeps 18</strong></li>\n                      <li><strong>Private Gym</strong></li>'),
 ('<li>Whale watching observatory and sunset bar</li>', '<li>Whale watching observatory and sunset bar</li>\n<li>Private gym</li>'),
 ('<li><strong>Nature</strong>:', '<li><strong>Wellness</strong>: Private gym to keep up your routine.</li>\n                  <li><strong>Nature</strong>:'),
]
n = 0
for a, b in R:
    if a in s: s = s.replace(a, b, 1); n += 1
    else: print('No encontre: ' + a[:50])
if not n: raise SystemExit('No se cambio nada')
os.makedirs('/root/respaldos', exist_ok=True)
shutil.copy2(P, '/root/respaldos/ultimate-estate.html-' + time.strftime('%Y%m%d%H%M%S'))
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(s)
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('Cambios: %d' % n)
print('LISTO: https://www.propertiesincostarica.com/properties/tambor/for_rent/ultimate-estate.html')

#!/usr/bin/env python3
# Corrige la direccion canonical (le faltaba .com) y un error de texto en el #3760.
import shutil, time
P = '/var/www/propertiesincostarica.com/web/properties/tambor/for_rent/lavish-vacation-rental.html'
t = open(P, encoding='utf-8', errors='surrogateescape').read(); o = t
t = t.replace('https://www.propertiesincostarica/properties/', 'https://www.propertiesincostarica.com/properties/')
t = t.replace('a short walk the beach', 'a short walk to the beach')
t = t.replace('December Rates are not published.', 'December rates on request.')
if t != o:
    shutil.copy2(P, '/root/respaldos/lavish-' + time.strftime('%Y%m%d%H%M') + '.html')
    open(P, 'w', encoding='utf-8', errors='surrogateescape').write(t); print('Corregido')
else: print('Nada que corregir')
print('LISTO')

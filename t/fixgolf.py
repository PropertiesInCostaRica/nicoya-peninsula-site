#!/usr/bin/env python3
# Corrige el texto de entrada de golf_residences.htm (sin rayas, sin errores).
import shutil, time
P = '/var/www/propertiesincostarica.com/web/golf_residences.htm'
t = open(P, encoding='utf-8', errors='surrogateescape').read(); o = t
OLD = "Life can't get any better than this - a beautiful luxury home in Costa Rica next to a world class golf course only 10 minutes from the city. There are also options with a marina on the Pacific coast deveopments of Los Sue&ntilde;os or in Guanacaste."
NEW = "Life can't get any better than this: a beautiful luxury home in Costa Rica next to a world class golf course, only 10 minutes from the city. There are also options with a marina in the Pacific coast developments of Los Sue&ntilde;os or in Guanacaste."
t = t.replace(OLD, NEW)
if t != o:
    shutil.copy2(P, '/root/respaldos/golf-' + time.strftime('%Y%m%d%H%M') + '.htm')
    open(P, 'w', encoding='utf-8', errors='surrogateescape').write(t); print('Texto corregido')
else: print('Nada que corregir')
print('LISTO')

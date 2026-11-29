#!/usr/bin/env python3
# #4194 Ultimate Event Beachfront Estate: rental price US$2,500 -> US$3,200 per night.
import os, sys, shutil, time
ROOT = '/var/www/propertiesincostarica.com/web'
F = ROOT + '/properties/tambor/for_rent/ultimate-estate.html'
OLD, NEW = 'US$2,500 per night', 'US$3,200 per night'
t = open(F, encoding='utf-8', errors='surrogateescape').read()
print('@@ Found', t.count(OLD), 'time(s):', OLD)
if '--aplicar' in sys.argv and OLD in t:
    bk = '/root/respaldos/price4194_' + time.strftime('%Y%m%d_%H%M%S') + '.html'
    os.makedirs('/root/respaldos', exist_ok=True); shutil.copy2(F, bk)
    open(F, 'w', encoding='utf-8', errors='surrogateescape').write(t.replace(OLD, NEW))
    print('@@ DONE. Now:', NEW, '| Backup:', bk)
else:
    print('@@ PREVIEW only. Run again with --aplicar')

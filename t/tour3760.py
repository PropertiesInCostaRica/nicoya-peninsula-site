#!/usr/bin/env python3
# #3760 Lavish Beach & Golf Estate: change the Matterport virtual tour link.
# Old: 7TdLxb4Nhte  ->  New: Qz5CAMExvDr
# Without --aplicar it only shows what it would change.
import os, sys, shutil, time
ROOT = '/var/www/propertiesincostarica.com/web'
F = ROOT + '/properties/tambor/for_rent/lavish-vacation-rental.html'
OLD, NEW = '7TdLxb4Nhte', 'Qz5CAMExvDr'
APPLY = '--aplicar' in sys.argv
t = open(F, encoding='utf-8', errors='surrogateescape').read()
n = t.count(OLD)
print('@@ File:', F.replace(ROOT, ''))
print('@@ Old tour link found', n, 'time(s)')
for i, l in enumerate(t.split('\n'), 1):
    if OLD in l:
        print('   line %d: %s' % (i, l.strip()[:160]))
if n == 0:
    print('!! Nothing to change'); sys.exit(0)
if APPLY:
    bk = '/root/respaldos/tour3760_' + time.strftime('%Y%m%d_%H%M%S') + '.html'
    os.makedirs('/root/respaldos', exist_ok=True)
    shutil.copy2(F, bk)
    open(F, 'w', encoding='utf-8', errors='surrogateescape').write(t.replace(OLD, NEW))
    print('@@ DONE. New link: https://my.matterport.com/show/?m=' + NEW)
    print('@@ Backup:', bk)
else:
    print('@@ PREVIEW only. Run again with --aplicar')

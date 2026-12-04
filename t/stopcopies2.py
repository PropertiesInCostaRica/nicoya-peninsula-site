#!/usr/bin/env python3
# Finishes stopcopies.py on the 2 old files it skipped: replaces only the outside address text (no added notes).
import os, re, shutil, subprocess, time
W = '/var/www/propertiesincostarica.com/web/properties/forms/cgi/'
B = '/root/respaldos/stopcopies2-' + time.strftime('%Y%m%d%H%M') + '/'
os.makedirs(B, exist_ok=True)
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
URL = re.compile(r"""https?://(?:www\.)?(?:propertiesincostarica\.us|[a-z0-9.-]*salesforce\.com)[^'"\s]*""", re.I)
for name in ('respaldo_p_recaptcha.php', 'sandspointcr.php'):
    f = W + name
    if not os.path.exists(f): continue
    before = sh('php -l %s' % f)
    t = open(f, encoding='utf-8', errors='surrogateescape').read()
    t2, n = URL.subn('http://127.0.0.1:9/', t)
    if not n: print('%s: nada que cambiar' % name); continue
    shutil.copy2(f, B + name)
    open(f, 'w', encoding='utf-8', errors='surrogateescape').write(t2)
    after = sh('php -l %s' % f)
    ok_before = 'No syntax errors' in before
    if ok_before and 'No syntax errors' not in after:
        shutil.copy2(B + name, f); print('%s: ERROR, lo deje como estaba' % name); continue
    print('%s: %d direccion(es) de afuera cambiadas%s' % (name, n, '' if ok_before else ' (este archivo ya estaba roto desde antes y no se usa)'))
import glob
pat = re.compile(r"""curl_init\(\s*['"]https?://(?:www\.)?(?:propertiesincostarica\.us|[a-z0-9.-]*salesforce\.com)""", re.I)
left = [os.path.basename(f) for f in glob.glob(W + '*.php') if any(pat.search(l) and not l.strip().startswith(('//', '#', '*')) for l in open(f, errors='ignore'))]
print('Copias activas que quedan: ' + (', '.join(left) if left else 'ninguna'))
print('LISTO')

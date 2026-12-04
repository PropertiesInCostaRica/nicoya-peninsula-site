#!/usr/bin/env python3
# Stops the lead copies to propertiesincostarica.us (DigitalOcean) and Salesforce in the form programs.
# The email to admin@ and the save in the site database are not touched.
# How: the outside address is replaced by a closed local port, so curl fails instantly and no data leaves the server
# (no PHP warnings, the rest of each form program keeps working). Backs up each file and checks PHP syntax; undoes a file if the check fails.
import os, re, glob, shutil, subprocess, time
W = '/var/www/propertiesincostarica.com/web/'
B = '/root/respaldos/stopcopies-' + time.strftime('%Y%m%d%H%M') + '/'
os.makedirs(B, exist_ok=True)
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
OUT = re.compile(r"""curl_init\(\s*(['"])((?:https?://)(?:www\.)?(?:propertiesincostarica\.us|[a-z0-9.-]*salesforce\.com)[^'"]*)\1\s*\)""", re.I)
files = sorted(set(glob.glob(W + 'properties/forms/cgi/*.php') + glob.glob(W + '*.php') + glob.glob(W + 'forms/*.php')))
changed = 0
for f in files:
    t = open(f, encoding='utf-8', errors='surrogateescape').read()
    lines = t.split('\n'); n = 0
    for i, ln in enumerate(lines):
        if ln.strip().startswith(('//', '#', '*')): continue
        new, k = OUT.subn(lambda m: "curl_init('http://127.0.0.1:9/') /* copia desactivada (Claude): %s */" % m.group(2).split('?')[0], ln)
        if k: lines[i] = new; n += k
    if not n: continue
    shutil.copy2(f, B + f[len(W):].replace('/', '_'))
    open(f, 'w', encoding='utf-8', errors='surrogateescape').write('\n'.join(lines))
    chk = sh('php -l %s' % f)
    if 'No syntax errors' not in chk:
        shutil.copy2(B + f[len(W):].replace('/', '_'), f)
        print('ERROR en %s, lo deje como estaba: %s' % (f[len(W):], chk[:200])); continue
    changed += 1
    print('%s: %d copia(s) desactivada(s)' % (f[len(W):], n))
print('--- Revision: copias activas que quedan')
left = 0
for f in files:
    for ln in open(f, errors='ignore'):
        if not ln.strip().startswith(('//', '#', '*')) and OUT.search(ln): left += 1; print('  QUEDA en ' + f[len(W):])
print('  ninguna' if not left else '')
print('%d archivos cambiados. Respaldo: %s' % (changed, B))
print('LISTO')

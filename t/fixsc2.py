#!/usr/bin/env python3
# Corrects 4 folder redirects from fixsc.py and adds 3 folders that only had an empty index page.
import re, shutil, subprocess, time
W = '/var/www/propertiesincostarica.com/web/'
HT = W + '.htaccess'
SITE = 'https://www.propertiesincostarica.com'
B = '/root/respaldos/htaccess_fixsc2_' + time.strftime('%Y%m%d%H%M')
shutil.copy2(HT, B)
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
FIX = {'properties/sierpe': '/osa-peninsula.html', 'espanol/propiedades/osa': '/osa-peninsula.html',
       'properties/puntarenas/caldera': '/jaco_real_estate.html', 'espanol/propiedades/san-jose': '/escazu.htm'}
NEW = {'properties/herradura': '/jaco_real_estate.html', 'manuel_antonio': '/manuel_antonio_real_estate.html',
       'properties/san_jose': '/escazu.htm'}
s = open(HT, encoding='utf-8', errors='surrogateescape').read()
a = s.find('# fixsc (Claude) start'); e = s.find('# fixsc (Claude) end')
if a < 0 or e < 0: raise SystemExit('No encontre el bloque de fixsc')
blk = s[a:e]
lines = blk.split('\n')
for i, ln in enumerate(lines):
    for rel, t in FIX.items():
        if ln.startswith('RedirectMatch 301 ^/%s/?$ ' % re.escape(rel).replace('\\/', '/')):
            lines[i] = 'RedirectMatch 301 ^/%s/?$ %s%s' % (re.escape(rel).replace('\\/', '/'), SITE, t)
            print('  corregido /%s/ -> %s' % (rel, t))
for rel, t in NEW.items():
    lines.insert(1, 'RedirectMatch 301 ^/%s/(index\\.html?)?$ %s%s' % (re.escape(rel).replace('\\/', '/'), SITE, t))
    print('  nuevo /%s/ -> %s' % (rel, t))
s = s[:a] + '\n'.join(lines) + s[e:]
open(HT, 'w', encoding='utf-8', errors='surrogateescape').write(s)
time.sleep(1)
def code(u): return sh("curl -s -o /dev/null -w '%%{http_code}' '%s%s'" % (SITE, u))
if code('/') != '200':
    shutil.copy2(B, HT); print('ERROR: la portada no responde, deshice el cambio'); raise SystemExit(1)
for u in ('/', '/properties/sierpe/', '/manuel_antonio/', '/properties/herradura/'):
    print('  %s -> %s' % (u, code(u)))
print('LISTO')

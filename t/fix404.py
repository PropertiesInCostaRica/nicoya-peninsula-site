#!/usr/bin/env python3
# Adds 301 redirects for the last 404 pages Google still reports. Backs up .htaccess first.
import os, shutil, subprocess, time
W='/var/www/propertiesincostarica.com/web/'
H=W+'.htaccess'
RULES='''
# fix404 (Claude) start
RedirectMatch 301 ^/properties/escazu/contact\\.html$ https://www.propertiesincostarica.com/contact.html
RedirectMatch 301 ^/properties/[^/]+/contact\\.html$ https://www.propertiesincostarica.com/contact.html
RedirectMatch 301 ^/properties/arboles/big/.*$ https://www.propertiesincostarica.com/listings.html
# fix404 (Claude) end
'''
txt=open(H).read() if os.path.exists(H) else ''
if 'fix404 (Claude) start' in txt:
    print('Ya estaba aplicado.')
else:
    os.makedirs('/root/respaldos',exist_ok=True)
    if txt: shutil.copy(H,'/root/respaldos/htaccess_fix404_%d'%int(time.time()))
    open(H,'a').write(RULES)
    print('Reglas agregadas.')
for u in ['/properties/escazu/contact.html','/properties/arboles/big/061.jpg','/contact.html','/']:
    out=subprocess.run(['curl','-s','-o','/dev/null','-L','-w','%{http_code} %{url_effective}','https://www.propertiesincostarica.com'+u],capture_output=True,text=True).stdout
    print(u,'->',out)
print('LISTO')

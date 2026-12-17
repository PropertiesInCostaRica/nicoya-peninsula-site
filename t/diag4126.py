# Diagnostico #4126 Casa Blanca Las Catalinas (alquiler): donde esta y donde falta. No cambia nada.
import subprocess, glob, re, http.client, ssl, urllib.parse
W = '/var/www/propertiesincostarica.com/web/'
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
print('== paginas de secciones que ya tienen catalinasvilla ==')
print(sh("grep -l 'catalinasvilla' %s*.htm* %s*/*.htm* 2>/dev/null | grep -v respaldo | head -30" % (W, W)) or 'ninguna')
print('== paginas de alquiler (rent/rental) y cuantas tarjetas tienen ==')
for f in sorted(glob.glob(W + '*rent*.htm*') + glob.glob(W + '*/*rent*.htm*') + glob.glob(W + '*guanacaste*.htm*') + glob.glob(W + '*/*guanacaste*.htm*')):
    if 'nuevo' in f: continue
    t = open(f, encoding='utf-8', errors='surrogateescape').read()
    print(f.replace(W, ''), t.count('<article class="listing"'))
ctx = ssl._create_unverified_context()
c = http.client.HTTPSConnection('www.propertiesincostarica.com', 443, context=ctx, timeout=20)
c.request('POST', '/a/search_by_id/', urllib.parse.urlencode({'id_listing': '4126'}), {'Content-Type': 'application/x-www-form-urlencoded', 'Referer': 'https://www.propertiesincostarica.com/'})
r = c.getresponse(); r.read(); print('== ID search 4126 ->', r.status, r.getheader('Location'))
code = r'''from django.db import connection
c = connection.cursor()
def q(s, a=None):
    c.execute(s, a or []); return c.fetchall()
print("@@DB 4126:", q("SELECT id, title, status_id, sales_price, rental_price, url FROM listing_listing WHERE id_code=4126"))
tabs = [r[0] for r in q("SHOW TABLES")]
st = [t for t in tabs if t.startswith("listing_section") and t not in ("listing_section_listing", "listing_section_type")][0]
print("@@SECCIONES:", q("SELECT id, name FROM " + st))
for r in q("SELECT id FROM listing_listing WHERE id_code=4126"):
    print("@@  en secciones:", q("SELECT section_id FROM listing_section_listing WHERE listing_id=%s", [r[0]]))
    print("@@  condicion:", q("SELECT property_condition_id FROM listing_listing_property_status WHERE listing_id=%s", [r[0]]))
print("@@CONDICIONES:", q("SELECT * FROM listing_propertycondition") if "listing_propertycondition" in tabs else [t for t in tabs if "condition" in t])
print("@@STATUS:", [t for t in tabs if "status" in t])
'''
open('/tmp/diag4126.py', 'w').write(code)
print(sh('cd /home/dapps/pcrappsearch && python2 manage.py shell < /tmp/diag4126.py 2>&1 | grep -o -E "@@.*|Error.*" | sed "s/^@@//" | cut -c1-3000'))
print('== cuando se quito (historial de cambios) ==')
print(sh("cat /root/pcr-git-respaldo.sh 2>/dev/null | head -5"))
for d in (W, '/root/pcr-git', '/root/web-git'):
    out = sh("cd %s 2>/dev/null && git log -S catalinasvilla --format='%%ad %%h %%s' --date=iso -- . 2>/dev/null | head -10" % d)
    if out: print(d + ':\n' + out)
print(sh("grep -l catalinasvilla /root/respaldos/* 2>/dev/null | head -10"))
print(sh("ls -la --time-style=long-iso " + W + "properties/catalinas/for_rent/catalinasvilla.html"))
print('LISTO')

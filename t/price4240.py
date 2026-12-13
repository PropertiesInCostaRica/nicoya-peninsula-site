#!/usr/bin/env python3
# #4240 Furnished 3 Bedroom House with Pool in Punta Riel, Puerto Viejo (Leo, listing system 564)
# Price change US$230,000 -> US$190,000 on the property page, on every listing card and in the search database.
#
#   python3 price4240.py            -> preview only, changes nothing
#   python3 price4240.py --aplicar  -> applies (backups in /root/respaldos)
#
# Python 3.5 compatible.
import os, re, sys, glob, shutil, subprocess, time
W = '/var/www/propertiesincostarica.com/web/'
REL = 'properties/caribe/for-sale/furnished-pool-house.html'
PAGE = W + REL
CODE = 4240
OLD, NEW, NUM = 'US$230,000', 'US$190,000', 190000
SHOW = '<s>' + OLD + '</s> Reduced to ' + NEW
AP = '--aplicar' in sys.argv
B = '/root/respaldos/price4240-' + time.strftime('%Y%m%d%H%M') + '/'
def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
def wr(p, s): open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s)
def save(p, s):
    if not AP: return
    d = B + p[len(W):].replace('/', '_')
    os.makedirs(B, exist_ok=True); shutil.copy2(p, d); wr(p, s)
if not os.path.exists(PAGE):
    raise SystemExit('No encuentro la pagina ' + REL + '. No cambie nada.')

# 1. Property page
s = rd(PAGE); t = s
if '#4240' not in s and '4240' not in s:
    raise SystemExit('OJO: la pagina no dice 4240. No cambie nada.')
t = re.sub(r'(<!-- InstanceBeginEditable name="price" -->).*?(<!-- InstanceEndEditable -->)',
           lambda m: m.group(1) + 'Sales Price: ' + SHOW + m.group(2), t, count=1, flags=re.S)
def body(m):
    x = m.group(2)
    for a, b in (('US$230,000', NEW), ('USD 230,000', 'USD 190,000'), ('$230,000', '$190,000'), ('US$ 230,000', NEW)):
        x = x.replace(a, b)
    return m.group(1) + x + m.group(3)
t = re.sub(r'(<!-- InstanceBeginEditable name="(?:content|features|title)" -->)(.*?)(<!-- InstanceEndEditable -->)', body, t, flags=re.S)
t = re.sub(r'(<meta[^>]+(?:description|og:description)[^>]*)\$230,000', r'\g<1>$190,000', t)
print('Pagina: https://www.propertiesincostarica.com/' + REL)
print('  precios que quedan en la pagina: ' + ', '.join(sorted(set(re.findall(r'(?:US\$|USD ?|\$)\s?[\d,]{5,}', re.sub(r'<s>.*?</s>', '', t))))))
if t != s:
    save(PAGE, t); print('  pagina ' + ('ACTUALIZADA' if AP else 'se actualizaria'))
else:
    print('  la pagina ya estaba asi, sin cambios')

# 2. Listing cards in every section page (not inside properties/)
def fixcard(m):
    c = m.group(0)
    if REL not in c: return c
    return re.sub(r'<li>(\s*<strong>)?\s*Sales Price:.*?</li>',
                  lambda k: '<li>' + ('<strong>' if k.group(1) else '') + 'Sales Price: ' + SHOW + ('</strong>' if k.group(1) else '') + '</li>',
                  c, count=1, flags=re.S)
n = 0
for f in sorted(glob.glob(W + '**/*.htm*', recursive=True)):
    r = f[len(W):]
    if r.startswith('properties/') or 'respaldo' in r or 'OLD' in r: continue
    try: s = rd(f)
    except Exception: continue
    if REL not in s or '<article' not in s: continue
    t = re.sub(r'<article class="listing".*?</article>', fixcard, s, flags=re.S)
    if t != s:
        save(f, t); n += 1
        print('Tarjeta ' + ('actualizada' if AP else 'se actualizaria') + ': https://www.propertiesincostarica.com/' + r)
print('%d paginas con tarjeta' % n)

# 3. Search database
code = r'''from django.db import connection
c = connection.cursor()
c.execute("SELECT id, sales_price FROM listing_listing WHERE id_code=%%s", [%d])
r = c.fetchall()
if not r: print("@@Buscador: #%d no esta en la base")
for i, p in r:
    print("@@Buscador: registro %%s precio actual %%s -> %d" %% (i, p))
    if %s:
        c.execute("UPDATE listing_listing SET sales_price=%%s WHERE id=%%s", [%d, i])
        try: connection.commit()
        except Exception: pass
        print("@@Buscador: ACTUALIZADO")
''' % (CODE, CODE, NUM, AP, NUM)
open('/tmp/price4240_code.py', 'w').write(code)
out = subprocess.run('cd /home/dapps/pcrappsearch && python2 manage.py shell < /tmp/price4240_code.py 2>&1 | grep -o -E "@@.*|Error.*|rror:.*" | sed "s/^@@//"',
                     shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
print(out)
if AP:
    os.makedirs(B, exist_ok=True)
    open(B + 'buscador.txt', 'w').write(out + '\n')
    os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
    print('LISTO. Respaldos en ' + B)
else:
    print('Vista previa, no se cambio nada. Para aplicar agregue --aplicar')

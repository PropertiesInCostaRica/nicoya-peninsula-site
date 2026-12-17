#!/usr/bin/env python3
# #4200 Villa Oasis del Golf (Los Delfines, Tambor): el precio al final del texto dice $799,000,
# el correcto es US$720,000 (pedido de Jacqui 16 dic 2026, "ID 4200-corregir precio").
#   python3 fix4200.py            -> solo muestra lo que haria
#   python3 fix4200.py --aplicar  -> corrige (respaldo en /root/respaldos)
# Tambien revisa el precio de #4200 en la base del buscador y lo pone en 720000 si es distinto.
# Python 3.5 compatible.
import sys, os, re, json, shutil, subprocess, time
W = '/var/www/propertiesincostarica.com/web/'
REL = 'properties/tambor/for_sale/golf-living.html'
CODE = 4200
OLD = r'\$\s*799,000'
NEW = '$720,000'
PRICE = 720000
AP = '--aplicar' in sys.argv
B = '/root/respaldos/fix4200-' + time.strftime('%Y%m%d%H%M') + '/'

def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
def wr(p, t): open(p, 'w', encoding='utf-8', errors='surrogateescape').write(t)

p = W + REL
if not os.path.exists(p):
    print('No existe ' + p); sys.exit(1)
t = rd(p)
if '4200' not in t:
    print('OJO: la pagina no dice 4200, no toco nada'); sys.exit(1)
hits = [m for m in re.finditer(OLD, t)]
if not hits:
    print('La pagina ya no tiene $799,000 (nada que corregir en la pagina)')
for m in hits:
    a = max(0, m.start() - 60); z = min(len(t), m.end() + 30)
    print('Encontrado: ...' + re.sub(r'\s+', ' ', t[a:z]) + '...')
nt = re.sub(OLD, NEW, t)
if nt != t:
    if AP:
        os.makedirs(B, exist_ok=True); shutil.copy2(p, B + 'golf-living.html')
        wr(p, nt); print('CORREGIDO: https://www.propertiesincostarica.com/' + REL)
    else:
        print('Cambiaria %d vez/veces $799,000 por %s en https://www.propertiesincostarica.com/%s' % (len(hits), NEW, REL))

# otras paginas del sitio que todavia digan 799,000 junto al enlace de esta propiedad (solo aviso)
for root, dirs, files in os.walk(W):
    if '/.git' in root or root.startswith(W + 'properties/Images'): continue
    for fn in files:
        if not re.search(r'\.(html?|php)$', fn): continue
        f = os.path.join(root, fn)
        if f == p: continue
        try: x = rd(f)
        except Exception: continue
        if 'golf-living.html' in x and re.search(OLD, x):
            print('AVISO: tambien dice 799,000 en https://www.propertiesincostarica.com/' + f[len(W):] + ' (no la toco)')

# buscador
code = r'''from django.db import connection
c = connection.cursor()
c.execute("SELECT id, sales_price FROM listing_listing WHERE id_code=%%s", [%d])
r = c.fetchall()
if not r: print("@@Buscador: #%d no esta en la base")
for i, pr in r:
    print("@@Buscador: registro %%s precio actual %%s" %% (i, pr))
    if pr is None or int(pr) != %d:
        if %s:
            c.execute("UPDATE listing_listing SET sales_price=%%s WHERE id=%%s", [%d, i])
            try: connection.commit()
            except Exception: pass
            print("@@Buscador: precio cambiado a %d")
        else: print("@@Buscador: lo cambiaria a %d")
    else: print("@@Buscador: ya esta bien")
''' % (CODE, CODE, PRICE, AP, PRICE, PRICE, PRICE)
open('/tmp/fix4200_db.py', 'w').write(code)
if AP:
    os.makedirs(B, exist_ok=True)
    sh('cd /home/dapps/pcrappsearch && echo "from django.db import connection; c=connection.cursor(); c.execute(\'SELECT id,id_code,sales_price FROM listing_listing WHERE id_code=%d\'); print(\'@@\'+repr(c.fetchall()))" | python2 manage.py shell 2>&1 | grep @@ > %sdb-antes.txt' % (CODE, B))
print(sh('cd /home/dapps/pcrappsearch && python2 manage.py shell < /tmp/fix4200_db.py 2>&1 | grep -o -E "@@.*|Error.*|rror:.*" | sed "s/^@@//" | cut -c1-300'))
if AP:
    os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('LISTO' + ('' if AP else ' (solo vista previa, no se cambio nada)'))

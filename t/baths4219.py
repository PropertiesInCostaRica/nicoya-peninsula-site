#!/usr/bin/env python3
# #4219 Casa Coral (Tango Mar / Cocolito): tiene 2 banos, no 3.5 (pedido de Jacqui 16 dic 2026, "ID 4219 corregir").
# La pagina de la propiedad ya dice "Bathrooms: 2"; las tarjetas en las paginas de categoria decian "3.5 Baths".
#   python3 baths4219.py            -> solo muestra lo que haria
#   python3 baths4219.py --aplicar  -> corrige (respaldo en /root/respaldos)
# Tambien revisa banos de #4219 en la base del buscador y los pone en 2.
# Python 3.5 compatible.
import sys, os, re, shutil, subprocess, time
W = '/var/www/propertiesincostarica.com/web/'
REL = 'properties/tambor/for_sale/coral.html'
CODE = 4219
BATHS = 2
AP = '--aplicar' in sys.argv
B = '/root/respaldos/baths4219-' + time.strftime('%Y%m%d%H%M') + '/'
PAT = re.compile(r'3\.5(\s*(?:&nbsp;)?\s*Bath)', re.I)        # "3.5 Baths" -> "2 Baths"
PAT2 = re.compile(r'(Bathrooms?\s*:?\s*(?:</[^>]+>)?\s*)3\.5', re.I)  # "Bathrooms: 3.5" -> "Bathrooms: 2"

def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
def fixblock(a):
    a = PAT.sub(str(BATHS) + r'\1', a)
    return PAT2.sub(r'\g<1>' + str(BATHS), a)

n = 0
for root, dirs, files in os.walk(W):
    if '/.git' in root or root.startswith(W + 'properties/Images'): continue
    for fn in files:
        if not re.search(r'\.(html?|php)$', fn): continue
        f = os.path.join(root, fn); rel = f[len(W):]
        try: t = rd(f)
        except Exception: continue
        if 'coral.html' not in t and rel != REL: continue
        if rel == REL:
            if '4219' not in t: print('OJO: ' + REL + ' no dice 4219, no la toco'); continue
            nt = fixblock(t)
        else:
            # solo dentro de la tarjeta que enlaza a coral.html
            nt = re.sub(r'<article class="listing"(?:(?!</article>).)*?for_sale/coral\.html.*?</article>', lambda m: fixblock(m.group(0)), t, flags=re.S)
            if nt == t and not re.search(r'<article class="listing"(?:(?!</article>).)*?for_sale/coral\.html', t, re.S):
                i = t.find('for_sale/coral.html')
                if PAT.search(t[max(0, i - 1500):i + 1500]):
                    print('AVISO: cerca del enlace a coral.html hay "3.5 Bath" pero no es tarjeta normal, revisar a ojo: https://www.propertiesincostarica.com/' + rel)
        if nt != t:
            n += 1
            if AP:
                os.makedirs(B, exist_ok=True); shutil.copy2(f, B + rel.replace('/', '_'))
                open(f, 'w', encoding='utf-8', errors='surrogateescape').write(nt)
                print('Corregida: https://www.propertiesincostarica.com/' + rel)
            else:
                print('Corregiria: https://www.propertiesincostarica.com/' + rel)
print('Paginas con 3.5 banos para #4219:', n)

code = r'''from django.db import connection
c = connection.cursor()
c.execute("SELECT id, bathrooms FROM listing_listing WHERE id_code=%%s", [%d])
r = c.fetchall()
if not r: print("@@Buscador: #%d no esta en la base")
for i, ba in r:
    print("@@Buscador: registro %%s banos actuales %%s" %% (i, ba))
    if ba is None or float(ba) != %d:
        if %s:
            c.execute("UPDATE listing_listing SET bathrooms=%%s WHERE id=%%s", [%d, i])
            try: connection.commit()
            except Exception: pass
            print("@@Buscador: banos cambiados a %d")
        else: print("@@Buscador: los cambiaria a %d")
    else: print("@@Buscador: ya esta bien")
''' % (CODE, CODE, BATHS, AP, BATHS, BATHS, BATHS)
open('/tmp/baths4219_db.py', 'w').write(code)
if AP:
    os.makedirs(B, exist_ok=True)
    sh('cd /home/dapps/pcrappsearch && echo "from django.db import connection; c=connection.cursor(); c.execute(\'SELECT id,id_code,bathrooms FROM listing_listing WHERE id_code=%d\'); print(\'@@\'+repr(c.fetchall()))" | python2 manage.py shell 2>&1 | grep @@ > %sdb-antes.txt' % (CODE, B))
print(sh('cd /home/dapps/pcrappsearch && python2 manage.py shell < /tmp/baths4219_db.py 2>&1 | grep -o -E "@@.*|Error.*|rror:.*" | sed "s/^@@//" | cut -c1-300'))
if AP and n:
    os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('LISTO' + ('' if AP else ' (solo vista previa, no se cambio nada)'))

#!/usr/bin/env python3
# #4159 Work From Home rental, Alajuela: the owners did not renew the contract (Jacqui, 17 dic 2026, "ID 4159 quitamos el anuncio?").
# Takes the ad down without deleting anything: marks it OFF THE MARKET on its page and on every listing card
# (the card moves down to the sold/off market group).
# Nothing is deleted. The page stays (no broken links) but shows Off the Market.
# In the search database it shows the status table and, with --aplicar, sets an inactive/off market status if one exists.
#
#   python3 off4159.py            -> preview only, changes nothing
#   python3 off4159.py --aplicar  -> applies (backups in /root/respaldos)
#
# Python 3.5 compatible.
import os, re, sys, glob, shutil, subprocess, time
W = '/var/www/propertiesincostarica.com/web/'
REL = 'properties/alajuela/for_rent/work-from-home.html'
PAGE = W + REL
CODE = 4159
AP = '--aplicar' in sys.argv
B = '/root/respaldos/off4159-' + time.strftime('%Y%m%d%H%M') + '/'
OFFLI = '<li><div class="sold">Off the Market! Looking for similar properties? <a href="/contact.html">Contact Us</a></div></li>'
def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
def wr(p, s): open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s)
def save(p, s):
    if not AP: return
    os.makedirs(B, exist_ok=True); shutil.copy2(p, B + p[len(W):].replace('/', '_')); wr(p, s)
if not os.path.exists(PAGE):
    raise SystemExit('No encuentro la pagina ' + REL + '. No cambie nada.')

# 1. Property page
s = rd(PAGE)
if '4159' not in s:
    raise SystemExit('OJO: la pagina no dice 4159. No cambie nada.')
t = re.sub(r'(<!-- InstanceBeginEditable name="price" -->).*?(<!-- InstanceEndEditable -->)',
           lambda m: m.group(1) + '<span class="sold">OFF THE MARKET</span> Looking for similar properties? <a href="/contact.html">Contact Us</a>' + m.group(2),
           s, count=1, flags=re.S)
t = t.replace('<script src="/pcr-showing.js" defer></script>\n', '').replace('<script src="/pcr-showing.js" defer></script>', '')
print('Pagina: https://www.propertiesincostarica.com/' + REL)
if t != s:
    save(PAGE, t); print('  pagina ' + ('marcada OFF THE MARKET' if AP else 'se marcaria OFF THE MARKET'))
else:
    print('  la pagina ya estaba asi')

# 2. Cards in section pages: price line becomes Off the Market, card moves to the start of the sold/off market group
href = REL
n = 0
for f in sorted(glob.glob(W + '**/*.htm*', recursive=True)):
    r = f[len(W):]
    if r.startswith('properties/') or 'respaldo' in r or 'OLD' in r: continue
    try: s = rd(f)
    except Exception: continue
    if href not in s or 'class="listing"' not in s: continue
    arts = list(re.finditer(r'<article class="listing">.*?</article>', s, re.S))
    mine = [m for m in arts if href in m.group(0)]
    if not mine: continue
    t = s
    for m in reversed(mine):
        card = m.group(0)
        if re.search(r'Off the Market|class="sold"', card, re.I): continue
        new = re.sub(r'<li>(?:(?!</li>).)*?(?:Price|Precio)(?:(?!</li>).)*?</li>', OFFLI, card, count=1, flags=re.S | re.I)
        if new == card: new = card.replace('</ul>', '  ' + OFFLI + '\n    </ul>', 1)
        rest = t[:m.start()] + t[m.end():]
        gone = [x for x in re.finditer(r'<article class="listing">.*?</article>', rest, re.S)
                if re.search(r'class="sold"|Off the Market|Under Contract', x.group(0), re.I) and x.start() >= m.start()]
        if gone:
            i = gone[0].start(); t = rest[:i] + new + '\n' + rest[i:]
        else:
            t = t[:m.start()] + new + t[m.end():]
    if t != s:
        save(f, t); n += 1
        print('Tarjeta ' + ('actualizada' if AP else 'se actualizaria') + ': https://www.propertiesincostarica.com/' + r)
print('%d paginas con tarjeta' % n)

# 3. Search database
code = r'''from django.db import connection
c = connection.cursor()
c.execute("SHOW TABLES LIKE 'listing_status'")
st = []
if c.fetchall():
    c.execute("SELECT * FROM listing_status")
    st = c.fetchall()
    print("@@Estados en la base: " + "; ".join(str(x) for x in st))
off = [x[0] for x in st if any(w in " ".join(str(y) for y in x[1:]).lower() for w in ("off", "inactiv", "withdraw", "retir", "cancel"))]
c.execute("SELECT id, status_id, title FROM listing_listing WHERE id_code=%%s", [%d])
r = c.fetchall()
if not r: print("@@Buscador: #%d no esta en la base")
for i, s, ti in r:
    print("@@Buscador: registro %%s estado actual %%s (%%s)" %% (i, s, (ti or "")[:50]))
    if not off:
        print("@@Buscador: no encontre un estado inactivo/off market, NO lo cambie")
    elif %s:
        print("@@Buscador: respaldo: UPDATE listing_listing SET status_id=%%s WHERE id=%%s" %% (s, i))
        c.execute("UPDATE listing_listing SET status_id=%%s WHERE id=%%s", [off[0], i])
        try: connection.commit()
        except Exception: pass
        print("@@Buscador: estado cambiado a %%s" %% off[0])
    else:
        print("@@Buscador: se cambiaria a estado %%s" %% off[0])
''' % (CODE, CODE, AP)
open('/tmp/off4159_code.py', 'w').write(code)
out = subprocess.run('cd /home/dapps/pcrappsearch && python2 manage.py shell < /tmp/off4159_code.py 2>&1 | grep -o -E "@@.*|Error.*|rror:.*" | sed "s/^@@//"',
                     shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
print(out)
if AP:
    os.makedirs(B, exist_ok=True)
    open(B + 'buscador.txt', 'w').write(out + '\n')
    os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
    print('LISTO. Respaldos en ' + B)
else:
    print('Vista previa, no se cambio nada. Para aplicar agregue --aplicar')

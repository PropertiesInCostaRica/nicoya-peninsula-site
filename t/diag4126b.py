# Diagnostico #4126 (version corta). No cambia nada.
import subprocess
W = '/var/www/propertiesincostarica.com/web/'
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
print('1) Secciones con la tarjeta de 4126:')
print(sh("grep -l 'catalinasvilla' %s*.htm* %s*/*.htm* 2>/dev/null | grep -v -i -E 'nuevo|old|bak' | sed 's#%s##'" % (W, W, W)) or '   NINGUNA')
code = '''from django.db import connection
c = connection.cursor()
q = lambda s, a=None: (c.execute(s, a or []), c.fetchall())[1]
tabs = [r[0] for r in q("SHOW TABLES")]
st = [t for t in tabs if t.startswith("listing_section") and t not in ("listing_section_listing", "listing_section_type")][0]
rows = q("SELECT id, title, status_id, sales_price, rental_price FROM listing_listing WHERE id_code=4126")
print("@@2) Buscador (Customize), registro: " + repr(rows))
secs = dict(q("SELECT id, name FROM " + st))
for r in rows: print("@@   secciones del buscador: " + repr([secs.get(x[0]) for x in q("SELECT section_id FROM listing_section_listing WHERE listing_id=%s", [r[0]])]))
for r in rows: print("@@   condicion: " + repr(q("SELECT property_condition_id FROM listing_listing_property_status WHERE listing_id=%s", [r[0]])))
print("@@   status posibles: " + repr([t for t in tabs if "status" in t or "condition" in t]))
'''
open('/tmp/diag4126b.py', 'w').write(code)
print(sh('cd /home/dapps/pcrappsearch && python2 manage.py shell < /tmp/diag4126b.py 2>&1 | grep -o -E "@@.*|Error.*" | sed "s/^@@//" | cut -c1-1500'))
print('3) Historial:')
print(sh("cd " + W + " && git log -S catalinasvilla --format='   %ad %s' --date=short -- '*.html' 2>&1 | head -8") or '   sin historial')
print(sh("ls -l --time-style=+%Y-%m-%d " + W + "vacation_rentals.html " + W + "rentals_2.html | awk '{print \"   \"$6, $7}'"))
print('LISTO')

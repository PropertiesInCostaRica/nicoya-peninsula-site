#!/usr/bin/env python3
# READ ONLY. Why does the ID search not find 4227? Shows the search code and what the
# database has for 4227, 4190 and two IDs that work. Emails the report to admin@.
import subprocess, os, re

def run(args, t=120):
    try:
        return subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=t).stdout.decode('utf-8', 'replace')
    except subprocess.TimeoutExpired:
        return '(tardo demasiado)'
def sql(q, db=''):
    return run(['mysql', '-e', q] + ([db] if db else []))

if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i).'); raise SystemExit
rep = []
dirs = [d for d in ('/var/www', '/home', '/root', '/opt', '/srv') if os.path.isdir(d)]
files = run(['grep', '-rIl', '--include=*.py', '--exclude-dir=respaldos', '--exclude-dir=node_modules', '--exclude-dir=site-packages',
             '--exclude-dir=Images', 'search_by_id'] + dirs, 170)
fl = [f for f in files.split('\n') if f.startswith('/') and '/t/' not in f and not f.endswith(('findid.py',))][:8]
rep.append('ARCHIVOS: ' + ', '.join(fl))
for f in fl:
    txt = open(f, encoding='utf-8', errors='replace').read()
    rep.append('\n===== ' + f)
    for m in re.finditer(r'search_by_id', txt):
        s = txt.rfind('\n', 0, max(0, m.start() - 1500)); e = txt.find('\n', m.end() + 2500)
        rep.append(txt[s:e]); break
rep.append('\n===== Tablas con listings/propiedades')
for db in ('db1pcrapp', 'db1pcrappsearch'):
    rep.append(sql("SELECT table_name, table_rows FROM information_schema.tables WHERE table_schema='%s' AND (table_name LIKE '%%listing%%' OR table_name LIKE '%%propert%%') ORDER BY table_name" % db))
for db in ('db1pcrapp', 'db1pcrappsearch'):
    tabs = sql("SELECT table_name FROM information_schema.tables WHERE table_schema='%s' AND (table_name LIKE '%%listing%%' OR table_name LIKE '%%propert%%')" % db).split('\n')[1:]
    for tb in [x for x in tabs if x]:
        cols = sql("SELECT column_name FROM information_schema.columns WHERE table_schema='%s' AND table_name='%s'" % (db, tb)).split('\n')[1:]
        idc = [c for c in cols if c.lower() in ('id', 'id_listing', 'code', 'listing_id', 'id_code', 'pcr_id')]
        if not idc: continue
        cond = ' OR '.join("`%s` IN ('4227','4190','4241','4250')" % c for c in idc)
        r = sql('SELECT * FROM `%s`.`%s` WHERE %s' % (db, tb, cond))
        rep.append('\n--- %s.%s (columnas id: %s)\n%s' % (db, tb, ','.join(idc), r[:3000]))
text = '\n'.join(rep)
open('/root/findid.txt', 'w').write(text)
mail = ('From: Servidor PCR <forms@propertiesincostarica.com>\nTo: admin@propertiesincostarica.com\n'
        'Subject: Informe findid (busqueda por ID)\nContent-Type: text/plain; charset=utf-8\n\n' + text + '\n')
subprocess.run(['/usr/sbin/sendmail', '-t', '-f', 'forms@propertiesincostarica.com'], input=mail.encode('utf-8'))
print('Archivos de busqueda: %d' % len(fl))
print('Informe enviado a admin@')
print('LISTO (no se cambio nada)')

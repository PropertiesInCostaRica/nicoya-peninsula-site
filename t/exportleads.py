#!/usr/bin/env python3
# Leads Sept 1 to Nov 30, 2026 from the site database (form messages + newsletter signups), same format as Luis's file:
# email;first_name;last_name  (no duplicates). Saves /tmp/base-pcr-sep-nov-2026.csv. Only reads the database.
import subprocess, csv, re
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout
DB = 'db11'
START, END = '2026-09-01 00:00:00', '2026-11-30 23:59:59'
OUT = '/tmp/base-pcr-sep-nov-2026.csv'
def cols(t):
    return [l.split('\t')[:2] for l in sh("mysql -N -B -e 'SHOW COLUMNS FROM %s' %s" % (t, DB)).strip().split('\n') if '\t' in l]
def pick(cs, *keys, kind=None):
    for k in keys:
        for n, ty in cs:
            if k == n.lower() or (len(k) > 3 and k in n.lower()):
                if kind and not re.search(kind, ty, re.I): continue
                return n
    return None
rows = {}
for t in ('mails', 'join_email_list'):
    cs = cols(t)
    print('== %s: %s' % (t, ', '.join(n for n, _ in cs)))
    em = pick(cs, 'email', 'mail', 'correo')
    fn = pick(cs, 'first_name', 'firstname', 'name', 'nombre')
    ln = pick(cs, 'last_name', 'lastname', 'apellido')
    dt = pick(cs, 'fecha', 'created_at', 'created', 'date_sent', 'timestamp', kind='date|time|int|char|text')
    print('   usando: email=%s  nombre=%s  apellido=%s  fecha=%s' % (em, fn, ln, dt))
    if not em or not dt: print('   (no encontre email o fecha en esta tabla, la salto)'); continue
    dtype = [ty for n, ty in cs if n == dt][0].lower()
    print('   tipo de fecha: %s | ejemplos: %s' % (dtype, sh("mysql -N -B -e 'SELECT %s FROM %s ORDER BY id DESC LIMIT 3' %s" % (dt, t, DB)).strip().replace('\n', ' / ')))
    if 'int' in dtype: cond = "FROM_UNIXTIME(%s) BETWEEN '%s' AND '%s'" % (dt, START, END)
    elif 'char' in dtype or 'text' in dtype: cond = "LEFT(%s,10) BETWEEN '%s' AND '%s'" % (dt, START[:10], END[:10])
    else: cond = "%s BETWEEN '%s' AND '%s'" % (dt, START, END)
    sel = ', '.join([em, fn or "''", ln or "''"])
    out = sh("mysql -N -B -e \"SELECT %s FROM %s WHERE %s\" %s" % (sel, t, cond, DB))
    n = 0
    for line in out.split('\n'):
        p = line.split('\t')
        if len(p) < 3: continue
        e = p[0].strip().lower()
        if '@' not in e or ' ' in e: continue
        f, l = p[1].strip(), p[2].strip()
        if fn and not ln and ' ' in f: f, l = f.split(' ', 1)
        if e not in rows or (not rows[e][0] and f): rows[e] = (f, l)
        n += 1
    print('   %d registros en el periodo' % n)
skip = ('propertiesincostarica.com', 'dmblocks.com', 'example.com', 'test.com')
with open(OUT, 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh, delimiter=';')
    w.writerow(['email', 'first_name', 'last_name'])
    k = 0
    for e, (f, l) in sorted(rows.items()):
        if e.endswith(skip): continue
        w.writerow([e, f, l]); k += 1
sh('chmod 644 %s' % OUT)
print('Personas unicas: %d' % k)
print('Archivo: ' + OUT)
print('LISTO')

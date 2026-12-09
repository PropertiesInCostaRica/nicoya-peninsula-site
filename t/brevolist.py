#!/usr/bin/env python3
# Saca UNA lista limpia de las personas que se suscribieron al newsletter en la web (db11.join_email_list,
# db1pcrapp y db1pcrappsearch newsletter_newsletter): sin repetidos, sin correos invalidos ni robots.
# La manda como archivo CSV a admin@propertiesincostarica.com. No cambia nada en la base de datos.
import subprocess, re, csv, io, smtplib, time
from email.message import EmailMessage
SRC = [('db11', 'join_email_list'), ('db1pcrapp', 'newsletter_newsletter'), ('db1pcrappsearch', 'newsletter_newsletter')]
def q(sql, db=None):
    a = ['mysql', '-N', '-B', '-e', sql] + ([db] if db else [])
    return subprocess.run(a, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True).stdout
EMRX = re.compile(r'^[A-Za-z0-9._%+\'-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$')
BAD = re.compile(r'(@example\.|@test\.|tsslauep|mailinator|\.ru$|\.cn$|noreply|no-reply)', re.I)
people = {}; stats = {}
for db, tb in SRC:
    cols = [c for c in q("SELECT column_name FROM information_schema.columns WHERE table_schema='%s' AND table_name='%s' ORDER BY ordinal_position" % (db, tb)).split('\n') if c]
    if not cols: stats[db+'.'+tb] = 'no existe'; continue
    lc = [c.lower() for c in cols]
    def pick(*keys):
        for k in keys:
            for i, c in enumerate(lc):
                if k in c: return cols[i]
        return None
    em = pick('email', 'mail', 'correo'); fn = pick('first', 'nombre', 'name'); ln = pick('last', 'apellido')
    dt = pick('date', 'fecha', 'created', 'time')
    if not em: stats[db+'.'+tb] = 'sin columna email'; continue
    sel = ', '.join('IFNULL(`%s`,"")' % c if c else '""' for c in (em, fn, ln, dt))
    rows = [r.split('\t') for r in q('SELECT %s FROM `%s`' % (sel, tb), db).split('\n') if r]
    ok = 0
    for r in rows:
        e = r[0].strip().lower(); 
        if not EMRX.match(e) or BAD.search(e) or BAD.search(r[1] if len(r) > 1 else ''): continue
        first = (r[1] if len(r) > 1 else '').strip()[:60]; last = (r[2] if len(r) > 2 else '').strip()[:60]
        if fn == ln: last = ''
        d = (r[3] if len(r) > 3 else '').strip()[:10]
        if e not in people: people[e] = [e, first, last, d, db + '.' + tb]; ok += 1
        elif d and (not people[e][3] or d > people[e][3]): people[e][3] = d
    stats[db+'.'+tb] = '%d filas, %d nuevas validas (columnas: %s / %s / %s / %s)' % (len(rows), ok, em, fn, ln, dt)
buf = io.StringIO(); w = csv.writer(buf); w.writerow(['EMAIL', 'FIRSTNAME', 'LASTNAME', 'SIGNUP_DATE', 'SOURCE'])
for p in sorted(people.values(), key=lambda x: x[3], reverse=True): w.writerow(p)
data = buf.getvalue().encode('utf-8')
open('/root/brevo-newsletter.csv', 'wb').write(data)
for k, v in stats.items(): print(k, ':', v)
print('TOTAL personas unicas:', len(people))
m = EmailMessage(); m['From'] = 'forms@propertiesincostarica.com'; m['To'] = 'admin@propertiesincostarica.com'
m['Subject'] = 'Lista newsletter para Brevo (%d contactos)' % len(people)
m.set_content('Lista limpia de suscriptores del newsletter de la web, sin repetidos. Archivo adjunto. No reenviar.\n\n' + '\n'.join('%s: %s' % kv for kv in stats.items()))
m.add_attachment(data, maintype='text', subtype='csv', filename='brevo-newsletter-%s.csv' % time.strftime('%Y%m%d'))
p = subprocess.run(['/usr/sbin/sendmail', '-t', '-f', 'forms@propertiesincostarica.com'], input=m.as_bytes())
print('Enviado a admin@' if p.returncode == 0 else 'No se pudo enviar el correo; el archivo esta en /root/brevo-newsletter.csv')
print('LISTO (no se cambio nada en la base de datos)')

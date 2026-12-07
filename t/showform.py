#!/usr/bin/env python3
# READ ONLY. Emails admin@ the newsletter form code so Claude can review it.
# Also shows when the attacker's rows were saved. Changes nothing.
import subprocess, os

def run(args, t=90):
    try:
        return subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=t).stdout.decode('utf-8', 'replace')
    except subprocess.TimeoutExpired:
        return '(tardo demasiado)'

if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i).'); raise SystemExit

dirs = [d for d in ('/var/www', '/home', '/root', '/opt', '/srv') if os.path.isdir(d)]
files = run(['grep', '-rIl', '--include=*.py', '--include=*.php',
             '--exclude-dir=respaldos', '--exclude-dir=node_modules', '--exclude-dir=uploads',
             '--exclude-dir=images', '--exclude-dir=img', '--exclude=stopbot.py', '--exclude=findnews*.py', '--exclude=showform.py',
             '-e', 'where Suscribed', '-e', 'New Newsletter Subscriber', '-e', 'New User Subscribed'] + dirs)
flist = [x for x in files.split('\n') if x.startswith('/')][:6]

report = ['ARCHIVOS: ' + ', '.join(flist), '']
for f in flist:
    report.append('=' * 70)
    report.append(f)
    report.append('=' * 70)
    with open(f, encoding='utf-8', errors='replace') as fh:
        for i, line in enumerate(fh, 1):
            report.append('%4d  %s' % (i, line.rstrip('\n')))

report.append('\n=== Cuando se guardaron las filas del atacante ===')
for q in ("SELECT DATE(fecha), COUNT(*) FROM db11.join_email_list WHERE first_name LIKE '%Tsslauep%' OR last_name LIKE '%Tsslauep%' OR email LIKE '%example.com%' GROUP BY 1",
          "SHOW COLUMNS FROM db11.join_email_list",
          "SHOW COLUMNS FROM db11.mails",
          "SHOW COLUMNS FROM db1pcrappsearch.newsletter_newsletter"):
    report.append('> ' + q)
    report.append(run(['mysql', '-e', q]))

text = '\n'.join(report)
with open('/root/showform.txt', 'w') as fh:
    fh.write(text)
mail = ('From: Servidor PCR <forms@propertiesincostarica.com>\nTo: admin@propertiesincostarica.com\n'
        'Subject: Informe showform (codigo del formulario newsletter)\nContent-Type: text/plain; charset=utf-8\n\n' + text + '\n')
subprocess.run(['/usr/sbin/sendmail', '-t', '-f', 'forms@propertiesincostarica.com'], input=mail.encode('utf-8'))
print('Archivos revisados: %d' % len(flist))
print('Informe enviado a admin@ y guardado en /root/showform.txt')
print('LISTO (no se cambio nada)')

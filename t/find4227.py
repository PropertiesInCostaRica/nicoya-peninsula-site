#!/usr/bin/env python3
# READ ONLY. Finds the page(s) for ID 4227 on the PCR website and emails their HTML to admin@.
import subprocess, os
if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i).'); raise SystemExit
W = '/var/www/propertiesincostarica.com/web/'
out = subprocess.run(['grep', '-rIl', '--include=*.htm*', '--exclude-dir=respaldos', '-e', '#4227', '-e', 'value="4227"', '-e', 'ID 4227', W + 'properties'],
                     stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=170).stdout.decode('utf-8', 'replace')
files = [f for f in out.split('\n') if f and '.bak' not in f][:4]
print('Paginas con 4227:')
print('\n'.join(f[len(W):] for f in files) or '(ninguna)')
rep = []
for f in files:
    rep.append('=' * 70 + '\n' + f + '\n' + '=' * 70)
    rep.append(open(f, encoding='utf-8', errors='replace').read())
if rep:
    mail = ('From: Servidor PCR <forms@propertiesincostarica.com>\nTo: admin@propertiesincostarica.com\n'
            'Subject: Informe find4227 (pagina actual)\nContent-Type: text/plain; charset=utf-8\n\n' + '\n'.join(rep) + '\n')
    subprocess.run(['/usr/sbin/sendmail', '-t', '-f', 'forms@propertiesincostarica.com'], input=mail.encode('utf-8'))
    print('Pagina enviada a admin@')
print('LISTO (no se cambio nada)')

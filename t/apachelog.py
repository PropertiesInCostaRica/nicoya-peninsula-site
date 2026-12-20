#!/usr/bin/env python3
# Guarda copia comprimida del log grande de Apache en /mnt/log-archive y lo vacia. Revisa por que no rota.
import subprocess, sys, os, time
AP = '--aplicar' in sys.argv
def run(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
BIG = '/var/log/apache2/other_vhosts_access.log'; ARC = '/mnt/log-archive'
print('Log:', run("du -sh %s | cut -f1" % BIG).stdout.strip(), '| desde:', run("head -c 300 %s | grep -oE '\\[[0-9]+/[A-Za-z]+/[0-9]+' | head -1" % BIG).stdout.strip())
print('Regla de rotacion:', run("grep -l apache2 /etc/logrotate.d/* 2>/dev/null").stdout.strip() or 'NO HAY')
print('Ultima rotacion apache:', run("grep -A0 'apache2' /var/lib/logrotate/status 2>/dev/null | head -3").stdout.strip() or '(sin registro)')
print('Error de logrotate:', run("logrotate -d /etc/logrotate.d/apache2 2>&1 | grep -iE 'error|skip' | head -3").stdout.strip() or 'ninguno')
if not AP: print('\nPRUEBA. Para aplicar:  - --aplicar'); sys.exit()
os.makedirs(ARC, exist_ok=True)
out = '%s/other_vhosts_access-%s.log.gz' % (ARC, time.strftime('%Y%m%d-%H%M'))
r = run("gzip -c %s > %s" % (BIG, out))
ok = os.path.exists(out) and os.path.getsize(out) > 1000000 and r.returncode in (0, 2)
if ok:
    run("truncate -s 0 %s" % BIG); print('Guardado en', out, run("du -sh %s | cut -f1" % out).stdout.strip(), '| log vaciado')
else: print('NO se vacio. gzip dijo:', r.stdout[:200])
print('Libre ahora:', run("df -h / | tail -1 | awk '{print $4\" (\"$5\")\"}'").stdout.strip()); print('LISTO')

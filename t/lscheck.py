#!/usr/bin/env python3
# READ ONLY (Listing System): how many leads, since when, assigned to whom;
# and confirms Silina and Victor have a new password (compared with the backup). Changes nothing.
import subprocess, os, re, glob
if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i).'); raise SystemExit
E = {}
for l in open('/var/www/html/.env', errors='replace'):
    m = re.match(r'\s*([A-Z0-9_]+)\s*=\s*(.*)', l)
    if m: E[m.group(1)] = m.group(2).strip().strip('"\'')
env = dict(os.environ, MYSQL_PWD=E.get('DB_PASSWORD', ''))
def my(q, n=False):
    return subprocess.run(['mysql', '-h', E.get('DB_HOST', 'localhost'), '-u', E.get('DB_USERNAME', '')] + (['-N'] if n else []) + ['-e', q, E.get('DB_DATABASE', '')],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, timeout=120).stdout.decode('utf-8', 'replace').strip()
print('1. Leads guardados en el Listing System:')
print(my("SELECT COUNT(*) total, MIN(fecha) primero, MAX(fecha) ultimo FROM leads"))
print('\n   Asignados a (por usuario):')
print(my("SELECT IFNULL(u.name,'(sin asignar)') usuario, COUNT(*) leads, MAX(l.fecha) ultimo FROM leads l LEFT JOIN users u ON u.id=l.asignar_leads GROUP BY u.name ORDER BY leads DESC"))
print('\n2. Clave de Silina y Victor cambiada?')
bks = sorted(glob.glob('/root/respaldos/ls-users-*.sql'))
if not bks:
    print('   No hay respaldo: el paso de apagar logins no corrio.')
else:
    old = open(bks[-1], errors='replace').read()
    for i, n in ((68, 'Silina'), (99, 'Victor')):
        cur = my("SELECT password FROM users WHERE id=%d" % i, True)
        print('   %s: %s' % (n, 'SI, clave nueva (no puede entrar)' if cur and cur not in old else 'NO, sigue la clave vieja'))
print('\nLISTO (no se cambio nada)')

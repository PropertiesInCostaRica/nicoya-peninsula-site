#!/usr/bin/env python3
# Listing System: the code sends 3 kinds of emails TO dmunoz@dmblocks.com (Daniel).
# Changes that address to admin@propertiesincostarica.com. Backup of each file, PHP check,
# undo if the check fails. Also shows which emails they are and how many leads are stored.
import subprocess, os, re, time, shutil
if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i). No cambie nada.'); raise SystemExit
ROOT = '/var/www/html'
OLD, NEW = 'dmunoz@dmblocks.com', 'admin@propertiesincostarica.com'
out = subprocess.run(['grep', '-rIl', OLD, ROOT + '/app', ROOT + '/routes', ROOT + '/config', ROOT + '/resources'], stdout=subprocess.PIPE).stdout.decode()
files = [f for f in out.split('\n') if f]
B = '/root/respaldos/ls-dmunoz-' + time.strftime('%Y%m%d%H%M') + '/'
print('1. Correos que iban a Daniel:')
for f in files:
    t = open(f, encoding='utf-8', errors='surrogateescape').read()
    cls = re.search(r'class\s+(\w+)', t)
    for m in re.finditer(re.escape(OLD), t):
        ln = t.count('\n', 0, m.start()) + 1
        print('   %s linea %d (%s)' % (f[len(ROOT) + 1:], ln, cls.group(1) if cls else '?'))
    os.makedirs(B, exist_ok=True)
    shutil.copy2(f, B + f[len(ROOT) + 1:].replace('/', '_'))
    nt = t.replace(OLD, NEW)
    open(f, 'w', encoding='utf-8', errors='surrogateescape').write(nt)
    if f.endswith('.php'):
        lint = subprocess.run(['php', '-l', f], stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout.decode()
        if 'No syntax errors' not in lint:
            shutil.copy2(B + f[len(ROOT) + 1:].replace('/', '_'), f)
            print('   ERROR en revision PHP, deje el archivo como estaba: ' + f); continue
    print('   Cambiado a %s: %s' % (NEW, f[len(ROOT) + 1:]))
left = subprocess.run(['grep', '-rIc', OLD, ROOT + '/app', ROOT + '/routes', ROOT + '/config'], stdout=subprocess.PIPE).stdout.decode()
print('   Quedan menciones de Daniel en el codigo: %d' % sum(int(x.split(':')[-1]) for x in left.split('\n') if x))
subprocess.run('cd %s && php artisan config:clear >/dev/null 2>&1; php artisan view:clear >/dev/null 2>&1; apachectl -k graceful >/dev/null 2>&1' % ROOT, shell=True)
if files: print('   Respaldo: ' + B)
E = {}
for l in open(ROOT + '/.env', errors='replace'):
    m = re.match(r'\s*([A-Z0-9_]+)\s*=\s*(.*)', l)
    if m: E[m.group(1)] = m.group(2).strip().strip('"\'')
env = dict(os.environ, MYSQL_PWD=E.get('DB_PASSWORD', ''))
def my(q):
    return subprocess.run(['mysql', '-h', E.get('DB_HOST', 'localhost'), '-u', E.get('DB_USERNAME', ''), '-e', q, E.get('DB_DATABASE', '')],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, timeout=120).stdout.decode('utf-8', 'replace').strip()
print('\n2. Tabla de leads en el Listing System:')
print(my("SELECT COUNT(*) total, MIN(created_at) primero, MAX(created_at) ultimo FROM leads"))
print(my("SHOW COLUMNS FROM leads"))
print('\n3. Logins de Silina y Victor (deben tener clave nueva):')
print(my("SELECT id, name, email, updated_at FROM users WHERE id IN (68,99)"))
print('\nLISTO')

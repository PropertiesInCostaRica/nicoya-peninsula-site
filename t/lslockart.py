#!/usr/bin/env python3
# Listing System: turns off the login of Art Guzman (id 57, art@propertiesincostarica.com).
# His password becomes a random one nobody knows and "remember me" is cleared. Listings stay. Backup first.
import subprocess, os, re, time
if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i). No cambie nada.'); raise SystemExit
UID, MAIL = 57, 'art@propertiesincostarica.com'
E = {}
for l in open('/var/www/html/.env', errors='replace'):
    m = re.match(r'\s*([A-Z0-9_]+)\s*=\s*(.*)', l)
    if m: E[m.group(1)] = m.group(2).strip().strip('"\'')
env = dict(os.environ, MYSQL_PWD=E.get('DB_PASSWORD', ''))
base = ['-h', E.get('DB_HOST', 'localhost'), '-u', E.get('DB_USERNAME', '')]
def my(q):
    return subprocess.run(['mysql'] + base + ['-N', '-e', q, E.get('DB_DATABASE', '')], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env).stdout.decode().strip()
if my("SELECT email FROM users WHERE id=%d" % UID) != MAIL:
    print('ERROR: el usuario %d no es %s. No cambie nada.' % (UID, MAIL)); raise SystemExit
os.makedirs('/root/respaldos', exist_ok=True)
bk = '/root/respaldos/ls-user57-%s.sql' % time.strftime('%Y%m%d%H%M')
with open(bk, 'w') as fh:
    subprocess.run(['mysqldump'] + base + ['--no-create-info', '--skip-extended-insert', '--where=id=%d' % UID, E.get('DB_DATABASE', ''), 'users'], stdout=fh, env=env)
os.chmod(bk, 0o600)
if subprocess.run(['grep', '-c', 'INSERT', bk], stdout=subprocess.PIPE).stdout.decode().strip() != '1':
    print('ERROR: el respaldo no salio bien. No cambie nada.'); raise SystemExit
old = my("SELECT password FROM users WHERE id=%d" % UID)
h = subprocess.run(['php', '-r', 'echo password_hash(bin2hex(random_bytes(24)), PASSWORD_BCRYPT);'], stdout=subprocess.PIPE).stdout.decode().strip()
if not h.startswith('$2y$'):
    print('ERROR: no pude crear la clave nueva. No cambie nada.'); raise SystemExit
cols = my("SELECT GROUP_CONCAT(column_name) FROM information_schema.columns WHERE table_schema=DATABASE() AND table_name='users'")
sets = ["password='%s'" % h] + (["remember_token=NULL"] if 'remember_token' in cols else [])
err = my("UPDATE users SET %s WHERE id=%d" % (', '.join(sets), UID))
new = my("SELECT password FROM users WHERE id=%d" % UID)
print(('Login de Art Guzman apagado (ya no puede entrar al Listing System).' if new and new != old else 'ERROR: no cambio. ' + err))
print('Respaldo: ' + bk)
print('LISTO')

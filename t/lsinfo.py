#!/usr/bin/env python3
# READ ONLY (Listing System). Who has a login to the Listing System, where it sends emails,
# whether it keeps leads, and what is in /home/keys (file names only). Never prints passwords.
import subprocess, os, re
def sh(c, t=60, env=None):
    try:
        return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=t, env=env).stdout.decode('utf-8', 'replace').strip()
    except subprocess.TimeoutExpired:
        return '(tardo demasiado)'
if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i).'); raise SystemExit
print('1. Archivos en /home/keys (solo nombres y fechas):')
print(sh("ls -la /home/keys"))
E = {}
for l in open('/var/www/html/.env', errors='replace'):
    m = re.match(r'\s*([A-Z0-9_]+)\s*=\s*(.*)', l)
    if m: E[m.group(1)] = m.group(2).strip().strip('"\'')
print('\n2. Correo del sistema (.env, sin contrasenas):')
for k in sorted(E):
    if k.startswith('MAIL') or 'NOTIF' in k or k in ('APP_URL', 'APP_NAME', 'APP_ENV', 'APP_DEBUG'):
        v = E[k]
        if 'PASS' in k or 'SECRET' in k or 'KEY' in k: v = '(oculto)'
        print('   %s = %s' % (k, v))
print('   Otras claves en .env: ' + ', '.join(k for k in sorted(E) if not k.startswith('MAIL')))
db, user = E.get('DB_DATABASE'), E.get('DB_USERNAME')
env = dict(os.environ, MYSQL_PWD=E.get('DB_PASSWORD', ''))
def my(q):
    return subprocess.run(['mysql', '-h', E.get('DB_HOST', 'localhost'), '-u', user, '-e', q, db], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, timeout=120).stdout.decode('utf-8', 'replace').strip()
print('\n3. Tablas de la base %s:' % db)
tabs = my("SELECT table_name, table_rows FROM information_schema.tables WHERE table_schema=DATABASE() ORDER BY table_rows DESC")
print(tabs)
print('\n4. Usuarios con login al Listing System:')
for t in ('users', 'admins', 'agents'):
    if re.search(r'^%s\s' % t, tabs, re.M):
        cols = my("SELECT GROUP_CONCAT(column_name) FROM information_schema.columns WHERE table_schema=DATABASE() AND table_name='%s'" % t)
        keep = [c for c in ('id', 'name', 'email', 'role', 'type', 'is_admin', 'status', 'active', 'last_login', 'updated_at') if re.search(r'\b%s\b' % c, cols)]
        print('   Tabla %s:' % t)
        print(my("SELECT %s FROM %s ORDER BY id" % (','.join(keep) or '*', t)))
print('\n5. Donde aparece Daniel en la base:')
print(sh("mysqldump -h %s -u %s --skip-extended-insert --no-create-info %s 2>/dev/null | grep -oiE \"INSERT INTO \\`[a-z_]+\\`|[a-z0-9._%%+-]*(dmblocks|dmunoz)[a-z0-9.@-]*\" | sort | uniq -c | grep -iE 'dmblocks|dmunoz' | head" % (E.get('DB_HOST', 'localhost'), user, db), 170, env) or '   (no aparece)')
print('\n6. Ultimos cambios al codigo desde git (quien subio cambios):')
print(sh("cd /home/git/projects/newlistingsystem.git && git log --all -8 --format='   %ci  %an <%ae>  %s' 2>/dev/null"))
print('\nLISTO (no se cambio nada)')

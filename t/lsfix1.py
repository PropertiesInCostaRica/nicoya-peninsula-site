#!/usr/bin/env python3
# Listing System:
# 1) Turns off the logins of Silina (id 68) and Victor (id 99): their password becomes a random
#    one nobody knows and their "remember me" is cleared. Their listings stay. Backup first.
# 2) READ ONLY: does the Listing System keep leads? Lists the tables that look like leads,
#    contacts or requests, how many rows they have, and where the system sends emails.
import subprocess, os, re, time, json
if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i). No cambie nada.'); raise SystemExit
E = {}
for l in open('/var/www/html/.env', errors='replace'):
    m = re.match(r'\s*([A-Z0-9_]+)\s*=\s*(.*)', l)
    if m: E[m.group(1)] = m.group(2).strip().strip('"\'')
env = dict(os.environ, MYSQL_PWD=E.get('DB_PASSWORD', ''))
def my(q, extra=()):
    return subprocess.run(['mysql', '-h', E.get('DB_HOST', 'localhost'), '-u', E.get('DB_USERNAME', ''), *extra, '-e', q, E.get('DB_DATABASE', '')],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, timeout=120).stdout.decode('utf-8', 'replace').strip()
IDS = {68: 'silina@propertiesincostarica.com', 99: 'victor@propertiesincostarica.com'}
print('1. Apagar logins de Silina y Victor')
cols = my("SELECT GROUP_CONCAT(column_name) FROM information_schema.columns WHERE table_schema=DATABASE() AND table_name='users'", ['-N'])
ok = True
for i, mail in IDS.items():
    if my("SELECT email FROM users WHERE id=%d" % i, ['-N']).strip() != mail:
        print('   ERROR: el usuario %d no es %s. No cambie nada.' % (i, mail)); ok = False
if ok:
    os.makedirs('/root/respaldos', exist_ok=True)
    bk = '/root/respaldos/ls-users-%s.sql' % time.strftime('%Y%m%d%H%M')
    with open(bk, 'w') as fh:
        subprocess.run(['mysqldump', '-h', E.get('DB_HOST', 'localhost'), '-u', E.get('DB_USERNAME', ''), '--no-create-info', '--skip-extended-insert',
                        '--where=id IN (68,99)', E.get('DB_DATABASE', ''), 'users'], stdout=fh, env=env)
    if subprocess.run(['grep', '-c', 'INSERT', bk], stdout=subprocess.PIPE).stdout.decode().strip() != '2':
        print('   ERROR: el respaldo no salio bien. No cambie nada.')
    else:
        for i in IDS:
            h = subprocess.run(['php', '-r', 'echo password_hash(bin2hex(random_bytes(24)), PASSWORD_BCRYPT);'], stdout=subprocess.PIPE).stdout.decode().strip()
            if not h.startswith('$2y$'):
                print('   ERROR: no pude crear la clave nueva. No cambie nada.'); break
            sets = ["password='%s'" % h] + (["remember_token=NULL"] if 'remember_token' in cols else [])
            print('   ' + (my("UPDATE users SET %s WHERE id=%d" % (', '.join(sets), i)) or 'Login apagado: ' + IDS[i]))
        print('   Respaldo: ' + bk)
        print('   Para deshacer: mysql (con la clave del .env) < ' + bk + '  (avisar a Claude)')
print('\n2. Tablas que podrian tener leads o contactos (filas):')
print(my("SELECT table_name, table_rows FROM information_schema.tables WHERE table_schema=DATABASE() AND table_name REGEXP 'lead|contact|solicit|consult|inquir|request|client|mail|mensaj|message|form|interes' ORDER BY table_rows DESC"))
print('\n3. Todas las tablas (para revisar):')
print(my("SELECT GROUP_CONCAT(table_name ORDER BY table_name SEPARATOR ', ') FROM information_schema.tables WHERE table_schema=DATABASE()", ['-N']))
print('\n4. Correo del sistema (sin contrasenas):')
for k in sorted(E):
    if k.startswith('MAIL'):
        print('   %s = %s' % (k, '(oculto)' if re.search('PASS|SECRET|KEY', k) else E[k]))
print('   Destinatarios fijos en el codigo:')
print(subprocess.run("grep -rhoE \"(to|cc|bcc)\\(['\\\"][^'\\\"]+@[^'\\\"]+\" /var/www/html/app /var/www/html/routes /var/www/html/config 2>/dev/null | sort | uniq -c", shell=True, stdout=subprocess.PIPE).stdout.decode() or '   (ninguno)')
print('\nLISTO')

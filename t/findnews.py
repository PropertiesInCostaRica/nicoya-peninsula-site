#!/usr/bin/env python3
# READ ONLY. Finds the newsletter form code (only code files) and checks
# what the attacker left in the database. Changes nothing.
import subprocess, os

def sh(c, t=60):
    try:
        return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=t).stdout.decode('utf-8', 'replace').strip()
    except subprocess.TimeoutExpired:
        return '(tardo demasiado, se salto)'

if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i).'); raise SystemExit

print('1. Archivos de codigo con el aviso de suscriptor:')
dirs = ' '.join(d for d in ('/var/www', '/home', '/root', '/opt', '/srv') if os.path.isdir(d))
files = sh("grep -rIl --include='*.py' --include='*.php' --exclude-dir=respaldos --exclude-dir=node_modules --exclude-dir=uploads --exclude-dir=images --exclude-dir=img -e 'where Suscribed' -e 'New Newsletter Subscriber' -e 'New User Subscribed' %s 2>/dev/null | head -10" % dirs, 90)
print(files or '(no encontrado)')
for f in [x for x in files.split('\n') if x.startswith('/')]:
    print('\n--- ' + f)
    print(sh("grep -nE -i 'insert|select|execute|cursor|query|mysql|format\\(|request\\.|_POST|_GET|_REQUEST' '%s' | cut -c1-170 | head -40" % f))

print('\n2. Filas que dejo el atacante en la base (nombre Tsslauep o testing@example.com):')
dbs = [d for d in sh("mysql -N -e 'SHOW DATABASES'").split('\n') if d and d not in ('information_schema', 'performance_schema', 'mysql', 'sys', 'phpmyadmin')]
for db in dbs:
    for tb in sh("mysql -N -e \"SELECT table_name FROM information_schema.tables WHERE table_schema='%s' AND (table_name LIKE '%%mail%%' OR table_name LIKE '%%news%%' OR table_name LIKE '%%subscri%%')\"" % db).split('\n'):
        if not tb:
            continue
        cols = sh("mysql -N -e \"SELECT GROUP_CONCAT(column_name) FROM information_schema.columns WHERE table_schema='%s' AND table_name='%s' AND data_type IN ('varchar','text','char','longtext','mediumtext')\"" % (db, tb))
        if not cols or cols == 'NULL':
            continue
        cond = ' OR '.join("`%s` LIKE '%%Tsslauep%%' OR `%s` LIKE '%%example.com%%'" % (c, c) for c in cols.split(','))
        n = sh("mysql -N -e \"SELECT COUNT(*) FROM \\`%s\\`.\\`%s\\` WHERE %s\"" % (db, tb, cond))
        if n and n != '0':
            print('   %s.%s: %s filas' % (db, tb, n))
print('\nLISTO')

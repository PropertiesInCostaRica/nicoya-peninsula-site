#!/usr/bin/env python3
# READ ONLY: where the propertiesincostarica.us CRM lives, and every user who can log in to the CRMs. Changes nothing.
import subprocess
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
print('=== 1. Donde esta el sitio propertiesincostarica.us en este servidor')
print(sh("grep -rlis 'propertiesincostarica.us' /etc/apache2/sites-enabled/ 2>/dev/null | head -5") or '  (no esta configurado en este servidor)')
print(sh("grep -rhis -A3 'ServerName.*propertiesincostarica.us\\|ServerAlias.*propertiesincostarica.us' /etc/apache2/sites-enabled/ 2>/dev/null | grep -i 'DocumentRoot' | head -3"))
print(sh("find / -path /proc -prune -o -name x.php -path '*crm*' -print 2>/dev/null | head -5"))
print('=== 2. Usuarios que pueden entrar a cada CRM')
dbs = [d for d in sh("mysql -N -e 'SHOW DATABASES'").split('\n') if 'crm' in d.lower()]
for db in dbs:
    if not sh("mysql -N -e \"SHOW TABLES FROM \\`%s\\` LIKE 'users'\"" % db): continue
    cols = sh("mysql -N -e \"SHOW COLUMNS FROM \\`%s\\`.users\"" % db)
    c = [l.split('\t')[0] for l in cols.split('\n')]
    name = 'user_name' if 'user_name' in c else ('username' if 'username' in c else c[1])
    extra = [x for x in ('first_name', 'last_name', 'email1', 'email', 'status', 'is_admin', 'deleted', 'date_modified') if x in c]
    print('  -- base %s' % db)
    fields = ', '.join([name] + ["IFNULL(%s,'')" % x for x in extra])
    order = 'date_modified' if 'date_modified' in c else name
    print(sh("mysql -N -e \"SELECT CONCAT_WS(' | ', %s) FROM %s.users ORDER BY %s DESC\" 2>&1 | sed 's/^/     /' | head -40" % (fields, db, order)))
print('LISTO (solo lectura, no se cambio nada)')

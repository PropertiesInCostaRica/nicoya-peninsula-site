#!/usr/bin/env python3
# Turns OFF (is_active=0) old logins in EVERY database that has an auth_user table:
# any account with no login since 2020, plus "daniel" / dmblocks / dmunoz accounts.
# Keeps: "listings" and admin@propertiesincostarica.com. Backup first per database. Nothing is deleted.
import subprocess, time

def sh(c):
    return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout.decode('utf-8', 'replace').strip()

def q(db, sql):
    return sh('mysql -N -e "%s" \'%s\' 2>&1' % (sql.replace('"', '\\"'), db))

stamp = time.strftime('%Y%m%d-%H%M%S')
sh('mkdir -p /root/respaldos')
dbs = [d for d in sh("mysql -N -e 'SHOW DATABASES'").split('\n') if d and d not in ('information_schema', 'performance_schema', 'mysql', 'sys', 'phpmyadmin')]

KEEP = "username <> 'listings' AND email <> 'admin@propertiesincostarica.com'"
OLD = "(username = 'daniel' OR email LIKE '%dmblocks%' OR email LIKE '%dmunoz%' OR last_login IS NULL OR last_login < '2020-01-01')"
WHERE = "is_active = 1 AND %s AND %s" % (OLD, KEEP)
ROW = "CONCAT('     ',username,' | ',email,' | activo=',is_active,' | admin=',is_superuser,' | ultimo ingreso=',IFNULL(last_login,'nunca'))"

found = 0
for db in dbs:
    if 'auth_user' not in q(db, "SHOW TABLES LIKE 'auth_user'"):
        continue
    found += 1
    print('\n######## Base: ' + db)
    bk = '/root/respaldos/auth_user-%s-%s.sql' % (db, stamp)
    sh("mysqldump '%s' auth_user > %s" % (db, bk))
    if sh('grep -c "INSERT INTO" %s' % bk) in ('', '0'):
        print('  ERROR: respaldo vacio, no toque esta base.')
        continue
    print('  Respaldo: ' + bk)
    print('  -- Se apagan:')
    print(q(db, "SELECT %s FROM auth_user WHERE %s" % (ROW, WHERE)) or '     (ninguno)')
    q(db, "UPDATE auth_user SET is_active = 0 WHERE " + WHERE)
    print('  -- Siguen ACTIVOS:')
    print(q(db, "SELECT %s FROM auth_user WHERE is_active = 1 ORDER BY last_login DESC" % ROW) or '     (ninguno)')
    print('  Total apagados en esta base: ' + q(db, "SELECT COUNT(*) FROM auth_user WHERE is_active = 0"))
    print('  Para deshacer: mysql %s < %s' % (db, bk))

if not found:
    print('No encontre tablas auth_user. No cambie nada.')
print('\nLISTO')

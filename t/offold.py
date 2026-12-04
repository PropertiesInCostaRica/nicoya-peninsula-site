#!/usr/bin/env python3
# Turns OFF (is_active=0) old logins of the property search admin (db1pcrappsearch.auth_user):
# the "daniel" account and every account with no login since 2020.
# Keeps: "listings" and any account with an @propertiesincostarica.com admin email.
# Makes a backup first and prints the result. Nothing is deleted.
import subprocess, time

DB = 'db1pcrappsearch'

def sh(c):
    return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout.decode('utf-8', 'replace').strip()

def q(sql):
    return sh('mysql -N -e "%s" %s 2>&1' % (sql.replace('"', '\\"'), DB))

if 'auth_user' not in q("SHOW TABLES LIKE 'auth_user'"):
    print('ERROR: no encuentro la tabla auth_user en ' + DB + '. No cambie nada.')
    raise SystemExit

stamp = time.strftime('%Y%m%d-%H%M%S')
bk = '/root/respaldos/auth_user-%s.sql' % stamp
sh('mkdir -p /root/respaldos')
sh('mysqldump %s auth_user > %s' % (DB, bk))
if sh('grep -c "INSERT INTO" %s' % bk) in ('', '0'):
    print('ERROR: el respaldo salio vacio. No cambie nada.')
    raise SystemExit
print('Respaldo: ' + bk)

KEEP = "username <> 'listings' AND email NOT IN ('admin@propertiesincostarica.com')"
OLD = "(username = 'daniel' OR last_login IS NULL OR last_login < '2020-01-01')"
WHERE = "is_active = 1 AND %s AND %s" % (OLD, KEEP)

print('\n=== Se van a apagar:')
print(q("SELECT CONCAT('  ',username,' | ',email,' | ultimo ingreso=',IFNULL(last_login,'nunca')) FROM auth_user WHERE " + WHERE) or '  (ninguno)')
q("UPDATE auth_user SET is_active = 0 WHERE " + WHERE)

print('\n=== Como quedan todos ahora:')
print(q("SELECT CONCAT('  ',username,' | ',email,' | activo=',is_active,' | admin=',is_superuser,' | ultimo ingreso=',IFNULL(last_login,'nunca')) FROM auth_user ORDER BY is_active DESC, last_login DESC"))

left = q("SELECT COUNT(*) FROM auth_user WHERE username = 'daniel' AND is_active = 1")
print('\nCuenta daniel activa: ' + ('NO, apagada' if left == '0' else 'SI, revisar'))
print('Para deshacer: mysql %s < %s' % (DB, bk))
print('LISTO')

#!/usr/bin/env python3
# READ ONLY: Listing System / search admin users and any place in the databases that still has Daniel's email. Changes nothing.
import subprocess
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
dbs = [d for d in sh("mysql -N -e 'SHOW DATABASES'").split('\n') if d and d not in ('information_schema', 'performance_schema', 'mysql', 'sys', 'phpmyadmin')]
print('=== A. Usuarios con acceso de administracion (tablas auth_user)')
for db in dbs:
    if sh("mysql -N -e \"SHOW TABLES FROM \\`%s\\` LIKE 'auth_user'\"" % db):
        print('  -- base ' + db)
        print(sh("mysql -N -e \"SELECT CONCAT('    ',username,' | ',email,' | activo=',is_active,' | admin=',is_superuser,' | ultimo ingreso=',IFNULL(last_login,'nunca')) FROM \\`%s\\`.auth_user ORDER BY last_login DESC\"" % db))
print('=== B. Donde aparece el correo de Daniel (dmblocks / dmunoz) dentro de las bases')
found = False
for db in dbs:
    n = sh("mysqldump --skip-extended-insert --no-create-info '%s' 2>/dev/null | grep -ciE 'dmblocks|dmunoz'" % db)
    if n and n.isdigit() and int(n) > 0:
        found = True
        print('  -- base %s: %s filas con su correo' % (db, n))
        print(sh("mysqldump --skip-extended-insert --no-create-info '%s' 2>/dev/null | grep -iE 'dmblocks|dmunoz' | sed -E 's/INSERT INTO `([^`]+)`.*/    tabla \\1/' | sort | uniq -c | head -15" % db))
if not found: print('  (ninguna)')
print('LISTO (solo lectura, no se cambio nada)')

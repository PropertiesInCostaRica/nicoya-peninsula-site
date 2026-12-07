#!/usr/bin/env python3
# READ ONLY. Who can get into this server and its admin logins. Changes nothing.
import subprocess, os, glob, pwd
def sh(c, t=60):
    try:
        return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=t).stdout.decode('utf-8', 'replace').strip()
    except subprocess.TimeoutExpired:
        return '(tardo demasiado)'
if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i).'); raise SystemExit
print('Servidor: ' + sh('hostname') + ' | IP publica: ' + sh('curl -s -m 5 https://checkip.amazonaws.com || echo ?'))
print('\n1. Llaves que pueden entrar por SSH (solo el nombre de cada llave):')
for u in pwd.getpwall():
    f = os.path.join(u.pw_dir, '.ssh', 'authorized_keys')
    if os.path.isfile(f):
        for line in open(f, errors='replace'):
            p = line.split()
            if len(p) >= 2 and not line.startswith('#'):
                print('   usuario %-10s llave %s...%s  nombre: %s' % (u.pw_name, p[1][:12], p[1][-8:], ' '.join(p[2:]) or '(sin nombre)'))
print('\n2. Usuarios que pueden iniciar sesion:')
for u in pwd.getpwall():
    if u.pw_shell.endswith(('bash', '/sh', 'zsh')) and (u.pw_uid == 0 or u.pw_uid >= 1000):
        print('   %s (%s)' % (u.pw_name, u.pw_dir))
print('\n3. Con permiso de administrador (sudo):')
print('   ' + (sh("getent group sudo admin wheel | cut -d: -f1,4") or '(ninguno)'))
print('   ' + (sh("grep -rhv '^#' /etc/sudoers /etc/sudoers.d 2>/dev/null | grep -i NOPASSWD") or ''))
print('\n4. Entradas por SSH recientes:')
print(sh("last -a -n 15 2>/dev/null | head -15"))
print('\n5. Claves con contrasena permitida en SSH:')
print('   ' + sh("sshd -T 2>/dev/null | grep -iE '^(passwordauthentication|permitrootlogin|pubkeyauthentication)'"))
print('\n6. Logins de administrador del sistema web (activos):')
dbs = [d for d in sh("mysql -N -e 'SHOW DATABASES' 2>/dev/null").split('\n') if d and d not in ('information_schema', 'performance_schema', 'mysql', 'sys', 'phpmyadmin')]
for db in dbs:
    if 'auth_user' in sh("mysql -N -e \"SHOW TABLES LIKE 'auth_user'\" %s" % db):
        print('   Base %s:' % db)
        print(sh("mysql -N -e \"SELECT CONCAT('     ',username,' | ',email,' | admin=',is_superuser,' | ultimo ingreso=',IFNULL(last_login,'nunca')) FROM auth_user WHERE is_active=1 ORDER BY last_login DESC\" %s" % db))
if not dbs:
    print('   (no pude leer MySQL en este servidor)')
print('\n7. Donde aparece Daniel (correos dmunoz / dmblocks) en codigo y configuracion:')
hits = sh("grep -rIn --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=site-packages --exclude-dir=static --exclude-dir=media --exclude-dir=Images -iE 'dmblocks|dmunoz' /home /var/www /etc /root 2>/dev/null | grep -v checkaccess | cut -c1-200 | head -40", 170)
print(hits or '   (no aparece en ningun archivo)')
print('\n8. Correos de Daniel en la base de datos:')
for db in dbs:
    n = sh("mysqldump --skip-extended-insert --no-create-info %s 2>/dev/null | grep -ciE 'dmblocks|dmunoz'" % db, 170)
    if n and n != '0': print('   %s: %s filas' % (db, n))
print('\nLISTO (no se cambio nada)')

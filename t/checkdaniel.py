#!/usr/bin/env python3
# READ ONLY: looks for any access Daniel (dmunoz / dmblocks) may still have to the server, leads or forms. Changes nothing.
import os, glob, subprocess
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
PAT = 'dmunoz|dmblocks|daniel'
print('=== 1. Usuarios del servidor que pueden entrar (con shell)')
print(sh("awk -F: '$7 !~ /(nologin|false)$/ {print \"  \"$1}' /etc/passwd"))
print('=== 2. Llaves SSH (quien puede conectarse al servidor)')
for f in glob.glob('/home/*/.ssh/authorized_keys') + ['/root/.ssh/authorized_keys']:
    if os.path.exists(f):
        for ln in open(f, errors='ignore'):
            ln = ln.strip()
            if ln and not ln.startswith('#'):
                print('  %s: ...%s  (nombre: %s)' % (f, ln.split()[1][-12:] if len(ln.split()) > 1 else '', ln.split()[-1] if len(ln.split()) > 2 else 'sin nombre'))
print('=== 3. Usuarios de administracion del Listing System y del buscador (Django)')
for app in glob.glob('/home/dapps/*/manage.py'):
    d = os.path.dirname(app)
    code = ("from django.contrib.auth.models import User\n"
            "for u in User.objects.all().order_by('-is_superuser'):\n"
            "    print('@@  %s | %s | activo=%s | admin=%s | staff=%s | ultimo ingreso=%s' % (u.username, u.email, u.is_active, u.is_superuser, u.is_staff, u.last_login))\n")
    open('/tmp/chkd.py', 'w').write(code)
    print('  -- ' + d)
    print(sh("cd %s && python2 manage.py shell < /tmp/chkd.py 2>&1 | grep '@@' | sed 's/@@//'" % d) or '  (no pude leer los usuarios)')
print('=== 4. Usuarios de la base de datos MySQL')
print(sh("mysql -N -e \"SELECT CONCAT('  ',user,'@',host) FROM mysql.user\" 2>&1 | head -30"))
print('=== 5. Donde aparece Daniel en la configuracion, formularios y tareas automaticas')
for where in ['/etc/aliases', '/etc/crontab', '/etc/cron.d', '/var/spool/cron', '/home/dapps', '/var/www/propertiesincostarica.com/web/*.php', '/var/www/propertiesincostarica.com/web/*/*.php', '/var/www/propertiesincostarica.com/web/cgi-bin']:
    out = sh("grep -rIilE '%s' %s 2>/dev/null | grep -v -E '\\.(log|jpg|png|gif|pyc)$' | head -15" % (PAT, where))
    if out: print('  ' + out.replace('\n', '\n  '))
print('  -- lineas exactas con correo de Daniel:')
print(sh("grep -rIhoE '[a-zA-Z0-9._-]*@(dmblocks)[a-zA-Z0-9.]*' /home/dapps /etc /var/spool/cron /var/www/propertiesincostarica.com/web/*.php 2>/dev/null | sort | uniq -c | head -20") or '  (ninguna)')
print('=== 6. Ultimas conexiones al servidor')
print(sh("last -n 15 2>/dev/null | head -15"))
print('LISTO (solo lectura, no se cambio nada)')

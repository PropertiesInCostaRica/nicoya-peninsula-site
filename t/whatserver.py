#!/usr/bin/env python3
# READ ONLY. What is on this server, and what the "git" user (where Daniel's keys are) can reach.
# Never prints passwords. Changes nothing.
import subprocess, os, re
def sh(c, t=60):
    try:
        return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=t).stdout.decode('utf-8', 'replace').strip()
    except subprocess.TimeoutExpired:
        return '(tardo demasiado)'
if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i).'); raise SystemExit
print('1. Sitios web que sirve este servidor:')
print(sh("grep -rhoE '^\\s*(server_name|ServerName|ServerAlias)\\s+[^;]+' /etc/nginx/sites-enabled /etc/apache2/sites-enabled 2>/dev/null | sed 's/^ *//' | sort -u") or '   (ninguno encontrado)')
print('\n2. Programas corriendo (web, base de datos, correo):')
print(sh("ps -eo user,comm --no-headers | sort | uniq -c | sort -rn | grep -iE 'nginx|apache|httpd|gunicorn|uwsgi|python|node|php|mysql|maria|postgres|redis|postfix|exim|celery|supervisor' | head -20"))
print('\n3. Carpetas principales y tamano:')
print(sh("du -sh /home/* /var/www/* /srv/* /opt/* 2>/dev/null | sort -rh | head -20"))
print('\n4. Que hay en la carpeta del usuario git (donde estan las llaves de Daniel):')
print(sh("ls -la /home/git | head -30"))
print(sh("find /home/git -maxdepth 3 -type d -name '*.git' 2>/dev/null | head -20"))
print('   Shell del usuario git: ' + sh("getent passwd git | cut -d: -f7"))
print('\n5. Base de datos que usa el sistema (sin contrasenas):')
for f in sh("grep -rlE \"DATABASES|'HOST'|DB_HOST\" /home /srv /opt /var/www --include=*.py --include=*.env --include=*.php 2>/dev/null | grep -v site-packages | head -8", 120).split('\n'):
    if not f.startswith('/'): continue
    txt = open(f, errors='replace').read()
    hosts = sorted(set(re.findall(r"['\"]HOST['\"]\s*:\s*['\"]([^'\"]+)", txt) + re.findall(r'DB_HOST\s*=\s*([^\s#]+)', txt)))
    names = sorted(set(re.findall(r"['\"]NAME['\"]\s*:\s*['\"]([^'\"]+)", txt)))
    if hosts or names:
        print('   %s -> servidor de base: %s | base: %s' % (f, ', '.join(hosts) or '?', ', '.join(names) or '?'))
print('\n6. Tareas automaticas (cron):')
print(sh("for u in $(cut -d: -f1 /etc/passwd); do crontab -l -u $u 2>/dev/null | grep -v '^#' | grep . | sed \"s/^/   $u: /\"; done; ls /etc/cron.d 2>/dev/null | sed 's/^/   cron.d: /'"))
print('\n7. A quien envia correos el sistema (direcciones en la configuracion):')
print(sh("grep -rhoE '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[a-z]{2,}' /home /srv /opt --include=*.py --include=*.env --include=*.json 2>/dev/null | grep -v -iE 'example|site-packages|noreply@django|\\.png' | sort | uniq -c | sort -rn | head -20", 120))
print('\nLISTO (no se cambio nada)')

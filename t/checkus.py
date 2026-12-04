#!/usr/bin/env python3
# READ ONLY for the .us server (propertiesincostarica.us). Changes nothing.
# Shows who can log in, recent logins, the CRM that received the lead copies, and where it sends things.
import subprocess

def sh(c):
    return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout.decode('utf-8', 'replace').strip()

print('=== 1. Usuarios que pueden entrar al servidor')
print(sh("awk -F: '$7 !~ /(nologin|false|sync|halt|shutdown)$/ {print \"  \"$1\" | \"$6}' /etc/passwd"))

print('\n=== 2. Llaves SSH guardadas (quien puede entrar sin clave)')
print(sh("for f in /root/.ssh/authorized_keys /home/*/.ssh/authorized_keys; do [ -f $f ] && echo \"  $f\" && awk '{print \"     \"$NF}' $f; done") or '  ninguna')

print('\n=== 3. Se puede entrar con clave?')
print('  ' + (sh("sshd -T 2>/dev/null | grep -Ei '^(passwordauthentication|permitrootlogin)'").replace('\n', '\n  ') or 'no se pudo leer'))

print('\n=== 4. Ultimos ingresos')
print(sh("last -a -n 25 2>/dev/null | head -25"))
print(sh("zgrep -h 'Accepted' /var/log/auth.log* 2>/dev/null | awk '{print \"  \"$1,$2,$3,$9,$11}' | tail -25") or '  (sin registro en auth.log)')

print('\n=== 5. Carpetas del CRM')
print(sh("find / -path /proc -prune -o -type d -name crm -print 2>/dev/null | head -10"))
print(sh("find / -path /proc -prune -o -type f -name x.php -path '*crm*' -print 2>/dev/null | head -5"))

print('\n=== 6. Bases de datos y cuantos registros tienen')
dbs = [d for d in sh("mysql -N -e 'SHOW DATABASES' 2>&1").split('\n') if d and d not in ('information_schema', 'performance_schema', 'mysql', 'sys', 'phpmyadmin')]
for db in dbs:
    print('  [' + db + ']')
    print(sh("mysql -N -e \"SELECT CONCAT('     ',table_name,' = ',table_rows) FROM information_schema.tables WHERE table_schema='%s' AND table_rows > 0 ORDER BY table_rows DESC LIMIT 12\" 2>&1" % db))

print('\n=== 7. A donde manda correos o datos el CRM (direcciones y webs dentro del codigo)')
for d in sh("find / -path /proc -prune -o -type d -name crm -print 2>/dev/null | head -3").split('\n'):
    if d:
        print(sh("grep -rhoE '[A-Za-z0-9._%%+-]+@[A-Za-z0-9.-]+\\.[a-z]{2,}' %s --include=*.php 2>/dev/null | sort | uniq -c | sort -rn | head -15" % d))
        print(sh("grep -rhoE 'curl_init\\([^)]*\\)|https?://[A-Za-z0-9./_-]+' %s --include=*.php 2>/dev/null | grep -v propertiesincostarica | sort | uniq -c | sort -rn | head -15" % d))

print('\n=== 8. Tareas automaticas')
print(sh("crontab -l 2>/dev/null; ls /etc/cron.d 2>/dev/null"))
print('\nLISTO (no cambie nada)')

#!/usr/bin/env python3
# 1) Blocks the attacking IP 185.184.68.143 on this server right now.
# 2) READ ONLY: finds the code that sends "New Newsletter Subscriber" emails
#    and shows how it saves to the database, so we can fix it next.
import subprocess, os

def sh(c):
    return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout.decode('utf-8', 'replace').strip()

if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i).'); raise SystemExit

IP = '185.184.68.143'
if sh('iptables -C INPUT -s %s -j DROP 2>&1 && echo YA' % IP).endswith('YA'):
    print('1. La IP %s ya estaba bloqueada.' % IP)
else:
    sh('iptables -I INPUT -s %s -j DROP' % IP)
    ok = sh('iptables -C INPUT -s %s -j DROP 2>&1 && echo OK' % IP)
    print('1. Bloqueo de %s: %s' % (IP, 'LISTO' if ok.endswith('OK') else 'ERROR ' + ok))

print('\n2. Visitas de esa IP hoy en los registros web:')
print(sh("grep -h '%s' /var/log/apache2/*access*.log /var/log/nginx/*access*.log 2>/dev/null | wc -l" % IP))
print(sh("grep -h '%s' /var/log/apache2/*access*.log /var/log/nginx/*access*.log 2>/dev/null | awk '{print $6, $7}' | cut -c1-90 | sort | uniq -c | sort -rn | head -8" % IP))

print('\n3. Codigo que envia el aviso de suscriptor:')
files = sh("grep -rIl --exclude-dir=respaldos --exclude='*.bak*' -e 'New Newsletter Subscriber' -e 'New User Subscribed' /var/www /home /root/apps 2>/dev/null | head -10")
print(files or '(no encontrado)')
for f in [x for x in files.split('\n') if x]:
    print('\n--- ' + f)
    print(sh("grep -nE -i 'insert|select|execute|cursor|query|format\\(|%%s|request\\.|POST|\\$_' '%s' | cut -c1-170 | head -40" % f))
print('\nLISTO')

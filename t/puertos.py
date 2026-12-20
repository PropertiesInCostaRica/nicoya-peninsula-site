#!/usr/bin/env python3
# SOLO LECTURA: que programas escuchan en los puertos abiertos en AWS. No cambia nada.
import subprocess, os, glob
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
P = {'3306':'Base de datos MySQL','8088':'8088','8089':'8089','10000':'Webmin (panel admin)','53':'DNS','21':'FTP','20':'FTP datos','8080':'AdminWeb','22':'SSH'}
print('== Puertos que escuchan hacia afuera ==')
out = sh("ss -tulpnH")
for l in out.splitlines():
    c = l.split()
    if len(c) < 5: continue
    loc = c[4]; port = loc.rsplit(':',1)[-1]
    local_only = loc.startswith('127.') or loc.startswith('[::1]') or loc.startswith('127.0.0.53')
    if local_only: continue
    prog = c[-1] if 'users:' in c[-1] else ''
    try: p = int(port)
    except: continue
    if port in P or 60000 <= p <= 65535 or p in (80,443):
        print('%-6s %-5s %-22s %s %s' % (port, c[0], loc, P.get(port,''), prog[:60]))
print('\n== MySQL: escucha solo local o hacia afuera? ==')
print(sh("grep -rhs '^\\s*bind-address' /etc/mysql/ | sort -u") or '(sin bind-address: escucha en todas)')
print('\n== MySQL: usuarios que pueden entrar desde cualquier lugar (%) ==')
print(sh("mysql -N -e \"SELECT user,host FROM mysql.user WHERE host NOT IN ('localhost','127.0.0.1','::1')\" 2>&1 | head -20") or '(ninguno)')
print('\n== MySQL: intentos de acceso rechazados (log) ==')
print(sh("grep -hs 'Access denied' /var/log/mysql/error.log* 2>/dev/null | wc -l"), 'rechazos en el log')
print(sh("grep -hs 'Access denied' /var/log/mysql/error.log 2>/dev/null | grep -oE \"'@'[0-9.]+'\" | sort | uniq -c | sort -rn | head -8"))
print('\n== Webmin (puerto 10000) instalado? ==')
print(sh("systemctl is-active webmin 2>/dev/null; ls /etc/webmin 2>/dev/null | head -1") or 'no')
if os.path.exists('/var/webmin/miniserv.error'):
    print(sh("grep -ci 'invalid login\\|failed' /var/webmin/miniserv.error"), 'intentos fallidos Webmin')
print('\nLISTO (no se cambio nada)')

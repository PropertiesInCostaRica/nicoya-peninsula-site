#!/usr/bin/env python3
# SOLO LECTURA. Busca "Guzman" / "Arturo" / "Art Guzman" en todas las paginas web
# y en todas las bases de datos del servidor. No cambia nada.
# El informe completo se envia a admin@propertiesincostarica.com.
import subprocess, os

def sh(c):
    return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout.decode('utf-8', 'replace').strip()

if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i).'); raise SystemExit

PAT = 'guzm[aá]n|arturo|art guzman'
out = []
def p(s=''):
    out.append(s)

p('=== 1. Sitios alojados en este servidor (buscando pinilla y otros dominios) ===')
p(sh("grep -rhoiE '^\\s*(ServerName|ServerAlias|server_name)\\s+.*' /etc/apache2/sites-enabled /etc/nginx/sites-enabled 2>/dev/null | sed 's/^ *//' | sort -u | head -80") or '(ninguno)')
p('')
p('Carpetas web:')
p(sh('ls -1 /var/www 2>/dev/null'))
p('')

p('=== 2. Archivos web que mencionan Guzman o Arturo ===')
files = sh("grep -rIliE '%s' /var/www --include='*.htm*' --include='*.php' --include='*.txt' --include='*.xml' --include='*.js' --include='*.json' 2>/dev/null | grep -v '/respaldo' | grep -v '\\.bak' | head -300" % PAT)
flist = [f for f in files.split('\n') if f]
p('Total archivos: %d' % len(flist))
for f in flist:
    p('')
    p('--- ' + f)
    p(sh("grep -noiE '.{0,120}(%s).{0,120}' '%s' | head -6" % (PAT, f)))
p('')

p('=== 3. Bases de datos que mencionan Guzman o Arturo ===')
dbs = [d for d in sh("mysql -N -e 'SHOW DATABASES'").split('\n') if d and d not in ('information_schema', 'performance_schema', 'mysql', 'sys', 'phpmyadmin')]
for db in dbs:
    n = sh("mysqldump --skip-extended-insert --no-create-info '%s' 2>/dev/null | grep -ciE '%s'" % (db, PAT))
    if n in ('', '0'):
        continue
    p('')
    p('######## Base: %s  (%s filas con la palabra)' % (db, n))
    p(sh("mysqldump --skip-extended-insert --no-create-info '%s' 2>/dev/null | grep -iE '%s' | grep -oiE 'INSERT INTO `[^`]+`|.{0,100}(%s).{0,100}' | head -60" % (db, PAT, PAT)))

report = '\n'.join(out)
with open('/root/findart.txt', 'w') as f:
    f.write(report)

mail = 'From: Servidor PCR <forms@propertiesincostarica.com>\nTo: admin@propertiesincostarica.com\nSubject: Informe findart (Guzman/Arturo en sitios PCR)\nContent-Type: text/plain; charset=utf-8\n\n' + report + '\n'
subprocess.run(['/usr/sbin/sendmail', '-t', '-f', 'forms@propertiesincostarica.com'], input=mail.encode('utf-8'))

print('Archivos web con el nombre: %d' % len(flist))
print('Informe completo guardado en /root/findart.txt y enviado a admin@')
print('LISTO (no se cambio nada)')

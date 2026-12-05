#!/usr/bin/env python3
# Installs an email alert to admin@propertiesincostarica.com every time someone logs in
# to this server by SSH (user, IP, time). Uses "optional" so it can never block a login.
# Makes a backup first and prints how to undo.
import os, subprocess, time, shutil, re

PAM = '/etc/pam.d/sshd'
SCRIPT = '/usr/local/bin/pcr-login-alert.sh'
LINE = 'session optional pam_exec.so ' + SCRIPT

def sh(c):
    return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout.decode('utf-8', 'replace').strip()

ALERT = r'''#!/bin/sh
# PCR login alert. Sends an email on every SSH login. Never blocks a login.
[ "$PAM_TYPE" = "open_session" ] || exit 0
(
printf 'From: Servidor PCR <forms@propertiesincostarica.com>\nTo: admin@propertiesincostarica.com\nSubject: ALERTA: ingreso al servidor PCR, usuario %s desde %s\n\nAlguien acaba de entrar al servidor PCR (50.17.231.128).\n\nUsuario: %s\nIP de origen: %s\nFecha y hora (UTC): %s\n\nSu IP habitual es 200.229.6.137.\nSi esta IP no es suya, avise a Luis de inmediato.\n' "$PAM_USER" "$PAM_RHOST" "$PAM_USER" "$PAM_RHOST" "$(date -u '+%Y-%m-%d %H:%M:%S')" | /usr/sbin/sendmail -t -f forms@propertiesincostarica.com
) >/dev/null 2>&1 &
exit 0
'''

if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i). No cambie nada.'); raise SystemExit
if not os.path.exists('/usr/sbin/sendmail'):
    print('ERROR: no hay sendmail en este servidor. No cambie nada.'); raise SystemExit
if not os.path.exists(PAM):
    print('ERROR: no existe ' + PAM + '. No cambie nada.'); raise SystemExit

usepam = sh("sshd -T 2>/dev/null | grep -i '^usepam'")
print('Configuracion SSH: ' + (usepam or 'no se pudo leer'))

# 1. alert script
with open(SCRIPT, 'w') as f:
    f.write(ALERT)
os.chmod(SCRIPT, 0o755)
syntax = sh('sh -n ' + SCRIPT + ' && echo OK')
print('Script de aviso: ' + SCRIPT + ' (revision: ' + syntax + ')')
if syntax != 'OK':
    os.remove(SCRIPT)
    print('ERROR: el script tiene un error, lo quite. No cambie nada mas.'); raise SystemExit

# 2. PAM line, with backup
os.makedirs('/root/respaldos', exist_ok=True)
bk = '/root/respaldos/pam-sshd-' + time.strftime('%Y%m%d-%H%M%S')
shutil.copy2(PAM, bk)
cur = open(PAM).read()
if SCRIPT in cur:
    print('La linea del aviso ya estaba en ' + PAM)
else:
    with open(PAM, 'a') as f:
        f.write('\n# PCR: email alert on every SSH login\n' + LINE + '\n')
    print('Linea agregada a ' + PAM)
print('Respaldo: ' + bk)
print('Linea activa: ' + sh("grep -n 'pcr-login-alert' " + PAM))

# 3. test email now
env = dict(os.environ, PAM_TYPE='open_session', PAM_USER='PRUEBA', PAM_RHOST='prueba de instalacion')
subprocess.run([SCRIPT], env=env)
time.sleep(3)
print('Correo de prueba enviado a admin@ (asunto: "ALERTA: ingreso al servidor PCR, usuario PRUEBA").')
print(sh("tail -n 3 /var/log/mail.log 2>/dev/null | grep -o 'to=<[^>]*>.*status=[a-z]*' | tail -1") or '')

print('\nIMPORTANTE: NO cierre esta ventana todavia.')
print('Abra OTRA ventana de Terminal y conectese de nuevo con su comando de siempre.')
print('Si entra bien y le llega el correo de alerta, todo quedo listo.')
print('Para deshacer: cp ' + bk + ' ' + PAM)
print('LISTO')

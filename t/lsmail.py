#!/usr/bin/env python3
# Listing System: send its emails from an account Mirtha controls instead of pcrlistingsystem@gmail.com.
# Asks for the email and its Google APP PASSWORD (typed here, never shown or saved anywhere else).
# Tests the login first; only if it works it updates .env (backup first) and sends a test email.
import os, re, time, shutil, smtplib, ssl, getpass, subprocess
from email.message import EmailMessage
if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i). No cambie nada.'); raise SystemExit
ENV = '/var/www/html/.env'
user = input('Correo que enviara los emails del Listing System: ').strip()
if not re.match(r'^[^@\s]+@[^@\s]+\.[a-z]{2,}$', user):
    print('Correo no valido. No cambie nada.'); raise SystemExit
pw = getpass.getpass('Contrasena de aplicacion de Google (16 letras, no se ve al escribir): ').replace(' ', '')
print('Probando el inicio de sesion...')
try:
    s = smtplib.SMTP_SSL('smtp.gmail.com', 465, context=ssl.create_default_context(), timeout=30)
    s.login(user, pw)
except Exception as e:
    print('No funciono el inicio de sesion (%s). No cambie nada.' % e.__class__.__name__); raise SystemExit
msg = EmailMessage()
msg['From'] = 'Sistemas de Listado <%s>' % user
msg['To'] = 'admin@propertiesincostarica.com'
msg['Subject'] = 'Prueba: el Listing System ya envia desde %s' % user
msg.set_content('Este es un correo de prueba del Listing System. Desde ahora sus correos salen de %s y ya no de pcrlistingsystem@gmail.com.' % user)
s.send_message(msg); s.quit()
print('Inicio de sesion OK y correo de prueba enviado a admin@.')
t = open(ENV, encoding='utf-8', errors='surrogateescape').read()
bk = '/root/respaldos/ls-env-' + time.strftime('%Y%m%d%H%M')
os.makedirs('/root/respaldos', exist_ok=True)
shutil.copy2(ENV, bk); os.chmod(bk, 0o600)
def setv(t, k, v):
    line = '%s=%s' % (k, v)
    return re.sub(r'(?m)^%s=.*$' % k, lambda m: line, t) if re.search(r'(?m)^%s=' % k, t) else t.rstrip('\n') + '\n' + line + '\n'
for k, v in (('MAIL_MAILER', 'smtp'), ('MAIL_HOST', 'smtp.gmail.com'), ('MAIL_PORT', '465'), ('MAIL_ENCRYPTION', 'ssl'),
             ('MAIL_USERNAME', user), ('MAIL_PASSWORD', pw), ('MAIL_FROM_ADDRESS', user)):
    t = setv(t, k, v)
st = os.stat(ENV)
open(ENV, 'w', encoding='utf-8', errors='surrogateescape').write(t)
os.chown(ENV, st.st_uid, st.st_gid); os.chmod(ENV, st.st_mode & 0o777)
subprocess.run('cd /var/www/html && php artisan config:clear >/dev/null 2>&1; apachectl -k graceful >/dev/null 2>&1', shell=True)
left = 'pcrlistingsystem@gmail.com' in open(ENV).read()
print('Listing System actualizado: ahora envia desde %s' % user)
print('Quedan menciones de pcrlistingsystem@gmail.com en la configuracion: %s' % ('SI, avisar a Claude' if left else 'no'))
print('Respaldo de la configuracion anterior: ' + bk)
print('LISTO')

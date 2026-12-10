# Reenvia /root/brevo-newsletter.csv a admin@ con codificacion base64 correcta (Python 3.5)
import subprocess, hashlib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

P = '/root/brevo-newsletter.csv'
data = open(P, 'rb').read()
print('Archivo:', P, len(data), 'bytes,', data.count(b'\n'), 'lineas, md5', hashlib.md5(data).hexdigest())
print('Primera linea de datos:', data.split(b'\n')[1][:40])

m = MIMEMultipart()
m['From'] = 'forms@propertiesincostarica.com'
m['To'] = 'admin@propertiesincostarica.com'
m['Subject'] = 'Lista newsletter para Brevo (archivo corregido)'
m.attach(MIMEText('Archivo corregido de la lista newsletter. No reenviar.\nmd5 %s\n' % hashlib.md5(data).hexdigest()))
a = MIMEBase('application', 'octet-stream')
a.set_payload(data)
encoders.encode_base64(a)
a.add_header('Content-Disposition', 'attachment', filename='brevo-newsletter-ok.csv')
m.attach(a)
p = subprocess.run(['/usr/sbin/sendmail', '-t', '-f', 'forms@propertiesincostarica.com'], input=m.as_bytes())
print('Enviado a admin@' if p.returncode == 0 else 'No se pudo enviar')

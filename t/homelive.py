# Pone la vista previa como pagina principal. Respaldo del index.html actual en /root/respaldos/
import shutil, time, os
W = '/var/www/propertiesincostarica.com/web'
P = W + '/index-preview.html'
I = W + '/index.html'
if not os.path.exists(P): raise SystemExit('No existe index-preview.html. Corre primero homepreview.py')
os.makedirs('/root/respaldos', exist_ok=True)
B = '/root/respaldos/index-' + time.strftime('%Y%m%d%H%M') + '.html'
shutil.copy2(I, B)
s = open(P, encoding='utf-8').read()
s = s.replace('<meta name="robots" content="noindex,nofollow">\n', '', 1)
assert 'noindex' not in s[:3000]
st = os.stat(I)
open(I, 'w', encoding='utf-8').write(s)
os.chown(I, st.st_uid, st.st_gid)
print('Pagina principal actualizada. Respaldo:', B)
print('Para volver atras: cp', B, I)

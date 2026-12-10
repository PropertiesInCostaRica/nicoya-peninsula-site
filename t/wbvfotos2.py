# Whale Bay Villa: mover la foto mp-terrace (vista de la casita) a la fila de la casita
import re, shutil, time
P = '/var/www/propertiesincostarica.com/web/properties/puntarenas/for_sale/whale-bay-villa.html'
shutil.copy2(P, '/root/respaldos/whale-bay-villa.html-fotos2-' + time.strftime('%Y%m%d%H%M'))
s = open(P, encoding='utf-8', errors='surrogateescape').read()
m = re.search(r'<a href="[^"]*/mp-terrace\.jpg"><img [^>]*></a>', s)
if not m: raise SystemExit('No encontre la foto mp-terrace')
a = m.group(0).replace('covered terrace with lounge and pool view', 'casita terrace with lounge and pool view')
s = s.replace(m.group(0), '', 1)
k = re.search(r'<a href="[^"]*/mp-casita-view\.jpg"><img [^>]*></a>', s)
if not k: raise SystemExit('No encontre la fila de la casita')
s = s[:k.end()] + a + s[k.end():]
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('Listo: la foto de la terraza ahora esta en la fila de la casita')

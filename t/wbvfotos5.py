# Whale Bay Villa: unir la sala con la fila de terraza y cocina (filas de 3, sin foto sola)
import re, shutil, time
P = '/var/www/propertiesincostarica.com/web/properties/puntarenas/for_sale/whale-bay-villa.html'
shutil.copy2(P, '/root/respaldos/whale-bay-villa.html-fotos5-' + time.strftime('%Y%m%d%H%M'))
s = open(P, encoding='utf-8', errors='surrogateescape').read()
def grab(n):
    m = re.search(r'<a href="[^"]*/' + n + r'\.jpg"><img [^>]*></a>', s); return m.group(0)
liv, ter, k1, k2 = grab('mp-living-1'), grab('mp-terrace'), grab('mp-kitchen-1'), grab('mp-kitchen-2')
# quitar la fila que solo tiene la sala
s = re.sub(r'<p class="photo">\n' + re.escape(liv) + r'\n<span class="to_enlarge">[^<]*</span>\n</p>\n', '', s, count=1)
# fila: sala, terraza, cocina (la segunda foto de cocina se quita por parecida)
s = s.replace(ter + k1 + k2, liv + ter + k1, 1)
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('Listo' if s.count('mp-living-1.jpg') == 2 and 'mp-kitchen-2' not in s else 'Revisar')

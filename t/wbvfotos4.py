# Whale Bay Villa: quitar la foto repetida de la sala (mp-living-2)
import re, shutil, time
P = '/var/www/propertiesincostarica.com/web/properties/puntarenas/for_sale/whale-bay-villa.html'
shutil.copy2(P, '/root/respaldos/whale-bay-villa.html-fotos4-' + time.strftime('%Y%m%d%H%M'))
s = open(P, encoding='utf-8', errors='surrogateescape').read()
s2 = re.sub(r'<a href="[^"]*/mp-living-2\.jpg"><img [^>]*></a>', '', s, count=1)
print('Listo: foto repetida de la sala quitada' if s2 != s else 'Ya no estaba')
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(s2)

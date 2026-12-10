# Whale Bay Villa: la foto 11 (sala con sofas blancos) es la casita; la terraza vuelve a la casa principal
import re, shutil, time
P = '/var/www/propertiesincostarica.com/web/properties/puntarenas/for_sale/whale-bay-villa.html'
shutil.copy2(P, '/root/respaldos/whale-bay-villa.html-fotos3-' + time.strftime('%Y%m%d%H%M'))
s = open(P, encoding='utf-8', errors='surrogateescape').read()
def take(name):
    global s
    m = re.search(r'<a href="[^"]*/' + name + r'\.jpg"><img [^>]*></a>', s)
    if not m: raise SystemExit('No encontre ' + name)
    s = s.replace(m.group(0), '', 1)
    return m.group(0)
liv = take('mp-living-view').replace('living room with ocean view', 'casita living room with pool and ocean view')
ter = take('mp-terrace').replace('casita terrace with lounge and pool view', 'covered terrace with lounge and pool view')
k = re.search(r'<a href="[^"]*/mp-casita-view\.jpg"><img [^>]*></a>', s)
s = s[:k.end()] + liv + s[k.end():]
k = re.search(r'<a href="[^"]*/mp-kitchen-1\.jpg"><img [^>]*></a>', s)
s = s[:k.start()] + ter + s[k.start():]
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('Listo: foto 11 en la casita, terraza con la casa principal')

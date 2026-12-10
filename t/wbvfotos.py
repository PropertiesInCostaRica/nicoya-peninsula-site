# Whale Bay Villa: fotos de Matterport para los interiores. Respaldo en /root/respaldos/
import os, re, shutil, time, urllib.request
W = '/var/www/propertiesincostarica.com/web/'
P = W + 'properties/puntarenas/for_sale/whale-bay-villa.html'
D = W + 'properties/Images/whale-bay-villa-2/opt/'
SRC = 'https://www.properties-in-costa-rica.com/t/wbv/'
CDN = 'https://cdn.propertiesincostarica.com/properties/Images/whale-bay-villa-2/opt/'
ALT = {'mp-living-1': 'living room with vaulted beamed ceiling', 'mp-living-2': 'living room open to the terrace',
       'mp-living-view': 'living room with ocean view', 'mp-terrace': 'covered terrace with lounge and pool view',
       'mp-kitchen-1': 'kitchen with granite counters', 'mp-kitchen-2': 'kitchen with stainless steel appliances',
       'mp-bedroom-1': 'main bedroom', 'mp-bedroom-2': 'bedroom with garden view', 'mp-bath': 'bathroom with walk in shower',
       'mp-casita-view': 'casita with view to the pool and the ocean', 'mp-casita-bed': 'casita bedroom'}
st = os.stat(D + 'photo-1.jpg')
os.makedirs(D + 'thumbs', exist_ok=True)
for k in ALT:
    for suf, dest in (('', D + k + '.jpg'), ('-t', D + 'thumbs/' + k + '.jpg')):
        urllib.request.urlretrieve(SRC + k + suf + '.jpg', dest)
        os.chown(dest, st.st_uid, st.st_gid)
print('Fotos copiadas:', len(ALT) * 2)

def a(k):
    return ('<a href="%s%s.jpg"><img src="%sthumbs/%s.jpg" alt="Whale Bay Villa, %s, Villas del Mar, Tango Mar, Costa Rica" width="250" height="187"></a>'
            % (CDN, k, CDN, k, ALT[k]))
def row(ks):
    return '<p class="photo">\n' + ''.join(a(k) for k in ks) + '\n<span class="to_enlarge">Click on the pictures to enlarge</span>\n</p>\n'

os.makedirs('/root/respaldos', exist_ok=True)
shutil.copy2(P, '/root/respaldos/whale-bay-villa.html-fotos-' + time.strftime('%Y%m%d%H%M'))
s = open(P, encoding='utf-8', errors='surrogateescape').read()
if 'mp-living-1' in s: raise SystemExit('Ya estaban las fotos nuevas, no cambie nada')
i = s.find('<p class="photo">\n<a href="' + CDN + 'photo-k1.jpg')
j = s.find('photo-28.jpg', i); j = s.find('</p>', j) + 5
assert i > 0 and j > i, 'no encontre las filas de interiores'
s = s[:i] + row(['mp-living-1', 'mp-living-view', 'mp-living-2']) + row(['mp-terrace', 'mp-kitchen-1', 'mp-kitchen-2']) + row(['mp-bedroom-1', 'mp-bedroom-2', 'mp-bath']) + s[j:]
c = s.find('<p class="photo">\n<a href="' + CDN + 'photo-14.jpg')
assert c > 0, 'no encontre la fila de la casita'
s = s[:c] + row(['mp-casita-view', 'mp-casita-bed']) + s[c:]
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('Pagina actualizada: https://www.propertiesincostarica.com/properties/puntarenas/for_sale/whale-bay-villa.html')

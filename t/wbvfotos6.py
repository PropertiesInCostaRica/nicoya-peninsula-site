# Whale Bay Villa: interiores de la casa principal con las 2 habitaciones y los 2 banos
import os, re, shutil, time, urllib.request
W = '/var/www/propertiesincostarica.com/web/'
P = W + 'properties/puntarenas/for_sale/whale-bay-villa.html'
D = W + 'properties/Images/whale-bay-villa-2/opt/'
CDN = 'https://cdn.propertiesincostarica.com/properties/Images/whale-bay-villa-2/opt/'
st = os.stat(D + 'photo-1.jpg')
for suf, dest in (('', D + 'mp-bath2.jpg'), ('-t', D + 'thumbs/mp-bath2.jpg')):
    urllib.request.urlretrieve('https://www.properties-in-costa-rica.com/t/wbv/mp-bath2' + suf + '.jpg', dest)
    os.chown(dest, st.st_uid, st.st_gid)
shutil.copy2(P, '/root/respaldos/whale-bay-villa.html-fotos6-' + time.strftime('%Y%m%d%H%M'))
s = open(P, encoding='utf-8', errors='surrogateescape').read()
ALT = {'mp-living-1': 'living room with vaulted beamed ceiling', 'mp-terrace': 'covered terrace with lounge and pool view',
       'mp-kitchen-1': 'kitchen with granite counters', 'mp-bedroom-1': 'main bedroom', 'mp-bedroom-2': 'main bedroom with garden view',
       'photo-25': 'second bedroom', 'mp-bath': 'bathroom with walk in shower', 'mp-bath2': 'second bathroom'}
def a(k):
    return ('<a href="%s%s.jpg"><img src="%sthumbs/%s.jpg" alt="Whale Bay Villa, %s, Villas del Mar, Tango Mar, Costa Rica" width="250" height="187"></a>' % (CDN, k, CDN, k, ALT[k]))
def row(ks):
    return '<p class="photo">\n' + ''.join(a(k) for k in ks) + '\n<span class="to_enlarge">Click on the pictures to enlarge</span>\n</p>\n'
i = s.find('<p class="photo">', s.find('Inside, the living room'))
j = s.find('<p class="photo">\n<a href="' + CDN + 'photo-2.jpg')
if i < 0 or j < 0 or j < i: raise SystemExit('No encontre las filas')
j = s.rfind('<p>', i, j) if s.rfind('<p>', i, j) > 0 else j
s = s[:i] + row(['mp-living-1', 'mp-terrace', 'mp-kitchen-1']) + row(['mp-bedroom-1', 'mp-bedroom-2', 'photo-25']) + row(['mp-bath', 'mp-bath2']) + s[j:]
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('Listo: sala, terraza, cocina | 2 habitaciones | 2 banos')

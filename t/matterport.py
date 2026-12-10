# Agrega un tour 3D de Matterport a una pagina de propiedad.
# Uso: python3 matterport.py <pagina relativa> <link de matterport>
# Ej:  python3 matterport.py properties/puntarenas/for_sale/whale-bay-villa.html "https://my.matterport.com/show/?m=XXXX"
import sys, re, shutil, time, os
W = '/var/www/propertiesincostarica.com/web/'
page, url = sys.argv[1], sys.argv[2].strip()
m = re.search(r'm=([A-Za-z0-9]+)', url)
if not m: raise SystemExit('El link no parece de Matterport (debe tener ?m=...)')
src = 'https://my.matterport.com/show/?m=' + m.group(1)
P = W + page
os.makedirs('/root/respaldos', exist_ok=True)
shutil.copy2(P, '/root/respaldos/' + os.path.basename(P) + '-' + time.strftime('%Y%m%d%H%M'))
s = open(P, encoding='utf-8', errors='surrogateescape').read()
if 'my.matterport.com' in s:
    s = re.sub(r'https://my\.matterport\.com/show/\?m=[A-Za-z0-9]+', src, s)
    print('Ya tenia tour 3D: link actualizado')
else:
    i = s.find('<div class="contactus_link">')
    j = s.rfind('<!-- InstanceEndEditable -->', 0, i)
    if j < 0: raise SystemExit('No encontre donde ponerlo')
    tag = ('<h2>3D Virtual Tour:</h2>\n<div style="position:relative;width:100%;padding-top:56.25%;margin:0 0 20px">'
           '<iframe id="virtual-tour" src="' + src + '" style="position:absolute;inset:0;width:100%;height:100%;border:0" '
           'allowfullscreen allow="autoplay; fullscreen; web-share; xr-spatial-tracking;" title="3D virtual tour"></iframe></div>\n')
    s = s[:j] + tag + s[j:]
    print('Tour 3D agregado')
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('https://www.propertiesincostarica.com/' + page)

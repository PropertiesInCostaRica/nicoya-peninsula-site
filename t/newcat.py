#!/usr/bin/env python3
# Pone una pagina de CATEGORIA vieja en el DISENO NUEVO usando otra pagina ya nueva como base.
# Uso: python3 newcat.py <pagina> <base_nueva>
# Ej:  python3 newcat.py homes/sea_side_homes.html homes/ocean_front_homes.html
import re, sys, os, shutil, time
W = '/var/www/propertiesincostarica.com/web/'
def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
if len(sys.argv) < 3: raise SystemExit('Uso: python3 newcat.py <pagina> <base_nueva>')
P = W + sys.argv[1].lstrip('/'); S = W + sys.argv[2].lstrip('/')
t = rd(P); shell = rd(S)
if 'hd--v2' not in shell: raise SystemExit('ERROR: la base no esta en el diseno nuevo. No cambie nada.')
if 'hd--v2' in t: raise SystemExit('YA ESTA EN DISENO NUEVO')
OLD = re.compile(r'<!-- (?:#BeginEditable "|InstanceBeginEditable name=")([^"]+)" -->(.*?)<!-- (?:#EndEditable|InstanceEndEditable) -->', re.S)
r = {k: v for k, v in OLD.findall(t)}
if 'content' not in r: raise SystemExit('SIN REGION content. No cambie nada.')
c = r['content']
# quita la tabla vieja de navegacion del inicio (los enlaces a otras categorias ya estan en el menu nuevo)
c = re.sub(r'^\s*<center>\s*<table.*?</table>\s*</center>\s*(?:<br>\s*)*', '', c, count=1, flags=re.S | re.I)
c = c.replace('<h2 align="center">', '<h2>')
if r.get('banner', '').strip(): c = r['banner'] + c
r['content'] = c
NEW = re.compile(r'(<!-- InstanceBeginEditable name="([^"]+)" -->)(.*?)(<!-- InstanceEndEditable -->)', re.S)
n = NEW.sub(lambda m: m.group(1) + (r[m.group(2)] if m.group(2) in r else m.group(3)) + m.group(4), shell)
B = '/root/respaldos/newcat-' + time.strftime('%Y%m%d%H%M') + '-' + os.path.basename(P)
os.makedirs('/root/respaldos', exist_ok=True); shutil.copy2(P, B)
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(n)
os.system('chown --reference="%s" "%s"; chmod --reference="%s" "%s"' % (S, P, S, P))
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('Propiedades en la pagina:', n.count('<article class="listing">'))
print('Respaldo:', B)
print('Diseno nuevo: https://www.propertiesincostarica.com/' + sys.argv[1].lstrip('/'))
print('LISTO')

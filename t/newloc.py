#!/usr/bin/env python3
# Pone una pagina de ZONA (ej. san-ramon-real-estate.html) en el DISENO NUEVO usando caribbean.html como base.
# Uso: python3 newloc.py pagina.html [mas paginas]
import re, sys, os, shutil, time
W = '/var/www/propertiesincostarica.com/web/'
SHELL = W + 'caribbean.html'
RX = re.compile(r'(<!-- InstanceBeginEditable name="([^"]+)" -->)(.*?)(<!-- InstanceEndEditable -->)', re.S)
def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
shell = rd(SHELL)
if 'hd--v2' not in shell: raise SystemExit('ERROR: caribbean.html no esta en el diseno nuevo. No cambie nada.')
B = '/root/respaldos/newloc-' + time.strftime('%Y%m%d%H%M') + '/'
for a in sys.argv[1:]:
    p = W + a.replace('https://www.propertiesincostarica.com/', '').lstrip('/')
    if not os.path.exists(p): print('NO EXISTE', a); continue
    t = rd(p)
    if 'hd--v2' in t: print('YA ESTA EN DISENO NUEVO', a); continue
    r = {m.group(2): m.group(3) for m in RX.finditer(t)}
    if 'content' not in r: print('SIN REGION content, no la toco', a); continue
    if r.get('banner', '').strip(): r['content'] = r['banner'] + r['content']
    def put(m):
        k = m.group(2)
        return m.group(1) + (r[k] if k in r else m.group(3)) + m.group(4)
    n = RX.sub(put, shell)
    os.makedirs(B + os.path.dirname(p.replace(W, '')), exist_ok=True)
    shutil.copy2(p, B + p.replace(W, ''))
    open(p, 'w', encoding='utf-8', errors='surrogateescape').write(n)
    os.system('chown --reference=%s "%s"; chmod --reference=%s "%s"' % (SHELL, p, SHELL, p))
    print('Diseno nuevo: https://www.propertiesincostarica.com/' + p.replace(W, ''))
print('Respaldo:', B)
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('LISTO')

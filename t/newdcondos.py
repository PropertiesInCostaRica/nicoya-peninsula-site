import re, shutil, time, os
W='/var/www/propertiesincostarica.com/web/'
P=W+'condos.html'; SHELL=W+'beach.html'
def rd(p): return open(p,encoding='utf-8',errors='surrogateescape').read()
def get(s,n):
    a=s.index('<!-- InstanceBeginEditable name="%s" -->'%n); a=s.index('-->',a)+3
    return s[a:s.index('<!-- InstanceEndEditable -->',a)]
def put(s,n,v):
    a=s.index('<!-- InstanceBeginEditable name="%s" -->'%n); a=s.index('-->',a)+3
    e=s.index('<!-- InstanceEndEditable -->',a)
    return s[:a]+v+s[e:]
s=rd(P)
if 'new_site.css' in s: raise SystemExit('condos.html ya tiene el diseno nuevo')
out=rd(SHELL)
for n in ['doctitle','title','content']: out=put(out,n,get(s,n))
old='<p>Beachfront and ocean view homes, condos and lots in Guanacaste, the Nicoya Peninsula, the Central Pacific and the Caribbean.</p>'
new='<p>Condos, apartments and townhouses for sale and for rent in Escaz&uacute;, Santa Ana and the Central Valley, plus beach condos on the Pacific coast.</p>'
if old not in out: raise SystemExit('No encontre el subtitulo del encabezado, no se cambio nada')
out=out.replace(old,new,1)
c=get(out,'content')
if 'condos.html' not in get(out,'doctitle') or 'Condominiums' not in get(out,'title') or c.count('<article')<10:
    raise SystemExit('Algo no se ve bien, no se cambio nada')
os.makedirs('/root/respaldos',exist_ok=True)
shutil.copy(P,'/root/respaldos/condos.html-'+time.strftime('%Y%m%d-%H%M%S'))
open(P,'w',encoding='utf-8',errors='surrogateescape').write(out)
print('Propiedades en la pagina:',c.count('<article'))
print('LISTO: https://www.propertiesincostarica.com/condos.html con el diseno nuevo')

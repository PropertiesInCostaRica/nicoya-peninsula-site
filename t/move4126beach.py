import re, shutil, time
p='/var/www/propertiesincostarica.com/web/beach.html'
s=open(p,encoding='utf-8',errors='surrogateescape').read()
shutil.copy(p,p+'.bak_move4126_'+time.strftime('%Y%m%d%H%M'))
arts=list(re.finditer(r'<article\b[^>]*>.*?</article>',s,re.S))
cb=[m for m in arts if 'catalinasvilla' in m.group(0)]
if len(cb)!=1: raise SystemExit('No encontre Casa Blanca (encontre %d)'%len(cb))
blk=cb[0].group(0)
s2=s[:cb[0].start()]+s[cb[0].end():]
arts2=list(re.finditer(r'<article\b[^>]*>.*?</article>',s2,re.S))
sold=[m for m in arts2 if 'class="sold"' in m.group(0)]
if not sold: raise SystemExit('No encontre propiedades vendidas')
i=sold[0].start()
s2=s2[:i]+blk+'\n'+s2[i:]
open(p,'w',encoding='utf-8',errors='surrogateescape').write(s2)
arts3=list(re.finditer(r'<article\b[^>]*>.*?</article>',s2,re.S))
pos=[k for k,m in enumerate(arts3) if 'catalinasvilla' in m.group(0)][0]
print('Casa Blanca movida a la posicion',pos+1,'de',len(arts3),'(justo antes de las vendidas)')
print('LISTO')

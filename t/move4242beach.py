import re, shutil, time
p='/var/www/propertiesincostarica.com/web/beach.html'
s=open(p,encoding='utf-8',errors='surrogateescape').read()
shutil.copy(p,p+'.bak_move4242_'+time.strftime('%Y%m%d%H%M'))
R=r'<article\b[^>]*>.*?</article>'
arts=list(re.finditer(R,s,re.S))
m=[a for a in arts if 'modern-tropical-pool-home' in a.group(0)]
if len(m)!=1: raise SystemExit('No encontre #4242 (encontre %d)'%len(m))
blk=m[0].group(0)
s2=s[:m[0].start()]+s[m[0].end():]
first=re.search(R,s2,re.S)
s2=s2[:first.start()]+blk+'\n'+s2[first.start():]
open(p,'w',encoding='utf-8',errors='surrogateescape').write(s2)
arts3=list(re.finditer(R,s2,re.S))
pos=[k for k,a in enumerate(arts3) if 'modern-tropical-pool-home' in a.group(0)][0]
print('#4242 movida a la posicion',pos+1,'(justo despues de Whale Bay y Casa Leon)')
print('LISTO')

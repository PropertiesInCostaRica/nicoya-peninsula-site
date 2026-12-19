import re, shutil, time
p='/var/www/propertiesincostarica.com/web/beach.html'
s=open(p,encoding='utf-8',errors='surrogateescape').read()
shutil.copy(p,p+'.bak_fix4242_'+time.strftime('%Y%m%d%H%M'))
R=r'<article\b[^>]*>.*?</article>'
m=[a for a in re.finditer(R,s,re.S) if 'modern-tropical-pool-home' in a.group(0)]
if len(m)!=1: raise SystemExit('No encontre #4242 (encontre %d)'%len(m))
blk=m[0].group(0)
s=s[:m[0].start()]+s[m[0].end():]
i=s.find('featured_listing')
if i<0: raise SystemExit('No encontre la seccion de exclusivas')
j=s.find('</section>',i)
k=re.compile(R,re.S).search(s,j)
s=s[:k.start()]+blk+'\n'+s[k.start():]
open(p,'w',encoding='utf-8',errors='surrogateescape').write(s)
sec=s[i:s.find('</section>',i)]
print('En exclusivas ahora:', ', '.join(x for x in ['whale-bay-villa','ocean-setting','modern-tropical-pool-home'] if x in sec))
print('#4242 quedo como primera propiedad despues de las exclusivas')
print('LISTO')

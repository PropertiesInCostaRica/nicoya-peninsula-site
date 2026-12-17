#!/usr/bin/env python3
# Cambia el precio de #4166 (half-villa) de US$325,000 a US$310,000 solo en su bloque, en las paginas de secciones
import re, shutil, os
W='/var/www/propertiesincostarica.com/web/'
FS=['nicoya_peninsula_real_estate-nuevo.html','tambor_real_estate.html','golf_marina-nuevo.html','golf_marina.html',
'beach/homes_condos.html','beach/homes_condos-nuevo.html','beach.html','tambor_real_estate-nuevo.html','nicoya_peninsula_real_estate.html']
pat=re.compile(r'(half-villa\.html(?:(?!</article>|<article|half-villa\.html).){0,4000}?)US\$325,000',re.S)
tot=0
for f in FS:
    p=W+f
    if not os.path.exists(p): print('NO EXISTE',f); continue
    s=open(p,encoding='utf-8',errors='surrogateescape').read()
    n,c=pat.subn(r'\1US$310,000',s)
    if c:
        shutil.copy2(p,p+'.bak4166')
        open(p,'w',encoding='utf-8',errors='surrogateescape').write(n)
    tot+=c
    print(f, 'cambios:', c)
print('TOTAL', tot, 'LISTO')

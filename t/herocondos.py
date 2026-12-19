import re, shutil, time, os
P='/var/www/propertiesincostarica.com/web/condos.html'
s=open(P,encoding='utf-8',errors='surrogateescape').read()
a=s.index('<section class="sp-hero"'); b=s.index('<picture>',a); e=s.index('</picture>',b)+10
if 'title-bg' not in s[b:e]: raise SystemExit('La foto ya fue cambiada, no se hizo nada')
new='<picture>\n    <img src="https://cdn.propertiesincostarica.com/properties/Images/exceptional-landscaping-condo-across-from-the-beach/opt/2.jpg" alt="Condominium pool and residential towers in Costa Rica" width="1422" height="800" fetchpriority="high" decoding="async">\n  </picture>'
os.makedirs('/root/respaldos',exist_ok=True)
shutil.copy(P,'/root/respaldos/condos.html-'+time.strftime('%Y%m%d-%H%M%S'))
open(P,'w',encoding='utf-8',errors='surrogateescape').write(s[:b]+new+s[e:])
print('LISTO: foto de condominio en el encabezado de condos.html')

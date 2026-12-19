import re, shutil, time, html
W='/var/www/propertiesincostarica.com/web/'
J={
 'ocean_view_properties.htm':('Ocean View Properties for Sale in Costa Rica | Homes, Lots and Condos | PCR',
   'Ocean view homes, condos, lots and estates for sale in Costa Rica, from the Nicoya Peninsula and Guanacaste to the Central and Southern Pacific. Photos, prices and local agents.'),
 'homes/ocean_front_homes.html':('Oceanfront and Beachfront Homes for Sale in Costa Rica | PCR',
   'Oceanfront and beachfront homes for sale in Costa Rica, steps from the sand on the Pacific and Caribbean coasts. See photos, prices and details, and talk to a local agent.'),
}
for f,(t,d) in J.items():
    p=W+f; s=open(p,encoding='utf-8',errors='surrogateescape').read()
    shutil.copy(p,p+'.bak_titles_'+time.strftime('%Y%m%d%H%M'))
    te=html.escape(t,quote=False); de=html.escape(d,quote=True)
    s,n1=re.subn(r'<title>.*?</title>','<title>'+te+'</title>',s,count=1,flags=re.S|re.I)
    s,n2=re.subn(r'(<meta\s+name=["\']description["\']\s+content=["\'])[^"\']*(["\'])',lambda m:m.group(1)+de+m.group(2),s,count=1,flags=re.I)
    s,n3=re.subn(r'(<meta\s+(?:property|name)=["\']og:title["\']\s+content=["\'])[^"\']*(["\'])',lambda m:m.group(1)+te+m.group(2),s,flags=re.I)
    s,n4=re.subn(r'(<meta\s+(?:property|name)=["\']og:description["\']\s+content=["\'])[^"\']*(["\'])',lambda m:m.group(1)+de+m.group(2),s,flags=re.I)
    open(p,'w',encoding='utf-8',errors='surrogateescape').write(s)
    print(f,'title',n1,'desc',n2,'og',n3,n4)
print('LISTO')

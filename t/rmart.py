import re, shutil, time
W='/var/www/propertiesincostarica.com/web/'
total=0
for f in ['testimonials.html']:
    p=W+f; s=open(p,encoding='utf-8',errors='surrogateescape').read()
    shutil.copy(p,p+'.bak_art_'+time.strftime('%Y%m%d%H%M'))
    # Rushton: keep testimonial, drop Arturo's name
    s=s.replace('I heartily recommend Arturo and his company.','I heartily recommend this company.')
    m=re.search(r'<table[^>]*class="testimon"[^>]*>.*?</table>',s,re.S)
    tb=m.group(0); n=0
    def r(x):
        global n
        txt=re.sub(r'<[^>]+>',' ',x.group(0)).replace('Luis Arturo Zaldivar','')
        if re.search(r'Arturo|Guzman|\bArt\b',txt):
            n+=1; print('QUITADO:',re.sub(r'\s+',' ',txt).strip()[-50:]); return ''
        return x.group(0)
    tb2=re.sub(r'<tr\b.*?</tr>',r,tb,flags=re.S)
    s=s.replace(tb,tb2)
    open(p,'w',encoding='utf-8',errors='surrogateescape').write(s)
    left=len(re.findall(r'<tr\b',tb2)); total+=n
    print(f,'quitados',n,'quedan',left)
print('LISTO')

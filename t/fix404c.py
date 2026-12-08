import http.client,ssl,urllib.parse,shutil,time,os
H="www.propertiesincostarica.com"
HT="/var/www/propertiesincostarica.com/web/.htaccess"
B="https://"+H
BLOCK="""
# --- fix404c (Claude) 2026-12: paginas rotas de Search Console ---
RewriteCond %{REQUEST_FILENAME} !-f
RewriteRule ^properties/escazu/(?:properties/)?los_suenos_real_estate\\.html?$ """+B+"""/los_suenos/index.html [R=301,L,NC]
RewriteCond %{REQUEST_FILENAME} !-f
RewriteCond %{DOCUMENT_ROOT}/$1 -f
RewriteRule ^properties/escazu/(?:properties/)?(.+)$ """+B+"""/$1 [R=301,L]
RewriteRule ^nicoya_peninsula\\.html$ """+B+"""/nicoya_peninsula_real_estate.html [R=301,L,NC]
RewriteRule ^alquileres_vacacionales\\.html$ """+B+"""/espanol/alquileres_vacacionales.html [R=301,L,NC]
RewriteRule ^propiedades_de_lujo\\.html$ """+B+"""/espanol/propiedades_de_lujo.html [R=301,L,NC]
RewriteRule ^nuestra\\.html?$ """+B+"""/espanol/nuestra.htm [R=301,L,NC]
RewriteRule ^properties/breathtaking_mountain_estate\\.html$ """+B+"""/mountain.html [R=301,L,NC]
RewriteCond %{REQUEST_FILENAME} !-f
RewriteRule ^about_us\\.html?$ """+B+"""/our.html [R=301,L,NC]
# --- fix404c fin ---
"""
TEST=["/properties/escazu/list_your_properties.html","/properties/escazu/luxury_estates_in_costa_rica.html","/properties/escazu/homes.html",
"/properties/escazu/flamingo_real_estate.html","/properties/escazu/dominical-real-estate.html","/properties/escazu/golf_residences.htm",
"/properties/escazu/palmares-real-estate.html","/properties/escazu/homes/ocean_front_homes.html","/properties/escazu/turrialba.html",
"/properties/escazu/ocean_view_properties.htm","/properties/escazu/testimonials.html","/properties/escazu/manuel_antonio_real_estate.html",
"/nicoya_peninsula.html","/alquileres_vacacionales.html","/properties/escazu/invest/bars_and_restaurants.html",
"/properties/escazu/homes/ocean_view_homes.html","/properties/escazu/mountain.html","/properties/escazu/properties/los_suenos_real_estate.htm",
"/properties/breathtaking_mountain_estate.html","/propiedades_de_lujo.html","/nuestra.htm","/about_us.html"]
GOOD=["/","/beach.html","/properties/caribe/for-sale/cahuita-lots.html","/properties/escazu/for_sale/region_and_price/index.html","/blog/","/our.html"]
ctx=ssl._create_unverified_context()
def get(p):
    c=http.client.HTTPSConnection(H,443,context=ctx,timeout=20)
    c.request("GET",p,headers={"User-Agent":"Mozilla/5.0 PCRcheck"}); r=c.getresponse(); r.read(); return r.status,r.getheader("Location")
def final(p):
    for i in range(6):
        s,loc=get(p)
        if s in (301,302) and loc:
            u=urllib.parse.urlparse(loc)
            if u.netloc and u.netloc!=H: return s,loc
            p=u.path+("?"+u.query if u.query else ""); continue
        return s,p
    return 0,p
s=open(HT).read()
bk=None
if "fix404c (Claude)" in s:
    print("Ya estaba aplicado.")
else:
    bk="/root/respaldos/htaccess-fix404c-"+time.strftime("%Y%m%d%H%M")
    os.makedirs("/root/respaldos",exist_ok=True); shutil.copy2(HT,bk); print("Respaldo:",bk)
    k="RewriteEngine On\n"; i=s.find(k)
    if i<0: print("No encontre RewriteEngine On, no cambio nada"); raise SystemExit
    s=s[:i+len(k)]+BLOCK+s[i+len(k):]
    open(HT,"w").write(s)
time.sleep(1)
bad=0
for p in GOOD:
    st,f=final(p)
    if st!=200: bad+=1; print("PROBLEMA pagina normal",p,st)
if bad:
    if bk: print("Revirtiendo por seguridad"); shutil.copy2(bk,HT); print("LISTO"); raise SystemExit
ok=0
for p in TEST:
    st,f=final(p)
    print(("OK " if st==200 else "MAL ")+str(st),p,"->",f); ok+=(st==200)
print("Arregladas %d de %d"%(ok,len(TEST)))
print("LISTO")

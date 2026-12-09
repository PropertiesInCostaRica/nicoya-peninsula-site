import os,re,glob,shutil,time,subprocess,http.client,ssl
MAIN="/var/www/propertiesincostarica.com/web"
APP="/mnt/www/app.propertiesincostarica.com/web"
def run(c): return subprocess.run(["bash","-c",c],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,timeout=300).stdout
ctx=ssl._create_unverified_context()
def get(host,p):
    k=http.client.HTTPSConnection(host,443,context=ctx,timeout=20);k.request("GET",p);r=k.getresponse();b=r.read().decode("utf-8","ignore");return r.status,r.getheader("Location"),b
TXT=run("grep -rlI 'founded in 1999 by' "+MAIN+" --include=*.html --include=*.htm --include=*.dwt --include='*OLD*' 2>/dev/null").split()
TXT=[f for f in TXT if os.path.isfile(f)]
LINKS=[f for f in run("grep -rlI 'real_estate_professional_arturo_guzman' "+MAIN+" --include=*.html --include=*.htm 2>/dev/null").split() if not f.endswith("real_estate_professional_arturo_guzman.html")]
print("== 1. Paginas con 'founded in 1999 by' (se cambia a 'co-founded in 1999 by Mirtha Gomez and Arturo Guzman') ==")
for f in TXT: print(" ",f.replace(MAIN,""))
print("\n== 2. Pagina biografia de Art: /real_estate_professional_arturo_guzman.html -> se redirige a /our.html ==")
print("   Paginas que la enlazan (se quita solo el enlace):")
for f in LINKS: print(" ",f.replace(MAIN,""))
print("\n== 3. Sitio app.propertiesincostarica.com ==")
print("   carpeta existe:",os.path.isdir(APP))
print("   archivos que mencionan Guzman:",run("grep -rlI -i 'guzman' "+APP+" 2>/dev/null | head -20").replace(APP,"") or "ninguno")
r=input("\nHacer los cambios 1, 2 y 3? Escriba si y Enter: ").strip().lower()
if r not in ("si","sí","s"): print("No se cambio nada. LISTO"); raise SystemExit
bk="/root/respaldos/sinart-"+time.strftime("%Y%m%d%H%M")
def save(f):
    d=bk+f; os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy2(f,d)
for f in TXT:
    s=open(f,errors="ignore").read(); o=s
    s=re.sub(r'founded in 1999 by\s*(?:<a[^>]*>)?\s*Arturo\s+Guzman\s*(?:</a>)?',"co-founded in 1999 by Mirtha Gomez and Arturo Guzman",s)
    s=re.sub(r'Arturo Guzman\s*,\s*a\s+(?:<a[^>]*>)?\s*visionary.*?market\s+in\s+Costa\s+Rica\s*\.',"Arturo Guzman.",s,flags=re.S|re.I)
    s=re.sub(r"(?:Arturo|Art)'s\s+and\s+the\s+Company's","the Company's",s)
    if s!=o: save(f); open(f,"w").write(s); print("Cambiado:",f.replace(MAIN,""))
for f in LINKS:
    s=open(f,errors="ignore").read(); o=s
    s=re.sub(r'<a[^>]*real_estate_professional_arturo_guzman[^>]*>(.*?)</a>',r'\1',s,flags=re.S|re.I)
    if s!=o: save(f); open(f,"w").write(s); print("Enlace quitado:",f.replace(MAIN,""))
HT=MAIN+"/.htaccess"; s=open(HT).read()
if "sinart (Claude)" not in s:
    save(HT); k="RewriteEngine On\n"; i=s.find(k)
    blk="# --- sinart (Claude) ---\nRewriteRule ^real_estate_professional_arturo_guzman\\.html$ https://www.propertiesincostarica.com/our.html [R=301,L,NC]\n"
    s=s[:i+len(k)]+blk+s[i+len(k):]; open(HT,"w").write(s)
if os.path.isdir(APP):
    AH=APP+"/.htaccess"
    if os.path.exists(AH): save(AH); a=open(AH).read()
    else: a=""
    if "sinart (Claude)" not in a:
        a+="\n# sinart (Claude)\nRedirect 301 /about.html https://www.propertiesincostarica.com/our.html\n"
        open(AH,"w").write(a)
        st=os.stat(APP); os.chown(AH,st.st_uid,st.st_gid)
time.sleep(1)
print("\n== Verificacion ==")
for host,p,want in [("www.propertiesincostarica.com","/",200),("www.propertiesincostarica.com","/our.html",200),("www.propertiesincostarica.com","/properties/our.html",200),("www.propertiesincostarica.com","/real_estate_professional_arturo_guzman.html",301),("www.propertiesincostarica.com","/testimonials.html",200),("app.propertiesincostarica.com","/about.html",301)]:
    try:
        st,loc,b=get(host,p)
        print(("OK " if st==want else "REVISAR ")+host+p,st,loc or "","| menciona Guzman:" ,"si" if "Guzman" in b else "no")
    except Exception as e: print("REVISAR",host+p,e)
print("Respaldo de todo lo cambiado:",bk)
print("LISTO")

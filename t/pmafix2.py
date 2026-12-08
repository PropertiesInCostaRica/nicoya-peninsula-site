import subprocess,os,re,shutil,time,http.client,ssl
def run(c): return subprocess.run(["bash","-c",c],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,timeout=120)
print("== Donde esta configurado /phpmyadmin ==")
hits=run("grep -rnis 'alias[[:space:]]\\+/phpmyadmin' /etc/apache2/ 2>/dev/null").stdout.strip()
print(hits or "no encontrado")
tgt=re.findall(r'[Aa]lias\s+/phpmyadmin\S*\s+"?([^"\s]+)',hits)
for t in set(tgt):
    print("Carpeta servida:",t,"existe:",os.path.exists(t))
    c=os.path.join(t,"config.inc.php")
    if os.path.exists(c):
        s=open(c,errors="ignore").read()
        print("  config.inc.php con contrasena escrita:","SI" if re.search(r"\['password'\]\s*=\s*'[^']+'",s) else "no")
for c in ["/etc/phpmyadmin/config-db.php","/etc/phpmyadmin/config.inc.php"]:
    print(c,"existe" if os.path.exists(c) else "no","(esta fuera de la web)")
ctx=ssl._create_unverified_context()
def code(p):
    k=http.client.HTTPSConnection("www.propertiesincostarica.com",443,context=ctx,timeout=20);k.request("GET",p);r=k.getresponse();r.read();return r.status
print("Hoy /phpmyadmin/ responde:",code("/phpmyadmin/"))
if not hits: print("LISTO"); raise SystemExit
r=input("\nApagar /phpmyadmin en la web? Escriba si y Enter: ").strip().lower()
if r not in ("si","sí","s"): print("No se cambio nada. LISTO"); raise SystemExit
if os.path.exists("/etc/apache2/conf-enabled/phpmyadmin.conf"):
    print(run("a2disconf phpmyadmin").stdout); undo="a2enconf phpmyadmin && systemctl reload apache2"
else:
    f=hits.split(":")[0]; bk="/root/respaldos/"+os.path.basename(f)+"-"+time.strftime("%Y%m%d%H%M")
    os.makedirs("/root/respaldos",exist_ok=True); shutil.copy2(f,bk)
    s=open(f).read(); s=re.sub(r'(?im)^(\s*)(alias\s+/phpmyadmin)',r'\1# \2',s); open(f,"w").write(s)
    undo="cp "+bk+" "+f+" && systemctl reload apache2"
t=run("apache2ctl configtest")
print(t.stdout.strip())
if "Syntax OK" not in t.stdout:
    print("Algo no quedo bien, deshaciendo"); print(run(undo).stdout); print("LISTO"); raise SystemExit
run("systemctl reload apache2"); time.sleep(2)
print("Ahora /phpmyadmin/ responde:",code("/phpmyadmin/"),"(debe ser 404)")
print("Portada:",code("/"),"(debe ser 200)")
print("Para deshacer:",undo)
print("LISTO")

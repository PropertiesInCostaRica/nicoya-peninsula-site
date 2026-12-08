import os,re,shutil,time,http.client,ssl
W="/var/www/propertiesincostarica.com/web"
P=os.path.join(W,"phpmyadmin")
print("Carpeta:",os.path.realpath(P),"existe:",os.path.isdir(P))
if not os.path.isdir(P):
    print("No existe, nada que hacer. LISTO"); raise SystemExit
for f in ["config.inc.php","config","setup"]:
    q=os.path.join(P,f); print(" ",f,"existe" if os.path.exists(q) else "no")
c=os.path.join(P,"config.inc.php")
if os.path.exists(c):
    t=open(c,errors="ignore").read()
    print("  config.inc.php tiene contrasena escrita:", "SI" if re.search(r"\['password'\]\s*=\s*'[^']+'",t) else "no")
    print("  config.inc.php tiene blowfish_secret:", "SI" if "blowfish_secret" in t else "no")
ctx=ssl._create_unverified_context()
def code(p):
    k=http.client.HTTPSConnection("www.propertiesincostarica.com",443,context=ctx,timeout=20);k.request("GET",p);r=k.getresponse();b=r.read(300);return r.status,b[:40]
print("Desde internet /phpmyadmin/ :",code("/phpmyadmin/"))
print("Desde internet /phpmyadmin/config.inc.php :",code("/phpmyadmin/config.inc.php")[0])
r=input("\nSacar la carpeta phpmyadmin del sitio web (se guarda en /root/respaldos)? Escriba si y Enter: ").strip().lower()
if r in ("si","sí","s"):
    os.makedirs("/root/respaldos",exist_ok=True)
    d="/root/respaldos/phpmyadmin-web-"+time.strftime("%Y%m%d%H%M")
    shutil.move(P,d); print("Movida a",d)
    print("Ahora /phpmyadmin/ responde:",code("/phpmyadmin/")[0],"(debe ser 404 o redirigir)")
    print("Portada:",code("/")[0])
    print("Para deshacer: mv",d,P)
else: print("No se cambio nada.")
print("LISTO")

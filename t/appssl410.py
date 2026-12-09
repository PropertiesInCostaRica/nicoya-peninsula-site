import subprocess,os,re,time,http.client,ssl
def run(c): return subprocess.run(["bash","-c",c],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,timeout=120).stdout
APP="/mnt/www/app.propertiesincostarica.com/web"
src=run("grep -lsi 'artguzmancostarica.com' /etc/apache2/sites-enabled/* | head -1").strip()
print("vhost de Art (usado por defecto en https):",src)
t=open(src).read()
m=re.search(r'<VirtualHost\s+([^>]+:443)>(.*?)</VirtualHost>',t,re.S)
if not m: print("No encontre bloque 443, no cambio nada. LISTO"); raise SystemExit
addr=m.group(1); blk=m.group(2)
m80=re.search(r'<VirtualHost\s+([^>]+:80)>',t)
addr80=m80.group(1) if m80 else "*:80"
print("Direccion http:",addr80)
cf=re.search(r'^\s*SSLCertificateFile\s+(\S+)',blk,re.M); kf=re.search(r'^\s*SSLCertificateKeyFile\s+(\S+)',blk,re.M)
if not (cf and kf): print("No encontre certificado, no cambio nada. LISTO"); raise SystemExit
print("Direccion:",addr,"| cert:",cf.group(1))
if not os.path.exists(APP+"/.htaccess") or "appgone" not in open(APP+"/.htaccess").read():
    print("Primero corra appgone.py (falta el cierre del sitio app). LISTO"); raise SystemExit
r=input("Hacer que app.propertiesincostarica.com (http y https) diga 'ya no existe'? Escriba si y Enter: ").strip().lower()
if r not in ("si","sí","s"): print("No se cambio nada. LISTO"); raise SystemExit
conf="/etc/apache2/sites-available/000-app-gone.conf"
open(conf,"w").write("""# appgone (Claude) 2026-12: app.propertiesincostarica.com ya no existe
<VirtualHost %s>
    ServerName app.propertiesincostarica.com
    DocumentRoot %s
    <Directory %s>
        AllowOverride All
        Require all granted
    </Directory>
</VirtualHost>
<VirtualHost %s>
    ServerName app.propertiesincostarica.com
    DocumentRoot %s
    SSLEngine on
    SSLCertificateFile %s
    SSLCertificateKeyFile %s
    <Directory %s>
        AllowOverride All
        Require all granted
    </Directory>
</VirtualHost>
""" % (addr80,APP,APP,addr,APP,cf.group(1),kf.group(1),APP))
print(run("a2ensite 000-app-gone"))
ct=run("apache2ctl configtest"); print(ct.strip())
if "Syntax OK" not in ct:
    print("Deshaciendo"); print(run("a2dissite 000-app-gone; rm -f "+conf)); print("LISTO"); raise SystemExit
run("systemctl reload apache2"); time.sleep(2)
ctx=ssl._create_unverified_context()
def g(h,p,s=True):
    k=(http.client.HTTPSConnection(h,443,context=ctx,timeout=15) if s else http.client.HTTPConnection(h,80,timeout=15));k.request("GET",p);r=k.getresponse();r.read();return r.status
res=[("http app /about.html",g("app.propertiesincostarica.com","/about.html",False),410),("http archivo Google",g("app.propertiesincostarica.com","/google595fb7d427752b21.html",False),200),("https app /about.html",g("app.propertiesincostarica.com","/about.html"),410),("https app /",g("app.propertiesincostarica.com","/"),410),
     ("https www portada",g("www.propertiesincostarica.com","/"),200),("https artguzmancostarica.com",g("artguzmancostarica.com","/"),200)]
bad=False
for n,s,w in res:
    print(("OK " if s==w else "REVISAR ")+n,s,"(esperado %d)"%w)
    if n.startswith("https www") and s!=200: bad=True
if bad:
    print("La portada fallo, deshaciendo"); run("a2dissite 000-app-gone; systemctl reload apache2")
print("Para deshacer: a2dissite 000-app-gone && systemctl reload apache2")
print("LISTO")

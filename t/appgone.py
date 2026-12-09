import os,shutil,time,http.client
APP="/mnt/www/app.propertiesincostarica.com/web"
V="google595fb7d427752b21.html"
def get(p):
    k=http.client.HTTPConnection("app.propertiesincostarica.com",80,timeout=15);k.request("GET",p);r=k.getresponse();b=r.read(200).decode("utf-8","ignore");return r.status,b
print("Antes: / ->",get("/")[0],"  /about.html ->",get("/about.html")[0])
r=input("Cerrar app.propertiesincostarica.com (responde 'ya no existe') y poner archivo de Google? Escriba si y Enter: ").strip().lower()
if r not in ("si","sí","s"): print("No se cambio nada. LISTO"); raise SystemExit
bk="/root/respaldos/app-web-"+time.strftime("%Y%m%d%H%M"); shutil.copytree(APP,bk,symlinks=True); print("Respaldo:",bk)
st=os.stat(APP)
open(os.path.join(APP,V),"w").write("google-site-verification: "+V)
open(os.path.join(APP,".htaccess"),"w").write("# appgone (Claude) 2026-12: este sitio ya no existe\nRewriteEngine On\nRewriteCond %{REQUEST_URI} !^/"+V.replace(".","\\.")+"$\nRewriteRule ^ - [G,L]\n")
for f in [V,".htaccess"]:
    p=os.path.join(APP,f); os.chown(p,st.st_uid,st.st_gid); os.chmod(p,0o644)
time.sleep(1)
a=get("/"); b=get("/about.html"); c=get("/"+V)
print("Despues: / ->",a[0],"(debe ser 410)")
print("         /about.html ->",b[0],"(debe ser 410)")
print("         archivo Google ->",c[0],c[1].strip(),"(debe ser 200)")
print("Para deshacer: rm -rf",APP,"&& cp -a",bk,APP)
print("LISTO")

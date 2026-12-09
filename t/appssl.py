import subprocess,http.client,ssl
def run(c): return subprocess.run(["bash","-c",c],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,timeout=300).stdout
print("== Sitio que Apache usa por defecto en https (puerto 443) ==")
print(run("apache2ctl -S 2>/dev/null | grep -A3 ':443' | head -8"))
print("== about.html con 'Arturo Guzman' en el servidor ==")
print(run("grep -lsI 'Arturo Guzman' /var/www/*/web/about.html /mnt/www/*/web/about.html /var/www/clients/client1/*/web/about.html 2>/dev/null | head"))
ctx=ssl._create_unverified_context()
k=http.client.HTTPSConnection("app.propertiesincostarica.com",443,context=ctx,timeout=15);k.request("GET","/about.html");r=k.getresponse();b=r.read().decode("utf-8","ignore")
import re
t=re.search(r"<title>(.*?)</title>",b,re.S|re.I)
print("https app/about.html ->",r.status,"titulo:",t.group(1).strip() if t else "?")
print("LISTO (no se cambio nada)")

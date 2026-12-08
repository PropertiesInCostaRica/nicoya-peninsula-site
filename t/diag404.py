import subprocess,http.client,ssl
def run(c):
    return subprocess.run(["bash","-c",c],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,timeout=60).stdout
HT="/var/www/propertiesincostarica.com/web/.htaccess"
print("== ruta real ==");print(run("readlink -f "+HT+"; ls -la "+HT))
print("== donde quedo el bloque ==");print(run("grep -n 'fix404b\\|RewriteEngine' "+HT+" | head"))
print(run("n=$(grep -n 'fix404b (Claude)' "+HT+" | head -1 | cut -d: -f1); sed -n \"$((n-6)),$((n+3))p\" "+HT))
print("== servidor web ==");print(run("ss -ltnp | grep -E ':80 |:443 ' | head"))
print(run("grep -rl 'propertiesincostarica.com' /etc/apache2/sites-enabled /etc/nginx/sites-enabled 2>/dev/null | head"))
print(run("grep -rhn 'DocumentRoot\\|AllowOverride\\|root \\|proxy_pass' $(grep -rl 'www.propertiesincostarica.com' /etc/apache2/sites-enabled /etc/nginx/sites-enabled 2>/dev/null) 2>/dev/null | head -20"))
ctx=ssl._create_unverified_context()
for p in ["/caribbean.htm","/nicoya_peninsula.html","/about"]:
    c=http.client.HTTPSConnection("www.propertiesincostarica.com",443,context=ctx,timeout=20);c.request("GET",p);r=c.getresponse();r.read()
    print("PRUEBA",p,r.status,r.getheader("Location"),r.getheader("Server"))
print("LISTO")

import subprocess,http.client,ssl
def run(c): return subprocess.run(["bash","-c",c],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,timeout=120).stdout
V=run("ls /etc/apache2/sites-enabled/ | grep -i '^.*app.propertiesincostarica'").strip()
print("== vhost:",V)
print(run("grep -n 'VirtualHost\\|SSLEngine\\|SSLCertificateFile\\|DocumentRoot\\|Redirect\\|RewriteRule' /etc/apache2/sites-enabled/"+V+" 2>/dev/null | head -20"))
print("== certificado que entrega app (nombres) ==")
print(run("echo | openssl s_client -connect 127.0.0.1:443 -servername app.propertiesincostarica.com 2>/dev/null | openssl x509 -noout -subject -ext subjectAltName -enddate 2>/dev/null | head -6"))
print("== http (sin https) ==")
try:
    k=http.client.HTTPConnection("app.propertiesincostarica.com",80,timeout=15);k.request("GET","/");r=k.getresponse();b=r.read(400).decode("utf-8","ignore")
    print(r.status,r.getheader("Location"),b[:150].replace("\n"," "))
except Exception as e: print(e)
print("== contenido de la carpeta ==")
print(run("ls -la /mnt/www/app.propertiesincostarica.com/web | head -25; du -sh /mnt/www/app.propertiesincostarica.com/web"))
print("== herramientas de certificado ==")
print(run("which certbot acme.sh 2>/dev/null; ls /root/.acme.sh 2>/dev/null | head -3; ls /etc/letsencrypt/live 2>/dev/null | head"))
print("LISTO (no se cambio nada)")

import subprocess,http.client,ssl,urllib.parse
def run(c): return subprocess.run(["bash","-c",c],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,timeout=60).stdout
print("== quien atiende /a/ ==")
print(run("grep -rhn '/a\\b\\|/a/\\|WSGI\\|ProxyPass\\|Alias' /etc/apache2/sites-enabled/*propertiesincostarica.com* | grep -v '#' | head -20"))
print(run("grep -rn 'search_by_id' /home/dapps/*/*/urls.py /home/dapps/*/urls.py 2>/dev/null | head"))
ctx=ssl._create_unverified_context()
for idc in ["4227","4190","4241","4250"]:
    c=http.client.HTTPSConnection("www.propertiesincostarica.com",443,context=ctx,timeout=20)
    body=urllib.parse.urlencode({"id_listing":idc})
    c.request("POST","/a/search_by_id/",body,{"Content-Type":"application/x-www-form-urlencoded","Referer":"https://www.propertiesincostarica.com/"})
    r=c.getresponse(); r.read()
    print("ID",idc,"->",r.status,r.getheader("Location"))
print("LISTO")

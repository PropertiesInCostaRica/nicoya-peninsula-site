import subprocess,glob,os,time
IP="186.176.232.104"
def run(c):
    try: return subprocess.run(c,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,timeout=60).stdout
    except Exception as e: return str(e)
print("== Hoy: ingresos y salidas de esa IP ==")
hoy=time.strftime("%b %e")
for f in ["/var/log/auth.log"]:
    for l in open(f,errors="ignore"):
        if l.startswith(hoy) and (IP in l or ("git" in l and ("session" in l or "Accepted" in l))):
            print(l.rstrip()[:200])
print("\n== Ultimos comandos del usuario git (.bash_history) ==")
h="/home/git/.bash_history"
if os.path.exists(h):
    print("modificado:",time.ctime(os.path.getmtime(h)))
    print("".join(open(h,errors="ignore").readlines()[-40:]))
else: print("no hay historial")
print("== Repositorios git en /home/git ==")
for d in sorted(glob.glob("/home/git/*"))+sorted(glob.glob("/home/git/*/*.git")):
    print(d, time.ctime(os.path.getmtime(d)))
print("\n== Archivos cambiados hoy desde las 18:40 UTC (web y git) ==")
print(run(["bash","-c","touch -d '"+time.strftime('%Y-%m-%d')+" 18:40' /tmp/.ref && find /var/www /home/git /etc /root -newer /tmp/.ref -type f -not -path '*/.git/objects/*' -not -path '*/cache/*' -not -name '*.log' 2>/dev/null | head -60"]))
print("LISTO")

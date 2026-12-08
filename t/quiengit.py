import subprocess,glob,os,pwd
IP="186.176.232.104"
def run(c):
    try: return subprocess.run(c,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,timeout=30).stdout
    except Exception as e: return str(e)
print("== Lineas de ingreso de esa IP (auth.log) ==")
lines=[]
for f in sorted(glob.glob("/var/log/auth.log*")):
    if f.endswith(".gz"): continue
    for l in open(f,errors="ignore"):
        if IP in l: lines.append(l.rstrip())
for l in lines[-15:]: print(l)
print("Total lineas con esa IP:",len(lines))
print("\n== Usuario git ==")
try:
    p=pwd.getpwnam("git"); print("home:",p.pw_dir,"shell:",p.pw_shell)
    ak=os.path.join(p.pw_dir,".ssh/authorized_keys")
    if os.path.exists(ak):
        print("\n== Llaves autorizadas de git (huella y nombre) ==")
        for l in open(ak):
            l=l.strip()
            if not l or l.startswith("#"): continue
            fp=subprocess.run(["ssh-keygen","-lf","/dev/stdin"],input=l,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True).stdout.strip()
            print(fp)
except KeyError: print("no existe usuario git")
print("\n== Ultimos ingresos de git ==")
print(run(["last","-n","10","git"]))
print("== Procesos de git ahora ==")
print(run(["ps","-u","git","-o","pid,etime,cmd"]))
print("== Quien esta conectado ==")
print(run(["who"]))
print("LISTO")

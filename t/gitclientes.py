import subprocess,glob,os,re
def run(c,cwd=None):
    try: return subprocess.run(c,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,timeout=120,cwd=cwd).stdout
    except Exception as e: return str(e)
SENS=re.compile(r'(\.sql(\.gz)?$|\.env$|wp-config|settings\.py$|config\.php$|password|passwd|credential|\.pem$|id_rsa|\.csv$|\.xls)',re.I)
print("=== PARTE 1: QUE HAY DE OTROS CLIENTES (solo lectura) ===")
print("\n-- /home/git/clientes --")
print(run(["bash","-c","ls -la /home/git/clientes | head -30; du -sh /home/git/clientes"]))
for g in sorted(glob.glob("/home/git/proyectos/*.git")):
    name=os.path.basename(g)
    size=run(["du","-sh",g]).split()[0] if os.path.exists(g) else "?"
    last=run(["git","--git-dir",g,"log","-1","--all","--format=%ci | %an <%ae> | %s"]).strip()[:160]
    files=run(["git","--git-dir",g,"ls-tree","-r","--name-only","HEAD"]).splitlines()
    sens=[f for f in files if SENS.search(f)]
    tops=sorted(set(f.split("/")[0] for f in files))[:12]
    print("\n-- %s  (%s, %d archivos)"%(name,size,len(files)))
    print("   ultimo cambio:",last)
    print("   carpetas:",", ".join(tops))
    if sens: print("   ARCHIVOS SENSIBLES (%d):"%len(sens),"; ".join(sens[:12]))
print("\n=== PARTE 2: ACCESO DEL USUARIO git ===")
print("grupos:",run(["id","git"]).strip())
print("sudo:",run(["bash","-c","sudo -l -U git 2>&1 | tail -4"]).strip())
gs=run(["bash","-c","command -v git-shell || ls /usr/bin/git-shell"]).strip()
print("git-shell:",gs)
print("shell actual:",run(["getent","passwd","git"]).strip())
if not gs.startswith("/"):
    print("No hay git-shell; no cambio nada."); print("LISTO"); raise SystemExit
r=input("\nCambiar el acceso de git a SOLO CODIGO (git-shell)? Escriba si y Enter: ").strip().lower()
if r in ("si","sí","s","yes","y"):
    os.makedirs("/root/respaldos",exist_ok=True)
    run(["cp","-a","/etc/passwd","/root/respaldos/passwd-antes-gitshell"])
    if gs not in open("/etc/shells").read():
        open("/etc/shells","a").write(gs+"\n")
    print(run(["chsh","-s",gs,"git"]))
    print("shell nuevo:",run(["getent","passwd","git"]).strip())
    print("Prueba terminal (debe fallar):",run(["su","-","git","-c","echo TERMINAL_ABIERTA"]).strip()[:200])
    print("Respaldo: /root/respaldos/passwd-antes-gitshell  Para deshacer: chsh -s /bin/bash git")
else:
    print("No se cambio nada.")
print("LISTO")

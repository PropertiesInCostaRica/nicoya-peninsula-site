import subprocess,os,glob,time
def run(c): return subprocess.run(["bash","-c",c],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,timeout=600)
FILES=sorted(glob.glob("/opt/backups_msql/*.sql"))+[f for f in ["/opt/migrateIspconfig/dbispconfig.sql"] if os.path.exists(f)]
print("== Se va a guardar UNA copia y luego borrar del servidor ==")
print(" Base de datos: db1amvix (copia vieja del panel, 2017) y su usuario u1amvix")
for f in FILES: print(" Archivo:",f,round(os.path.getsize(f)/1048576,1),"MB")
print("\n== Usuarios FTP actuales del servidor (solo para revisar, no se tocan) ==")
print(run("mysql -t -e \"SELECT username, active, dir FROM ftp_user\" dbispconfig").stdout)
r=input("Guardar copia y borrar lo de 2017? Escriba si y Enter: ").strip().lower()
if r not in ("si","sí","s"):
    print("No se cambio nada. LISTO"); raise SystemExit
d="/root/respaldos/archivo-2017-"+time.strftime("%Y%m%d%H%M"); os.makedirs(d)
x=run("mysqldump db1amvix | gzip > "+d+"/db1amvix.sql.gz && gzip -t "+d+"/db1amvix.sql.gz")
if x.returncode!=0: print("ERROR copiando db1amvix, no borro nada:",x.stdout); raise SystemExit
if FILES:
    x=run("tar -czf "+d+"/sql-2017.tar.gz "+" ".join(FILES)+" 2>&1 && tar -tzf "+d+"/sql-2017.tar.gz >/dev/null")
    if x.returncode!=0: print("ERROR con el archivo, no borro nada:",x.stdout); raise SystemExit
run("chmod -R 700 "+d)
print("Copia guardada en",d); print(run("ls -la "+d).stdout)
print(run("mysql -e \"DROP DATABASE db1amvix; DROP USER 'u1amvix'@'localhost';\"").stdout or "Base db1amvix y usuario u1amvix borrados")
for f in FILES: os.remove(f); print("Borrado",f)
print("Verificacion:",run("mysql -N -e \"SHOW DATABASES LIKE 'db1amvix'\"").stdout.strip() or "db1amvix ya no existe")
print("LISTO")

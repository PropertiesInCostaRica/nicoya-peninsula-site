import subprocess,os,time
def run(c): return subprocess.run(["bash","-c",c],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,timeout=120)
print("== Como revisa el FTP las cuentas ==")
print(run("grep -i 'MYSQLGetPW\\|active' /etc/pure-ftpd/db/mysql.conf 2>/dev/null | head -3").stdout or "no encontre mysql.conf")
print("== Cuentas FTP activas ahora ==")
print(run("mysql -t -e \"SELECT ftp_user_id,username,dir FROM ftp_user WHERE active='y'\" dbispconfig").stdout)
print("== Ultimas conexiones FTP en el registro ==")
print(run("grep -h 'pure-ftpd' /var/log/syslog /var/log/syslog.1 2>/dev/null | grep -i 'logged in\\|authentication failed' | tail -8").stdout or "ninguna reciente")
r=input("Apagar TODAS las cuentas FTP activas? Escriba si y Enter: ").strip().lower()
if r not in ("si","sí","s"): print("No se cambio nada. LISTO"); raise SystemExit
os.makedirs("/root/respaldos",exist_ok=True)
bk="/root/respaldos/ftp_user-"+time.strftime("%Y%m%d%H%M")+".sql"
x=run("mysqldump dbispconfig ftp_user > "+bk)
if x.returncode!=0 or os.path.getsize(bk)<200: print("ERROR respaldo, no cambio nada",x.stdout); raise SystemExit
ids=run("mysql -N -e \"SELECT GROUP_CONCAT(ftp_user_id) FROM ftp_user WHERE active='y'\" dbispconfig").stdout.strip()
run("mysql -e \"UPDATE ftp_user SET active='n' WHERE active='y'\" dbispconfig")
print("Respaldo:",bk)
print("Activas ahora:",run("mysql -N -e \"SELECT COUNT(*) FROM ftp_user WHERE active='y'\" dbispconfig").stdout.strip(),"(debe ser 0)")
print("Para volver a encender una cuenta: mysql -e \"UPDATE ftp_user SET active='y' WHERE username='NOMBRE'\" dbispconfig")
print("Para encender todas las que estaban: mysql -e \"UPDATE ftp_user SET active='y' WHERE ftp_user_id IN ("+ids+")\" dbispconfig")
print("LISTO")

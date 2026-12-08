import subprocess
def q(s,db="db1amvix"):
    return subprocess.run(["mysql","-t","-e",s,db],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True).stdout
print("== Tablas de db1amvix (nombre, filas) ==")
print(q("SELECT table_name, table_rows, create_time, update_time FROM information_schema.tables WHERE table_schema='db1amvix' ORDER BY table_rows DESC LIMIT 40","information_schema"))
t=q("SELECT table_name FROM information_schema.tables WHERE table_schema='db1amvix' AND (table_name LIKE '%options' OR table_name LIKE '%config%' OR table_name LIKE '%setting%')","information_schema")
print("== Pistas de que sitio es (nombre del sitio y direccion) ==")
for name in [l.strip(" |") for l in t.splitlines() if l.startswith("|") and "table_name" not in l]:
    if name.endswith("options"):
        print(q("SELECT option_name, LEFT(option_value,80) v FROM `%s` WHERE option_name IN ('siteurl','home','blogname','blogdescription','admin_email')"%name))
    else:
        print(q("SELECT * FROM `%s` WHERE CONCAT_WS(' ',*) IS NOT NULL LIMIT 0"%name))
print("== Usuario de base de datos que la usa ==")
print(q("SELECT user,host FROM mysql.db WHERE db='db1amvix'","mysql"))
print("== Sitios del servidor que mencionan amvix ==")
print(subprocess.run(["bash","-c","grep -rl 'db1amvix' /var/www/clients/*/*/web/*.php /var/www/clients/*/*/web/*/*.php 2>/dev/null | head; ls /var/www | grep -i amvix"],stdout=subprocess.PIPE,universal_newlines=True).stdout)
print("LISTO (no se cambio nada)")

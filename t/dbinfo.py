import subprocess,glob,os,time
def run(c): return subprocess.run(["bash","-c",c],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,timeout=300).stdout
print("== BASES DE DATOS EN EL SERVIDOR (nombre, tamano MB, tablas, ultima actualizacion) ==")
print(run("""mysql -t -e "SELECT table_schema base, ROUND(SUM(data_length+index_length)/1048576,1) MB, COUNT(*) tablas, MAX(update_time) ultima FROM information_schema.tables GROUP BY table_schema ORDER BY MB DESC" """))
print("== TABLAS CON DATOS DE PERSONAS (nombres que parecen contactos, leads, usuarios, emails) ==")
print(run("""mysql -t -e "SELECT table_schema base, table_name tabla, table_rows filas FROM information_schema.tables WHERE table_schema NOT IN ('mysql','information_schema','performance_schema','sys') AND (table_name REGEXP 'lead|contact|user|subscri|newsletter|client|customer|email|form|inquir|request|member') AND table_rows>0 ORDER BY table_rows DESC LIMIT 40" """))
print("== COPIAS COMPLETAS (.sql) EN EL SERVIDOR ==")
print(run("find / -xdev \\( -name '*.sql' -o -name '*.sql.gz' \\) -size +1M -not -path '/proc/*' -printf '%TY-%Tm-%Td  %10s  %p\\n' 2>/dev/null | sort | tail -60"))
print(run("du -ch $(find / -xdev \\( -name '*.sql' -o -name '*.sql.gz' \\) -size +1M -not -path '/proc/*' 2>/dev/null) 2>/dev/null | tail -1"))
f=sorted(glob.glob("/home/ubuntu/all_mysql_*.sql"))
if f:
    print("== BASES DENTRO DE LA COPIA MAS RECIENTE:",f[-1],"==")
    print(run("grep -o '^CREATE DATABASE [^;]*' '"+f[-1]+"' | head -40"))
print("LISTO (no se cambio nada)")

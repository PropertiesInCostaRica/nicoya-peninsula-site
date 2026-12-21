# #4220: precio US$680,000 en el buscador (ID y Customize). Python 3.5 compatible.
import subprocess
inner = '''from django.db import connection
c = connection.cursor()
c.execute("SELECT id, sales_price FROM listing_listing WHERE id_code=%s", [4220])
r = c.fetchall()
if not r:
    print("@@Buscador: #4220 no esta en la base")
for i, p in r:
    print("@@Buscador: registro %s precio actual %s -> 680000" % (i, p))
    c.execute("UPDATE listing_listing SET sales_price=%s WHERE id=%s", [680000, i])
    try:
        connection.commit()
    except Exception:
        pass
    c.execute("SELECT sales_price FROM listing_listing WHERE id=%s", [i])
    print("@@Buscador: ahora dice %s" % c.fetchall()[0][0])
'''
open('/tmp/p4220_inner.py', 'w').write(inner)
open('/tmp/p4220_shell.py', 'w').write("exec(open('/tmp/p4220_inner.py').read())\n")
print(subprocess.run('cd /home/dapps/pcrappsearch && python2 manage.py shell < /tmp/p4220_shell.py 2>&1 | grep -o -E "@@.*|Error.*|rror:.*" | sed "s/^@@//"',
      shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip())
print('LISTO')

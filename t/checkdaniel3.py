#!/usr/bin/env python3
# READ ONLY: shows what the rows with Daniel's email are in db11 (mails, join_email_list) and c1dbcrrealestate. Changes nothing.
import subprocess
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
def q(db, sql): return sh('mysql -N -B -e "%s" %s' % (sql.replace('\\', '\\\\').replace('"', '\\"').replace('`', '\\`'), db))
for db, table in (('db11', 'mails'), ('db11', 'join_email_list'), ('c1dbcrrealestate', 'clientes'), ('c1dbcrrealestate', 'noticias')):
    cols = [c.split('\t')[0] for c in q(db, 'SHOW COLUMNS FROM `%s`' % table).split('\n') if c]
    total = q(db, 'SELECT COUNT(*) FROM `%s`' % table)
    print('=== %s.%s  (%s filas en total)' % (db, table, total))
    print('  columnas: ' + ', '.join(cols))
    where = ' OR '.join("`%s` LIKE '%%dmblocks%%' OR `%s` LIKE '%%dmunoz%%'" % (c, c) for c in cols)
    sel = ', '.join("LEFT(REPLACE(REPLACE(IFNULL(`%s`,''),'\\n',' '),'\\t',' '),45)" % c for c in cols)
    rows = q(db, 'SELECT %s FROM `%s` WHERE %s LIMIT 20' % (sel, table, where))
    for r in rows.split('\n'):
        if r.strip():
            vals = r.split('\t')
            print('  - ' + ' | '.join('%s=%s' % (c, v) for c, v in zip(cols, vals) if v and v != 'NULL'))
print('LISTO (solo lectura, no se cambio nada)')

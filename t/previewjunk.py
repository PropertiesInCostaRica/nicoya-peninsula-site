#!/usr/bin/env python3
# READ ONLY. Changes nothing, deletes nothing.
# Shows the attacker's fake rows (name Tsslauep or email @example.com) in the 3 tables,
# and saves a backup copy of exactly those rows to /root/respaldos.
import subprocess, os, time

def run(args, t=180):
    try:
        return subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=t).stdout.decode('utf-8', 'replace').strip()
    except subprocess.TimeoutExpired:
        return '(tardo demasiado)'

def sql(q):
    return run(['mysql', '-N', '-e', q])

if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i).'); raise SystemExit

stamp = time.strftime('%Y%m%d%H%M')
os.makedirs('/root/respaldos', exist_ok=True)
TABLES = [('db11', 'join_email_list'), ('db11', 'mails'), ('db1pcrappsearch', 'newsletter_newsletter')]

for db, tb in TABLES:
    cols = sql("SELECT column_name, data_type FROM information_schema.columns WHERE table_schema='%s' AND table_name='%s' ORDER BY ordinal_position" % (db, tb))
    cl = [l.split('\t') for l in cols.split('\n') if '\t' in l]
    text = [c for c, t in cl if t in ('varchar', 'char', 'text', 'mediumtext', 'longtext')]
    names = [c for c, t in cl]
    datecol = next((c for c, t in cl if t in ('datetime', 'timestamp', 'date')), None)
    show = [c for c in ('id', 'first_name', 'last_name', 'name', 'email') if c in names]
    cond = ' OR '.join("`%s` LIKE '%%Tsslauep%%' OR `%s` LIKE '%%@example.%%'" % (c, c) for c in text)
    T = '`%s`.`%s`' % (db, tb)
    print('\n######## %s.%s' % (db, tb))
    print('Filas del atacante: %s de %s' % (sql('SELECT COUNT(*) FROM %s WHERE %s' % (T, cond)), sql('SELECT COUNT(*) FROM %s' % T)))
    if datecol:
        print('Fechas: %s' % sql('SELECT CONCAT(MIN(`%s`), "  hasta  ", MAX(`%s`)) FROM %s WHERE %s' % (datecol, datecol, T, cond)))
        print('Por dia:\n' + sql('SELECT DATE(`%s`), COUNT(*) FROM %s WHERE %s GROUP BY 1 ORDER BY 1' % (datecol, T, cond)))
    sel = ', '.join('LEFT(`%s`,40)' % c for c in show + ([datecol] if datecol else []))
    print('Ejemplos:\n' + sql('SELECT %s FROM %s WHERE %s ORDER BY 1 DESC LIMIT 5' % (sel, T, cond)))
    real = ' AND '.join("IFNULL(`%s`,'') NOT LIKE '%%Tsslauep%%'" % c for c in text)
    odd = sql("SELECT %s FROM %s WHERE (%s) AND %s LIMIT 10" % (sel, T, cond, real))
    print('Filas que coinciden SIN la palabra Tsslauep (revisar que no sean clientes reales):\n' + (odd or '   (ninguna)'))
    bk = '/root/respaldos/junk-%s-%s-%s.sql' % (db, tb, stamp)
    with open(bk, 'w') as fh:
        subprocess.run(['mysqldump', '--skip-extended-insert', '--no-create-info', '--where=' + cond, db, tb], stdout=fh, stderr=subprocess.DEVNULL)
    print('Respaldo de esas filas: %s (%s filas)' % (bk, run(['grep', '-c', 'INSERT INTO', bk])))

print('\nLISTO (no se borro nada)')

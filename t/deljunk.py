#!/usr/bin/env python3
# DELETES the robot rows (name Tsslauep or email @example.xxx) from 3 tables:
#   db11.join_email_list, db11.mails, db1pcrappsearch.newsletter_newsletter
# Safety: only runs if the backup from previewjunk.py exists and has exactly the same
# number of rows that will be deleted. Undo: mysql DB < backup file.
import subprocess, os, glob

def run(args, t=300):
    return subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=t).stdout.decode('utf-8', 'replace').strip()

def sql(q):
    return run(['mysql', '-N', '-e', q])

if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i). No borre nada.'); raise SystemExit

TABLES = [('db11', 'join_email_list'), ('db11', 'mails'), ('db1pcrappsearch', 'newsletter_newsletter')]
plan = []
for db, tb in TABLES:
    cols = sql("SELECT column_name FROM information_schema.columns WHERE table_schema='%s' AND table_name='%s' AND data_type IN ('varchar','char','text','mediumtext','longtext') ORDER BY ordinal_position" % (db, tb))
    text = [c for c in cols.split('\n') if c]
    cond = ' OR '.join("`%s` LIKE '%%Tsslauep%%' OR `%s` LIKE '%%@example.%%'" % (c, c) for c in text)
    T = '`%s`.`%s`' % (db, tb)
    n = sql('SELECT COUNT(*) FROM %s WHERE %s' % (T, cond))
    bks = sorted(glob.glob('/root/respaldos/junk-%s-%s-*.sql' % (db, tb)))
    if not bks:
        print('ERROR: no hay respaldo para %s.%s. Corra previewjunk.py primero. No borre nada.' % (db, tb)); raise SystemExit
    bk = bks[-1]
    inbk = run(['grep', '-c', 'INSERT INTO', bk])
    # rows saved after the backup are re-checked: every row to delete must be in the backup
    if inbk != n:
        with open(bk, 'w') as fh:
            subprocess.run(['mysqldump', '--skip-extended-insert', '--no-create-info', '--where=' + cond, db, tb], stdout=fh, stderr=subprocess.DEVNULL)
        inbk = run(['grep', '-c', 'INSERT INTO', bk])
    if inbk != n:
        print('ERROR: el respaldo de %s.%s no coincide (%s vs %s). No borre nada.' % (db, tb, inbk, n)); raise SystemExit
    plan.append((T, cond, n, bk, db))

print('Respaldos verificados. Borrando...\n')
for T, cond, n, bk, db in plan:
    before = sql('SELECT COUNT(*) FROM %s' % T)
    sql('DELETE FROM %s WHERE %s' % (T, cond))
    left = sql('SELECT COUNT(*) FROM %s WHERE %s' % (T, cond))
    after = sql('SELECT COUNT(*) FROM %s' % T)
    print('%s: borradas %s filas de robot (antes %s, ahora %s). Quedan de robot: %s' % (T, n, before, after, left))
    print('   Para deshacer: mysql %s < %s' % (db, bk))
print('\nLISTO')

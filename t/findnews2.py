#!/usr/bin/env python3
# READ ONLY. Changes nothing.
# 1) Finds the newsletter form code (only .py and .php files).
# 2) Counts what the attacker left in the newsletter tables.
# Database queries are sent WITHOUT the shell, so no text is ever run as a command.
import subprocess, os

def run(args, t=90):
    try:
        return subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=t).stdout.decode('utf-8', 'replace').strip()
    except subprocess.TimeoutExpired:
        return '(tardo demasiado, se salto)'

def sql(q):
    return run(['mysql', '-N', '-e', q])

if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i).'); raise SystemExit

print('1. Archivos de codigo con el aviso de suscriptor:')
dirs = [d for d in ('/var/www', '/home', '/root', '/opt', '/srv') if os.path.isdir(d)]
files = run(['grep', '-rIl', '--include=*.py', '--include=*.php',
             '--exclude-dir=respaldos', '--exclude-dir=node_modules', '--exclude-dir=uploads',
             '--exclude-dir=images', '--exclude-dir=img', '--exclude=stopbot.py', '--exclude=findnews*.py',
             '-e', 'where Suscribed', '-e', 'New Newsletter Subscriber', '-e', 'New User Subscribed'] + dirs)
flist = [x for x in files.split('\n') if x.startswith('/')][:10]
print('\n'.join(flist) or '(no encontrado)')
for f in flist:
    print('\n--- ' + f)
    out = run(['grep', '-nEi', 'insert|select|execute|cursor|query|mysql|format\\(|request\\.|_POST|_GET|_REQUEST', f])
    print('\n'.join(l[:170] for l in out.split('\n')[:40]))

print('\n2. Filas que dejo el atacante (Tsslauep o example.com):')
rows = sql("SELECT table_schema, table_name, column_name FROM information_schema.columns "
           "WHERE table_schema NOT IN ('information_schema','performance_schema','mysql','sys','phpmyadmin') "
           "AND (table_name LIKE '%mail_list%' OR table_name LIKE '%news%' OR table_name LIKE '%subscri%' OR table_name = 'mails') "
           "AND data_type IN ('varchar','char','text','mediumtext','longtext')")
tables = {}
for line in rows.split('\n'):
    p = line.split('\t')
    if len(p) == 3:
        tables.setdefault((p[0], p[1]), []).append(p[2])
for (db, tb), cols in sorted(tables.items()):
    cond = ' OR '.join("`%s` LIKE '%%Tsslauep%%' OR `%s` LIKE '%%example.com%%'" % (c, c) for c in cols)
    n = sql('SELECT COUNT(*) FROM `%s`.`%s` WHERE %s' % (db, tb, cond))
    total = sql('SELECT COUNT(*) FROM `%s`.`%s`' % (db, tb))
    print('   %s.%s: %s del atacante, de %s filas en total' % (db, tb, n, total))
print('\nLISTO')

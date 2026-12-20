#!/usr/bin/env python3
# SOLO LECTURA (Listing System): muestra los datos y las fotos del listado 583 (Azul del Mar Condo #24, Klaudia).
# No cambia nada. No imprime contrasenas.
import subprocess, os, re
ID = 583
if os.geteuid() != 0: raise SystemExit('ERROR: corra esto con sudo')
import glob
cands = [p for p in glob.glob('/var/www/*/.env') + glob.glob('/var/www/*/*/.env') + glob.glob('/home/*/*/.env') + glob.glob('/srv/*/.env') if 'DB_DATABASE' in open(p, errors='replace').read()]
if not cands:
    print('El Listing System NO esta en este servidor (' + subprocess.run('hostname', stdout=subprocess.PIPE, universal_newlines=True).stdout.strip() + ').')
    print('Sitios web aqui:', ' '.join(sorted(glob.glob('/var/www/*'))))
    raise SystemExit
print('Configuracion del Listing System:', cands[0])
ROOT = os.path.dirname(cands[0])
E = {}
for l in open(cands[0], errors='replace'):
    m = re.match(r'\s*([A-Z0-9_]+)\s*=\s*(.*)', l)
    if m: E[m.group(1)] = m.group(2).strip().strip('"\'')
env = dict(os.environ, MYSQL_PWD=E.get('DB_PASSWORD', ''))
def my(q, extra=()):
    return subprocess.run(['mysql', '-h', E.get('DB_HOST', 'localhost'), '-u', E.get('DB_USERNAME'), *extra, '-e', q, E.get('DB_DATABASE')],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, timeout=120).stdout.decode('utf-8', 'replace').strip()
tabs = my("SELECT table_name FROM information_schema.tables WHERE table_schema=DATABASE()", ['-N']).split()
print('Tablas:', ', '.join(tabs))
main = None
for t in tabs:
    if re.search(r'listing|propert', t) and not re.search(r'photo|image|pic|gallery|_has_|pivot|section|type|feature|amenit|log', t):
        if my("SELECT COUNT(*) FROM `%s` WHERE id=%d" % (t, ID), ['-N']).strip() == '1':
            cols = my("SELECT GROUP_CONCAT(column_name) FROM information_schema.columns WHERE table_schema=DATABASE() AND table_name='%s'" % t, ['-N'])
            if re.search(r'title|titulo', cols): main = t; break
print('\n== Tabla principal:', main)
if main:
    print(my("SELECT * FROM `%s` WHERE id=%d\\G" % (main, ID)))
print('\n== Tablas relacionadas con el listado %d:' % ID)
for t in tabs:
    cols = my("SELECT GROUP_CONCAT(column_name) FROM information_schema.columns WHERE table_schema=DATABASE() AND table_name='%s'" % t, ['-N']).split(',')
    fk = [c for c in cols if c in ('listing_id', 'property_id', 'listings_id', 'propiedad_id')]
    for c in fk:
        n = my("SELECT COUNT(*) FROM `%s` WHERE `%s`=%d" % (t, c, ID), ['-N']).strip()
        if n not in ('0', ''):
            print('\n-- %s (%s filas)' % (t, n))
            print(my("SELECT * FROM `%s` WHERE `%s`=%d ORDER BY 1 LIMIT 80" % (t, c, ID)))
print('\n== Carpetas o archivos con 583 en el sistema:')
print(subprocess.run("find %s/storage %s/public -path '*583*' 2>/dev/null | head -60" % (ROOT, ROOT), shell=True, stdout=subprocess.PIPE, universal_newlines=True).stdout or '(nada)')
print('LISTO (no se cambio nada)')

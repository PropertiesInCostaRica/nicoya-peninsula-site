#!/usr/bin/env python3
# READ ONLY. 4227 and 4190 are in the search database but the ID search does not show them.
# Compares their rows with 4241 and 4250 (which work) and shows the search code.
import subprocess, os, re
def run(a, t=120):
    return subprocess.run(a, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=t).stdout.decode('utf-8', 'replace')
if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i).'); raise SystemExit
IDS = "(4227,4190,4241,4250)"
q = lambda s: run(['mysql', '-t', '-e', s, 'db1pcrappsearch'])
print(q("SELECT id, id_code, status_id, LEFT(title,40) title, url, LEFT(full_url,70) full_url, sales_price, date_last_mod FROM listing_listing WHERE id_code IN %s ORDER BY id_code" % IDS))
print(q("SELECT l.id_code, s.* FROM listing_listing_property_status s JOIN listing_listing l ON l.id=s.listing_id WHERE l.id_code IN %s ORDER BY l.id_code" % IDS))
print(q("SELECT l.id_code, sl.section_id FROM listing_section_listing sl JOIN listing_listing l ON l.id=sl.listing_id WHERE l.id_code IN %s ORDER BY l.id_code" % IDS))
print(q("SELECT * FROM listing_status"))
print(q("SELECT id_code, COUNT(*) n FROM listing_listing WHERE id_code IN %s GROUP BY id_code" % IDS))
base = '/home/dapps/pcrappsearch'
for f in run(['grep', '-rIl', '--include=*.py', 'id_listing', base]).split('\n'):
    if not f.startswith('/') or 'migrations' in f: continue
    txt = open(f, encoding='utf-8', errors='replace').read()
    for m in re.finditer(r'id_listing', txt):
        a = txt.rfind('\ndef ', 0, m.start()); b = txt.find('\ndef ', m.end())
        print('===== %s\n%s' % (f, txt[a:b if b > 0 else None][:2500])); break
print('LISTO (no se cambio nada)')

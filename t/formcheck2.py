#!/usr/bin/env python3
# READ ONLY. Finds the script behind the "List Your Property with Us" form and shows
# exactly how it sets the sender (From). Changes nothing.
import os, re, glob
ROOT = '/var/www/propertiesincostarica.com/web'

def show(path):
    try:
        t = open(path, encoding='utf-8', errors='replace').read().split('\n')
    except Exception as e:
        print('   no se pudo leer:', e); return
    print('   %d lineas, modificado %s' % (len(t), __import__('time').ctime(os.path.getmtime(path))))
    for i, l in enumerate(t, 1):
        if re.search(r'From|Reply-To|mail\s*\(|setFrom|addReplyTo|headers|include|require', l):
            print('   %4d: %s' % (i, l.strip()[:170]))

print('=== 1. Paginas con el formulario "List Your Property" y a donde envian')
acts = set()
for p in glob.glob(ROOT + '/**/*.htm*', recursive=True):
    if '/blog/' in p or not os.path.isfile(p):
        continue
    t = open(p, encoding='utf-8', errors='replace').read()
    if 'List Your Property' in t and '<form' in t:
        for a in re.findall(r'<form[^>]*action=["\']([^"\']*)', t, re.I):
            acts.add((a, p.replace(ROOT, '')))
seen = set()
for a, p in sorted(acts):
    if a not in seen:
        print('   action=%s   (ej. %s)' % (a, p))
        seen.add(a)

print('\n=== 2. Contenido de envio de cada script')
for a in seen:
    path = a.split('?')[0]
    if path.startswith('http'):
        path = re.sub(r'https?://[^/]+', '', path)
    cand = ROOT + path if path.startswith('/') else None
    if not cand or not os.path.exists(cand):
        hits = [h for h in glob.glob(ROOT + '/**/' + os.path.basename(path), recursive=True) if os.path.isfile(h)]
        cand = hits[0] if hits else None
    print('-- ' + a + ' -> ' + (cand.replace(ROOT, '') if cand else 'NO ENCONTRADO'))
    if cand:
        show(cand)

print('\n=== 3. Archivos que mencionan "List Your Property" o "Mail Request" en PHP')
for p in glob.glob(ROOT + '/**/*.php', recursive=True):
    if '/blog/' in p or not os.path.isfile(p):
        continue
    t = open(p, encoding='utf-8', errors='replace').read()
    if 'Mail Request' in t or 'size_land' in t:
        print('   ' + p.replace(ROOT, ''))

print('\n=== 4. Respaldos de formfix (si se aplico antes)')
print('   ' + ('\n   '.join(sorted(glob.glob('/root/respaldos/formfix_*'))) or 'ninguno'))
print('\nLISTO (no cambie nada)')

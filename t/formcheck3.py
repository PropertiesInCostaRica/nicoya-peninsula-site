#!/usr/bin/env python3
# READ ONLY. Finds the exact form Steve used (it has the field "size_land"),
# the script it posts to, and every PHP line that sets the sender from the visitor.
import os, re, glob, subprocess
ROOTS = ['/var/www']

def sh(c):
    return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout.decode('utf-8', 'replace').strip()

print('=== 1. Paginas con el campo size_land y a donde envian')
acts = {}
for r in ROOTS:
    for p in glob.glob(r + '/**/*.htm*', recursive=True) + glob.glob(r + '/**/*.php', recursive=True):
        if not os.path.isfile(p) or '/blog/' in p or '/respaldos' in p:
            continue
        t = open(p, encoding='utf-8', errors='replace').read()
        if 'size_land' in t and '<form' in t:
            for a in re.findall(r'<form[^>]*action=["\']([^"\']*)', t, re.I):
                acts.setdefault(a, []).append(p)
for a, ps in acts.items():
    print('   action=%s  <- %d paginas, ej. %s' % (a, len(ps), ps[0]))

print('\n=== 2. Lineas PHP que ponen como remitente (From) una variable del visitante')
for r in ROOTS:
    for p in glob.glob(r + '/**/*.php', recursive=True):
        if not os.path.isfile(p) or '/blog/wp-' in p:
            continue
        try:
            L = open(p, encoding='utf-8', errors='replace').read().split('\n')
        except Exception:
            continue
        for i, l in enumerate(L, 1):
            s = l.strip()
            if s.startswith(('//', '#', '*')):
                continue
            if (re.search(r'From:\s*["\']?\s*\.?\s*\$|From:[^"\']*\$|setFrom\s*\(\s*\$|->From\s*=\s*\$|addReplyTo', s)
                    and 'forms@' not in s and 'propertiesincostarica.com' not in s):
                print('   %s:%d: %s' % (p, i, s[:170]))

print('\n=== 3. Registro de correo de hoy alrededor de las 18:43 UTC (12:43 CR)')
print(sh("grep -h 'Dec  4 18:4[2-4]' /var/log/mail.log 2>/dev/null | head -20") or '   (sin registro)')
print('\nLISTO (no cambie nada)')

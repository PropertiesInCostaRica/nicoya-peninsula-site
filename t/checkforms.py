#!/usr/bin/env python3
# READ ONLY: for each form program, the emails it sends to and the ACTIVE outside addresses it copies leads to. Changes nothing.
import re, glob
W = '/var/www/propertiesincostarica.com/web/'
files = sorted(set(glob.glob(W + 'properties/forms/cgi/*.php') + glob.glob(W + '*.php') + glob.glob(W + 'forms/*.php')))
for f in files:
    t = open(f, errors='ignore').read()
    live = '\n'.join(l for l in t.split('\n') if not l.strip().startswith(('//', '#', '*')))
    live = re.sub(r'/\*.*?\*/', '', live, flags=re.S)
    urls = sorted(set(u for u in re.findall(r"curl_init\(\s*['\"]([^'\"]+)", live)))
    mails = sorted(set(re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}', live)))
    if not urls and not mails: continue
    name = f[len(W):]
    print(name)
    print('   envia a: ' + (', '.join(mails) if mails else '-'))
    print('   COPIA A FUERA: ' + (', '.join(u.split('?')[0] for u in urls) if urls else 'nada'))
print('LISTO (solo lectura)')

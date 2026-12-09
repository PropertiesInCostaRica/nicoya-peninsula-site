#!/usr/bin/env python3
# Agrega el logo pequeno de la CCCBR en el pie de pagina (footer) de todas las paginas con el diseno nuevo.
import os, re, shutil, time
W = '/var/www/propertiesincostarica.com/web/'
B = '/root/respaldos/ftcccbr-' + time.strftime('%Y%m%d%H%M') + '/'
if not os.path.exists(W + 'images/cccbr-logo.png'): raise SystemExit('Falta el logo. Corra primero cccbr.py. No cambie nada.')
BADGE = ('\n      <a class="ft-cccbr" href="https://www.camara.cr/" target="_blank" rel="noopener" '
         'style="display:inline-flex;align-items:center;gap:10px;margin-top:14px;text-decoration:none;color:#585A59;font-size:13px;line-height:1.3">'
         '<img src="/images/cccbr-logo.png" width="64" height="42" alt="CCCBR member" loading="lazy" style="display:block;height:auto;width:64px">'
         '<span>Member of the Cámara Costarricense<br>de Corredores de Bienes Raíces</span></a>')
RX = re.compile(r'(<nav class="ft-soc"[^>]*>.*?</nav>)', re.S)
n = 0
for root, dirs, files in os.walk(W):
    dirs[:] = [d for d in dirs if d not in ('blog', 'stats', 'error')]
    for fn in files:
        if not fn.endswith(('.html', '.htm', '.php')): continue
        p = os.path.join(root, fn)
        try: t = open(p, encoding='utf-8', errors='surrogateescape').read()
        except Exception: continue
        if 'class="ft-soc"' not in t or 'class="ft-cccbr"' in t: continue
        new, k = RX.subn(lambda m: m.group(1) + BADGE, t, count=1)
        if not k: continue
        d = B + p.replace(W, ''); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(p, d)
        open(p, 'w', encoding='utf-8', errors='surrogateescape').write(new); n += 1
print('Paginas con el logo en el footer:', n)
print('Respaldo:', B)
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('LISTO')

#!/usr/bin/env python3
# Pone el logo de la Camara Costarricense de Corredores de Bienes Raices (CCCBR) en la portada, bajo "1999 Serving clients since".
import urllib.request, ssl, shutil, time, os
W = '/var/www/propertiesincostarica.com/web/'
P = W + 'index.html'
LOGO = W + 'images/cccbr-logo.png'
if not os.path.exists(LOGO):
    ctx = ssl._create_unverified_context()
    req = urllib.request.Request('https://www.camara.cr/wp-content/uploads/2021/03/cccbrlogo.png', headers={'User-Agent': 'Mozilla/5.0'})
    data = urllib.request.urlopen(req, context=ctx, timeout=30).read()
    if not data.startswith(b'\x89PNG'): raise SystemExit('No pude bajar el logo. No cambie nada.')
    open(LOGO, 'wb').write(data); os.system('chown --reference=%s %s' % (P, LOGO)); os.chmod(LOGO, 0o644)
    print('Logo guardado:', len(data), 'bytes')
t = open(P, encoding='utf-8', errors='surrogateescape').read()
if 'cccbr-logo.png' in t:
    print('Ya estaba en la portada.')
else:
    BADGE = '''
      <div class="member-cccbr" style="display:flex;align-items:center;gap:16px;margin:18px 0 6px;padding:14px 18px;border:1px solid #e3e8ee;border-radius:6px;background:#fff;max-width:560px">
        <a href="https://www.camara.cr/" target="_blank" rel="noopener" style="flex:0 0 auto"><img src="/images/cccbr-logo.png" width="120" height="78" alt="Member of the Camara Costarricense de Corredores de Bienes Raices, CCCBR" loading="lazy" style="display:block;height:auto"></a>
        <span style="font-size:15px;line-height:1.45;color:#444">Proud member of the<br><b>Cámara Costarricense de Corredores de Bienes Raíces</b> (CCCBR), Costa Rica's official chamber of real estate brokers.</span>
      </div>'''
    k = '<div><b>3D</b><span>Tours and drone photos</span></div>\n      </div>'
    if k not in t: raise SystemExit('No encontre el lugar en la portada. No cambie nada.')
    B = '/root/respaldos/index-' + time.strftime('%Y%m%d%H%M') + '.html'
    shutil.copy2(P, B)
    t = t.replace(k, k + BADGE, 1)
    open(P, 'w', encoding='utf-8', errors='surrogateescape').write(t)
    print('Respaldo:', B); print('Logo CCCBR agregado en la portada')
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('LISTO')

#!/usr/bin/env python3
# ID 4022 (Wide Open Views Home): its card showed the animated photo of 3848 (Waterfalls, sold).
# Makes a new animated photo from 4022's own photos and puts it on every card of 4022.
import os, re, time, shutil
from PIL import Image
W = '/var/www/propertiesincostarica.com/web/'
D = W + 'properties/Images/wide-open-views-home/'
NUMS = [1, 2, 10, 11, 12, 13, 14, 15]
name = 'p-' + time.strftime('%Y%m%d%H%M') + '.gif'
size = (400, 354)
frames = []
for n in NUMS:
    p = D + 'opt/photo-%d.jpg' % n
    if not os.path.exists(p): print('No existe ' + p); continue
    im = Image.open(p).convert('RGB')
    r = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    x = (im.width - size[0]) // 2; y = (im.height - size[1]) // 2
    frames.append(im.crop((x, y, x + size[0], y + size[1])).convert('P', palette=Image.ADAPTIVE, colors=256))
if len(frames) < 4:
    raise SystemExit('Muy pocas fotos, no cambie nada.')
frames[0].save(D + name, save_all=True, append_images=frames[1:], duration=2500, loop=0)
shutil.copy2(D + name, D + 'p.gif')
print('Foto animada nueva de 4022: %d fotos (%s)' % (len(frames), name))
NEW = 'https://cdn.propertiesincostarica.com/properties/Images/wide-open-views-home/' + name
B = '/root/respaldos/fix4022-' + time.strftime('%Y%m%d%H%M') + '/'
n = 0
for root, dirs, files in os.walk(W):
    dirs[:] = [d for d in dirs if d not in ('.git', 'Images', 'blog')]
    for fn in files:
        if not re.search(r'\.(html?|php)$', fn): continue
        f = os.path.join(root, fn)
        try: t = open(f, encoding='utf-8', errors='surrogateescape').read()
        except Exception: continue
        if '4022' not in t: continue
        def card(m):
            a = m.group(0)
            if not re.search(r'ID CODE:\s*#?4022\b', a): return a
            return re.sub(r'(src=")[^"]*waterfalls-paradise/p[^"]*\.gif(")', r'\g<1>' + NEW + r'\2', a)
        nt = re.sub(r'<article class="listing".*?</article>', card, t, flags=re.S)
        if nt != t:
            rel = f[len(W):]; os.makedirs(B, exist_ok=True)
            shutil.copy2(f, B + rel.replace('/', '_'))
            open(f, 'w', encoding='utf-8', errors='surrogateescape').write(nt); n += 1
            print('Tarjeta corregida: https://www.propertiesincostarica.com/' + rel)
print('Paginas corregidas: %d' % n)
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('LISTO')

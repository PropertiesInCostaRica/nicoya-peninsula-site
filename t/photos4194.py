#!/usr/bin/env python3
# #4194 Ultimate Event Beachfront Estate: replace the photo gallery with the
# 38 photos of Palacio Musical from thepalaciocollection.com.
# New files go to /properties/Images/ultimate-estate/pm/ (old photos are kept).
# Without --aplicar it only checks the tools and downloads one test photo.
import os, sys, re, shutil, time, subprocess, urllib.request, urllib.parse
ROOT = '/var/www/propertiesincostarica.com/web'
PAGE = ROOT + '/properties/tambor/for_rent/ultimate-estate.html'
DIR = ROOT + '/properties/Images/ultimate-estate/pm'
SRC = 'https://thepalaciocollection.com/images/villas/palacio-musical/'
CDN = 'https://cdn.propertiesincostarica.com/properties/Images/ultimate-estate/pm/'
APPLY = '--aplicar' in sys.argv
NAMES = ['palacio-musical-hero.jpg','palacio-musical-aerial-view.webp','palacio-musical-beachfront-view.webp',
 'palacio-musical-infinity-pool.webp','palacio-musical-ocean-panorama.jpg','palacio-musical-sunset-view.webp',
 'decks 1.webp','whaledeck 1.webp','palacio-musical-ocean-view-terrace-1.webp','palacio-musical-ocean-view-terrace-2.webp',
 'palacio-musical-ocean-view-deck-1.webp','palacio-musical-ocean-view-deck-2.webp','palacio-musical-ocean-view-deck-3.webp',
 'palacio-musical-beachfront-pool.webp','palacio-musical-luxury-living-room-1.webp','palacio-musical-luxury-living-room-2.webp',
 'palacio-musical-interior-lounge.webp','palacio-musical-kitchen-dining.webp','palacio-musical-dining-area.webp',
 'palacio-musical-outdoor-dining.webp','palacio-musical-master-suite-1.webp','palacio-musical-master-suite-2.webp',
 'palacio-musical-bedroom-3.webp','palacio-musical-bedroom-4.webp','palacio-musical-garden-terrace.webp',
 'palacio-musical-villa-entrance.jpg','studio 1 (1).jpg','studio 1 (2).jpg','studio 1 (3).jpg','studio 1 (4).jpg',
 'studio 1 (5).jpg','studio 1 (6).jpg','Studio 1 (7).jpg','image (15).webp','image (16).webp','image (17).webp',
 'image (18).webp','image (19).webp']

def fetch(name, dest):
    url = SRC + urllib.parse.quote(name)
    if name.endswith('.webp'):
        # the server cannot read webp: get it as JPG through the wsrv.nl image service
        url = 'https://wsrv.nl/?url=' + urllib.parse.quote(url, safe='') + '&output=jpg&q=90'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=60) as r, open(dest, 'wb') as f:
        f.write(r.read())

def tools():
    t = {}
    try:
        from PIL import Image, features
        t['pil'] = True
        try: t['pil_webp'] = features.check('webp')
        except Exception: t['pil_webp'] = False
    except Exception:
        t['pil'] = False; t['pil_webp'] = False
    t['convert'] = shutil.which('convert'); t['dwebp'] = shutil.which('dwebp')
    return t

def to_jpg(src, big, thumb, T):
    # big: max 1200 wide; thumb: 250x187 center crop
    tmp = src
    if src.endswith('.webp') and not T['pil_webp']:
        tmp = src + '.png'
        if T['dwebp']: subprocess.check_call([T['dwebp'], '-quiet', src, '-o', tmp])
        else: subprocess.check_call([T['convert'], src, tmp])
    if T['pil']:
        from PIL import Image
        im = Image.open(tmp).convert('RGB')
        w, h = im.size
        if w > 1200: im = im.resize((1200, int(h * 1200 / w)), Image.LANCZOS)
        im.save(big, 'JPEG', quality=85, optimize=True)
        tw, th = 250, 187; r = max(tw / w, th / h)
        t = Image.open(tmp).convert('RGB').resize((int(w * r) + 1, int(h * r) + 1), Image.LANCZOS)
        L = (t.size[0] - tw) // 2; U = (t.size[1] - th) // 2
        t.crop((L, U, L + tw, U + th)).save(thumb, 'JPEG', quality=82)
    else:
        subprocess.check_call([T['convert'], tmp, '-resize', '1200x>', '-quality', '85', big])
        subprocess.check_call([T['convert'], tmp, '-resize', '250x187^', '-gravity', 'center', '-extent', '250x187', '-quality', '82', thumb])

T = tools()
print('@@ Tools:', T)
if not (T['pil'] or T['convert']):
    print('!! No PIL and no ImageMagick: cannot convert. Stop.'); sys.exit(1)
work = '/root/pm4194'; os.makedirs(work, exist_ok=True)
if not APPLY:
    fetch(NAMES[1], work + '/test_raw.jpg')
    to_jpg(work + '/test_raw.jpg', work + '/test.jpg', work + '/test_t.jpg', T)
    print('@@ Test download and conversion OK:', os.path.getsize(work + '/test.jpg'), 'bytes')
    page = open(PAGE, encoding='utf-8', errors='surrogateescape').read()
    print('@@ Page has', page.count('<p class="photo">'), 'photo blocks and', page.count('ultimate-estate/opt/thumbs/'), 'thumbnails now')
    print('@@ PREVIEW only. Run again with --aplicar'); sys.exit(0)

os.makedirs(DIR + '/thumbs', exist_ok=True)
ok = []
for i, n in enumerate(NAMES, 1):
    raw = '%s/%d.jpg' % (work, i)
    try:
        fetch(n, raw)
        to_jpg(raw, '%s/%d.jpg' % (DIR, i), '%s/thumbs/%d.jpg' % (DIR, i), T)
        ok.append(i); print('   ok', i, n)
    except Exception as e:
        print('   !! failed', i, n, e)
os.system('chown -R --reference=%s %s' % (os.path.dirname(DIR), DIR))
if len(ok) < 20:
    print('!! Too few photos converted, page NOT changed'); sys.exit(1)

page = open(PAGE, encoding='utf-8', errors='surrogateescape').read()
bk = '/root/respaldos/photos4194_' + time.strftime('%Y%m%d_%H%M%S') + '.html'
os.makedirs('/root/respaldos', exist_ok=True); shutil.copy2(PAGE, bk)
alt = 'The Ultimate Event Beachfront Estate, Tambor, Costa Rica'
def link(i):
    return '<a href="%s%d.jpg"><img src="%sthumbs/%d.jpg" alt="%s" width="250" height="187"></a>' % (CDN, i, CDN, i, alt)
blocks = [m.start() for m in re.finditer(r'<p class="photo">', page)]
# fill existing photo blocks in order with the new photos, same count each, rest in the last block
counts = []
for s in blocks:
    e = page.find('</p>', s)
    counts.append(page[s:e].count('<a href='))
seq = list(ok); out = page; shift = 0
for bi, s in enumerate(blocks):
    s += shift; e = out.find('</p>', s)
    blk = out[s:e]
    take = counts[bi] if bi < len(blocks) - 1 else len(seq)
    mine, seq = seq[:take], seq[take:]
    span = re.search(r'<span class="to_enlarge">.*?</span>', blk, re.S)
    new = '<p class="photo">\n                  ' + ''.join(link(i) for i in mine)
    if span: new += '\n                  ' + span.group(0)
    new += '\n                '
    out = out[:s] + new + out[e:]
    shift += len(new) - len(blk)
# social image
out = re.sub(r'(<meta property="og:image" content=")[^"]*(")', r'\g<1>' + CDN + '1.jpg\\2', out)
open(PAGE, 'w', encoding='utf-8', errors='surrogateescape').write(out)
print('@@ DONE. Photos on the page:', len(ok), '| blocks:', counts)
print('@@ Backup:', bk)
print('@@ Check: https://www.propertiesincostarica.com/properties/tambor/for_rent/ultimate-estate.html')

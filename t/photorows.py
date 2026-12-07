#!/usr/bin/env python3
# Spreads a property page's photos in rows of 3 between the text sections, like Whale Bay Villa.
# Same photos, same order, same text. Backup first. Use --test to only show the result.
# Usage: python3 photorows.py properties/caribe/for-sale/jungle-views.html [--test]
import re, sys, os, shutil, time
W = '/var/www/propertiesincostarica.com/web/'
args = [a for a in sys.argv[1:] if not a.startswith('--')]
TEST = '--test' in sys.argv
P = args[0] if args[0].startswith('/') else W + args[0].replace('https://www.propertiesincostarica.com/', '').lstrip('/')
t = open(P, encoding='utf-8', errors='surrogateescape').read()
TAG = '<!-- InstanceBeginEditable name="content" -->'
s = t.index(TAG) + len(TAG)
e = t.index('<!-- InstanceEndEditable -->', s)
c = t[s:e]
blocks = re.findall(r'<p class="photo">.*?</p>', c, re.S)
links = []
for b in blocks:
    links += re.findall(r'<a [^>]*href="[^"]+"[^>]*>\s*<img [^>]+>\s*</a>', b)
n = len(links)
if n < 4:
    print('ERROR: solo %d fotos, no cambie nada.' % n); raise SystemExit
top = c.strip().startswith('<p class="photo">')
for b in blocks:
    c = c.replace(b, '', 1)
c = re.sub(r'\n{3,}', '\n\n', c)
sizes = [3] * (n // 3)
if n % 3 == 2: sizes.append(2)
elif n % 3 == 1: sizes[-1] = 2; sizes.append(2)
rows, k = [], 0
for z in sizes:
    rows.append(links[k:k + z]); k += z
def html(row, first):
    return ('\n<p class="photo">\n  ' + ''.join(row) +
            ('\n  <span class="to_enlarge">Click on the pictures to enlarge</span>' if first else '') + '\n</p>\n')
out_rows = list(rows)
if top:
    c = html(out_rows.pop(0), True) + c
# text paragraphs at the top level (not inside lists), long enough to be a section
paras = [m for m in re.finditer(r'<p(?![^>]*class="photo")[^>]*>(.*?)</p>', c, re.S)
         if len(re.sub(r'<[^>]+>', '', m.group(1))) > 80]
R, Pn = len(out_rows), len(paras)
if Pn:
    picks = sorted(set(min(Pn - 1, int(round((i + 1) * Pn / float(R))) - 1) for i in range(R))) if R <= Pn else list(range(Pn))
else:
    picks = []
ins = []
for i, pi in enumerate(picks):
    ins.append((paras[pi].end(), out_rows[i]))
left = out_rows[len(picks):]
first_done = top
for end, row in sorted(ins, key=lambda x: -x[0]):
    pass
# insert from the end so positions stay valid; the first row in page order gets the "click" note
order = sorted(ins, key=lambda x: x[0])
pieces, last = [], 0
for idx, (end, row) in enumerate(order):
    pieces.append(c[last:end]); pieces.append(html(row, (not top) and idx == 0)); last = end
pieces.append(c[last:])
c = ''.join(pieces)
for row in left:
    c += html(row, False)
new = t[:s] + c + t[e:]
print('Fotos: %d | filas: %s' % (n, ', '.join(str(len(r)) for r in rows)))
if new.count('<img') - t.count('<img') != 0:
    print('ERROR: cambio la cantidad de fotos, no guarde nada.'); raise SystemExit
if TEST:
    print('PRUEBA: no se guardo nada'); raise SystemExit
B = '/root/respaldos/photorows-' + time.strftime('%Y%m%d%H%M') + '-' + os.path.basename(P)
os.makedirs('/root/respaldos', exist_ok=True)
shutil.copy2(P, B)
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(new)
print('Respaldo: ' + B)
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('Revisar: https://www.propertiesincostarica.com/' + P[len(W):])
print('LISTO')

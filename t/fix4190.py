#!/usr/bin/env python3
# ID 4190 (jungle-views.html): cleans the text Jacqui sent on Dec 7 if it is on the page:
# takes out the long dashes used as punctuation and fixes "Caribbean Caribbean".
# Photos, price and layout are not touched. Sentences that are not on the page are skipped.
#   python3 fix4190.py            -> preview only, shows what it would change
#   python3 fix4190.py --aplicar  -> saves (backup first in /root/respaldos)
import os, sys, shutil, time
W = '/var/www/propertiesincostarica.com/web/'
P = W + 'properties/caribe/for-sale/jungle-views.html'
AP = '--aplicar' in sys.argv
FIX = [
 (u'Costa Rica – 3BR, Pool, Jungle Views, Fully Furnished',
  u'Costa Rica, 3 Bedrooms, Pool, Jungle Views, Fully Furnished'),
 (u'villa in Puerto Viejo — private pool, jungle views, fully furnished, 7 km from Punta Uva Beach.',
  u'villa in Puerto Viejo with a private pool and jungle views, fully furnished, 7 km from Punta Uva Beach.'),
 (u'Punta Uva Beach — recognized among the Top 50 Beaches in the World in 2025 — and is accessible',
  u'Punta Uva Beach, recognized among the Top 50 Beaches in the World in 2025, and is accessible'),
 (u'separate master suite — a design decision that enhances privacy',
  u'separate master suite, a layout that gives more privacy'),
 (u'Caribbean Caribbean coast', u'Caribbean coast'),
 (u'Wildlife — including monkeys, sloths, toucans, and parrots — is visible',
  u'Wildlife such as monkeys, sloths, toucans and parrots is visible'),
 (u'Day-to-day conveniences — supermarkets, cafés, and restaurants — are accessible',
  u'Daily conveniences such as supermarkets, cafés and restaurants are'),
 (u'(0.82 acres) — private, no 4×4 required', u'(0.82 acres), private, no 4×4 needed'),
 (u'Jungle and mountain panoramas — monkeys', u'Jungle and mountain panoramas with monkeys'),
 (u'Independent rental unit — strong short-term rental demand',
  u'Independent rental unit with strong short term rental demand'),
 (u'coastal destinations — offering a compelling', u'coastal destinations, offering a compelling'),
]
ENT = [(u'—', '&mdash;'), (u'–', '&ndash;'), (u'é', '&eacute;'), (u'×', '&times;')]
def variants(s):
    out = [s]
    for ch, en in ENT:
        out += [x.replace(ch, en) for x in out if ch in x]
    return out
def enc_like(found, b):
    for ch, en in ENT:
        if en in found and ch in b and ch not in found:
            b = b.replace(ch, en)
    return b
if not os.path.exists(P):
    print('ERROR: no existe ' + P + '. No cambie nada.'); raise SystemExit
t = open(P, encoding='utf-8', errors='surrogateescape').read()
new, n, skip = t, 0, 0
for a, b in FIX:
    hit = None
    for v in variants(a):
        if v in new: hit = v; break
    if hit:
        k = new.count(hit)
        new = new.replace(hit, enc_like(hit, b)); n += k
        print('CAMBIA (%dx): %s' % (k, a[:70]))
    else:
        skip += 1
        print('no esta en la pagina (se salta): %s' % a[:70])
left = new.count(u'—') + new.count('&mdash;')
print('\nCambios: %d | saltadas: %d | rayas largas que quedan en la pagina: %d' % (n, skip, left))
if n == 0:
    print('Nada que cambiar. LISTO'); raise SystemExit
if not AP:
    print('PRUEBA: no se guardo nada. Para guardar: python3 fix4190.py --aplicar'); raise SystemExit
B = '/root/respaldos/jungle-views-' + time.strftime('%Y%m%d%H%M') + '.html'
os.makedirs('/root/respaldos', exist_ok=True)
shutil.copy2(P, B)
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(new)
print('Respaldo: ' + B)
print('Para deshacer: cp %s %s' % (B, P))
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('Revisar: https://www.propertiesincostarica.com/properties/caribe/for-sale/jungle-views.html')
print('LISTO')

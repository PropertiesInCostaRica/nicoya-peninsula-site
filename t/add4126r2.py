# Agrega la tarjeta de #4126 Casa Blanca a rentals_2.html (esa pagina no tiene bloque Featured): la pone de primera en la lista.
import re, shutil, time, os
W = '/var/www/propertiesincostarica.com/web/'
def rd(f): return open(f, encoding='utf-8', errors='surrogateescape').read()
src = rd(W + 'vacation_rentals.html')
card = next((a for a in re.findall(r'<article class="listing".*?</article>', src, re.S) if 'catalinasvilla' in a), None)
if not card: raise SystemExit('No encontre la tarjeta de 4126 en vacation_rentals.html')
P = W + 'rentals_2.html'
s = rd(P)
if 'catalinasvilla' in s: raise SystemExit('Ya estaba en rentals_2.html')
INI = '<!--###################INI#####################-->'; FIN = '<!--###################FIN#####################-->'
m = re.search(re.escape(INI) + r'\s*<article class="listing"', s) or re.search(r'<article class="listing"', s)
if not m: raise SystemExit('No encontre la lista de propiedades en rentals_2.html')
os.makedirs('/root/respaldos', exist_ok=True)
shutil.copy2(P, '/root/respaldos/rentals_2.html.add4126.' + time.strftime('%Y%m%d%H%M'))
s = s[:m.start()] + INI + '\n' + card + '\n' + FIN + '\n' + s[m.start():]
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('Agregada #4126 en rentals_2.html (primera de la lista)')
print('Ver: https://www.propertiesincostarica.com/rentals_2.html')
print('LISTO')

# #4126 Casa Blanca: la descripcion decia "accommodating 10 guests"; lo correcto es 8 huespedes comodamente.
import shutil, time
P = '/var/www/propertiesincostarica.com/web/properties/catalinas/for_rent/catalinasvilla.html'
s = open(P, encoding='utf-8', errors='surrogateescape').read()
n = s.count('accommodating 10 guests')
if not n: raise SystemExit('No encontre "accommodating 10 guests" (quizas ya estaba corregido)')
shutil.copy2(P, '/root/respaldos/catalinasvilla.html.guests.' + time.strftime('%Y%m%d%H%M'))
s = s.replace('accommodating 10 guests', 'comfortably accommodating 8 guests')
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('Cambiado %d vez/veces: ahora dice "comfortably accommodating 8 guests"' % n)
print('Ver: https://www.propertiesincostarica.com/properties/catalinas/for_rent/catalinasvilla.html')
print('LISTO')

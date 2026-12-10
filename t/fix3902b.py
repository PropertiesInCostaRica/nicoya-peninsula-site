# #3902: quitar mencion de Airbnb. Respaldo en /root/respaldos/
import shutil, time
P = '/var/www/propertiesincostarica.com/web/properties/atenas/for_sale/mountain-views.html'
shutil.copy2(P, '/root/respaldos/mountain-views-' + time.strftime('%Y%m%d%H%M') + '.html')
s = open(P, encoding='utf-8', errors='surrogateescape').read()
s = s.replace(' The owner has already rented it for events and on Airbnb.', '')
s = s.replace('                    <li>Already rented for events and on Airbnb</li>\n', '')
open(P, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('Airbnb todavia en la pagina:', 'Airbnb' in s)

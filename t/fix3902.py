# #3902 Atenas: 700 m2 y texto nuevo mas accesible. Respaldo en /root/respaldos/fix3902-FECHA
import os, re, glob, shutil, time
W = '/var/www/propertiesincostarica.com/web'
B = '/root/respaldos/fix3902-' + time.strftime('%Y%m%d%H%M')
os.makedirs(B, exist_ok=True)
OLD = 'Construction: 800 m2 (8,611 sq.ft.)'
NEW = 'Construction: 700 m2 (7,535 sq.ft.)'
P = W + '/properties/atenas/for_sale/mountain-views.html'

DESC = ('<p>Picture your own private hilltop in Atenas, with wide mountain and valley views from every room. '
        'This 700 m2 home sits on one hectare (2.47 acres) of land and has 4 bedrooms and 3.5 bathrooms, '
        'with plenty of room for the whole family and for guests. Outside you will find a pool and Jacuzzi, '
        'a private tennis court, an outdoor shower and dozens of fruit trees: mango, banana, avocado, lemon, guava and more.</p>\n'
        '                <p>It works as a full time home, a place to retire, a family gathering spot or a vacation rental. '
        'The owner has already rented it for events and on Airbnb. Atenas is known for its mild, spring like weather all year, '
        'and the house is just 8 minutes from town and about 40 minutes from the airport and from Santa Ana.</p>\n\n'
        '                <h2>Highlights:</h2>\n'
        '                  <ul>\n'
        '                    <li>Mountain and valley views from every room</li>\n'
        '                    <li>700 m2 home on 1 hectare (2.47 acres)</li>\n'
        '                    <li>4 bedrooms and 3.5 bathrooms</li>\n'
        '                    <li>Pool, Jacuzzi and private tennis court</li>\n'
        '                    <li>Dozens of fruit trees</li>\n'
        '                    <li>Built in 2007, 100% concrete construction</li>\n'
        '                    <li>Already rented for events and on Airbnb</li>\n'
        '                    <li>No HOA</li>\n'
        '                    <li>8 minutes from Atenas, about 40 minutes from the airport</li>\n'
        '                  </ul>')
META = ('Atenas mountain view home on 1 hectare: 4 bedrooms, 3.5 baths, pool, Jacuzzi, tennis court and fruit trees. '
        '8 minutes from town, 40 minutes from the airport.')

def save(f, s):
    rel = os.path.relpath(f, W)
    os.makedirs(os.path.dirname(os.path.join(B, rel)), exist_ok=True)
    shutil.copy2(f, os.path.join(B, rel))
    open(f, 'w', encoding='utf-8').write(s)

# 1. Pagina de la propiedad
s = open(P, encoding='utf-8', errors='surrogateescape').read()
o = s
s = s.replace(OLD, NEW)
s = re.sub(r'<p>Beautiful Atenas Mountain Estate includes.*?</p>', lambda m: DESC, s, count=1, flags=re.S)
s = re.sub(r'(<meta (?:name|property)="(?:og:)?description" content=")[^"]*(")', lambda m: m.group(1) + META + m.group(2), s)
if s != o:
    save(P, s); print('Pagina #3902 actualizada:', 'texto nuevo' if 'Picture your own private hilltop' in s else 'SIN texto', '/', '700 m2' if NEW in s else 'SIN 700')
else:
    print('Pagina #3902: sin cambios')

# 2. Tarjetas de #3902 en otras paginas (solo el article que enlaza mountain-views.html)
n = 0
for f in glob.glob(W + '/**/*.htm*', recursive=True):
    try:
        s = open(f, encoding='utf-8', errors='surrogateescape').read()
    except Exception:
        continue
    if 'mountain-views.html' not in s or OLD not in s:
        continue
    def fix(m):
        a = m.group(0)
        return a.replace(OLD, NEW) if 'mountain-views.html' in a else a
    t = re.sub(r'<article\b.*?</article>', fix, s, flags=re.S)
    if t != s:
        save(f, t); n += 1
print('Tarjetas corregidas en', n, 'paginas')
left = [os.path.relpath(f, W) for f in glob.glob(W + '/**/*.htm*', recursive=True)
        if 'mountain-views.html' in open(f, encoding='utf-8', errors='ignore').read()
        and re.search(r'<article\b(?:(?!</article>).)*mountain-views\.html(?:(?!</article>).)*800 m2', open(f, encoding='utf-8', errors='ignore').read(), re.S)]
print('Tarjetas que aun dicen 800 m2:', left or 'ninguna')
print('Respaldo:', B)

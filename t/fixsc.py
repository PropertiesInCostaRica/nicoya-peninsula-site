#!/usr/bin/env python3
# Search Console: Soft 404 + Blocked (403) = empty folders like /properties/tambor/ -> 301 to their area page.
# Duplicate without canonical = adds <link rel="canonical"> to the pages missing it.
# Backs up .htaccess and every page it touches; undoes the .htaccess change if the homepage stops answering.
import os, re, glob, shutil, subprocess, time
W = '/var/www/propertiesincostarica.com/web/'
HT = W + '.htaccess'
SITE = 'https://www.propertiesincostarica.com'
B = '/root/respaldos/fixsc-' + time.strftime('%Y%m%d%H%M') + '/'
os.makedirs(B, exist_ok=True)
shutil.copy2(HT, B + 'htaccess')
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
def wr(p, s): open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s)
SC = '''properties/herradura manuel_antonio properties/san_jose properties/ciudad_colon properties/liberia properties/hermosa
properties/playas_del_coco properties/montezuma properties/Montezuma properties/rohrmoser properties/uvita properties/santa_ana
properties/grecia properties/atenas properties/avalon properties/perez_zeledon properties/puriscal properties/lindora
properties/hacienda_pinilla properties/malpais properties/puntarenas properties/manuel_antonio properties/cariari properties/flamingo
properties/puntarenas/caldera properties/sierpe properties/central-valley properties/ojochal properties/santa_cruz properties/catalinas
espanol/propiedades/san-jose properties/caribe properties/tambor properties/playa-grande properties/paquera properties/quepos
properties/san-ramon espanol/propiedades/tamarindo espanol/propiedades/osa'''.split()
# every other folder under /properties/ with no index page gets the same treatment
for d in glob.glob(W + 'properties/*/'):
    rel = d[len(W):].rstrip('/')
    if rel not in SC and os.path.basename(rel) not in ('Images', 'images', 'forms', 'gallery', 'css', 'js'): SC.append(rel)
ROOT = [os.path.basename(p) for p in glob.glob(W + '*.htm*') if '-nuevo' not in p and 'demo' not in p]
ALIAS = {'manuel_antonio': 'manuel antonio', 'hermosa': 'jaco', 'herradura': 'jaco', 'playas_del_coco': 'coco', 'malpais': 'mal pais',
         'santa_cruz': 'tamarindo', 'playa-grande': 'tamarindo', 'avalon': 'escazu', 'lindora': 'santa ana', 'cariari': 'heredia',
         'san_jose': 'escazu', 'rohrmoser': 'rohrmoser', 'ciudad_colon': 'colon', 'central-valley': 'central valley', 'caldera': 'puntarenas',
         'catalinas': 'catalinas', 'hacienda_pinilla': 'pinilla', 'osa': 'osa', 'sierpe': 'osa', 'ojochal': 'ojochal', 'caribe': 'caribbean',
         'paquera': 'tambor', 'perez_zeledon': 'perez', 'uvita': 'uvita', 'quepos': 'manuel antonio'}
def norm(s): return re.sub(r'[^a-z]', '', s.lower())
def target(rel):
    name = rel.rstrip('/').split('/')[-1].lower()
    keys = [ALIAS.get(name, name), name]
    for k in keys:
        n = norm(k)
        if len(n) < 3: continue
        hits = [f for f in ROOT if n in norm(f)]
        if hits:
            hits.sort(key=lambda f: (0 if 'real' in f.lower() else 1, len(f)))
            return '/' + hits[0]
    return '/listings.html' if os.path.exists(W + 'listings.html') else '/'
def has_index(rel):
    return any(os.path.exists(W + rel + '/' + i) for i in ('index.html', 'index.htm', 'index.php'))
rules = []
for rel in SC:
    if os.path.isdir(W + rel) and has_index(rel): continue
    t = target(rel)
    rules.append('RedirectMatch 301 ^/%s/?$ %s%s' % (re.escape(rel).replace('\\/', '/'), SITE, t))
    print('  /%s/  ->  %s' % (rel, t))
s = rd(HT)
s = re.sub(r'\n# fixsc \(Claude\) start.*?# fixsc \(Claude\) end\n', '\n', s, flags=re.S)
wr(HT, s.rstrip('\n') + '\n\n# fixsc (Claude) start\n' + '\n'.join(rules) + '\n# fixsc (Claude) end\n')
print('%d carpetas vacias redirigidas' % len(rules))
# canonical tags
CAN = ['index.html', 'properties/escazu/for_rent/fully_furnished_loft_style_condo_with_views.html',
       'properties/santa_ana/for_sale/build_a_dream_home.html', 'properties/escazu/for_sale/stand-alone-home.html', 'espanol/articulos/index.htm']
for rel in CAN:
    p = W + rel
    if not os.path.exists(p): print('  no existe ' + rel); continue
    t = rd(p)
    if re.search(r'<link[^>]+rel=["\']canonical', t, re.I): print('  ya tenia canonical: ' + rel); continue
    url = SITE + '/' + ('' if rel == 'index.html' else rel)
    t2, n = re.subn(r'(<head[^>]*>)', r'\1\n<link rel="canonical" href="%s">' % url, t, count=1, flags=re.I)
    if not n: print('  OJO sin <head>: ' + rel); continue
    shutil.copy2(p, B + rel.replace('/', '_'))
    wr(p, t2); print('  canonical agregado: ' + rel)
time.sleep(1)
def code(u): return sh("curl -s -o /dev/null -w '%%{http_code}' '%s%s'" % (SITE, u))
home = code('/')
if home != '200':
    shutil.copy2(B + 'htaccess', HT); print('ERROR: la portada respondio %s, deshice el cambio de .htaccess' % home); raise SystemExit(1)
for u in ('/', '/beach.html', '/properties/tambor/', '/properties/atenas/', '/espanol/propiedades/tamarindo/'):
    print('  %s -> %s' % (u, code(u)))
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('Respaldo: ' + B)
print('LISTO')

#!/usr/bin/env python3
# Removes the old shared keys (pcrkey, pcrkey2017, pcrkey2020) from every authorized_keys
# file on this server, ONLY if Mirtha's new key (mirtha-2026) is already installed for ubuntu.
# Other keys (for example Luis's on the git user) are kept and listed. Backup first.
import os, re, glob, time, shutil

NEW = 'mirtha-2026'
UBU = '/home/ubuntu/.ssh/authorized_keys'
OLD = re.compile(r'pcrkey', re.I)

if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i). No cambie nada.'); raise SystemExit
if not os.path.exists(UBU) or NEW not in open(UBU).read():
    print('ERROR: la llave nueva (' + NEW + ') NO esta instalada para ubuntu.')
    print('No cambie nada, para que no se quede sin acceso. Haga primero los pasos A, B y C.')
    raise SystemExit

def label(l):
    parts = l.split()
    for i, p in enumerate(parts):
        if p.startswith(('ssh-', 'ecdsa-')) and i + 2 <= len(parts):
            return parts[i] + ' ...' + parts[i + 1][-12:] + ' ' + ' '.join(parts[i + 2:])
    return l[:60]

stamp = time.strftime('%Y%m%d-%H%M%S')
bkdir = '/root/respaldos/keys-' + stamp
files = sorted(set(glob.glob('/root/.ssh/authorized_keys*') + glob.glob('/home/*/.ssh/authorized_keys*')))
removed = 0
for f in files:
    if not os.path.isfile(f):
        continue
    lines = open(f).read().split('\n')
    keep, gone = [], []
    for l in lines:
        s = l.strip()
        if s and not s.startswith('#') and OLD.search(s) and NEW not in s:
            gone.append(l)
        else:
            keep.append(l)
    print('\n-- ' + f)
    if gone:
        dst = bkdir + f
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(f, dst)
        with open(f, 'w') as h:
            h.write('\n'.join(keep))
        for l in gone:
            print('   QUITADA: ' + label(l))
        removed += len(gone)
    for l in keep:
        if l.strip() and not l.strip().startswith('#'):
            print('   queda:   ' + label(l))

print('\nLlaves viejas quitadas: %d' % removed)
print('Llave nueva para ubuntu: ' + ('SI' if NEW in open(UBU).read() else 'NO, REVISAR'))
if removed:
    print('Respaldo: ' + bkdir + '  (para deshacer, copiar esos archivos de vuelta)')
print('\nNO cierre esta ventana. Pruebe en OTRA ventana que la llave nueva entra')
print('y que la vieja (pcrkey2020.pem) ya NO entra.')
print('LISTO')

#!/usr/bin/env python3
# Listing System server: removes Daniel's 2 keys (kronos@Daniels-MacBook-Pro.local) from the git user.
# Backup first. Keeps every other key (Luis, PCR iMac, servidor_prueba). Nothing else changes.
import os, shutil, time, pwd
if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i). No cambie nada.'); raise SystemExit
F = '/home/git/.ssh/authorized_keys'
if not os.path.isfile(F):
    print('ERROR: no existe ' + F + '. No cambie nada.'); raise SystemExit
lines = open(F).read().split('\n')
out = [l for l in lines if 'kronos@Daniels-MacBook-Pro' not in l]
gone = len(lines) - len(out)
if gone == 0:
    print('No habia llaves de Daniel. No cambie nada.'); raise SystemExit
B = '/root/respaldos'
os.makedirs(B, exist_ok=True)
bk = B + '/git-authorized_keys-' + time.strftime('%Y%m%d%H%M')
shutil.copy2(F, bk)
st = os.stat(F)
open(F, 'w').write('\n'.join(out))
os.chown(F, st.st_uid, st.st_gid); os.chmod(F, st.st_mode & 0o777)
print('Llaves de Daniel quitadas: %d' % gone)
print('Respaldo: ' + bk)
print('Llaves que quedan en el usuario git:')
for l in out:
    p = l.split()
    if len(p) >= 2 and not l.startswith('#'):
        print('   ' + (' '.join(p[2:]) or '(sin nombre)'))
print('Para deshacer: cp %s %s' % (bk, F))
print('LISTO')

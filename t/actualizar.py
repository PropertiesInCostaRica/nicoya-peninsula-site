#!/usr/bin/env python3
# Lista las actualizaciones pendientes. Con --aplicar instala SOLO las de la misma version de Ubuntu
# (apt-get upgrade, sin cambiar de version ni instalar paquetes nuevos), conservando la configuracion actual.
import subprocess, sys
AP = '--aplicar' in sys.argv
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
sh("apt-get update -qq")
lst = [l for l in sh("apt list --upgradable 2>/dev/null").splitlines() if '/' in l]
imp = ('mysql','mariadb','php','apache','openssl','libssl','linux','openssh','sudo','python')
print('== %d actualizaciones pendientes ==' % len(lst))
for l in lst:
    n = l.split('/')[0]; seg = 'SEGURIDAD' if 'security' in l or 'esm' in l else ''
    marca = '  <== importante' if n.startswith(imp) else ''
    print('%-40s %s%s' % (n, seg, marca))
print('\nSe quedarian sin instalar (necesitan paquetes nuevos):', sh("apt-get -s upgrade 2>/dev/null | grep -A20 'kept back' | grep '^ ' | xargs") or 'ninguna')
print('Espacio libre:', sh("df -h / | tail -1 | awk '{print $4}'"))
if not AP: print('\nPRUEBA: no se instalo nada. Para instalar:  - --aplicar'); sys.exit()
print('\nInstalando...')
print(sh("DEBIAN_FRONTEND=noninteractive apt-get -y -o Dpkg::Options::=--force-confold upgrade 2>&1 | tail -5"))
print('\nServicios:')
for s in ('apache2','mysql','mariadb'):
    r = sh("systemctl is-active %s 2>/dev/null" % s)
    if r in ('active','failed','activating'): print(' ', s, r)
print('Reinicio necesario:', 'SI' if sh("test -f /var/run/reboot-required && echo y") else 'no')
print('LISTO')

#!/usr/bin/env python3
# Libera espacio en el disco principal SIN perder datos del sitio:
# - borra cache de apt y recorta el journal a 100M
# - MUEVE logs viejos y el log grande de Apache al disco grande (/mnt/log-archive), comprimidos
# - quita solo los "linux-aws-headers" viejos (no el kernel en uso, no otras librerias)
# Sin --aplicar solo muestra lo que haria.
import subprocess, sys, os, time
AP = '--aplicar' in sys.argv
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
def libre(): return sh("df -h / | tail -1 | awk '{print $4\" libres (\"$5\" usado)\"}'")
cur = sh("uname -r").replace('-aws','')
heads = [h for h in sh("dpkg -l 'linux-aws-headers-*' 2>/dev/null | awk '/^ii/{print $2}'").split() if cur not in h]
BIG = '/var/log/apache2/other_vhosts_access.log'
ARC = '/mnt/log-archive'
print('Antes:', libre())
print('1) Cache apt:', sh("du -sh /var/cache/apt | cut -f1"))
print('2) Journal:', sh("journalctl --disk-usage 2>/dev/null | grep -oE '[0-9.]+[KMG]'"), '-> se deja en 100M')
print('3) Logs .gz de mas de 30 dias -> se MUEVEN a', ARC, ':', sh("find /var/log -type f -name '*.gz' -mtime +30 | wc -l"), 'archivos')
print('4) Log grande de Apache -> copia comprimida en', ARC, 'y se vacia:', sh("du -sh %s 2>/dev/null | cut -f1" % BIG))
print('5) Headers viejos a quitar:', len(heads), '| kernel en uso (NO se toca):', sh("uname -r"))
if not AP:
    print('\nPRUEBA: no se cambio nada. Para aplicar:  - --aplicar'); sys.exit()
os.makedirs(ARC, exist_ok=True)
sh("apt-get clean"); sh("journalctl --vacuum-size=100M")
sh("find /var/log -type f -name '*.gz' -mtime +30 -exec sh -c 'd=%s/$(dirname \"$1\"); mkdir -p \"$d\"; mv \"$1\" \"$d\"/' _ {} \\;" % ARC)
st = time.strftime('%Y%m%d')
if os.path.exists(BIG) and sh("gzip -c %s > %s/other_vhosts_access-%s.log.gz && echo ok" % (BIG, ARC, st)) == 'ok':
    sh("truncate -s 0 %s" % BIG); print('Log de Apache guardado en', ARC)
else: print('AVISO: no se pudo copiar el log de Apache; no se vacio')
if heads: print(sh("DEBIAN_FRONTEND=noninteractive apt-get -y purge %s 2>&1 | tail -2" % ' '.join(heads)))
print('\nDespues:', libre()); print('LISTO')

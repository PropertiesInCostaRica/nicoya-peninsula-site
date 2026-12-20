#!/usr/bin/env python3
# Libera espacio SOLO en cosas seguras: cache de apt, logs del sistema, logs viejos comprimidos,
# versiones viejas del sistema (kernels) que ya no se usan. NO toca el sitio, fotos ni base de datos.
# Sin --aplicar solo muestra lo que haria.
import subprocess, sys
AP = '--aplicar' in sys.argv
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
def libre(): return sh("df -h / | tail -1 | awk '{print $4\" libres (\"$5\" usado)\"}'")
print('Antes:', libre())
print('\n1) Cache de instaladores (apt):', sh("du -sh /var/cache/apt | cut -f1"))
print('2) Logs del sistema (journal):', sh("journalctl --disk-usage 2>/dev/null | grep -oE '[0-9.]+[KMG]'") or '0')
print('3) Logs viejos comprimidos (mas de 30 dias):', sh("find /var/log -type f -name '*.gz' -mtime +30 -print0 | du -ch --files0-from=- 2>/dev/null | tail -1 | cut -f1") or '0')
print('4) Versiones viejas del sistema (kernels y paquetes sin uso):')
print(sh("apt-get -s autoremove --purge 2>/dev/null | grep '^Purg' | awk '{print \"   \"$2}'") or '   (ninguna)')
print('   Version en uso (NO se toca):', sh("uname -r"))
if not AP:
    print('\nPRUEBA: no se borro nada. Para limpiar, corre el mismo comando con  - --aplicar')
    sys.exit()
print('\nLimpiando...')
sh("apt-get clean")
sh("journalctl --vacuum-size=100M")
sh("find /var/log -type f -name '*.gz' -mtime +30 -delete")
print(sh("DEBIAN_FRONTEND=noninteractive apt-get -y autoremove --purge 2>&1 | tail -3"))
print('\nDespues:', libre())
print('LISTO')

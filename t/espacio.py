#!/usr/bin/env python3
# SOLO LECTURA: que ocupa el disco. No cambia nada.
import subprocess
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
print('== Sistema ==')
print(sh("lsb_release -ds 2>/dev/null"), '|', sh("apt list --upgradable 2>/dev/null | grep -vc '^Listing'"), 'actualizaciones pendientes')
print('\n== Todos los discos ==')
print(sh("df -h -x tmpfs -x devtmpfs -x squashfs"))
print('\n== Lo mas grande en el disco principal (/) ==')
print(sh("du -xh --max-depth=2 / 2>/dev/null | sort -rh | head -15"))
print('\n== Cosas que se pueden limpiar sin riesgo ==')
print('Cache de apt:', sh("du -sh /var/cache/apt 2>/dev/null | cut -f1"))
print('Journal (logs del sistema):', sh("journalctl --disk-usage 2>/dev/null | grep -oE '[0-9.]+[MG]'"))
print('Logs viejos comprimidos:', sh("find /var/log -name '*.gz' -o -name '*.[0-9]' 2>/dev/null | xargs du -ch 2>/dev/null | tail -1 | cut -f1"))
print('Kernels instalados:', sh("dpkg -l 'linux-image-[0-9]*' 2>/dev/null | grep -c '^ii'"), '| en uso:', sh("uname -r"))
print('Archivos grandes en /tmp:', sh("du -sh /tmp 2>/dev/null | cut -f1"))
print('\n== Archivos de mas de 200 MB en / ==')
print(sh("find / -xdev -type f -size +200M -printf '%s %p\\n' 2>/dev/null | sort -rn | head -10 | awk '{printf \"%.0f MB  %s\\n\",$1/1048576,$2}'") or '(ninguno)')
print('\nLISTO (no se cambio nada)')

#!/usr/bin/env python3
# SOLO LECTURA: fechas de la llave EKLjb8s en git y si todavia puede entrar.
import re, glob, gzip, subprocess
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
lines = []
for f in sorted(glob.glob('/var/log/auth.log*'), reverse=True):
    try:
        op = gzip.open if f.endswith('.gz') else open
        with op(f, 'rt', errors='replace') as h: lines += h.readlines()
    except Exception: pass
d = {}
for l in lines:
    m = re.search(r'Accepted publickey for (\S+) from (\S+).*SHA256:(\S+)', l)
    if m and m.group(3).startswith(('EKLjb8s','W26ufsRi')):
        k = (m.group(3)[:8], m.group(1), m.group(2)); d.setdefault(k, []).append(l[:15])
print('== Llaves viejas: usuario | IP | primera vez | ultima vez | veces ==')
for (k,u,ip), v in d.items(): print(k, u, ip, '|', v[0], '|', v[-1], '|', len(v))
print('\n== Donde busca llaves el servidor ==')
print(sh("sshd -T 2>/dev/null | grep -Ei '^authorizedkeys'"))
print(sh("ls -la /home/*/.ssh/ /root/.ssh/ 2>/dev/null"))
print('\n== Esas llaves siguen en algun archivo? ==')
for f in sh("ls /home/*/.ssh/authorized_keys* /root/.ssh/authorized_keys* /etc/ssh/authorized_keys* 2>/dev/null").split():
    for line in sh("ssh-keygen -lf %s 2>/dev/null" % f).splitlines():
        if 'EKLjb8s' in line or 'W26ufsRi' in line: print('SIGUE ACTIVA:', f, line)
print('\nLISTO (no se cambio nada)')

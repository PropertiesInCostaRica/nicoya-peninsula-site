#!/usr/bin/env python3
# SOLO LECTURA: quien entro (o intento entrar) al servidor. No cambia nada.
import subprocess, re, glob, gzip, collections, os
def sh(c): return subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout.strip()
print('== Conectados ahora ==')
print(sh('who') or '(nadie mas)')
print('\n== Ultimos ingresos exitosos (last) ==')
print(sh("last -a -n 40 | grep -v '^reboot' | head -40"))
lines = []
for f in sorted(glob.glob('/var/log/auth.log*')):
    try:
        op = gzip.open if f.endswith('.gz') else open
        with op(f, 'rt', errors='replace') as h: lines += h.readlines()
    except Exception: pass
acc = collections.Counter(); fail = collections.Counter(); users = collections.Counter()
for l in lines:
    m = re.search(r'Accepted (\S+) for (\S+) from (\S+)', l)
    if m: acc[(m.group(2), m.group(3), m.group(1))] += 1; continue
    m = re.search(r'(?:Failed password|Invalid user|authentication failure|Connection closed by invalid user|Disconnected from invalid user)\D*?(?:for (?:invalid user )?|user )?(\S+)? ?(?:from|rhost=) ?(\d+\.\d+\.\d+\.\d+)', l)
    if m: fail[m.group(2)] += 1; users[m.group(1) or '?'] += 1
print('\n== Ingresos ACEPTADOS (auth.log, ~4 semanas): usuario | IP | metodo | veces ==')
for (u, ip, meth), n in acc.most_common(30): print('%s | %s | %s | %d' % (u, ip, meth, n))
print('\n== INTENTOS FALLIDOS: total %d desde %d IPs distintas ==' % (sum(fail.values()), len(fail)))
for ip, n in fail.most_common(10): print('  %s  %d intentos' % (ip, n))
print('  Usuarios que probaron:', ', '.join('%s(%d)' % x for x in users.most_common(10)))
print('\n== Llaves autorizadas para entrar ==')
for f in glob.glob('/home/*/.ssh/authorized_keys') + ['/root/.ssh/authorized_keys']:
    if os.path.exists(f):
        print(f); print(sh("ssh-keygen -lf %s 2>/dev/null" % f) or '  (vacio)')
print('\n== Entrar con contrasena permitido? ==')
print(sh("sshd -T 2>/dev/null | grep -Ei '^(passwordauthentication|permitrootlogin|pubkeyauthentication) '"))
print('\nLISTO (no se cambio nada)')

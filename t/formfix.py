#!/usr/bin/env python3
# Fixes form handlers that send mail "From" the visitor's own address.
# Gmail/Yahoo reject those (DMARC). New behavior:
#   From: Properties in Costa Rica <forms@propertiesincostarica.com>
#   Reply-To: <the visitor>   (so "Reply" still goes to the client)
# Without --aplicar it only shows what it would change.
import os, re, sys, shutil, subprocess, time
ROOT = '/var/www/propertiesincostarica.com/web'
SKIP = ('/blog/wp-', '/node_modules/', '/.git/')
APPLY = '--aplicar' in sys.argv
BK = '/root/respaldos/formfix_' + time.strftime('%Y%m%d_%H%M%S')
FROM = 'From: Properties in Costa Rica <forms@propertiesincostarica.com>\\r\\n'
pat = re.compile(r'^(\s*)(\$\w+)\s*(\.=|=)\s*(.*\bFrom:.*?);\s*$')
php = shutil.which('php')
changed = 0
for d, _, fs in os.walk(ROOT):
    if any(s in d + '/' for s in SKIP):
        continue
    for f in fs:
        if not f.endswith(('.php', '.inc')):
            continue
        p = os.path.join(d, f)
        try:
            t = open(p, encoding='utf-8', errors='surrogateescape').read()
        except Exception:
            continue
        if 'From:' not in t:
            continue
        out, hits, other = [], [], []
        for i, l in enumerate(t.split('\n'), 1):
            s = l.strip()
            m = pat.match(l)
            if (m and '$' in m.group(4) and 'forms@' not in l
                    and 'propertiesincostarica.com' not in l
                    and not s.startswith(('//', '#', '*'))):
                ind, var, op, rhs = m.group(1), m.group(2), m.group(3), m.group(4)
                rt = rhs.replace('From:', 'Reply-To:', 1)
                new1 = '%s%s %s "%s";' % (ind, var, op, FROM)
                new2 = '%s%s .= %s;' % (ind, var, rt)
                out += [new1, new2]
                hits.append((i, s, new1.strip(), new2.strip()))
            else:
                out.append(l)
                if ('From:' in l and '$' in l and not s.startswith(('//', '#'))
                        and 'forms@' not in l and 'propertiesincostarica.com' not in l):
                    other.append((i, s))
        if not hits and not other:
            continue
        print('FILE', p.replace(ROOT, ''))
        for i, s, a, b in hits:
            print('  line %d  OLD: %s' % (i, s[:150]))
            print('           NEW: %s' % a)
            print('                %s' % b[:150])
        for i, s in other:
            print('  line %d  (not changed, check by hand): %s' % (i, s[:150]))
        if hits and APPLY:
            dst = BK + p.replace(ROOT, '')
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(p, dst)
            open(p, 'w', encoding='utf-8', errors='surrogateescape').write('\n'.join(out))
            if php:
                r = subprocess.run([php, '-l', p], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                if r.returncode != 0:
                    shutil.copy2(dst, p)
                    print('  !! PHP syntax error, file restored:', r.stdout.decode()[:200])
                    continue
            print('  -> fixed (backup in %s)' % BK)
            changed += 1
print()
if APPLY:
    print('@@ DONE. Files fixed:', changed)
else:
    print('@@ PREVIEW only. If it looks right, run again with --aplicar')

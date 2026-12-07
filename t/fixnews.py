#!/usr/bin/env python3
# Fixes the newsletter form against robots. Backup first, nothing is deleted.
# 1) newsletter.php: rejects names with symbols or numbers, fake @example emails,
#    and more than 3 signups per hour from the same IP. (The blog form had no reCAPTCHA.)
# 2) Moves the 4 old copies (newsletter_base/_respaldo/_test/_old.php) out of the website
#    to /root/respaldos, so nobody can use them (they had no robot check and sent data to Mailchimp).
# 3) Tests the form with a fake robot entry: it must be rejected.
import subprocess, os, time, shutil

def run(args, t=120):
    try:
        return subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=t).stdout.decode('utf-8', 'replace').strip()
    except subprocess.TimeoutExpired:
        return '(tardo demasiado)'

if os.geteuid() != 0:
    print('ERROR: corra esto como root (sudo -i). No cambie nada.'); raise SystemExit

WEB = '/var/www/clients/client1/web1/web'
D = WEB + '/properties/forms/cgi'
F = D + '/newsletter.php'
stamp = time.strftime('%Y%m%d%H%M')
BK = '/root/respaldos/newsletter-' + stamp
os.makedirs(BK, exist_ok=True)

src = open(F, encoding='utf-8').read()
shutil.copy2(F, BK + '/newsletter.php')
print('Respaldo: ' + BK + '/newsletter.php')

ANCHOR = '$notRobot = $skipRobot ? TRUE : (isset($data["g-recaptcha-response"]) && checkRobot($data["g-recaptcha-response"]));'
GUARD = '''
/* 2026-12: anti-robot guard (the blog widget has no reCAPTCHA) */
$pcrName = function ($v) { return is_string($v) && $v !== '' && strlen($v) <= 80 && preg_match("/^[\\\\p{L} .'-]+$/u", $v); };
$pcrFirst = isset($data["first_name"]) ? $data["first_name"] : "";
$pcrLast = isset($data["last_name"]) ? $data["last_name"] : "";
$pcrMail = isset($data["email"]) ? $data["email"] : "";
if (!$pcrName($pcrFirst) || !$pcrName($pcrLast) || preg_match('/@example\\\\.(com|org|net)$/i', $pcrMail) || pcr_too_many()) {
    $response["valid"] = FALSE;
    $response["saved"] = FALSE;
    $response["sent"] = FALSE;
    array_push($response["responseText"], "Please check your name and e-mail.");
    die(json_encode($response));
}
'''
FUNC = '''
/* 2026-12: max 3 signups per hour from the same IP */
function pcr_too_many () {
    $ip = preg_replace('/[^0-9a-fA-F:.]/', '', $_SERVER['REMOTE_ADDR']);
    $f = sys_get_temp_dir() . '/pcrnl_' . md5($ip);
    $now = time();
    $t = array();
    if (is_file($f)) {
        foreach (explode(',', (string) @file_get_contents($f)) as $x) {
            if ((int) $x > $now - 3600) { $t[] = (int) $x; }
        }
    }
    if (count($t) >= 3) { return TRUE; }
    $t[] = $now;
    @file_put_contents($f, implode(',', $t));
    return FALSE;
}
'''

if 'pcr_too_many' in src:
    print('1. newsletter.php ya tenia la proteccion. No lo toque.')
elif src.count(ANCHOR) != 1 or src.rstrip().endswith('?>') is False:
    print('1. ERROR: newsletter.php no es como esperaba. No lo toque.')
else:
    new = src.replace(ANCHOR, ANCHOR + '\n' + GUARD, 1)
    cut = new.rstrip().rfind('?>')
    new = new[:cut] + FUNC + '?>\n'
    with open(F, 'w', encoding='utf-8') as fh:
        fh.write(new)
    lint = run(['php', '-l', F])
    if 'No syntax errors' in lint:
        print('1. newsletter.php protegido (revision PHP: OK)')
    else:
        shutil.copy2(BK + '/newsletter.php', F)
        print('1. ERROR en la revision PHP, deje el archivo como estaba: ' + lint)

print('\n2. Copias viejas:')
for name in ('newsletter_base.php', 'newsletter_respaldo.php', 'newsletter_test.php', 'newsletter_old.php'):
    p = D + '/' + name
    if not os.path.exists(p):
        print('   %s: ya no estaba' % name); continue
    refs = run(['grep', '-rIl', '--include=*.html', '--include=*.php', '--include=*.js', '--exclude-dir=respaldos', name, WEB])
    refs = [r for r in refs.split('\n') if r.startswith('/') and not r.startswith(D + '/newsletter')]
    if refs:
        print('   %s: lo usa %s, no lo movi' % (name, refs[0]))
    else:
        shutil.move(p, BK + '/' + name)
        print('   %s: movido fuera del sitio a %s' % (name, BK))

print('\n3. Prueba con datos de robot (debe rechazarse):')
out = run(['curl', '-s', '-m', '20', '-X', 'POST', 'https://www.propertiesincostarica.com/properties/forms/cgi/newsletter.php',
           '--data-urlencode', 'formClass=blog', '--data-urlencode', 'first_name=Robot123',
           '--data-urlencode', 'last_name=Test', '--data-urlencode', 'email=testing@example.com'])
print('   ' + out[:200])
print('   ' + ('RECHAZADO: la proteccion funciona' if 'Please check your name' in out else 'REVISAR: no se vio el rechazo'))
for name in ('newsletter_base.php', 'newsletter_test.php'):
    code = run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', '-m', '20', 'https://www.propertiesincostarica.com/properties/forms/cgi/' + name])
    print('   %s desde internet: %s' % (name, code))
print('\nPara deshacer: cp %s/newsletter.php %s' % (BK, F))
print('LISTO')

#!/usr/bin/env python3
# The blog shows the featured photo at the top AND the same photo again inside the post.
# Removes the duplicate photo from the start of the post text (the featured photo stays).
# Posts: Beyond the Closing, and Christmas and New Year. Backup of the old text first.
import os, glob, subprocess, time
cands = ['/var/www/propertiesincostarica.com/web/blog/wp-load.php'] + glob.glob('/var/www/*/web/blog/wp-load.php')
WL = next((c for c in cands if os.path.exists(c)), None)
if not WL: raise SystemExit('No encontre el blog')
B = '/root/respaldos/blognodup-' + time.strftime('%Y%m%d%H%M')
os.makedirs(B, exist_ok=True)
php = r'''<?php
require '%s';
foreach (array('beyond-the-closing-guiding-clients-costa-rica', 'christmas-new-year-costa-rica-2026') as $slug) {
  $p = get_page_by_path($slug, OBJECT, 'post');
  if (!$p) { echo "No existe: $slug\n"; continue; }
  file_put_contents('%s/'.$slug.'.html', $p->post_content);
  $c = ltrim($p->post_content);
  $new = preg_replace('~^<p>\s*<img [^>]*>\s*</p>\s*~i', '', $c, 1, $n);
  if ($n && get_post_thumbnail_id($p->ID)) {
    wp_update_post(array('ID'=>$p->ID, 'post_content'=>$new));
    echo "Foto repetida quitada: ".get_permalink($p->ID)."\n";
  } else { echo "Sin foto repetida al inicio: ".get_permalink($p->ID)."\n"; }
}
''' % (WL, B)
open('/root/blognodup.php', 'w').write(php)
print(subprocess.run(['php', '/root/blognodup.php'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout[-1500:])
os.remove('/root/blognodup.php')
print('Respaldo: ' + B)
print('LISTO')

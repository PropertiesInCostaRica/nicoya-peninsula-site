#!/usr/bin/env python3
# Change the photo of the Christmas blog post: new featured image + replaces the photo at the top of the post.
import os, subprocess, glob
cands = ['/var/www/propertiesincostarica.com/web/blog/wp-load.php'] + glob.glob('/var/www/*/web/blog/wp-load.php')
WL = next((c for c in cands if os.path.exists(c)), None)
if not WL: raise SystemExit('No encontre wp-load.php del blog')
SLUG = 'christmas-new-year-costa-rica-2026'
IMG = 'https://www.propertiesincostarica.com/images/title-bg-1672.jpg'   # PCR's own beach photo (beach.html)
ALT = 'Beach and turquoise ocean on the Pacific coast of Costa Rica'
php = r'''<?php
require '%s';
require_once ABSPATH.'wp-admin/includes/media.php';
require_once ABSPATH.'wp-admin/includes/file.php';
require_once ABSPATH.'wp-admin/includes/image.php';
$p = get_page_by_path('%s', OBJECT, 'post');
if (!$p) { echo "NO ENCONTRE EL POST\n"; exit; }
$att = media_sideload_image('%s', $p->ID, '%s', 'id');
if (is_wp_error($att)) { echo "FOTO ERROR: ".$att->get_error_message()."\n"; exit; }
set_post_thumbnail($p->ID, $att);
$src = wp_get_attachment_url($att);
$c = preg_replace('/<img [^>]*>/', '<img class="aligncenter size-full" src="'.$src.'" alt="%s" />', $p->post_content, 1);
wp_update_post(array('ID'=>$p->ID, 'post_content'=>$c));
echo "FOTO NUEVA: ".$src."\n";
echo "POST: ".get_permalink($p->ID)."\n";
''' % (WL, SLUG, IMG, ALT, ALT)
open('/root/blogimg.php', 'w').write(php)
r = subprocess.run(['php', '/root/blogimg.php'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
print(r.stdout[-2000:])
os.remove('/root/blogimg.php')
print('LISTO')

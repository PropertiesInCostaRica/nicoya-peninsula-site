#!/usr/bin/env python3
# Publish the Christmas and New Year in Costa Rica post on the PCR WordPress blog, with photo as featured image
import os, subprocess, glob
cands = ['/var/www/propertiesincostarica.com/web/blog/wp-load.php'] + glob.glob('/var/www/*/web/blog/wp-load.php') + glob.glob('/var/www/*/blog/wp-load.php')
WL = next((c for c in cands if os.path.exists(c)), None)
if not WL: raise SystemExit('No encontre wp-load.php del blog')
IMG = 'https://cdn.pixabay.com/photo/2017/07/30/15/49/red-flowers-2554689_1280.jpg'   # Pixabay, free license, no attribution required
IMG2 = 'https://cdn.propertiesincostarica.com/properties/Images/ocean-setting/opt2/photo-1.jpg'   # fallback: PCR photo
TITLE = 'Christmas and New Year in Costa Rica: Traditions, Festivals and Where to Go'
SLUG = 'christmas-new-year-costa-rica-2026'
BODY = r'''<h2>A Tico Christmas in the Sunshine</h2>
<p>Christmas in Costa Rica arrives with blue skies, cool breezes in the Central Valley and the start of the dry season on the coasts. Instead of snow, you get poinsettias blooming on the roadsides, coffee pickers in the hills and families heading to the beach.</p>
<p>For Costa Ricans, December is the most social month of the year. Many workers receive their aguinaldo, the year end bonus equal to about one extra month of pay, and much of the country slows down between Christmas and the first week of January. If you are visiting or thinking about moving here, it is one of the best times to see the country's culture up close.</p>
<h2>Traditions at Home</h2>
<ul>
<li><strong>The portal.</strong> Many homes set up a nativity scene, often large and handmade, with moss, lights and figures collected over generations. The baby Jesus is traditionally placed in the manger on Christmas Eve.</li>
<li><strong>Tamales.</strong> Making tamales is a family event in December. Corn dough is filled with pork or chicken, rice, vegetables and spices, then wrapped in banana leaves and boiled. Families often make dozens at once and share them with neighbors.</li>
<li><strong>Rompope.</strong> This creamy eggnog with rum is the classic holiday drink, served cold.</li>
<li><strong>Christmas Eve dinner.</strong> The main celebration is the night of December 24, with a late family meal and gifts, often after a midnight mass.</li>
<li><strong>Christmas lights.</strong> Towns light their central parks, and San Jos&eacute; turns on its holiday lighting at the end of November.</li>
</ul>
<h2>December Festivals in San Jos&eacute;</h2>
<p>The capital hosts the country's biggest holiday events. Here is the 2026 calendar.</p>
<table>
<thead><tr><th>Event</th><th>2026 date</th><th>Where</th><th>What to expect</th></tr></thead>
<tbody>
<tr><td>Festival de la Luz</td><td>Saturday, December 12, from 6 p.m.</td><td>From Plaza de la Democracia to Torre Mercedes on Paseo Col&oacute;n</td><td>The country's best known Christmas parade. This year it replaces floats with 10 giant balloons, 14 marching bands and six street shows.</td></tr>
<tr><td>Tope Nacional</td><td>Saturday, December 26</td><td>Streets of downtown San Jos&eacute;</td><td>The national horse parade, with riders from all over the country. It returns to the capital this year, organized by the Ministry of Culture.</td></tr>
<tr><td>Fiestas de Zapote</td><td>Traditionally December 25 to early January</td><td>Campo Ferial, Zapote</td><td>Rides, food stands, concerts and Tico style bullfights where no bull is harmed. Check final dates, as the 2026 edition was still being contracted in November.</td></tr>
</tbody>
</table>
<p>Arrive early for the Festival de la Luz: the best spots along Paseo Col&oacute;n fill up hours before the parade, and streets close around the route.</p>
<h2>Ringing in the New Year</h2>
<p>New Year's Eve is a family celebration that grows louder toward midnight. A few customs you will see:</p>
<ul>
<li><strong>Twelve grapes.</strong> At midnight, many people eat 12 grapes, one for each month, making a wish with each.</li>
<li><strong>A walk with a suitcase.</strong> Those hoping to travel in the new year carry an empty suitcase around the block.</li>
<li><strong>Yellow for luck.</strong> Wearing something yellow is said to bring good fortune and prosperity.</li>
<li><strong>Fireworks.</strong> Neighborhoods and beach towns light up the sky at midnight.</li>
</ul>
<p>Beach towns like Tamarindo, Playa Hermosa, Jac&oacute; and Santa Teresa have the liveliest parties, with music on the sand. For a quieter night, many families celebrate at home or at a rented beach house with friends.</p>
<h2>Where to Spend the Holidays</h2>
<ul>
<li><strong>Guanacaste beaches.</strong> Dry, sunny and warm, the north Pacific is the classic choice. Tamarindo, Playa Conchal, Las Catalinas and Hacienda Pinilla offer everything from lively town life to quiet gated communities.</li>
<li><strong>The Nicoya Peninsula.</strong> Tambor, Montezuma, Santa Teresa, S&aacute;mara and Nosara are calmer, with long beaches and a Blue Zone pace of life. Tambor and Paquera are a short ferry ride from Puntarenas.</li>
<li><strong>The Central Pacific.</strong> Jac&oacute;, Los Sue&ntilde;os and Manuel Antonio are close to San Jos&eacute;, so they are ideal for a long weekend between holiday events in the city.</li>
<li><strong>The mountains.</strong> Atenas, Grecia and San Ram&oacute;n have spring like weather, coffee farms and views of the valley, perfect if you prefer cool evenings.</li>
<li><strong>The Caribbean.</strong> Puerto Viejo, Cocles and Cahuita have a relaxed Afro Caribbean culture. December can bring some rain on this coast, so plan for a mix of sun and showers.</li>
</ul>
<h2>Tips for Holiday Visitors</h2>
<ol>
<li><strong>Book early.</strong> December 15 to January 5 is the busiest time of the year. Hotels, rental cars and flights fill up and cost more.</li>
<li><strong>Expect closures.</strong> Government offices, banks and many businesses close or reduce hours from about December 24 to January 1.</li>
<li><strong>Plan for traffic.</strong> Roads to the beaches are busiest the days after Christmas and the first weekend of January.</li>
<li><strong>Use your trip to look at property.</strong> Dry season is the best time to walk land, check access roads and see the views, and sellers are often at their homes for the holidays.</li>
</ol>
<p>Thinking about a home of your own for next Christmas? Properties in Costa Rica has helped international buyers find homes, land and rentals across the country since 1999. Browse our listings at <a href="https://www.propertiesincostarica.com">https://www.propertiesincostarica.com</a> or contact us at 1 888 607 6772 or WhatsApp +506 8822 5061 to schedule a showing during your holiday visit.</p>
<p>Feliz Navidad and Pr&oacute;spero A&ntilde;o Nuevo from the PCR team!</p>
<p><strong>Mirtha Gomez</strong><br>Managing Partner, Broker and Owner<br>Properties in Costa Rica</p>
<h3>Sources</h3>
<ul>
<li><a href="https://ticotimes.net/?p=202376">Festival de la Luz 2026 program, Tico Times</a></li>
<li><a href="https://www.teletica.com/entretenimiento/este-sera-el-recorrido-del-festival-de-la-luz-2026_417334">Festival de la Luz 2026 route and date, Teletica</a></li>
<li><a href="https://www.diarioextra.com/noticia/tope-nacional-2026-conozca-el-recorrido-y-como-asistir/">Tope Nacional 2026, Diario Extra</a></li>
<li><a href="https://observador.cr/municipalidad-de-san-jose-busca-salvar-fiestas-de-zapote-y-lanza-remate-en-partes-divididas/">Fiestas de Zapote 2026 to 2027, El Observador</a></li>
</ul>'''
php = r'''<?php
require '%s';
require_once ABSPATH.'wp-admin/includes/media.php';
require_once ABSPATH.'wp-admin/includes/file.php';
require_once ABSPATH.'wp-admin/includes/image.php';
$ex = get_page_by_path('%s', OBJECT, 'post');
if ($ex) { echo "YA EXISTE: ".get_permalink($ex->ID)."\n"; exit; }
$u = get_user_by('email','admin@propertiesincostarica.com');
if (!$u) { $a = get_users(array('role'=>'administrator','number'=>1)); $u = $a ? $a[0] : null; }
$body = file_get_contents('/root/blogxmas_body.html');
$id = wp_insert_post(array('post_title'=>'%s','post_name'=>'%s','post_content'=>$body,'post_status'=>'draft','post_author'=>$u?$u->ID:1), true);
if (is_wp_error($id)) { echo "ERROR: ".$id->get_error_message()."\n"; exit; }
$alt = 'Pascua (poinsettia), the Christmas flower of Costa Rica';
$att = media_sideload_image('%s', $id, $alt, 'id');
if (is_wp_error($att)) { echo "Foto 1 no se pudo bajar, uso la de respaldo\n"; $alt = 'Ocean view terrace in Tango Mar, Costa Rica'; $att = media_sideload_image('%s', $id, $alt, 'id'); }
if (is_wp_error($att)) { echo "FOTO ERROR: ".$att->get_error_message()."\n"; }
else {
  set_post_thumbnail($id, $att);
  $src = wp_get_attachment_url($att);
  $img = '<p><img class="aligncenter size-full" src="'.$src.'" alt="'.$alt.'" /></p>'."\n";
  wp_update_post(array('ID'=>$id,'post_content'=>$img.$body));
}
wp_update_post(array('ID'=>$id,'post_status'=>'publish'));
echo "PUBLICADO: ".get_permalink($id)."\n";
''' % (WL, SLUG, TITLE.replace("'", "\\'"), SLUG, IMG, IMG2)
open('/root/blogxmas_body.html', 'w').write(BODY)
open('/root/blogxmas.php', 'w').write(php)
r = subprocess.run(['php', '/root/blogxmas.php'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
print(r.stdout[-2000:])
os.remove('/root/blogxmas.php'); os.remove('/root/blogxmas_body.html')
print('LISTO')

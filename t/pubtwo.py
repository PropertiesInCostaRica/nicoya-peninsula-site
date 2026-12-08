#!/usr/bin/env python3
# Publishes:
#  A) Article "What It Really Costs to Buy and Own a Property in Costa Rica" in /articles/ (+ link at top of articles/index.htm)
#  B) Blog post "Beyond the Closing" on the PCR WordPress blog, with a photo from the PCR website
# Backups first. If a page already exists it is not touched.
import os, re, glob, shutil, subprocess, time
W = '/var/www/propertiesincostarica.com/web/'
B = '/root/respaldos/pubtwo-' + time.strftime('%Y%m%d%H%M') + '/'
os.makedirs(B, exist_ok=True)

# ---------------- A) ARTICLE ----------------
SLUG = 'cost-of-buying-and-owning-property-in-costa-rica'
URL = 'https://www.propertiesincostarica.com/articles/%s.html' % SLUG
TITLE = 'What It Really Costs to Buy and Own a Property in Costa Rica'
DESC = 'Closing costs and yearly ownership costs in Costa Rica explained for 2026: transfer tax, registry, notary fees, property tax, luxury home tax and corporate tax, with a US$400,000 example.'
IMG = 'https://cdn.propertiesincostarica.com/properties/Images/freehold/opt/photo-1.jpg'
ART = '''<main>
<article>
<img style="max-width: 100%%; height: auto;" src="%s" class="img" alt="Home with pool and tropical garden in Costa Rica">

<p>Most buyers budget for the price of the home. Fewer budget for what it costs to close the purchase and to keep the property year after year. In Costa Rica both are reasonable, but they are real, and knowing them from day one avoids surprises.</p>
<p>As a rule of thumb, plan on closing costs of roughly 3%% to 4%% of the registered price, plus yearly ownership costs that depend on the type of property, its value and how you use it. Here is how it breaks down.</p>

<h3 class="wp-block-heading">Closing costs</h3>
<p>In Costa Rica most closing costs are set by law and calculated as a percentage of the price, or of the registered fiscal value when that is higher. The notary, who must be a licensed attorney, charges according to an official legal fee table set in Costa Rica, so notary fees are not improvised. The notary calculates every item and both parties review the breakdown before signing. By custom the buyer pays them, although buyer and seller can agree to split them.</p>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;width:100%%">
<thead><tr><th>Item</th><th>Typical cost</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Transfer tax</td><td>1.5%%</td><td>Of the price or the fiscal value, whichever is higher</td></tr>
<tr><td>National Registry fee</td><td>0.5%%</td><td>To record the new owner</td></tr>
<tr><td>Municipal and agrarian stamps</td><td>about 0.35%%</td><td>Municipal about 0.2%%, agrarian about 0.15%%</td></tr>
<tr><td>Notary fee</td><td>about 1%% to 1.25%%</td><td>Set by Costa Rica's official legal fee table (arancel de honorarios); the percentage goes down as the price goes up</td></tr>
<tr><td>VAT on the notary fee</td><td>13%% of the fee</td><td>Adds about 0.15%% of the price</td></tr>
<tr><td>Small stamps</td><td>under US$100</td><td>Bar association, fiscal and archive stamps</td></tr>
<tr><td>Escrow service</td><td>varies</td><td>Optional but recommended; a flat fee agreed with the escrow company</td></tr>
</tbody></table>
<p>Added together, closing costs usually land between 3%% and 4%% of the price on a cash purchase. A mortgage adds its own registration, stamps and legal fees. Buying through a corporation, or buying the shares of the company that owns the property, has different rules, so ask your attorney before choosing that route.</p>

<h3 class="wp-block-heading">Yearly costs of owning</h3>
<p>Compared with many countries, property taxes in Costa Rica are low. What varies most from one owner to another is maintenance, the condominium fee and how the home is used.</p>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;width:100%%">
<thead><tr><th>Cost</th><th>How much</th><th>When</th></tr></thead>
<tbody>
<tr><td>Municipal property tax</td><td>0.25%% of the registered value</td><td>Yearly or in quarterly payments to the municipality</td></tr>
<tr><td>Luxury home tax (impuesto solidario)</td><td>Only if the construction value is above &cent;143,000,000 in 2026; progressive rates</td><td>Paid by January 15 each year</td></tr>
<tr><td>Corporate tax (if the home is in a company)</td><td>&cent;69,330 for an inactive company in 2026; more for active ones</td><td>By the end of January</td></tr>
<tr><td>Condominium (HOA) fee</td><td>Set by each condominium</td><td>Monthly</td></tr>
<tr><td>Home insurance</td><td>Depends on value and coverage</td><td>Yearly</td></tr>
<tr><td>Utilities</td><td>Electricity, water, internet and gas</td><td>Monthly</td></tr>
<tr><td>Maintenance</td><td>Garden, pool, painting, repairs from the sea air</td><td>Ongoing</td></tr>
<tr><td>Staff</td><td>Salary plus social security (CCSS) and benefits</td><td>Monthly</td></tr>
<tr><td>Property management</td><td>If you rent the home or live abroad</td><td>Monthly or a percentage of rentals</td></tr>
</tbody></table>
<p>A few practical notes. The registered value used for the property tax should be updated every five years with a declaration to the municipality. The luxury home tax is declared every three years but paid every year. And an inactive company still owes its corporate tax, so a home held in a company always carries that small yearly cost.</p>

<h3 class="wp-block-heading">Example: a US$400,000 home</h3>
<p>For a cash purchase of a US$400,000 home registered at the same value, closing costs would come to about US$15,150, or 3.8%% of the price.</p>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;width:100%%">
<thead><tr><th>Item</th><th>Approximate amount</th></tr></thead>
<tbody>
<tr><td>Transfer tax (1.5%%)</td><td>US$6,000</td></tr>
<tr><td>National Registry fee (0.5%%)</td><td>US$2,000</td></tr>
<tr><td>Municipal and agrarian stamps (about 0.35%%)</td><td>US$1,400</td></tr>
<tr><td>Notary fee (estimated 1.25%%)</td><td>US$5,000</td></tr>
<tr><td>VAT on the notary fee (13%%)</td><td>US$650</td></tr>
<tr><td>Small stamps</td><td>US$100</td></tr>
<tr><td><strong>Total</strong></td><td><strong>about US$15,150</strong></td></tr>
</tbody></table>
<p>Once it is yours, the municipal property tax on that same registered value would be about US$1,000 a year. Add insurance, utilities, maintenance and any condominium fee, which depend on the home. Whether the luxury home tax applies depends on the value of the construction alone, not the land, so your attorney or appraiser should check it for your specific home.</p>
<p>These figures are estimates for planning. Your notary will give you the exact numbers before closing.</p>

<h3 class="wp-block-heading">Plan ahead, enjoy more</h3>
<ol>
<li><strong>Ask for the estimate early:</strong> request the notary's cost breakdown before you sign the purchase agreement, not on closing day.</li>
<li><strong>Check the registered value:</strong> if the fiscal value is higher than your price, taxes are calculated on the higher number.</li>
<li><strong>Decide how to hold the property:</strong> in your own name or a company. Each has different yearly costs and paperwork.</li>
<li><strong>Mark the dates:</strong> corporate tax by the end of January, luxury home tax by January 15, and municipal tax on the municipality's schedule.</li>
<li><strong>Budget for upkeep:</strong> homes near the ocean need more maintenance because of salt air and humidity.</li>
</ol>
<p>At Properties in Costa Rica we help our clients understand these numbers before they make an offer, and we stay by their side after closing so nothing catches them by surprise.</p>
<p>If you are thinking about buying in Costa Rica, we would love to help. Call us toll free from the USA and Canada at +1 888 607 6772, in Costa Rica at +506 4034 8563, or write to <a href="mailto:admin@propertiesincostarica.com">admin@propertiesincostarica.com</a>. You can also <a href="https://www.propertiesincostarica.com/contact.html">contact us here</a>.</p>
<p><em>Mirtha Gomez, Managing Partner and Broker, Properties in Costa Rica</em></p>
<p><em>This article is general information based on 2026 rates and is not legal or tax advice. Rates and exempt amounts change every year; always confirm the exact figures with your attorney and accountant.</em></p>
</article>
</main>

                <p align="justify"><a href="index.htm">&lt;&lt; Back to Articles main page</a></p>
''' % IMG

dst = W + 'articles/%s.html' % SLUG
tpl = W + 'articles/the-caja-and-the-law-a-stress-free-guide-to-hiring-in-costa-rica.html'
print('A) Articulo')
if os.path.exists(dst):
    print('   Ya existe, no lo toque: ' + URL)
else:
    t = open(tpl, encoding='utf-8', errors='surrogateescape').read()
    def region(t, name, new):
        a = '<!-- InstanceBeginEditable name="%s" -->' % name
        s = t.index(a) + len(a); e = t.index('<!-- InstanceEndEditable -->', s)
        return t[:s] + new + t[e:]
    head = ('\n<title>%s</title>\n<meta name="description" content="%s">\n<meta name="keywords" content="closing costs costa rica, property tax costa rica, luxury home tax, cost of owning property costa rica">\n'
            '<link rel="canonical" href="%s" />\n<meta property="og:url" content="%s">\n<meta property="og:image" content="%s">\n') % (TITLE, DESC, URL, URL, IMG)
    t = region(t, 'doctitle', head)
    t = region(t, 'title', TITLE)
    t = region(t, 'content', '\n                ' + ART + '                      ')
    open(dst, 'w', encoding='utf-8', errors='surrogateescape').write(t)
    os.system('chown --reference=%s %s; chmod --reference=%s %s' % (tpl, dst, tpl, dst))
    print('   Publicado: ' + URL)
idx = W + 'articles/index.htm'
it = open(idx, encoding='utf-8', errors='surrogateescape').read()
if SLUG in it:
    print('   El indice de articulos ya tiene el enlace')
else:
    shutil.copy2(idx, B + 'articles_index.htm')
    m = re.search(r'(<ul>\s*)(<li><a href="https://www.propertiesincostarica.com/blog/whose-name)', it)
    if m:
        li = '<li><a href="/articles/%s.html">%s</a></li>\n                          ' % (SLUG, TITLE)
        it = it[:m.start(2)] + li + it[m.start(2):]
        open(idx, 'w', encoding='utf-8', errors='surrogateescape').write(it)
        print('   Enlace agregado arriba en https://www.propertiesincostarica.com/articles/index.htm')
    else:
        print('   AVISO: no encontre donde poner el enlace en el indice (avisar a Claude)')

# ---------------- B) BLOG POST ----------------
print('\nB) Blog')
cands = [W + 'blog/wp-load.php'] + glob.glob('/var/www/*/web/blog/wp-load.php')
WL = next((c for c in cands if os.path.exists(c)), None)
BSLUG = 'beyond-the-closing-guiding-clients-costa-rica'
BTITLE = 'Beyond the Closing: Guiding Your Client Before and After the Sale'
BIMG = 'https://cdn.propertiesincostarica.com/properties/Images/jungle-views/opt/photo-1.jpg'
BALT = 'Villa with pool surrounded by jungle in Puerto Viejo, Costa Rica'
BODY = '''<p>A successful sale in Costa Rica is not a single moment. It is a path that starts before the first offer and keeps going well after the keys change hands.</p>
<p>After helping international buyers in this market since 1999, I keep seeing the same gaps. Buyers get good help finding a property, then are left on their own at the most delicate steps: choosing an attorney, checking what they are really buying, and learning how to run their new home once the closing is over. Those gaps are where costly surprises happen.</p>
<p>This is how we guide our clients at Properties in Costa Rica, from the offer to life after closing, and why I believe a good broker belongs at every step.</p>
<h2>From the visit to the offer</h2>
<p>Once a client falls in love with a property, the broker's real work begins. A good offer is more than a price. It sets the deposit, the timeline, who pays which closing costs, what stays with the house, and the conditions the buyer needs before committing for good.</p>
<p>This is also the moment to bring in the right attorney. In Costa Rica the attorney prepares the purchase and sale agreement (SPA) and later the transfer deed before a notary. I always recommend independent, experienced attorneys who work every day with foreign buyers and who answer the phone when the client calls.</p>
<p>The attorney and the broker should work as a team. The attorney protects the legal side. The broker knows the property, the area, the seller and the market. Together they decide which checks this particular property needs before the deposit becomes final.</p>
<h2>Due diligence: every property is different</h2>
<p>No two properties need the same checks. A home on the beach raises very different questions than a condo in Escaz&uacute; or a farm in the mountains. That is why the broker and the attorney should agree on the list together, property by property.</p>
<h3>What every property needs</h3>
<ol>
<li><strong>Title at the National Registry:</strong> who the real owner is, and any mortgages, liens, easements or annotations on the property.</li>
<li><strong>Survey plan (plano catastrado):</strong> it must match the registry and what you see on the ground.</li>
<li><strong>Topographic study:</strong> a survey of the land's slopes, levels and boundary markers, done by a licensed surveyor. It shows where you can build, how water drains, and whether retaining walls or extra foundations will be needed, which matters most on hillsides and ocean view lots.</li>
<li><strong>Municipal taxes and services:</strong> certificates showing property taxes and municipal fees are paid.</li>
<li><strong>Land use (uso de suelo):</strong> what the municipality allows on that lot.</li>
<li><strong>Building permits:</strong> whether the construction, additions and pool were permitted.</li>
<li><strong>The selling corporation:</strong> if the property is held in a company, that it is in good standing and its corporate taxes are paid.</li>
<li><strong>Water and electricity:</strong> a real, documented source of water and an active power connection.</li>
<li><strong>Access:</strong> that the road in is public, or that a registered easement guarantees access.</li>
</ol>
<h3>Extra checks for beach properties</h3>
<ol>
<li><strong>Maritime zone:</strong> whether the land is titled or a concession inside the Maritime Terrestrial Zone, where the first 50 meters from high tide are public.</li>
<li><strong>Concession status:</strong> if it is a concession, its term, renewal and the rules that apply to foreign buyers.</li>
<li><strong>Water letter:</strong> a written commitment from the local water provider (AyA or the community ASADA), often the scarcest resource on the coast.</li>
<li><strong>Environmental limits:</strong> wetlands, protected areas, rivers and slopes that restrict building.</li>
<li><strong>Rental potential:</strong> whether short term rentals are allowed and what licenses they need.</li>
</ol>
<h3>Extra checks for city homes and condos</h3>
<ol>
<li><strong>Condominium rules and fees:</strong> the bylaws, the monthly HOA fee, and any special assessments coming.</li>
<li><strong>Condo debt certificate:</strong> proof that the unit owes nothing to the condominium.</li>
<li><strong>Zoning plan (plan regulador):</strong> what may be built around you in the future.</li>
<li><strong>Practical life:</strong> traffic, noise, flooding history, and distance to schools, hospitals and work.</li>
</ol>
<h2>After closing: the work is not over</h2>
<p>The day of closing is a celebration, but for a new owner it is also day one of running a home in another country. This is where many buyers feel alone, and where a broker who stays close makes the biggest difference.</p>
<ol>
<li><strong>Confirm the registration:</strong> make sure the transfer is recorded at the National Registry in the new owner's name, or the company's.</li>
<li><strong>Open a local bank account:</strong> Costa Rican banks ask for detailed documents and the process can take weeks, so it is best to start early.</li>
<li><strong>Transfer the utilities:</strong> electricity, water, internet and gas into the new owner's name, with automatic payments where possible.</li>
<li><strong>Know the yearly taxes:</strong> municipal property tax, the luxury home tax when the value requires it, and the corporate tax if the property is held in a company. Each has its own date.</li>
<li><strong>Insure the property:</strong> home insurance against fire, earthquake and other risks.</li>
<li><strong>Staff done right:</strong> a gardener, caretaker or housekeeper must be registered with the social security system (CCSS), with their benefits paid.</li>
<li><strong>Rentals done right:</strong> if the home will be rented, the right licenses, the tax registration and a reliable property manager.</li>
<li><strong>A trusted local team:</strong> maintenance, a pool service, an accountant and an attorney the owner can call when something comes up.</li>
</ol>
<p>We walk our clients through these steps and introduce them to people we have worked with for years. A home is only a good investment if the owner can enjoy it without worry.</p>
<h2>A partner for the whole journey</h2>
<p>Buying in Costa Rica should feel exciting, not overwhelming. At Properties in Costa Rica we see ourselves as partners for the whole journey: before the offer, during due diligence and closing, and long after the keys are in your hands.</p>
<p>If you are thinking about buying or selling in Costa Rica, we would love to talk. Call us toll free from the USA and Canada at +1 888 607 6772, or in Costa Rica at +506 4034 8563, or write to <a href="mailto:admin@propertiesincostarica.com">admin@propertiesincostarica.com</a>. Read also our article on <a href="https://www.propertiesincostarica.com/articles/cost-of-buying-and-owning-property-in-costa-rica.html">what it really costs to buy and own a property in Costa Rica</a>.</p>
<p><em>Mirtha Gomez, Managing Partner and Broker, Properties in Costa Rica</em></p>
<p><em>This article is general information and not legal or tax advice. Every purchase should be reviewed by an independent attorney.</em></p>'''
if not WL:
    print('   No encontre el blog (wp-load.php). No publique el blog.')
else:
    php = r'''<?php
require '%s';
require_once ABSPATH.'wp-admin/includes/media.php';
require_once ABSPATH.'wp-admin/includes/file.php';
require_once ABSPATH.'wp-admin/includes/image.php';
$ex = get_page_by_path('%s', OBJECT, 'post');
if ($ex) { echo "   Ya existe: ".get_permalink($ex->ID)."\n"; exit; }
$u = get_user_by('email','admin@propertiesincostarica.com');
if (!$u) { $a = get_users(array('role'=>'administrator','number'=>1)); $u = $a ? $a[0] : null; }
$body = file_get_contents('/root/pubtwo_body.html');
$id = wp_insert_post(array('post_title'=>'%s','post_name'=>'%s','post_content'=>$body,'post_status'=>'draft','post_author'=>$u?$u->ID:1), true);
if (is_wp_error($id)) { echo "   ERROR: ".$id->get_error_message()."\n"; exit; }
$att = media_sideload_image('%s', $id, '%s', 'id');
if (is_wp_error($att)) { echo "   FOTO ERROR: ".$att->get_error_message()."\n"; }
else { set_post_thumbnail($id, $att); $src = wp_get_attachment_url($att);
  wp_update_post(array('ID'=>$id,'post_content'=>'<p><img class="aligncenter size-full" src="'.$src.'" alt="%s" /></p>'."\n".$body)); }
wp_update_post(array('ID'=>$id,'post_status'=>'publish'));
echo "   Publicado: ".get_permalink($id)."\n";
''' % (WL, BSLUG, BTITLE, BSLUG, BIMG, BALT, BALT)
    open('/root/pubtwo_body.html', 'w').write(BODY)
    open('/root/pubtwo.php', 'w').write(php)
    r = subprocess.run(['php', '/root/pubtwo.php'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
    print(r.stdout[-1500:])
    os.remove('/root/pubtwo.php'); os.remove('/root/pubtwo_body.html')
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('Respaldo: ' + B)
print('LISTO')

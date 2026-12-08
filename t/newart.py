#!/usr/bin/env python3
# Puts the article "What It Really Costs to Buy and Own a Property in Costa Rica" in the NEW design
# (same shell as faq.html), with a smaller centered photo. Backup first.
import os, shutil, time
W = '/var/www/propertiesincostarica.com/web/'
SLUG = 'cost-of-buying-and-owning-property-in-costa-rica'
DST = W + 'articles/%s.html' % SLUG
URL = 'https://www.propertiesincostarica.com/articles/%s.html' % SLUG
TITLE = 'What It Really Costs to Buy and Own a Property in Costa Rica'
SUB = 'Closing costs and yearly ownership costs explained, with 2026 rates.'
DESC = 'Closing costs and yearly ownership costs in Costa Rica explained for 2026: transfer tax, registry, notary fees, property tax, luxury home tax and corporate tax, with a US$400,000 example.'
IMG = 'https://cdn.propertiesincostarica.com/properties/Images/freehold/opt/photo-1.jpg'
ART = '''<main>
<article>
<img class="art-img" src="%s" alt="Home with pool and tropical garden in Costa Rica">

<p>Most buyers budget for the price of the home. Fewer budget for what it costs to close the purchase and to keep the property year after year. In Costa Rica both are reasonable, but they are real, and knowing them from day one avoids surprises.</p>
<p>As a rule of thumb, plan on closing costs of roughly 3%% to 4%% of the registered price, plus yearly ownership costs that depend on the type of property, its value and how you use it. Here is how it breaks down.</p>

<h3 class="wp-block-heading">Closing costs</h3>
<p>In Costa Rica most closing costs are set by law and calculated as a percentage of the price, or of the registered fiscal value when that is higher. The notary, who must be a licensed attorney, charges according to an official legal fee table set in Costa Rica, so notary fees are not improvised. The notary calculates every item and both parties review the breakdown before signing. By custom the buyer pays them, although buyer and seller can agree to split them.</p>
<table class="art-tbl">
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
<table class="art-tbl">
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
<table class="art-tbl">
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

                <p class="art-back"><a href="/articles/index.htm">&lt;&lt; Back to Articles main page</a></p>
''' % IMG
CSS = """
<style>
.art-pcr{max-width:860px;margin:0 auto;font-size:17px;line-height:1.65}
.art-pcr .art-img{display:block;width:100%;max-width:640px;height:auto;margin:6px auto 26px;border-radius:6px}
.art-pcr h3{font-family:Oswald,sans-serif;font-weight:400;color:#216B3D;font-size:24px;margin:34px 0 12px;text-transform:uppercase;letter-spacing:.5px}
.art-pcr .art-tbl{border-collapse:collapse;width:100%;margin:14px 0 18px;font-size:15px}
.art-pcr .art-tbl th{background:#216B3D;color:#fff;text-align:left;padding:10px;font-weight:600}
.art-pcr .art-tbl td{border-bottom:1px solid #dfe7e3;padding:9px 10px;vertical-align:top}
.art-pcr .art-tbl tr:nth-child(even) td{background:#f6f9f7}
.art-pcr ol{padding-left:22px}.art-pcr li{margin:6px 0}
.art-pcr .art-back{margin-top:30px}
@media(max-width:640px){.art-pcr{font-size:16px}.art-pcr .art-tbl{font-size:13px}}
</style>
"""
t = open(W + 'faq.html', encoding='utf-8', errors='surrogateescape').read()
if 'hd--v2' not in t:
    raise SystemExit('ERROR: faq.html no esta en el diseno nuevo. No cambie nada.')
def region(t, name, new):
    a = '<!-- InstanceBeginEditable name="%s" -->' % name
    s = t.index(a) + len(a); e = t.index('<!-- InstanceEndEditable -->', s)
    return t[:s] + new + t[e:]
head = ('\n<title>%s | PCR</title>\n<link rel="canonical" href="%s">\n<meta name="description" content="%s">\n'
        '<meta property="og:url" content="%s">\n<meta property="og:image" content="%s">\n') % (TITLE, URL, DESC, URL, IMG)
t = region(t, 'doctitle', head)
t = region(t, 'head', CSS)
t = region(t, 'title', TITLE)
t = t.replace('<p>Answers to the questions buyers ask most about owning property and living in Costa Rica.</p>', '<p>%s</p>' % SUB, 1)
t = region(t, 'content', '<div class="art-pcr">\n' + ART + '\n</div>\n')
t = t.replace('srcset="images/', 'srcset="/images/').replace(', images/title-bg', ', /images/title-bg')
if os.path.exists(DST):
    B = '/root/respaldos/' + SLUG + '-' + time.strftime('%Y%m%d%H%M') + '.html'
    os.makedirs('/root/respaldos', exist_ok=True); shutil.copy2(DST, B); print('Respaldo: ' + B)
open(DST, 'w', encoding='utf-8', errors='surrogateescape').write(t)
os.system('chown --reference=%s %s; chmod --reference=%s %s' % (W + 'faq.html', DST, W + 'faq.html', DST))
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('Diseno nuevo: ' + URL)
print('LISTO')

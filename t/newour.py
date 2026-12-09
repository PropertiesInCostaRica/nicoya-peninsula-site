#!/usr/bin/env python3
# Pone our.html (About Us) en el DISENO NUEVO (misma base que faq.html), sin rayas, con "co-founded in 1999".
import os, shutil, time
W = '/var/www/propertiesincostarica.com/web/'
DST = W + 'our.html'
URL = 'https://www.propertiesincostarica.com/our.html'
TITLE = 'About Us'
SUB = 'Properties in Costa Rica, co-founded in 1999 by Mirtha Gomez and Arturo Guzman.'
DESC = 'About Properties in Costa Rica, a real estate company co-founded in 1999 by Mirtha Gomez and Arturo Guzman: our services, experience and approach for buyers, sellers and real estate professionals.'
IMG = 'https://www.propertiesincostarica.com/images/title-bg-1672.jpg'
ART = '''
<p>Properties in Costa Rica was co-founded in 1999 by Mirtha Gomez and Arturo Guzman, and since then it has been devoted to real estate.</p>
<p>Our primary goal is to give our clients and investors the best possible solutions for their real estate needs. We follow clear, sound procedures and provide accurate, up-to-date information so you can be confident in the safety of your investment.</p>
<p>Our team brings together professionals in engineering, international markets, finance and real estate brokerage. We also work with a network of consultants, including attorneys, architects and engineers, who help our clients accomplish their property and investment goals.</p>
<h3>Experience</h3>
<p>We have successfully designed, planned, developed and marketed:</p>
<ul>
<li><a href="/homes.html">Houses</a></li>
<li><a href="/luxury_estates_in_costa_rica.html">Luxury homes</a></li>
<li><a href="/commercial.html">Apartment and office buildings</a></li>
<li><a href="/condos.html">Condominiums</a></li>
<li>Resorts and other accommodations</li>
</ul>
<h3>Property Management</h3>
<p>We offer a range of services to manage your property remotely, including rental placement, rental collection, bill payment, and cleaning and gardening services. You can relax, knowing your property is being cared for to the highest standard.</p>
<h3>Our Services</h3>
<p><strong>Real Estate:</strong> we help you find the property that best suits your needs and keep you informed with up-to-date <a href="/listings.html">listings</a>.</p>
<p><strong>Technical, Legal and Financial Consulting:</strong> we provide the information you need on the laws and regulations related to the properties, homes or construction projects that interest you, so your investment stays secure. See our <a href="/faq.html">F.A.Q.</a> for common questions.</p>
<p><strong>Development of Construction Projects:</strong> we manage all your construction and development needs, delivering the highest quality at competitive prices.</p>
<h3>Our Approach</h3>
<p>We aim to be the most reliable, effective and quality-oriented company in the region. We hold ourselves to high ethical, technological and service standards, and we have built close working relationships with local developers, projects and property owners. We follow through on what we commit to, and that consistency has earned us lasting relationships of trust with both our providers and our clients.</p>
<p>Our partners hold their own land and development interests in Costa Rica, giving our company practical, hands-on market knowledge beyond what most firms bring to the table.</p>
<p>We have built our reputation serving an upscale clientele who expect the highest standards of quality, discretion and effectiveness. Over the years, we have also formed alliances with like-minded companies across North America and other regions, allowing us to offer clients an even more complete level of service.</p>
<p>At Properties in Costa Rica, we know the investment opportunities here are genuinely outstanding, and we are glad to be part of your decision.</p>
<h3>For Buyers</h3>
<p>Investing in a business opportunity or buying a vacation home is a major decision. With Properties in Costa Rica, you get objective information to help you make a well-informed purchase. Our years of experience and our track record speak for themselves. See what our <a href="/testimonials.html">clients have to say</a>. We hold ourselves to the highest ethical standards, because we care about every party involved in a transaction. We are also members of leading international real estate organizations, and we work to offer one of the widest selections of high quality properties for a discerning clientele.</p>
<p>Work with Properties in Costa Rica, and we will take the uncertainty out of buying in Costa Rica.</p>
<h3>For Sellers</h3>
<p>At Properties in Costa Rica, we lead in prospect generation. Put our marketing reach to work for you, and your property will be in front of a large pool of qualified buyers quickly. Our online presence, office network and industry alliances connect you with buyers efficiently, and we pre-screen every buyer so you receive serious, solid offers instead of wasted time.</p>
<p><a class="art-btn" href="/list_your_properties.html">List your property with us</a></p>
<h3>For Real Estate Professionals</h3>
<p>We build long lasting business relationships grounded in mutual respect, professionalism and trust. Service, people and reputation are at the center of how we work. If you are a real estate professional, we welcome the opportunity to work with you.</p>
<p>Our team is committed to providing the best possible service, with the expertise to guide you through the issues that can arise during a real estate purchase. Our experience and network of trusted contacts will help you feel confident from your first conversation with us through the day you take ownership. We listen closely to your needs and work hard to help you reach your real estate goals, whether you are relocating to Costa Rica and searching for the right property, or looking for a high yield investment. Properties in Costa Rica is your secure gateway to Costa Rica real estate.</p>
<p><a class="art-btn" href="/contact.html">Contact us</a></p>
'''
CSS = """
.art-pcr{max-width:860px;margin:0 auto;font-size:17px;line-height:1.65}
.art-pcr h3{font-family:Oswald,sans-serif;font-weight:400;color:#216B3D;font-size:24px;margin:34px 0 12px;text-transform:uppercase;letter-spacing:.5px}
.art-pcr ul{padding-left:22px}.art-pcr li{margin:6px 0}
.art-pcr .art-btn{display:inline-block;background:#216B3D;color:#fff;padding:10px 22px;border-radius:4px;text-decoration:none;font-weight:600;text-transform:uppercase;letter-spacing:.5px}
.art-pcr .art-btn:hover{background:#18512e}
@media(max-width:640px){.art-pcr{font-size:16px}}
"""
assert '—' not in ART and '–' not in ART
t = open(W + 'faq.html', encoding='utf-8', errors='surrogateescape').read()
if 'hd--v2' not in t:
    raise SystemExit('ERROR: faq.html no esta en el diseno nuevo. No cambie nada.')
def region(t, name, new):
    a = '<!-- InstanceBeginEditable name="%s" -->' % name
    s = t.index(a) + len(a); e = t.index('<!-- InstanceEndEditable -->', s)
    return t[:s] + new + t[e:]
head = ('\n<title>About Us | Properties in Costa Rica</title>\n<link rel="canonical" href="%s">\n<meta name="description" content="%s">\n'
        '<meta property="og:url" content="%s">\n<meta property="og:image" content="%s">\n') % (URL, DESC, URL, IMG)
t = region(t, 'doctitle', head)
t = region(t, 'head', '<style>' + CSS + '</style>\n')
t = region(t, 'title', TITLE)
t = t.replace('<p>Answers to the questions buyers ask most about owning property and living in Costa Rica.</p>', '<p>%s</p>' % SUB, 1)
t = region(t, 'content', '<div class="art-pcr">\n' + ART + '\n</div>\n')
os.makedirs('/root/respaldos', exist_ok=True)
B = '/root/respaldos/our-' + time.strftime('%Y%m%d%H%M') + '.html'
shutil.copy2(DST, B); print('Respaldo: ' + B)
open(DST, 'w', encoding='utf-8', errors='surrogateescape').write(t)
os.system('chown --reference=%s %s; chmod --reference=%s %s' % (W + 'faq.html', DST, W + 'faq.html', DST))
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('Diseno nuevo: ' + URL)
print('Para deshacer: cp ' + B + ' ' + DST)
print('LISTO')

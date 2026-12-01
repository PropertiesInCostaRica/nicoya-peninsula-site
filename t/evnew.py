#!/usr/bin/env python3
# Three more shared exclusives: #4252 Playa Grande pool home, #4253 Pinilla beachfront estate, #4254 Playa Grande investment home
# Photos come straight from the shared Drive folders (GPS data removed). Cards go after PCR listings, grouped with the other shared ones.
import os, re, shutil, subprocess, sys, time
from PIL import Image
try:
    from PIL import ImageOps
except ImportError:
    ImageOps = None
W = '/var/www/propertiesincostarica.com/web/'
SRC = W + 'properties/puntarenas/for_sale/whale-bay-villa.html'
B = '/root/respaldos/evnew-' + time.strftime('%Y%m%d%H%M') + '/'
TMP = '/root/evnew/'
for d in (B, TMP): os.makedirs(d, exist_ok=True)
EVOLD = ['modern-tropical-pool-home', 'tamarindo-pool-home', 'modern-home-casita-tamarindo', 'ocean-view-estate-flamingo',
         'courtyard-home-playa-grande', 'golf-view-residence-conchal', 'beach-villa-avellanas', 'golf-villa-conchal']
FIRST_OK = ['tamarindo-real-estate.html', 'pinilla_real_estate.html', 'conchal.html', 'flamingo_real_estate.html']
INI = '<!--###################INI#####################-->'
FIN = '<!--###################FIN#####################-->'
def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
def wr(p, s): open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s)

L = []
L.append(dict(
 code='4252', slug='contemporary-pool-home-playa-grande', ids='alba',
 title='Contemporary Pool Home with Guest Casita in a Gated Community, Playa Grande',
 price='US$1,775,000',
 alt='Modern house for sale with pool and guest casita, gated community, Playa Grande, Tamarindo, Guanacaste, Costa Rica',
 desc='Contemporary 5 bedroom home with two pools and a private guest casita on 1,754 m2 inside a gated community in Playa Grande, Guanacaste. US$1,775,000.',
 features=['Construction: 532 m2 (5,726 sq.ft.)', 'Land: 1,754 m2 (18,880 sq.ft.)', 'Bedrooms: 5 | Bathrooms: 5', 'Two Pools | Guest Casita | Gated Community'],
 cardline='Land: 1,754 m2 | 5 Bedrooms | 5 Bathrooms | Two Pools | Guest Casita',
 cardtext='Contemporary home wrapped in tropical forest, with a main pool, a separate guest casita with its own pool and generous covered terraces, inside a gated community in Playa Grande.',
 pages=['beach.html', 'homes.html', 'tamarindo-real-estate.html', 'gated_communities.html', 'luxury_estates_in_costa_rica.html', 'homes/sea_side_homes.html'],
 blocks=[
  ('p', 'Surrounded by mature tropical forest inside a gated community in Playa Grande, this contemporary residence was designed for easy indoor and outdoor living. Natural stone walls, warm wood ceilings and walls of glass open the home to its gardens, its main pool and a private guest casita with a pool of its own.'),
  ('ph', [[0, 12, 28], [26, 27]]),
  ('h2', 'Open Living Under Wood Ceilings'),
  ('p', 'The great room brings the living area, dining table and kitchen together under a vaulted wood ceiling. The kitchen has a large island with seating, quality appliances and plenty of storage, and sliding doors open the whole space to the terrace and the garden.'),
  ('ph', [[2, 6, 3], [4, 5]]),
  ('h2', 'Covered Terraces for Every Hour of the Day'),
  ('p', 'Outside, a covered dining terrace with a grill and a lounge area overlooks the pool. It is the natural place for long breakfasts, family dinners and evenings with friends, protected from sun and rain.'),
  ('ph', [[8, 9, 10], [11]]),
  ('h2', 'Primary Suite Facing the Pool'),
  ('p', 'The primary suite opens directly to the pool and the garden. Its bathroom has a double vanity, a walk in shower and large windows to the greenery. The other bedrooms are bright and comfortable, with a shared bathroom finished in the same clean, natural style.'),
  ('ph', [[13, 14, 15], [16, 18, 19], [17]]),
  ('h2', 'A Private Guest Casita'),
  ('p', 'The independent casita has its own entrance, living room, kitchen, bedroom, bathroom and pool. It is ideal for visiting family, long stay guests or rental income, while the main house stays completely private.'),
  ('ph', [[20, 21, 22], [23, 24, 25]]),
  ('h2', 'Playa Grande Living'),
  ('p', 'Playa Grande is known for its long sandy beach, its consistent surf and a relaxed community that values nature. Restaurants, cafes and shops are close by, and the services of Tamarindo are a short drive away.'),
  ('ph', [[1]]),
  ('ul', ['Contemporary home in a gated community in Playa Grande',
          '5 bedrooms and 5 bathrooms',
          'Living area of 532 m2 (5,726 sq.ft.) on a 1,754 m2 lot (18,880 sq.ft.)',
          'Main pool plus a separate guest casita with its own pool and kitchen',
          'Covered dining terrace with grill and lounge',
          'Vaulted wood ceilings, natural stone walls and large sliding doors',
          'Primary suite with direct pool access',
          'Surrounded by tropical forest for privacy']),
  ('p', 'A beautifully finished home with room for family, guests and rental income near one of the best beaches in Guanacaste, offered at US$1,775,000. Contact us today for more information or to arrange a private showing.'),
 ]))
L.append(dict(
 code='4253', slug='beachfront-estate-pinilla', ids='neptuno',
 title='Beachfront Estate with Pool on the Sand in Hacienda Pinilla',
 price='US$9,300,000',
 alt='Beachfront house for sale, pool, 6 bedrooms, Hacienda Pinilla, gated beach and golf community, Guanacaste, Costa Rica',
 desc='Titled beachfront estate with 6 bedrooms, pool and palapa on 2,344 m2 in the gated beach and golf community of Hacienda Pinilla, Guanacaste. US$9,300,000.',
 features=['Construction: 650 m2 (7,000 sq.ft.)', 'Land: 2,344 m2 (25,231 sq.ft.)', 'Bedrooms: 6 | Bathrooms: 5 full and 2 half', 'Beachfront | Pool | Three Car Garage | Gated Golf Community'],
 cardline='Land: 2,344 m2 | 6 Bedrooms | 5 Bathrooms + 2 Half | Pool | Beachfront',
 cardtext='Titled beachfront home with a long pool facing the ocean, palapa, second kitchen and three car garage in the gated beach and golf community of Hacienda Pinilla.',
 pages=['beach.html', 'homes.html', 'pinilla_real_estate.html', 'gated_communities.html', 'golf_residences.htm', 'golf_marina.html', 'luxury_estates_in_costa_rica.html', 'homes/sea_side_homes.html', 'homes/ocean_front_homes.html'],
 blocks=[
  ('p', 'Few homes in Guanacaste sit directly on the sand. This one does. From the front door your eye travels across a long pool straight to the Pacific, in one of the most sought after beachfront positions of Hacienda Pinilla, a 4,500 acre gated community of golf, beaches and protected nature.'),
  ('ph', [[0, 2, 3], [4, 32]]),
  ('h2', 'Space for Family and Guests'),
  ('p', 'The two story home offers about 650 m2 of living space with six bedrooms, five full bathrooms and two half bathrooms. Large rooms, open living areas and vaulted ceilings on the upper level make it equally comfortable for a quiet retreat or a full house of family and friends.'),
  ('ph', [[5, 6, 7], [16, 19, 24], [25, 11, 15]]),
  ('h2', 'Kitchen, Dining and a Second Kitchen'),
  ('p', 'The main kitchen with its breakfast bar flows into the dining areas, and a full second kitchen makes hosting easy. Wood finishes, natural light and air conditioning in every room keep the home warm in character and cool in comfort.'),
  ('ph', [[8, 20, 23], [21, 22]]),
  ('h2', 'Bedrooms with Garden and Ocean Light'),
  ('p', 'The bedrooms are spread across both levels for privacy, several with direct access to the outdoors, and an ocean view balcony upstairs catches the sunset breeze.'),
  ('ph', [[12, 13, 26], [27, 29, 30]]),
  ('ph', [[14, 28, 31]]),
  ('h2', 'Life on the Beach'),
  ('p', 'Mornings start with a swim or a surf a few steps from the terrace, and nearly five kilometers of coastline invite long walks with howler monkeys in the trees. An outdoor palapa, lush gardens and a three car garage complete the property.'),
  ('h2', 'Hacienda Pinilla'),
  ('p', 'Residents enjoy a championship golf course, an equestrian center, tennis and pickleball, trails for biking and hiking, several beaches and a beach club set in front of a famous surf break. A luxury resort hotel inside the community adds restaurants and spa services. Tamarindo is a short drive away.'),
  ('ul', ['Titled beachfront property in Hacienda Pinilla',
          'Construction of 650 m2 (7,000 sq.ft.) on 2,344 m2 of land (25,231 sq.ft.)',
          '6 bedrooms, 5 full bathrooms and 2 half bathrooms',
          'Long pool facing the ocean and an outdoor palapa',
          'Full second kitchen and ocean view balcony',
          'Vaulted ceilings, wood finishes and air conditioning in all rooms',
          'Three car garage, built in 2006',
          'Gated community with golf, beach club, equestrian center, tennis, pickleball and trails']),
  ('p', 'A rare chance to own true beachfront in one of the most complete communities of the Gold Coast, offered at US$9,300,000. Contact us today for more information or to arrange a private showing.'),
 ]))
L.append(dict(
 code='4254', slug='investment-home-playa-grande', ids='sharon',
 title='Walk to the Beach Pool Home with Room to Build, Playa Grande',
 price='US$675,000',
 alt='House for sale with pool, walk to the beach, Playa Grande, Tamarindo, Guanacaste, investment property, Costa Rica',
 desc='Pool home with three private bedroom modules and extra land to build, a short walk to the beach in Playa Grande, Guanacaste. Owner financing possible. US$675,000.',
 features=['Land: 756 m2 (8,137 sq.ft.)', 'Bedrooms: 3 | Bathrooms: 3', 'Pool | Walk to the Beach | Owner Financing Possible'],
 cardline='Land: 756 m2 | 3 Bedrooms | 3 Bathrooms | Pool | Walk to the Beach',
 cardtext='Young pool home a short walk from the sand in Playa Grande, with three private bedroom modules and land to add a second home. Owner financing possible.',
 pages=['beach.html', 'homes.html', 'tamarindo-real-estate.html', 'luxury_estates_in_costa_rica.html', 'homes/sea_side_homes.html'],
 blocks=[
  ('p', 'A short walk from the beach in Playa Grande, this young pool home offers one of the most interesting value plays in the area. Its layout already works for rentals, and the extra land at the back leaves room to build a second home or an owner residence. Owner financing is possible.'),
  ('ph', [[9, 10, 1], [13, 8, 0]]),
  ('h2', 'Three Private Bedroom Modules'),
  ('p', 'Each of the three bedrooms is its own module, with a private bathroom and a small garden. The setup gives guests, family members or individual renters real privacy, a big advantage for a rental property.'),
  ('ph', [[4, 11, 12], [7, 3]]),
  ('h2', 'Shared Living Around the Pool'),
  ('p', 'The common area includes a spacious living room, a flexible space for games or lounging and a standalone kitchen that opens to the pool terrace. There is plenty of room around the pool to add a rancho, a barbecue area or more lounge space.'),
  ('ph', [[5, 6, 2]]),
  ('h2', 'Room to Grow'),
  ('p', 'Polished concrete floors, natural light and clean lines make the home comfortable from day one, while the additional land at the back is ready for a second house or casita to increase income or create a private owner residence.'),
  ('ph', [[14]]),
  ('h2', 'Playa Grande'),
  ('p', 'Playa Grande is famous for its consistent surf, its protected nature and a friendly beach town feel, with new restaurants and boutique stays opening every year. Tamarindo is just minutes away.'),
  ('ul', ['Short walk to the beach in Playa Grande',
          '3 bedroom modules, each with its own bathroom and garden',
          'Pool with a large terrace',
          'Standalone kitchen, living room and flexible lounge space',
          'Lot of 756 m2 (8,137 sq.ft.) with room to build a second home',
          'Polished concrete floors and clean modern design',
          'Owner financing possible']),
  ('p', 'An easy entry into one of the strongest coastal markets in Guanacaste, offered at US$675,000. Contact us today for more information or to arrange a private showing.'),
 ]))

IDSJSON = '{"alba": {"0": "1hI-b1EoMnCzushzPBo58OOwEU5ZZO8dL", "1": "15Vn5JLsoHfn1m7XDpr2Z3114YNfPyhSZ", "2": "1DaNPIGtjrCzpWsLeHrVP68snjNd7ZgCF", "3": "1TnketRIJxPS1Pn6PAkGoNfmC-oPT8bTc", "4": "1ymJ9aUlLA1He67a49FeaVUTz2EqoGsza", "5": "1194TRf2kZrPvH61NuZZg2fUZP2Sl3NhU", "6": "1DQqDLUKba7dMgNbCeOB2In7fnIZrLIWy", "7": "1j4y_4ARySrTSnLxyC5rpomb9UsAr1FI7", "8": "1DME2KjS5-Ypj6IU6uA0UinKuMcjFf_fD", "9": "1A2F4IhHKaL0Ft2Ne2I3voanlr0DhxGIk", "10": "1zTARY4vebKMoW9t_IsKSk-LXRJhXUlvM", "11": "19QdwD0JLTd_NE2d5o-fPefS51kToJE0m", "12": "19wwznJK2oiHL8CkqLFKvRb1dswFXONBN", "13": "1gxtiUa5c1mXnLd8sxsccM7qJQ06qEHcD", "14": "1KOGOlQ7RArqj1UJU4IQbHn7y15dcQ4oB", "15": "1jrfj-78Z17nWzuJ6tQC8Mz0fAdzbhRHn", "16": "1wkLJbvLxbg-Jug36kzQZDq0R4__gBByI", "17": "1bKunoxGKN1PG8HJptCBpJz2iSW7Esff-", "18": "1VTvjMrMYzLWiBTBqmAuaIZmrm0dOowYm", "19": "16iB-YEMsC7GlPoRXppeIBu7b5lq_CrGc", "20": "1X9JeYiIF7oFRqA4bp_wWZJ0HwXhH_i1n", "21": "1JXko53nDUDUQ3P14DNjlR5axO1eD16rP", "22": "1s0RKbQVl34uPU8HubJXM5BJ5ivSWEsAQ", "23": "19du3oAn7aXX_9jHYIgq1ZrTGcB2Y9oQL", "24": "14pAXSvAJygoDi7-R93Msd3cqZoagen5I", "25": "1IJvMxlFp0rwG-bOgWudL5QKueR5-8Vvs", "26": "1bQ57a-QIH0qCWTFqL5wGzratoJ0dRu4v", "27": "14nM09Fnwx766crIPUL6VdhvGGHyYeJm_", "28": "18HVfiB84XPcEEswyZJH39qlsuZGwq_YX"}, "neptuno": {"0": "1Qfr9IVqKdkmEG1gJRQnQ4zb_u3wx2f-v", "1": "1ilF4AiF5Cnlkv3xPAbA5RAqgyptVGZuO", "2": "1pQM4fo0m5jbnFkwpkpTsvDTDpGHmaOve", "3": "1UwU5IrPD4hSiso2CSKhXcmhoa0vGs5hF", "4": "102ox72_lfLRfGq3__Vo1LEYvofouJ60X", "5": "1yeMzBKbaBxcjJ-jiqo2vuAwwKXHVyxrH", "6": "1PeFUzdbLhCrhX9vNKDhjEQxgp61eSFuc", "7": "1M8BFHv2AWS1eNNt9HEpWUIRApgc4jpZN", "8": "1ozlwYJkHGzoOJO6HeYDyVqb_2_lpxwqy", "9": "1QNqeF8ZcbJqpwZERBuE0SZbU9EbyQOJ1", "10": "1KSii2XZ6XeaZzD-Vk5AlNpy8Vox0DbL5", "11": "11e4aWhi5vvzN4AROuJykwJA-mOFeVLz9", "12": "14-bC3f6KfxCVA1kGI8bpKhoM17uX0NPT", "13": "1w0PQoBNP6DyVDNJW6adCmhbDnj7lV08Q", "14": "1izzVtDVQA-I-DPTyfa9q-mOfBin610Ew", "15": "18PQCxviSZFcDtRQVA195N9o6BVimWycB", "16": "1dvjOFIPSsuDvdDzd4wq80NeRv7V6Hh3Z", "17": "1zgWVYSK1i_YWrDvb5NXWtx6Ve7V2txQZ", "18": "18-7f_VrKYKHXGxKpKCz1ExHuGh-RejYc", "19": "1qOMg2w6z-p2IcL2dK84mdoHZ3nD-mgCp", "20": "1kENDoBx_lMuK4grZqxifSQVhU12ePa3g", "21": "1Sn1-zxk3hICeT_yTMbWBRzZp3j0LIuaO", "22": "1vajA1EJVWyXlMZLC8rdnfz3ZDQOnk1D_", "23": "1Gk09XBc7rqgqnN8nKTj3l7sHny_Jfv5f", "24": "1M_bggeZ2xrlVf_wVwJAJouD7QhYwmF-q", "25": "1bengEUBUOtkaYYNiWPxdRNI8rhgS9uLX", "26": "1MH8olKRYqC8hiyIKPpcclmzEuYsLOKRH", "27": "1FPOdofqKPR5rHPCkkM1zMzcJd3d9dFYO", "28": "11y6MUUSvupRARqCKmj3w6ocgq1T_ZNlT", "29": "1JqNJ_KBJR_i3LiSnBwJ89a_dQKjMFtPw", "30": "1VLs8dhh4lTWtAaxvFQuR5zFG2Yrbpu40", "31": "1zizOapKScv9bs7cBE8bukek6gDcZzzAV", "32": "1lLHjuW4vaHGq48WmYqE8gRr_DC1MiIbh", "33": "1y45j0c2foQ445ReiNXzA5BHiJI-XZ1w5"}, "sharon": {"0": "1uifCMDSoKJDFBILsyVLYG3CcxmrmMRsh", "1": "1PKxsqPbv-bEzEhKBQ9p41WzDsLaqk2Wq", "2": "1wgPZPWsEA9M6kKkgXZJ2TS4FhqkHFd1G", "3": "1Xh6_8pytAc2nmATG8HjEC5qGLI7Tp9af", "4": "1BJ_q_b24Sq1C9zA0SyWePMDM4IqYEfSn", "5": "1wE9uia9_5EB9XFCE_-5v_PGHvhYTXqoH", "6": "1WV48-CW54s07IaPu3bZDlIKBaqVRLcwu", "7": "1dgAfYdagiLx6Z3X1x8rS_i-tn4DUD3Et", "8": "1Srxj3acdSrcbN7GefXrvp-WIZbrFsD5j", "9": "1YRNxSY6lNtOMUCR0HPPmuoQScEC8ygb3", "10": "1pgDoHzkT6d4v8yseV7coG9vkzeg0kLXv", "11": "1-8oREz3-hLU309dy_v6WVt_WAhZIsJtK", "12": "14jlcfSC1UXljUkkzjbn4znOxs3is77bE", "13": "17m-uMvGtB92yw5ClGXzSnO_i1wHByERi", "14": "1638JDgv5xNMtflyBkOzTczwqlMYVhx8S"}}'
import json
IDS = json.loads(IDSJSON)
def get(fid):
    p = TMP + fid + '.jpg'
    if os.path.exists(p) and os.path.getsize(p) > 10000: return p
    for u in ('https://drive.google.com/thumbnail?id=%s&sz=w2000' % fid,
              'https://drive.usercontent.google.com/download?id=%s&export=download&confirm=t' % fid):
        for cmd in (['wget', '-q', '-U', 'Mozilla/5.0', '-O', p, u], ['curl', '-sL', '-A', 'Mozilla/5.0', '-o', p, u]):
            try:
                if subprocess.call(cmd) == 0 and os.path.getsize(p) > 10000:
                    try:
                        Image.open(p).verify(); return p
                    except Exception: pass
            except Exception: pass
    print('AVISO: no pude bajar la foto ' + fid + ', la salto'); return None
def conv(fid, imgd, k):
    p = get(fid)
    if not p: return False
    try:
        im = Image.open(p); im.load()
    except Exception:
        print('AVISO: foto no valida ' + fid); return False
    if ImageOps and hasattr(ImageOps, 'exif_transpose'):
        try: im = ImageOps.exif_transpose(im)
        except Exception: pass
    im = im.convert('RGB')
    if im.width > 1600: im = im.resize((1600, int(im.height * 1600.0 / im.width)), Image.LANCZOS)
    im.save(imgd + '%d.jpg' % k, quality=84, optimize=True, progressive=True)
    tw, th = 500, 374
    r = max(float(tw) / im.width, float(th) / im.height)
    t = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    x = (t.width - tw) // 2; y = (t.height - th) // 2
    t.crop((x, y, x + tw, y + th)).save(imgd + 'thumbs/%d.jpg' % k, quality=82, optimize=True)
    return True
def place(page, rel, card):
    p = W + page
    if not os.path.exists(p): print('  no existe ' + page); return
    t = rd(p)
    if ('href="/' + rel + '"') in t: print('  ya estaba en ' + page); return
    pos = -1
    for ev in EVOLD + [x['slug'] for x in L]:
        j = t.rfind('href="/properties/guanacaste/for_sale/' + ev + '.html"')
        if j >= 0:
            e = t.find(FIN, j)
            if e >= 0: pos = max(pos, e + len(FIN))
    if pos < 0:
        fs = re.search(r'<section class="featured_listing_of.*?</section>\s*', t, re.S)
        start = fs.end() if fs else t.find(INI)
        if page in FIRST_OK: pos = start
        else:
            for m in re.finditer(re.escape(INI) + r'.*?' + re.escape(FIN), t[start:], re.S):
                c = m.group(0); idm = re.search(r'#(\d+)', c)
                if 'Sold!' in c or re.search(r'Off the Market|Under Contract|RENTED', c, re.I) or (idm and int(idm.group(1)) < 2000):
                    pos = start + m.start(); break
            if pos < 0:
                last = t.rfind(FIN); pos = last + len(FIN) if last > 0 else start
    shutil.copy2(p, B + page.replace('/', '_'))
    wr(p, t[:pos] + '\n' + card + t[pos:])
    print('  tarjeta en ' + page)
for it in L:
    CODE, SLUG, TITLE, PRICE, ALT = it['code'], it['slug'], it['title'], it['price'], it['alt']
    REL = 'properties/guanacaste/for_sale/%s.html' % SLUG
    PAGE = W + REL; URL = 'https://www.propertiesincostarica.com/' + REL
    IMGD = W + 'properties/Images/%s/opt/' % SLUG
    CDN = 'https://cdn.propertiesincostarica.com/properties/Images/%s/opt/' % SLUG
    print('=== #%s %s' % (CODE, TITLE))
    if os.path.exists(PAGE):
        print('  la pagina ya existe, no la toco')
    else:
        os.makedirs(IMGD + 'thumbs', exist_ok=True)
        ph = IDS[it['ids']]; k = 0; html = []; first = True
        for kind, val in it['blocks']:
            if kind == 'p': html.append('<p>%s</p>' % val)
            elif kind == 'h2': html.append('<h2>%s</h2>' % val)
            elif kind == 'ul': html.append('<p><strong>Property Highlights</strong></p>\n<ul>\n' + '\n'.join('<li>%s</li>' % x for x in val) + '\n</ul>')
            else:
                for row in val:
                    a = ''
                    for n in row:
                        if not conv(ph[str(n)], IMGD, k + 1): continue
                        k += 1
                        a += '<a href="%s%d.jpg"><img src="%sthumbs/%d.jpg" alt="%s" width="250" height="187"></a>' % (CDN, k, CDN, k, ALT)
                    if not a: continue
                    if first:
                        a += '\n<span class="to_enlarge">Click on the pictures to enlarge</span>'; first = False
                    html.append('<p class="photo">\n' + a + '\n</p>')
        print('  %d fotos listas (sin datos GPS)' % k)
        if k == 0: print('  ERROR: sin fotos, no creo la pagina'); continue
        shutil.copy(IMGD + 'thumbs/1.jpg', IMGD + '../p.jpg')
        R = {
         'doctitle': '\n<meta property="og:title" content="%s, ID CODE: #%s">\n<meta property="og:description" content="%s">\n<meta property="og:image" content="%s1.jpg">\n<meta property="og:url" content="%s">\n<link rel="canonical" href="%s">\n<title>%s, ID CODE: #%s</title>\n<meta name="description" content="%s">\n<meta name="keywords" content="%s">\n' % (TITLE, CODE, it['desc'], CDN, URL, URL, TITLE, CODE, it['desc'], ALT),
         'title': TITLE, 'code': 'ID CODE: #' + CODE, 'price': 'Sales Price: ' + PRICE,
         'features': '\n<ul id="data_table">\n' + ''.join('<li><strong>%s</strong></li>\n' % f for f in it['features']) + '</ul>\n',
         'content': '\n' + '\n'.join(html) + '\n',
         'hidden': '\n<input type="hidden" name="CODE" value="%s">\n<input name="interested_in" type="hidden" id="interested_in" value="%s">\n' % (CODE, TITLE),
        }
        s = rd(SRC)
        for name, val in R.items():
            s, n = re.subn(r'(<!-- InstanceBeginEditable name="%s" -->).*?(<!-- InstanceEndEditable -->)' % name, lambda m: m.group(1) + val + m.group(2), s, count=1, flags=re.S)
            if n != 1: raise SystemExit('ERROR region ' + name)
        for bad in ('whale-bay-villa', 'Whale Bay', '4241'):
            if bad in s: print('  AVISO: quedo texto de la plantilla: ' + bad)
        os.makedirs(os.path.dirname(PAGE), exist_ok=True)
        wr(PAGE, s)
        print('  Pagina nueva: ' + URL)
    CARD = ('%s\n<article class="listing">\n<div class="listing_img"> <a href="/%s"> <img src="/images/spacer.gif" data-src="https://cdn.propertiesincostarica.com/properties/Images/%s/p.jpg" alt="%s" border="0" /> </a> <span class="idcodes">ID CODE: #%s</span></div>\n<div class="listing_data">\n<h3><a href="/%s">%s</a></h3>\n<ul>\n<li>%s</li>\n<li>Sales Price: %s</li>\n</ul>\n<div class="listing_content">%s <a href="/%s"> More Information... </a> </div>\n</div>\n</article>\n%s\n'
            % (INI, REL, SLUG, TITLE, CODE, REL, TITLE, it['cardline'], PRICE, it['cardtext'], REL, FIN))
    if os.path.exists(PAGE):
        for pg in it['pages']: place(pg, REL, CARD)
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('LISTO')

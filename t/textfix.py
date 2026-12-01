#!/usr/bin/env python3
# Rewrites sentences that were too close to the owner agent's text on #4252, #4253, #4254
import os, shutil, time
W = '/var/www/propertiesincostarica.com/web/properties/guanacaste/for_sale/'
B = '/root/respaldos/textfix-' + time.strftime('%Y%m%d%H%M') + '/'
os.makedirs(B, exist_ok=True)
FIX = {
'investment-home-playa-grande': [
 ("A short walk from the beach in Playa Grande, this young pool home offers one of the most interesting value plays in the area.",
  "This young pool home is an easy stroll to the beach in Playa Grande, and its price makes it one of the smart buys of the area."),
 ("The common area includes a spacious living room, a flexible space for games or lounging and a standalone kitchen that opens to the pool terrace.",
  "Everyone meets in the shared living area: a big lounge, an extra room that works as a game room or TV corner, and a separate kitchen building with doors onto the pool deck."),
 ("There is plenty of room around the pool to add a rancho, a barbecue area or more lounge space.",
  "The deck has space to spare, so a thatched rancho, an outdoor grill or more sun loungers would fit easily."),
 ("Polished concrete floors, natural light and clean lines make the home comfortable from day one, while the additional land at the back is ready for a second house or casita to increase income or create a private owner residence.",
  "Bright rooms with smooth cement floors and a simple modern look mean you can move in or rent right away. Behind the house, the unused part of the lot can hold a second home or a casita, either for more income or as your own private residence."),
 ("Playa Grande is famous for its consistent surf, its protected nature and a friendly beach town feel, with new restaurants and boutique stays opening every year. Tamarindo is just minutes away.",
  "Surfers come for the reliable waves, nature lovers for the leatherback turtle park, and many stay for the small town pace. Tamarindo, with its shops, banks and clinics, is only minutes away by car."),
],
'beachfront-estate-pinilla': [
 ("Residents enjoy a championship golf course, an equestrian center, tennis and pickleball, trails for biking and hiking, several beaches and a beach club set in front of a famous surf break.",
  "Owners have a championship golf course, horses and riding trails, courts for tennis and pickleball, kilometers of paths through the forest and a private beach club facing a well known surf spot."),
],
'contemporary-pool-home-playa-grande': [
 ("Playa Grande is known for its long sandy beach, its consistent surf and a relaxed community that values nature.",
  "Playa Grande offers a wide, uncrowded beach, dependable waves and a quiet village atmosphere next to a protected national park."),
],
}

for slug, pairs in FIX.items():
    p = W + slug + '.html'
    t = open(p, encoding='utf-8', errors='surrogateescape').read()
    shutil.copy2(p, B + slug + '.html')
    n = 0
    for a, b in pairs:
        if a in t: t = t.replace(a, b); n += 1
        elif b in t: n += 1
        else: print('OJO no encontre en ' + slug + ': ' + a[:50])
    open(p, 'w', encoding='utf-8', errors='surrogateescape').write(t)
    print('%s: %d de %d frases cambiadas' % (slug, n, len(pairs)))
os.system('bash /root/pcr-git-respaldo.sh >/dev/null 2>&1')
print('LISTO')

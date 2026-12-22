# Nombres SEO y textos alternativos de las fotos de la web (Google Imágenes y buscadores con IA).
# Convención: <qué se ve>-<dónde>[-hotel-gloria|-palma].jpg — en inglés (idioma principal de la web), sin acentos.
# Uso: python tools/seo_images.py   (renombra en site/ y site-web2/, actualiza HTML/CSS/JS y alts; idempotente)
import os, re, glob, subprocess

MAP = {
 # --- Home
 "home-house-paper": ("el-isleno-19th-century-newspaper-framed-hotel-gloria-palma", "El Isleño, a 19th-century Palma newspaper framed at Hotel Glòria de Sant Jaume"),
 "home-house-carving": ("carved-stone-detail-historic-house-palma", "Carved stone detail in the historic house of Glòria de Sant Jaume, Palma"),
 "home-house-tile": ("original-hydraulic-tiles-hotel-gloria-palma", "Original Mallorcan hydraulic tiles at Hotel Glòria de Sant Jaume"),
 "home-house-knocker": ("gilded-wrought-iron-detail-hotel-gloria-palma", "Gilded wrought-iron detail at Hotel Glòria de Sant Jaume"),
 "home-rooms": ("boutique-hotel-room-palma-old-town-gloria", "A room at Glòria de Sant Jaume, boutique hotel in Palma old town"),
 "home-patio": ("el-patio-courtyard-restaurant-hotel-gloria-palma", "The courtyard of El Patio de Glòria restaurant in Palma"),
 "home-music-dining": ("el-patio-dining-room-piano-palma", "The dining room of El Patio de Glòria with the piano by the window"),
 "wellness-beneath": ("heated-pool-spa-beneath-hotel-gloria-palma", "The heated pool of the spa beneath Hotel Glòria de Sant Jaume, Palma"),
 "palma-sunset": ("palma-rooftops-cathedral-sant-jaume-bell-tower", "The rooftops of Palma with the Cathedral and the Sant Jaume bell tower"),
 "home-palma-people": ("rooftop-terrace-sant-jaume-bell-tower-palma", "Rooftop terrace looking over the Sant Jaume bell tower in Palma"),
 "home-palma-courtyard": ("palma-courtyard-morning", "A quiet courtyard in Palma old town in the morning"),
 "home-palma-terrace": ("palma-cathedral-reflected-parc-de-la-mar", "Palma Cathedral reflected in the lake of Parc de la Mar"),
 "home-closing": ("rooftop-terrace-plunge-pool-hotel-gloria-palma", "The rooftop terrace and pool of Hotel Glòria de Sant Jaume over Palma"),
 # --- The House
 "house-hero": ("interior-patio-hotel-gloria-de-sant-jaume-palma", "The interior patio of Glòria de Sant Jaume, a historic house in Palma"),
 "house-hist-rosettes": ("carved-stone-rosettes-historic-house-palma", "A row of carved stone rosettes in the historic house of Glòria"),
 "house-hist-castle": ("castle-relief-carved-stone-hotel-gloria-palma", "A castle carved in stone at Glòria de Sant Jaume"),
 "house-hist-arms": ("carved-coat-of-arms-stone-hotel-gloria-palma", "A carved stone coat of arms at Glòria de Sant Jaume"),
 "house-hist-mares": ("mares-stone-wall-niche-hotel-gloria-palma", "An old marés stone wall with a niche at Glòria de Sant Jaume"),
 "house-hist-bicycle": ("antique-wooden-chest-painting-hotel-gloria", "An antique wooden chest beneath a painting at Glòria de Sant Jaume"),
 "house-material-santanyi": ("santanyi-stone-carved-capital-fireplace", "A carved Santanyí stone capital on a fireplace at Glòria de Sant Jaume"),
 "house-material-stair": ("historic-staircase-from-above-hotel-gloria-palma", "The historic staircase of Glòria de Sant Jaume seen from above"),
 "house-material-mares": ("mares-stone-wall-mallorca-hotel-gloria", "A Mallorcan marés stone wall at Glòria de Sant Jaume"),
 "house-material-gilded": ("gilded-antique-mirror-hotel-gloria-palma", "A gilded antique mirror at Glòria de Sant Jaume"),
 "house-material-carving": ("carved-stone-flowers-hotel-gloria-palma", "Carved stone flowers at Glòria de Sant Jaume"),
 "house-space-patio": ("courtyard-well-hotel-gloria-de-sant-jaume", "The courtyard and old well of Glòria de Sant Jaume"),
 "house-space-room": ("suite-wooden-beams-hotel-gloria-palma", "A suite with wooden beams at Glòria de Sant Jaume"),
 "house-space-pool": ("spa-pool-waterfall-hotel-gloria-palma", "The waterfall in the spa pool beneath Glòria de Sant Jaume"),
 "house-space-rooftop": ("rooftop-terrace-pool-palma-old-town", "The rooftop terrace and pool above Palma old town at Glòria"),
 "house-time-carving": ("facade-hotel-gloria-de-sant-jaume-carrer-sant-jaume", "The façade of Glòria de Sant Jaume on Carrer de Sant Jaume, Palma"),
 "house-time-sepia": ("room-antique-mirror-freestanding-bath-hotel-gloria", "A room with an antique mirror and a freestanding bath at Glòria"),
 "house-time-doorbell": ("antique-doorbell-historic-house-palma", "The antique doorbell of the historic house of Glòria de Sant Jaume"),
 "house-closing": ("lobby-lounge-hotel-gloria-de-sant-jaume-palma", "The lobby lounge of Glòria de Sant Jaume in Palma"),
 # --- Rooms
 "rooms-hero": ("boutique-hotel-room-gloria-de-sant-jaume-palma", "A room at Glòria de Sant Jaume, five-star boutique hotel in Palma"),
 "rooms-char-1": ("room-balcony-palma-old-town-hotel-gloria", "A room with a balcony over Palma old town at Glòria"),
 "rooms-char-2": ("antique-furniture-detail-room-hotel-gloria", "Antique furniture detail in a room at Glòria de Sant Jaume"),
 "rooms-cat-superior": ("deluxe-double-room-hotel-gloria-palma", "Deluxe Double Room at Glòria de Sant Jaume, Palma"),
 "rooms-cat-junior": ("junior-suite-hotel-gloria-palma", "Junior Suite at Glòria de Sant Jaume, Palma"),
 "rooms-cat-duplex": ("duplex-suite-hotel-gloria-palma", "Duplex Suite at Glòria de Sant Jaume, Palma"),
 "rooms-stay-breakfast": ("breakfast-el-patio-hotel-gloria-palma", "Breakfast at El Patio, Glòria de Sant Jaume"),
 "rooms-stay-spa": ("spa-vaulted-pool-hotel-gloria-palma", "The spa pool beneath Glòria de Sant Jaume"),
 "rooms-stay-piano": ("live-piano-el-patio-palma", "Live piano at El Patio de Glòria"),
 # --- El Patio
 "patio-hero": ("el-patio-de-gloria-restaurant-dining-room-palma", "The dining room of El Patio de Glòria restaurant, Palma"),
 "patio-doorway": ("el-patio-gate-original-well-palma", "Through the gate, the original well of the house at El Patio"),
 "patio-evening": ("el-patio-dining-room-piano-evening", "The dining room and the piano at El Patio de Glòria in the evening"),
 "patio-later": ("el-patio-cocktail-bar-palma", "The cocktail bar at El Patio de Glòria, Palma"),
 "patio-food": ("mediterranean-dish-el-patio-restaurant-palma", "A plated Mediterranean dish at El Patio de Glòria"),
 "patio-tomatoes": ("seasonal-mallorcan-produce-el-patio", "Seasonal Mallorcan produce at El Patio de Glòria"),
 "patio-chef": ("chef-plating-el-patio-restaurant-palma", "A chef plating a dish at El Patio de Glòria"),
 "patio-bar-coffee": ("cocktail-being-finished-el-patio-bar", "A cocktail being finished at the bar of El Patio de Glòria"),
 "patio-bar-cocktail": ("signature-cocktail-el-patio-palma", "A signature cocktail at El Patio de Glòria"),
 "patio-bar-piano": ("el-patio-bar-piano-palma", "The bar and the piano at El Patio de Glòria"),
 "patio-music": ("live-piano-dinner-el-patio-palma", "Live piano during dinner at El Patio de Glòria"),
 "patio-breakfast": ("breakfast-el-patio-de-gloria-palma", "Breakfast at El Patio de Glòria"),
 "patio-private": ("private-dining-el-patio-palma", "Private dining and gatherings at El Patio de Glòria"),
 "patio-closing": ("el-patio-de-gloria-tables-set-palma", "Tables set at El Patio de Glòria restaurant in Palma"),
 # --- Wellness
 "wellness-hero": ("heated-spa-pool-hotel-gloria-palma", "The heated pool of the spa beneath Glòria, Palma"),
 "wellness-vault": ("vaulted-spa-pool-palma", "The vaulted pool of the spa at Glòria de Sant Jaume"),
 "wellness-treatments-massage": ("massage-spa-by-eric-hotel-gloria-palma", "A massage at Spa by Eric, Glòria de Sant Jaume"),
 "wellness-above": ("rooftop-pool-over-palma-hotel-gloria", "The rooftop pool over Palma at Glòria de Sant Jaume"),
 "wellness-take-your-time-poster": ("spa-pool-hotel-gloria-poster", "The spa pool beneath Glòria de Sant Jaume"),
 # --- Experiences
 "exp-hero-1": ("brass-gloria-monogram-hotel-palma", "The Glòria monogram in brass"),
 "exp-hero-2": ("spa-pool-experience-palma", "The pool of the spa at Glòria"),
 "exp-hero-3": ("wine-cellar-el-patio-palma", "The wine cellar at El Patio de Glòria"),
 "exp-hero-4": ("cocktail-bar-el-patio-experience", "A cocktail at the bar of El Patio de Glòria"),
 "exp-hero-5": ("el-patio-dining-room-grand-piano", "The dining room of El Patio de Glòria with the grand piano"),
 "exp-hero-6": ("gloria-monogram-window-flowers", "The Glòria monogram on a window with yellow flowers"),
 "exp-card-breakfast": ("breakfast-experience-hotel-gloria-palma", "Breakfast experience at Glòria de Sant Jaume"),
 "exp-card-breakfast-spa": ("breakfast-and-spa-experience-palma", "Breakfast and spa experience at Glòria de Sant Jaume"),
 "exp-card-lunch-spa": ("lunch-and-spa-experience-palma", "Lunch and spa experience at Glòria de Sant Jaume"),
 "exp-card-evening": ("evening-dinner-live-piano-experience-palma", "An evening at Glòria: dinner with live piano"),
 "exp-day-morning": ("morning-at-hotel-gloria-palma", "Morning at Glòria de Sant Jaume"),
 "exp-day-wellness": ("wellness-spa-pool-hotel-gloria", "Wellness in the spa pool beneath Glòria"),
 "exp-day-patio": ("el-patio-courtyard-dining-palma", "Dining in the courtyard of El Patio de Glòria"),
 "exp-moment-monogram": ("gloria-monogram-brass-on-stone", "The Glòria monogram in brass on stone"),
 # --- Palma
 "palma-48h-street": ("horse-carriage-hotel-gloria-carrer-sant-jaume-palma", "A horse-drawn carriage outside Glòria de Sant Jaume in Palma old town"),
 "palma-48h-cafe": ("cocktail-bar-afternoon-el-patio-palma", "An afternoon cocktail at the bar of Glòria in Palma"),
 "palma-guide-art": ("street-art-mural-palma-old-town", "A painted mural in Palma old town"),
 "palma-guide-flavours": ("mallorcan-tapas-jamon-pa-amb-oli", "Mallorcan tapas: ham and pa amb oli"),
 "palma-guide-walk": ("narrow-passage-palma-old-town", "A narrow passage in Palma old town, a walk from Glòria"),
 "palma-guide-morning": ("coffee-mallorcan-ceramic-cup-palma", "Coffee in a Mallorcan ceramic cup, a morning in Palma"),
 "palma-doorstep-door": ("entrance-hotel-gloria-de-sant-jaume-palma", "The entrance of Glòria de Sant Jaume in Palma"),
 "palma-doorstep-street": ("sunlit-street-palma-old-town", "A sunlit street in Palma old town"),
 "palma-hero": ("palma-old-town-rooftops-view", "The rooftops of Palma old town"),
 "palma-cathedral-poster": ("palma-cathedral-aerial-view", "Aerial view of Palma Cathedral (La Seu) and the old town"),
 "shop-luca-main": ("luca-lorenzini-jewellery-palma", "Luca Lorenzini jewellery, neighbour of Glòria in Palma"),
 "barri-pelaires": ("galeria-pelaires-palau-can-veri-palma", "Galeria Pelaires in Palau Can Verí, Palma"),
 "barri-rialto": ("carrer-sant-feliu-rialto-living-palma", "Carrer de Sant Feliu, home of Rialto Living in Palma"),
 "sh-can-joan": ("can-joan-de-saigo-palma-oldest-chocolate-shop", "Can Joan de s'Aigo, Palma's historic chocolate and ensaimada shop"),
 "sh-forn-fondo": ("forn-fondo-historic-bakery-palma", "Forn Fondo, historic bakery in Palma"),
 "sh-la-pajarita": ("la-pajarita-chocolate-shop-palma", "La Pajarita, historic chocolate shop in Palma"),
 "sh-la-industrial": ("la-industrial-historic-toy-shop-palma", "La Industrial, historic toy shop in Palma"),
 "sh-paraguas": ("paraguas-umbrella-shop-palma", "Paraguas, historic umbrella shop in Palma"),
 "sh-fornet": ("forn-des-teatre-fornet-de-la-soca-palma", "Forn des Teatre, Fornet de la Soca bakery in Palma"),
 "sh-mimbreria": ("mimbreria-vidal-basket-shop-palma", "Mimbrería Vidal, wicker and esparto shop in Palma"),
 "sh-la-montana": ("colmado-la-montana-mallorcan-grocer-palma", "Colmado La Montaña, Mallorcan grocer in Palma since 1941"),
 # --- Palma · first day / 48 hours
 "pw-cathedral": ("la-seu-palma-cathedral", "La Seu, Palma Cathedral"),
 "pw-sant-jaume": ("sant-jaume-church-palma", "The church of Sant Jaume in Palma, next to Glòria"),
 "pw-passage": ("carrer-sagristia-sant-jaume-passage-palma", "Carrer de la Sagristia de Sant Jaume, a hidden passage in Palma"),
 "pw-passage-in": ("sagristia-sant-jaume-passage-entrance-palma", "The entrance to the Sagristia de Sant Jaume passage in Palma"),
 "pw-casasayas": ("can-casasayas-modernist-building-palma", "Can Casasayas, Modernist building in Palma"),
 "pw-gran-hotel": ("caixaforum-palma-gran-hotel-modernist", "CaixaForum Palma in the Modernist former Gran Hotel"),
 "pw-forteza-rey": ("can-forteza-rey-modernist-facade-palma", "Can Forteza Rey, Modernist façade in Palma"),
 "pw-forteza-corner": ("can-forteza-rey-corner-palma-old-town", "The corner of Can Forteza Rey in Palma old town"),
 "pw-sphere": ("cafe-sphere-mini-prints-machine-palma", "Cafésphère and the Mini Prints Mallorca machine in Palma"),
 "pw-santa-clara": ("convent-santa-clara-palma", "The Convent of Santa Clara in Palma"),
 "pw-arab-baths": ("arab-baths-banys-arabs-palma", "The Arab Baths (Banys Àrabs) in Palma"),
 "pw-arab-baths-garden": ("arab-baths-garden-palma", "The garden of the Arab Baths in Palma"),
 "pw-parc-de-la-mar": ("palma-cathedral-from-parc-de-la-mar", "Palma Cathedral seen from Parc de la Mar"),
 "pw-born": ("passeig-del-born-palma", "Passeig del Born in Palma"),
 "pw-born-window": ("shop-window-passeig-del-born-palma", "A shop window on Passeig del Born, Palma"),
 "pw-la-pajarita": ("la-pajarita-shopfront-palma", "The shopfront of La Pajarita in Palma"),
 "pw-way-home": ("street-back-to-carrer-sant-jaume-palma", "Walking back towards Carrer de Sant Jaume and Glòria"),
 "p48-cathedral": ("palma-cathedral-palms-parc-de-la-mar", "Palma Cathedral (La Seu) and the palms of Parc de la Mar"),
 "p48-arab-baths": ("banys-arabs-palma-islamic-baths", "Banys Àrabs, the Islamic baths of Palma"),
 "p48-afternoon": ("afternoon-walk-palma-old-town", "An afternoon walk in Palma old town"),
 "p48-arab-garden": ("banys-arabs-garden-palma", "The garden of the Banys Àrabs in Palma"),
 "p48-santa-clara": ("santa-clara-bell-tower-palma", "The bell tower of Santa Clara in Palma"),
}

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
EXTS = (".html", ".css", ".js", ".php")

def files(root):
    out = []
    for dp, dn, fn in os.walk(root):
        if ".git" in dp or os.sep + "docs" in dp: continue
        out += [os.path.join(dp, f) for f in fn if f.endswith(EXTS)]
    return out

def run(site):
    root = os.path.join(B, site)
    for old, (new, _) in MAP.items():
        o, n = os.path.join(root, "img", old + ".jpg"), os.path.join(root, "img", new + ".jpg")
        if os.path.exists(o) and not os.path.exists(n):
            subprocess.run(["git", "mv", o, n], cwd=root, check=True)
    for f in files(root):
        s = open(f, encoding="utf-8").read(); s0 = s
        for old, (new, alt) in MAP.items():
            s = re.sub(r'img/' + re.escape(old) + r'\.jpg', 'img/' + new + '.jpg', s)
            s = s.replace(f'src*="{old}"', f'src*="{new}"')
            if f.endswith(".html"):
                s = re.sub(r'(<img\b[^>]*src="img/' + re.escape(new) + r'\.jpg[^"]*"[^>]*?alt=")[^"]*(")',
                           lambda m: m.group(1) + alt.replace('"', "&quot;") + m.group(2), s)
        if s != s0: open(f, "w", encoding="utf-8").write(s)
    left = [o for o in MAP if os.path.exists(os.path.join(root, "img", o + ".jpg"))]
    print(site, "ok; old names still on disk:", left)

if __name__ == "__main__":
    for site in ("site", "site-web2"):
        run(site)

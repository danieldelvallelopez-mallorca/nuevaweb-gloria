# SEO por página: datos estructurados schema.org (JSON-LD), Open Graph / Twitter y jerarquía de títulos.
# Idempotente: el bloque va entre <!--seo:start--> y <!--seo:end--> dentro de <head>.
# Uso: python tools/seo_meta.py   (site/ y site-web2/)
import os, re, json, html

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BASE = {"site": "https://web.hotelgloria.es/", "site-web2": "https://web2.hotelgloria.es/"}
HOTEL_ID = "#hotel"

ADDRESS = {"@type": "PostalAddress", "streetAddress": "Carrer Sant Jaume, 18", "postalCode": "07012",
           "addressLocality": "Palma", "addressRegion": "Illes Balears", "addressCountry": "ES"}
GEO = {"@type": "GeoCoordinates", "latitude": 39.5733526, "longitude": 2.6480637}

# página: (nombre en migas, imagen principal, tipo, extra)
PAGES = {
 "index.html": ("Home", "interior-patio-hotel-gloria-de-sant-jaume-palma.jpg", "WebPage", {}),
 "the-house.html": ("The House", "interior-patio-hotel-gloria-de-sant-jaume-palma.jpg", "AboutPage", {}),
 "rooms.html": ("Rooms & Suites", "boutique-hotel-room-gloria-de-sant-jaume-palma.jpg", "WebPage", {"rooms": True}),
 "el-patio.html": ("El Patio", "el-patio-de-gloria-restaurant-dining-room-palma.jpg", "WebPage", {"restaurant": True}),
 "wellness.html": ("Wellness", "heated-spa-pool-hotel-gloria-palma.jpg", "WebPage", {"spa": True}),
 "experiences.html": ("Experiences", "spa-pool-experience-palma.jpg", "WebPage", {}),
 "palma.html": ("Palma", "palma-cathedral-aerial-view.jpg", "WebPage", {}),
 "palma-first-day.html": ("Your first day in Palma", "la-seu-palma-cathedral.jpg", "Article", {"trip": "first"}),
 "palma-48-hours.html": ("48 hours in Palma", "palma-cathedral-palms-parc-de-la-mar.jpg", "Article", {"trip": "48"}),
 "palma-art-walk.html": ("An art walk through Palma", "street-art-mural-palma-old-town.jpg", "Article", {"trip": "art"}),
 "palma-flavours-walk.html": ("A taste of Palma", "mallorcan-tapas-jamon-pa-amb-oli.jpg", "Article", {"trip": "flavours"}),
 "palma-morning-walk.html": ("A slow morning in Palma", "cafe-terraces-under-trees-palma.jpg", "Article", {"trip": "morning"}),
 "faq.html": ("FAQ", "interior-patio-hotel-gloria-de-sant-jaume-palma.jpg", "WebPage", {}),
 "careers.html": ("Work with us", "interior-patio-hotel-gloria-de-sant-jaume-palma.jpg", "WebPage", {}),
 "privacy.html": ("Privacy Policy", None, "WebPage", {}),
 "legal.html": ("Legal Notice", None, "WebPage", {}),
 "cookies.html": ("Cookie Policy", None, "WebPage", {}),
}

ROOMS_OLD = (("Deluxe Double Room", "deluxe-double-room-hotel-gloria-palma.jpg"),
             ("Junior Suite", "junior-suite-hotel-gloria-palma.jpg"),
             ("Duplex Suite", "duplex-suite-hotel-gloria-palma.jpg"))
ROOMS_WEB2 = (("Double Room", "double-room-pink-headboard-hotel-gloria-palma.jpg"),
              ("Deluxe Double Room", "deluxe-double-room-hotel-gloria-palma.jpg"),
              ("Junior Suite", "junior-suite-balcony-sofa-hotel-gloria-palma.jpg"),
              ("Superior Junior Suite", "superior-junior-suite-bath-wooden-beams-hotel-gloria.jpg"),
              ("Duplex Suite", "duplex-suite-hotel-gloria-palma.jpg"))

def meta(s, name):
    m = re.search(r'<meta name="%s" content="([^"]*)"' % name, s); return html.unescape(m.group(1)) if m else ""

def title(s):
    return html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1).strip())

def hotel(base):
    return {"@type": "Hotel", "@id": base + HOTEL_ID, "name": "Hotel Glòria de Sant Jaume",
            "url": base, "telephone": "+34 971 71 79 97", "email": "info@gloriasantjaume.com",
            "address": ADDRESS, "geo": GEO, "starRating": {"@type": "Rating", "ratingValue": "5"},
            "brand": {"@type": "Brand", "name": "Cabau Hotels", "url": "https://cabauhotels.com/"},
            "sameAs": ["https://www.instagram.com/hotelgloriasantjaume", "https://www.facebook.com/hotelgloriasantjaume"]}

def stops(s):
    """Paradas de las guías de Palma (lista numerada de la página) para el itinerario."""
    out = []
    for m in re.finditer(r'<li data-stop="[^"]*"><span class="num">\d+</span><span><b>(.*?)</b>', s):
        out.append(html.unescape(re.sub("<[^>]+>", "", m.group(1))))
    return out

def block(site, page, s):
    base = BASE[site]; name, img, typ, ex = PAGES[page]
    url = base + ("" if page == "index.html" else page)
    t, d = title(s), meta(s, "description")
    image = base + "img/" + img if img else None
    graph = []
    wp = {"@type": typ, "@id": url + "#webpage", "url": url, "name": t, "description": d,
          "inLanguage": "en", "isPartOf": {"@type": "WebSite", "@id": base + "#website", "url": base, "name": "Glòria de Sant Jaume"},
          "about": {"@id": base + HOTEL_ID}}
    if image: wp["primaryImageOfPage"] = {"@type": "ImageObject", "url": image}
    if typ == "Article":
        wp.update({"headline": t.split(" · ")[0], "image": image, "author": {"@id": base + HOTEL_ID},
                   "publisher": {"@id": base + HOTEL_ID}})
    graph.append(wp)
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Glòria de Sant Jaume", "item": base}]
    if page.startswith("palma-"):
        crumbs.append({"@type": "ListItem", "position": 2, "name": "Palma", "item": base + "palma.html"})
    if page != "index.html":
        crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": name, "item": url})
    graph.append({"@type": "BreadcrumbList", "itemListElement": crumbs})
    if page != "index.html":
        graph.append(hotel(base))  # en la home ya va el bloque Hotel completo
    if ex.get("rooms"):
        cats = ROOMS_WEB2 if site == "site-web2" else ROOMS_OLD   # web2 enseña 5 categorías; la web antigua, 3
        graph.append({"@id": base + HOTEL_ID, "@type": "Hotel", "numberOfRooms": 14, "containsPlace": [
            {"@type": "HotelRoom", "name": n, "image": base + "img/" + i} for n, i in cats]})
    if ex.get("restaurant"):
        graph.append({"@type": "Restaurant", "name": "El Patio de Glòria", "url": "https://www.elpatiodegloria.com/",
                      "servesCuisine": "Mediterranean", "address": ADDRESS, "geo": GEO, "image": image,
                      "acceptsReservations": "https://elpatiodegloria.com/reservas.html",
                      "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                          "dayOfWeek": ["Thursday", "Friday", "Saturday", "Sunday", "Monday"], "opens": "19:00", "closes": "22:30"}],
                      "containedInPlace": {"@id": base + HOTEL_ID}})
    if ex.get("spa"):
        graph.append({"@type": "DaySpa", "name": "Spa by Eric at Glòria de Sant Jaume", "image": image, "address": ADDRESS,
                      "containedInPlace": {"@id": base + HOTEL_ID},
                      "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True}
                                         for n in ("Heated pool in the spa beneath the house", "Sauna", "Steam bath", "Rooftop pool", "Massages and facials")]})
    if ex.get("trip"):
        st = stops(s)
        graph.append({"@type": "TouristTrip", "name": t.split(" · ")[0], "description": d, "touristType": "Walking",
                      "provider": {"@id": base + HOTEL_ID},
                      "itinerary": {"@type": "ItemList", "numberOfItems": len(st), "itemListElement": [
                          {"@type": "ListItem", "position": i + 1, "name": x} for i, x in enumerate(st)]}})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    og = [f'<meta property="og:type" content="{"article" if typ == "Article" else "website"}">',
          '<meta property="og:site_name" content="Glòria de Sant Jaume">',
          f'<meta property="og:title" content="{html.escape(t)}">',
          f'<meta property="og:description" content="{html.escape(d)}">',
          f'<meta property="og:url" content="{url}">']
    if image: og.append(f'<meta property="og:image" content="{image}">')
    og += ['<meta name="twitter:card" content="summary_large_image">',
           f'<meta name="twitter:title" content="{html.escape(t)}">',
           f'<meta name="twitter:description" content="{html.escape(d)}">']
    if image: og.append(f'<meta name="twitter:image" content="{image}">')
    if page == "index.html":
        og = [x for x in og if not x.startswith('<meta property="og:')] + [x for x in og if x.startswith('<meta property="og:url')]
    return "<!--seo:start-->\n" + "\n".join(og) + f'\n<script type="application/ld+json">{ld}</script>\n<!--seo:end-->\n'

def fix_headings(page, s):
    """Una sola h1 por página: en las legales (ES + EN) la segunda h1 pasa a h2 con el mismo aspecto."""
    if page in ("privacy.html", "legal.html", "cookies.html"):
        parts = s.split("<h1>")
        if len(parts) > 2:
            s = parts[0] + "<h1>" + parts[1] + "".join('<h2 class="lg-h1">' + p.replace("</h1>", "</h2>", 1) for p in parts[2:])
    return s

for site in ("site", "site-web2"):
    for page in PAGES:
        p = os.path.join(B, site, page)
        if not os.path.exists(p): continue
        s = open(p, encoding="utf-8").read()
        s = re.sub(r"<!--seo:start-->.*?<!--seo:end-->\n", "", s, flags=re.S)
        s = fix_headings(page, s)
        s = s.replace("</head>", block(site, page, s) + "</head>", 1)
        if page == "index.html":
            s = s.replace('"sameAs": ["https://www.instagram.com/hotelgloriasantjaume"]',
                          '"@id": "' + BASE[site] + HOTEL_ID + '", "geo": ' + json.dumps(GEO) + ', "sameAs": ["https://www.instagram.com/hotelgloriasantjaume", "https://www.facebook.com/hotelgloriasantjaume"]')
            s = s.replace("https://web.hotelgloria.es/", BASE[site]) if site == "site-web2" else s
        open(p, "w", encoding="utf-8").write(s)
    print(site, "ok")

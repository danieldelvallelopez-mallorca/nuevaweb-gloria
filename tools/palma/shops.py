# Sección "Shops with a story · Palma's oldest shops" en palma.html (web y web2) + traducciones.
# Datos: Emblemàtics Balears (ADR Balears), Guía Repsol, El Viajero.
import json, html, sys
from urllib.parse import quote
B = "C:/Users/direc/OneDrive - Cabau Hotels/Escritorio/web gloria/"
e = html.escape

HEAD = {"k": "Shops with a story", "h": "Palma’s oldest shops.",
        "p": "Behind some of the old town’s shopfronts, the same families have been baking, weaving and selling for generations. These are the addresses we love to send our guests to, from the oldest to the youngest.",
        "note": "Opening hours change with the seasons. Check before you go if a shop is important to you.",
        "cta": "Walk past them on our first-day walk"}

SHOPS = [
 ("can-joan-de-saigo-palma-oldest-chocolate-shop", "c. 1700", "Can Joan de s’Aigo", "Chocolate & ensaimadas",
  "It began by selling snow brought down from the Tramuntana mountains. Three centuries later, it is still the place for hot chocolate, ensaimadas and almond ice cream.",
  "Carrer de Can Sanç, 10"),
 ("forn-fondo-historic-bakery-palma", "1740", "Forn Fondo", "Bakery",
  "Already recorded in 1740, it is one of Palma’s oldest bakeries. The blue Modernist shopfront, the counter and the oven date from 1911, and the fourth generation of the Llull family still bakes here.",
  "Carrer de la Unió, 15"),
 ("la-pajarita-chocolate-shop-palma", "1872", "La Pajarita", "Chocolates & confectionery",
  "Six generations of the Mulet family have kept this corner of Carrer de Sant Nicolau smelling of chocolate for 150 years.",
  "Carrer de Sant Nicolau, 2"),
 ("la-industrial-historic-toy-shop-palma", "1898", "La Industrial", "Toy shop",
  "Dolls, puzzles and toys without batteries behind a green shopfront: a toy shop since 1898, run by the Aguiló family since 1929.",
  "Carrer del Pas d’en Quint, 8"),
 ("paraguas-umbrella-shop-palma", "1910", "Paraguas", "Umbrellas & fans",
  "Francisco Segura opened the first umbrella factory in Mallorca in 1910. His family still sells umbrellas, fans and walking sticks on Carrer de Jaume II.",
  "Carrer de Jaume II, 22"),
 ("forn-des-teatre-fornet-de-la-soca-palma", "1916", "Forn des Teatre", "Bakery · Fornet de la Soca",
  "The carved wooden Modernist shopfront has framed a bakery since 1916. Today Fornet de la Soca bakes traditional Mallorcan recipes inside.",
  "Plaça de Weyler, 9"),
 ("mimbreria-vidal-basket-shop-palma", "1925", "Mimbrería Vidal", "Wicker & esparto",
  "Opened in 1925 and run by the Vidal family since 1955, it is the last of the rope and basket workshops that gave Carrer de la Corderia its name.",
  "Carrer de la Corderia, 13"),
 ("colmado-la-montana-mallorcan-grocer-palma", "1941", "Colmado La Montaña", "Mallorcan grocer",
  "Sobrassada, cheeses and local specialities hanging from the ceiling, on the same street since the day it opened in 1941.",
  "Carrer de Jaume II, 27"),
]

TR = {
 "es": {"Shops with a story": "Comercios con historia", "Palma’s oldest shops.": "Las tiendas más antiguas de Palma.",
  HEAD["p"]: "Tras algunos escaparates del casco antiguo, las mismas familias llevan generaciones horneando, tejiendo y vendiendo. Son las direcciones a las que nos encanta enviar a nuestros huéspedes, de la más antigua a la más joven.",
  HEAD["note"]: "Los horarios cambian según la temporada. Compruébelos antes de ir si una tienda le interesa especialmente.",
  HEAD["cta"] + " →": "Descúbralas en nuestro paseo del primer día →",
  "Chocolate & ensaimadas": "Chocolate y ensaimadas", "Bakery": "Horno", "Chocolates & confectionery": "Bombones y dulces",
  "Toy shop": "Juguetería", "Umbrellas & fans": "Paraguas y abanicos", "Bakery · Fornet de la Soca": "Horno · Fornet de la Soca",
  "Wicker & esparto": "Mimbre y esparto", "Mallorcan grocer": "Colmado mallorquín",
  SHOPS[0][4]: "Empezó vendiendo la nieve que bajaba de la sierra de Tramuntana. Tres siglos después, sigue siendo el lugar del chocolate caliente, las ensaimadas y el helado de almendra.",
  SHOPS[1][4]: "Ya documentado en 1740, es uno de los hornos más antiguos de Palma. El escaparate modernista azul, el mostrador y el horno son de 1911, y la cuarta generación de la familia Llull sigue horneando aquí.",
  SHOPS[2][4]: "Seis generaciones de la familia Mulet llevan 150 años perfumando de chocolate esta esquina de la calle Sant Nicolau.",
  SHOPS[3][4]: "Muñecas, puzles y juguetes sin pilas tras un escaparate verde: juguetería desde 1898, en manos de la familia Aguiló desde 1929.",
  SHOPS[4][4]: "Francisco Segura abrió en 1910 la primera fábrica de paraguas de Mallorca. Su familia sigue vendiendo paraguas, abanicos y bastones en la calle Jaume II.",
  SHOPS[5][4]: "Su fachada modernista de madera tallada enmarca un horno desde 1916. Hoy, Fornet de la Soca elabora dentro recetas tradicionales mallorquinas.",
  SHOPS[6][4]: "Abierta en 1925 y en manos de la familia Vidal desde 1955, es el último de los talleres de cuerda y cestería que dieron nombre a la calle de la Corderia.",
  SHOPS[7][4]: "Sobrasadas, quesos y productos locales colgando del techo, en la misma calle desde el día en que abrió, en 1941.",
  "On the map →": "En el mapa →"},
 "de": {"Shops with a story": "Geschäfte mit Geschichte", "Palma’s oldest shops.": "Palmas älteste Geschäfte.",
  HEAD["p"]: "Hinter manchen Schaufenstern der Altstadt backen, flechten und verkaufen seit Generationen dieselben Familien. Es sind die Adressen, die wir unseren Gästen am liebsten empfehlen – von der ältesten bis zur jüngsten.",
  HEAD["note"]: "Die Öffnungszeiten ändern sich je nach Saison. Prüfen Sie sie vorab, wenn Ihnen ein Geschäft besonders wichtig ist.",
  HEAD["cta"] + " →": "Entdecken Sie sie auf unserem Spaziergang für den ersten Tag →",
  "Chocolate & ensaimadas": "Schokolade & Ensaïmadas", "Bakery": "Bäckerei", "Chocolates & confectionery": "Pralinen & Süßwaren",
  "Toy shop": "Spielwarengeschäft", "Umbrellas & fans": "Schirme & Fächer", "Bakery · Fornet de la Soca": "Bäckerei · Fornet de la Soca",
  "Wicker & esparto": "Korbwaren & Espartogras", "Mallorcan grocer": "Mallorquinischer Feinkostladen",
  SHOPS[0][4]: "Angefangen hat es mit dem Verkauf von Schnee aus dem Tramuntana-Gebirge. Drei Jahrhunderte später ist es noch immer die Adresse für heiße Schokolade, Ensaïmadas und Mandeleis.",
  SHOPS[1][4]: "Bereits 1740 erwähnt, ist sie eine der ältesten Bäckereien Palmas. Die blaue Jugendstilfassade, die Theke und der Ofen stammen von 1911, und die vierte Generation der Familie Llull backt hier bis heute.",
  SHOPS[2][4]: "Seit 150 Jahren lassen sechs Generationen der Familie Mulet diese Ecke der Carrer de Sant Nicolau nach Schokolade duften.",
  SHOPS[3][4]: "Puppen, Puzzles und Spielzeug ohne Batterien hinter einem grünen Schaufenster: ein Spielwarengeschäft seit 1898, seit 1929 im Besitz der Familie Aguiló.",
  SHOPS[4][4]: "Francisco Segura eröffnete 1910 die erste Schirmfabrik Mallorcas. Seine Familie verkauft bis heute Schirme, Fächer und Spazierstöcke in der Carrer de Jaume II.",
  SHOPS[5][4]: "Die geschnitzte hölzerne Jugendstilfassade rahmt seit 1916 eine Bäckerei ein. Heute backt Fornet de la Soca dort traditionelle mallorquinische Rezepte.",
  SHOPS[6][4]: "1925 eröffnet und seit 1955 in den Händen der Familie Vidal, ist sie die letzte der Seil- und Korbwerkstätten, denen die Carrer de la Corderia ihren Namen verdankt.",
  SHOPS[7][4]: "Sobrassada, Käse und lokale Spezialitäten hängen von der Decke – in derselben Straße seit dem Tag der Eröffnung 1941.",
  "On the map →": "Auf der Karte →"},
 "fr": {"Shops with a story": "Boutiques chargées d'histoire", "Palma’s oldest shops.": "Les plus anciennes boutiques de Palma.",
  HEAD["p"]: "Derrière certaines vitrines de la vieille ville, les mêmes familles cuisent, tressent et vendent depuis des générations. Ce sont les adresses que nous aimons recommander à nos hôtes, de la plus ancienne à la plus jeune.",
  HEAD["note"]: "Les horaires varient selon la saison. Vérifiez-les avant de partir si une boutique vous tient à cœur.",
  HEAD["cta"] + " →": "Découvrez-les lors de notre promenade du premier jour →",
  "Chocolate & ensaimadas": "Chocolat et ensaïmadas", "Bakery": "Boulangerie", "Chocolates & confectionery": "Chocolats et confiseries",
  "Toy shop": "Magasin de jouets", "Umbrellas & fans": "Parapluies et éventails", "Bakery · Fornet de la Soca": "Boulangerie · Fornet de la Soca",
  "Wicker & esparto": "Osier et sparte", "Mallorcan grocer": "Épicerie majorquine",
  SHOPS[0][4]: "Tout a commencé avec la vente de la neige descendue de la Serra de Tramuntana. Trois siècles plus tard, c'est toujours l'adresse du chocolat chaud, des ensaïmadas et de la glace à l'amande.",
  SHOPS[1][4]: "Déjà mentionnée en 1740, c'est l'une des plus anciennes boulangeries de Palma. La façade moderniste bleue, le comptoir et le four datent de 1911, et la quatrième génération de la famille Llull y cuit toujours le pain.",
  SHOPS[2][4]: "Depuis 150 ans, six générations de la famille Mulet parfument de chocolat ce coin de la Carrer de Sant Nicolau.",
  SHOPS[3][4]: "Poupées, puzzles et jouets sans piles derrière une vitrine verte : un magasin de jouets depuis 1898, tenu par la famille Aguiló depuis 1929.",
  SHOPS[4][4]: "Francisco Segura ouvrit en 1910 la première fabrique de parapluies de Majorque. Sa famille vend toujours parapluies, éventails et cannes dans la Carrer de Jaume II.",
  SHOPS[5][4]: "Sa façade moderniste en bois sculpté encadre une boulangerie depuis 1916. Aujourd'hui, Fornet de la Soca y prépare des recettes majorquines traditionnelles.",
  SHOPS[6][4]: "Ouverte en 1925 et tenue par la famille Vidal depuis 1955, c'est le dernier des ateliers de cordes et de vannerie qui ont donné son nom à la Carrer de la Corderia.",
  SHOPS[7][4]: "Sobrassada, fromages et spécialités locales suspendus au plafond, dans la même rue depuis le jour de son ouverture en 1941.",
  "On the map →": "Sur la carte →"},
 "sv": {"Shops with a story": "Butiker med historia", "Palma’s oldest shops.": "Palmas äldsta butiker.",
  HEAD["p"]: "Bakom några av gamla stadens skyltfönster har samma familjer bakat, flätat och sålt i generationer. Det är adresserna vi helst skickar våra gäster till, från den äldsta till den yngsta.",
  HEAD["note"]: "Öppettiderna varierar med säsongen. Kontrollera dem innan du går om en butik är viktig för dig.",
  HEAD["cta"] + " →": "Gå förbi dem på vår promenad för första dagen →",
  "Chocolate & ensaimadas": "Choklad och ensaimadas", "Bakery": "Bageri", "Chocolates & confectionery": "Praliner och konfektyr",
  "Toy shop": "Leksaksaffär", "Umbrellas & fans": "Paraplyer och solfjädrar", "Bakery · Fornet de la Soca": "Bageri · Fornet de la Soca",
  "Wicker & esparto": "Korgmakeri och esparto", "Mallorcan grocer": "Mallorkinsk speceriaffär",
  SHOPS[0][4]: "Det började med att sälja snö som fördes ner från Tramuntanabergen. Tre sekler senare är det fortfarande stället för varm choklad, ensaimadas och mandelglass.",
  SHOPS[1][4]: "Bageriet nämns redan 1740 och är ett av Palmas äldsta. Den blå jugendfasaden, disken och ugnen är från 1911, och fjärde generationen av familjen Llull bakar fortfarande här.",
  SHOPS[2][4]: "I 150 år har sex generationer av familjen Mulet fått det här hörnet av Carrer de Sant Nicolau att doft av choklad.",
  SHOPS[3][4]: "Dockor, pussel och leksaker utan batterier bakom ett grönt skyltfönster: en leksaksaffär sedan 1898, driven av familjen Aguiló sedan 1929.",
  SHOPS[4][4]: "Francisco Segura öppnade Mallorcas första paraplyfabrik 1910. Hans familj säljer fortfarande paraplyer, solfjädrar och promenadkäppar på Carrer de Jaume II.",
  SHOPS[5][4]: "Den snidade jugendfasaden i trä har ramat in ett bageri sedan 1916. I dag bakar Fornet de la Soca traditionella mallorkinska recept där inne.",
  SHOPS[6][4]: "Öppnad 1925 och driven av familjen Vidal sedan 1955 är den den sista av de rep- och korgverkstäder som gav Carrer de la Corderia dess namn.",
  SHOPS[7][4]: "Sobrassada, ostar och lokala specialiteter hänger från taket, på samma gata sedan dagen den öppnade 1941.",
  "On the map →": "På kartan →"},
}
TR["sv"][SHOPS[2][4]] = TR["sv"][SHOPS[2][4]].replace("doft av", "dofta")

def maps(q): return "https://www.google.com/maps/search/?api=1&query=" + quote(q + ", Palma")

def section():
    cards = []
    for img, year, name, kind, txt, addr in SHOPS:
        cards.append(
            f'      <li class="sh-card"><div class="imgframe"><img loading="lazy" decoding="async" src="img/{img}.jpg" alt="{e(name)}"></div>'
            f'<span class="sh-year">{e(year)}</span><span class="eyebrow">{e(kind)}</span><h3>{e(name)}</h3><p>{e(txt)}</p>'
            f'<p class="sh-addr" data-noi18n>{e(addr)}</p><a class="link-arrow" href="{e(maps(name + ", " + addr))}" target="_blank" rel="noopener">On the map →</a></li>')
    return "\n".join([
        '<!-- 03b SHOPS WITH A STORY · comercios con historia -->',
        '<section class="section sh-sec" id="shops">',
        '  <div class="wrap">',
        '    <div class="sh-head">',
        f'      <div><span class="eyebrow">{e(HEAD["k"])}</span><h2>{e(HEAD["h"])}</h2></div>',
        f'      <p class="muted">{e(HEAD["p"])}</p>',
        '    </div>',
        '    <ol class="sh-grid">', *cards, '    </ol>',
        f'    <div class="sh-foot"><p class="pg-note">{e(HEAD["note"])}</p><a class="link-arrow" href="palma-first-day.html">{e(HEAD["cta"])} →</a></div>',
        '  </div>', '</section>', ''])

for d in ("site", "site-web2"):
    p = B + d + "/palma.html"; s = open(p, encoding="utf-8").read()
    if "<!-- 03b SHOPS" in s:
        a = s.index("<!-- 03b SHOPS"); b = s.index("<!-- 04 DOORSTEP"); s = s[:a] + s[b:]
    s = s.replace("<!-- 04 DOORSTEP", section() + "<!-- 04 DOORSTEP", 1)
    if "palma-guide.css" not in s:
        s = s.replace('<link rel="stylesheet" href="css/concierge.css', '<link rel="stylesheet" href="css/palma-guide.css?v=3">\n<link rel="stylesheet" href="css/concierge.css', 1)
    open(p, "w", encoding="utf-8").write(s)
    p = B + d + "/js/i18n-data.js"; raw = open(p, encoding="utf-8").read(); i = raw.index("=") + 1
    data = json.loads(raw[i:].strip().rstrip(";"))
    for l, m in TR.items(): data[l].update(m)
    open(p, "w", encoding="utf-8").write(raw[:i] + " " + json.dumps(data, ensure_ascii=False) + ";\n")
    print(d, "ok")

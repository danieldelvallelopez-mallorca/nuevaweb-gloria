"""Datos de los paseos de Palma desde Glòria (web2). Los usa tools/palma_walks.py.
Paradas comprobadas el 22-12-2026 (existencia, estado, coordenadas OSM y horarios en fuentes oficiales o prensa).
Reglas del texto: inglés británico, sin guiones largos, sin precios, nunca «palace», «cistern» ni «aljibe»;
fotos solo de la biblioteca real de la web (si una parada no tiene foto propia, va sin foto)."""

NEXT_ALL = {
    "first": ("Your first day in Palma →", "palma-first-day.html"),
    "art": ("An art walk through Palma →", "palma-art-walk.html"),
    "flavours": ("A taste of Palma →", "palma-flavours-walk.html"),
    "morning": ("A slow morning in Palma →", "palma-morning-walk.html"),
    "palma": ("Palma by Glòria →", "palma.html"),
}
WHATS_ON = "What’s on →"
NOTE_PELAIRES = "Glòria’s note: Tuesday to Saturday, mornings only on Saturdays. Closed on Sundays and Mondays. Free to visit."
NOTE_OLIVAR = "Glòria’s note: Open Monday to Saturday, until early afternoon. Closed on Sundays and public holidays."
PH_PELAIRES = ("galeria-pelaires-palau-can-veri-palma.jpg", "Galeria Pelaires in Can Verí, Palma", "Galeria Pelaires, Can Verí")
PH_LASEU = ("la-seu-palma-cathedral.jpg", "La Seu, Palma Cathedral", "La Seu, Palma Cathedral")
PH_SAIGO = ("can-joan-de-saigo-palma-oldest-chocolate-shop.jpg", "Can Joan de s’Aigo, Palma’s historic chocolate and ensaimada shop", "Can Joan de s’Aigo")
P_OLIVAR = [39.573866, 2.653503]
P_SAIGO = [39.569911, 2.652621]


def nxt(*keys):
    return [NEXT_ALL[k] for k in keys]


ART = {
    "key": "art",
    "file": "palma-art-walk.html",
    "card_query": "art%20galleries%20old%20town%20Palma",
    "title": "An art walk through Palma · A walk from Glòria de Sant Jaume",
    "desc": "A walk from Glòria through Palma’s art: CaixaForum, the Juan March museum, Gaudí and Barceló in the Cathedral, old town galleries and Es Baluard on the city walls.",
    "seo_name": "An art walk through Palma",
    "hero": ("street-art-mural-palma-old-town.jpg", "A painted mural in Palma old town"),
    "hero_script": "Art, around every corner",
    "eyebrow": "Palma by Glòria · Art & Galleries",
    "h1": "An art walk through Palma.",
    "sub": "A Modernist hotel turned art centre, Gaudí and Barceló inside the Cathedral, galleries in old town houses and a museum on the city walls. It begins and ends at Glòria.",
    "intro": [
        "Palma wears its art lightly. A Modernist façade on the way to buy bread, Picasso and Miró in a house on a shopping street, a chapel of ceramic inside a Gothic cathedral. You rarely have to look for long.",
        "This walk links the places we most often recommend to guests who love art: two foundations, the Cathedral, a sculpture terrace, the galleries that keep the old town’s houses busy and a museum built into the city walls.",
        "Several stops are free to enter, and none is more than a few minutes from the next. Go inside wherever you are tempted, and enjoy the façades in between.",
    ],
    "intro_end": "Set off mid-morning on a weekday, when every door is open. And remember to look up.",
    "stops": [
        {
            "name": "CaixaForum Palma", "short": "A Modernist icon, now an art centre.",
            "label": "The grand façade", "h2": "Begin with a Modernist icon.", "address": "Plaça de Weyler, 3",
            "text": [
                "A few minutes from Glòria, Plaça de Weyler is home to the former Gran Hotel, finished in 1903 by the Catalan architect Lluís Domènech i Montaner. It was one of the first great Modernist buildings in Mallorca, with polychrome ceramics, wrought iron and flowers climbing up its façade.",
                "Since 1993 it has been CaixaForum, a public art centre with major temporary exhibitions and, on the first floor, a display of the painter Hermen Anglada Camarasa that changes every year.",
                "Before you go in, look across Plaça del Mercat at Can Casasayas: two Modernist buildings whose undulating façades face each other across a narrow street.",
            ],
            "note": "Glòria’s note: Open every day except 25 December and 1 and 6 January. Entry to the exhibitions is paid.",
            "photos": [("caixaforum-palma-gran-hotel-modernist.jpg", "CaixaForum Palma in the Modernist former Gran Hotel", "CaixaForum Palma, the former Gran Hotel"),
                       ("can-casasayas-modernist-building-palma.jpg", "Can Casasayas, Modernist building in Palma", "Can Casasayas")],
            "links": [(WHATS_ON, "https://caixaforum.org/es/palma")],
            "maps": "CaixaForum Palma, Plaça de Weyler 3, Palma", "p": [39.57181, 2.650163],
        },
        {
            "name": "Museu Fundación Juan March", "short": "Modern Spanish art in a family house.",
            "label": "Modern masters", "h2": "A collection in a family house.", "address": "Carrer de Sant Miquel, 11",
            "text": [
                "Two minutes up Carrer de Sant Miquel, a stately house hides one of Palma’s finest small museums. The March family bought Can Gallard del Canyar in 1916, and since 1990 it has shown the foundation’s collection of twentieth-century Spanish art.",
                "Picasso, Miró, Dalí, Juan Gris, Tàpies and Miquel Barceló are all in the collection. The rooms are rearranged around temporary exhibitions, so not every work is always on view, which is a good reason to come back.",
                "Even if you only have a few minutes, step into the entrance courtyard for its mosaic floor, the grand staircase and the glass dome above.",
            ],
            "note": "Glòria’s note: Free entry. Open Monday to Saturday, mornings only on Saturdays. Closed on Sundays and public holidays.",
            "photos": [],
            "links": [(WHATS_ON, "https://www.march.es/es/palma")],
            "maps": "Museu Fundación Juan March, Carrer de Sant Miquel 11, Palma", "p": [39.572194, 2.651994],
        },
        {
            "name": "Can Forteza Rey and L’Àguila", "short": "Two Modernist façades that read as one.",
            "label": "Modernism in the street", "h2": "The best gallery has no doors.", "address": "Plaça del Marquès del Palmer, 1",
            "text": [
                "Walk down to Plaça del Marquès del Palmer, just beside Plaça Major, where two Modernist buildings stand so close together that they read as one.",
                "Can Forteza Rey, from the first decade of the twentieth century, owes a clear debt to Gaudí: broken-tile mosaics, twisted iron railings and, somewhere on the façade, a strange face flanked by two winged dragons. Next door, L’Àguila was designed in 1908 for a department store, with an iron frame and Art Nouveau decoration that looks towards Vienna.",
                "If you have already done our first-day walk, you know where the face is. If not, find it before you move on.",
            ],
            "photos": [("can-forteza-rey-modernist-facade-palma.jpg", "Can Forteza Rey, Modernist façade in Palma", "Can Forteza Rey")],
            "maps": "Can Forteza Rey, Plaça del Marquès del Palmer 1, Palma", "p": [39.570845, 2.651256],
        },
        {
            "name": "La Seu, Palma Cathedral", "short": "Gaudí and Barceló under one Gothic roof.",
            "label": "Gaudí & Barceló", "h2": "A cathedral that kept changing.", "address": "Plaça de la Seu",
            "text": [
                "Follow the streets down past Plaça de Cort to La Seu. Begun in the thirteenth century, the Cathedral holds two of the boldest works of art in Mallorca.",
                "Between 1904 and 1915, Antoni Gaudí reorganised its interior and designed the great canopy over the main altar. In 2007, Miquel Barceló turned a Gothic side chapel into the Chapel of the Blessed Sacrament, covered in his own ceramic.",
                "Your ticket also opens the Museum of Sacred Art in the bishop’s residence, where the Saint George altarpiece and the tomb of King Jaume II are kept.",
            ],
            "note": "Glòria’s note: Visits Monday to Saturday, closing mid-afternoon in winter and earlier on Saturdays. No tourist visits on Sundays. Until 18 June 2027, a Gaudí exhibition runs through the Cathedral, the cloister and the museum.",
            "photos": [PH_LASEU],
            "links": [("Plan a cathedral visit →", "https://catedraldemallorca.org/")],
            "maps": "Catedral de Mallorca, Plaça de la Seu, Palma", "p": [39.567789, 2.648416],
        },
        {
            "name": "Palau March Museu", "short": "Moore and Chillida, facing the Cathedral.",
            "label": "Sculpture with a view", "h2": "Henry Moore, facing the Cathedral.", "address": "Carrer del Palau Reial, 18",
            "text": [
                "A few steps away, the former March family residence was built between 1939 and 1945 and is now home to the Bartolomé March Foundation.",
                "Its terrace garden is set with sculpture by Henry Moore, Barbara Hepworth, Max Bill and Eduardo Chillida, with the Cathedral as a backdrop. Inside, Josep Maria Sert painted the dome over the main staircase and a music room with a circus theme.",
                "Leave time for the eighteenth-century Neapolitan Nativity scene, with nearly two thousand pieces, and the Mallorcan sea charts from the fourteenth and fifteenth centuries.",
            ],
            "note": "Glòria’s note: Open Monday to Saturday, mornings only on Saturdays. Closed on Sundays and public holidays. Paid entry.",
            "photos": [],
            "links": [(WHATS_ON, "https://www.fundacionbmarch.es/")],
            "maps": "Palau March Museu, Carrer del Palau Reial 18, Palma", "p": [39.568681, 2.647824],
        },
        {
            "name": "Galeria Pelaires", "short": "Where Miró and Calder came first.",
            "label": "A gallery with a past", "h2": "Where Calder first showed in Spain.", "address": "Carrer de Can Verí, 3",
            "text": [
                "Walk up into the lanes to Carrer de Can Verí. Founded in 1969, Pelaires was the first space in the Balearic Islands devoted only to contemporary art. It gave Joan Miró his first solo show in Mallorca in 1970, and Alexander Calder his first exhibition in Spain in 1972.",
                "Since 1990 it has filled Can Verí, a seventeenth-century house, with exhibitions on two floors. Cross the courtyard, then go up to see what is on.",
            ],
            "note": NOTE_PELAIRES,
            "photos": [PH_PELAIRES],
            "links": [(WHATS_ON, "https://pelaires.com/")],
            "maps": "Galeria Pelaires, Carrer de Can Verí 3, Palma", "p": [39.570055, 2.648292],
        },
        {
            "name": "Casal Solleric", "short": "Contemporary art in an eighteenth-century house.",
            "label": "On the Born", "h2": "Contemporary art behind a noble door.", "address": "Passeig del Born, 27",
            "text": [
                "At the top of Passeig del Born, Casal Solleric was built in the eighteenth century for the Marquis of Solleric. Palma City Council bought it in 1975 and opened it ten years later as a free exhibition centre for contemporary art.",
                "Two minutes away along Carrer de Sant Feliu, the Kewenig gallery shows art inside the Oratori de Sant Feliu, a thirteenth-century chapel, when an exhibition is on. On the same street, Gerhardt Braun Gallery has rooms at number 10.",
            ],
            "note": "Glòria’s note: Casal Solleric is free and open Tuesday to Sunday, mornings only on Sundays. Kewenig opens while an exhibition is on, so check its programme first.",
            "photos": [("passeig-del-born-palma.jpg", "Passeig del Born in Palma", "Passeig del Born")],
            "links": [(WHATS_ON, "https://casalsolleric.palma.es/")],
            "maps": "Casal Solleric, Passeig del Born 27, Palma", "p": [39.570894, 2.646571],
        },
        {
            "name": "Es Baluard", "short": "A museum on the old city walls.",
            "label": "On the walls", "h2": "Finish above the bay.", "address": "Plaça de la Porta de Santa Catalina, 10",
            "text": [
                "Follow Carrer de Sant Feliu to Plaça de la Porta de Santa Catalina. Es Baluard, Palma’s museum of modern and contemporary art, opened in 2004 on the Bastion of Sant Pere, part of the Renaissance walls that enclosed the city until the early twentieth century.",
                "Ramps, skylights and balconies link three floors of galleries to the old stone. Walk among the sculpture along the walls and finish on the terrace, with the Cathedral and the bay in front of you.",
                "From here, it is a short walk home along Avinguda de Jaume III to Carrer de Sant Jaume.",
            ],
            "note": "Glòria’s note: Tuesday to Sunday, mornings only on Sundays. Closed on Mondays. On Fridays, you choose what to pay.",
            "photos": [],
            "links": [(WHATS_ON, "https://esbaluard.org/en/")],
            "maps": "Es Baluard Museu d'Art Contemporani de Palma, Plaça de la Porta de Santa Catalina 10, Palma", "p": [39.570443, 2.641368],
            "script": "Some views deserve your complete attention",
        },
    ],
    "note_h2": "Art takes time",
    "note": [
        "The walking itself takes less than an hour. Allow half a day if you go inside two or three places, and a full day if you would like to see every museum.",
        "Tuesday to Friday is best. On Sundays the Cathedral visits, the Juan March museum, Palau March and the galleries are closed, and on Mondays Es Baluard, Casal Solleric and most galleries close. Exhibitions change through the year, so check what is on before you go.",
    ],
    "next": nxt("first", "flavours", "morning", "palma"),
}

FLAVOURS = {
    "key": "flavours",
    "file": "palma-flavours-walk.html",
    "card_query": "ensaimada%20bakery%20Palma%20old%20town",
    "title": "A taste of Palma · A walk from Glòria de Sant Jaume",
    "desc": "A food walk from Glòria: historic bakeries, the Olivar market, hot chocolate at Can Joan de s’Aigo, sobrassada, chocolates, a llonguet at Bar Bosch and a drink at El Patio.",
    "seo_name": "A taste of Palma",
    "hero": ("mallorcan-tapas-jamon-pa-amb-oli.jpg", "Cured ham and tomato for pa amb oli, Mallorcan tapas"),
    "hero_script": "Palma, one bite at a time",
    "eyebrow": "Palma by Glòria · Mallorcan Flavours",
    "h1": "A taste of Palma.",
    "sub": "Ensaimadas from century-old bakeries, the city’s covered market, hot chocolate, sobrassada and a llonguet on a terrace, then a drink back at El Patio.",
    "intro": [
        "Mallorca tells its story through food as much as through stone: recipes that never left the island, bakeries run by the same families for generations and a market where Palma still does its shopping.",
        "This walk follows the flavours we most like to share with our guests, in the order a local might find them on a long, unhurried morning. First something sweet, then the market, then the shops that sell what the island makes best.",
        "Go hungry, but pace yourself. There is a great deal to taste, and the walk ends where it began, at El Patio.",
    ],
    "intro_end": "Bring an appetite. And leave a little room in your suitcase.",
    "stops": [
        {
            "name": "Forn Fondo", "short": "The ensaimada, done properly.",
            "label": "The first bite", "h2": "Start with an ensaimada.", "address": "Carrer de la Unió, 15",
            "text": [
                "Two minutes from Glòria, Forn Fondo is one of Palma’s oldest bakeries, already recorded in 1740. The Llull family has baked here since 1911, and the fourth generation still keeps the family recipes behind the blue Modernist shopfront.",
                "Order an ensaimada with the Ensaïmada de Mallorca PGI seal, plain or filled with cabell d’àngel, a pumpkin jam. Or try the quarto embetumat, a light sponge filled with egg-yolk cream under a meringue or chocolate coating, made here since the 1940s.",
                "Large ensaimadas come in several sizes if you would like to take one home.",
            ],
            "note": "Glòria’s note: Open every day.",
            "photos": [("forn-fondo-historic-bakery-palma.jpg", "Forn Fondo, historic bakery in Palma", "Forn Fondo")],
            "maps": "Forn Fondo, Carrer de la Unió 15, Palma", "p": [39.571597, 2.648591],
        },
        {
            "name": "Fornet de la Soca", "short": "Old island recipes, brought back.",
            "label": "Gastronomic archaeology", "h2": "Recipes rescued from the past.", "address": "Plaça de Weyler, 9",
            "text": [
                "Cross Plaça del Mercat to Plaça de Weyler and the Forn des Teatre, a bakery since 1916, with one of the most photographed shopfronts in Palma: carved wood, the founder’s name and a winged dragon on the sign.",
                "Since 2018 it has been home to Fornet de la Soca, where Tomeu Arbona and María José Orero bring back old Mallorcan recipes, a project they call gastronomic archaeology. They began in a tiny shop on Carrer de Sant Jaume, Glòria’s own street.",
                "Look for ensaimadas filled with custard or apricot, coca with peppers, savoury panades and seasonal sweets made to old island recipes.",
            ],
            "note": "Glòria’s note: Closed on Sundays, and usually on Mondays too. There is no seating, so this is a stop for something to take with you.",
            "photos": [("forn-des-teatre-fornet-de-la-soca-palma.jpg", "Forn des Teatre, Fornet de la Soca bakery in Palma", "Forn des Teatre")],
            "maps": "Fornet de la Soca, Plaça de Weyler 9, Palma", "p": [39.571383, 2.650176],
        },
        {
            "name": "Mercat de l’Olivar", "short": "Where Palma does its shopping.",
            "label": "The city’s pantry", "h2": "Oysters before noon.", "address": "Plaça de l’Olivar, 4",
            "text": [
                "Walk north along Carrer de la Riera to the Mercat de l’Olivar, Palma’s covered market since 1951. Its traders call it the city’s pantry.",
                "Wander the aisles of island fish and seafood, fruit and vegetables, cheeses and cured meats. Then do as the locals do and stop at one of the bars inside, for oysters with a glass of cava, or fish and tapas cooked to order at the counter.",
                "This is also the place to taste sobrassada, the soft, paprika-red sausage of Mallorca, including the one made from the island’s black pig.",
            ],
            "note": NOTE_OLIVAR,
            "photos": [],
            "maps": "Mercat de l'Olivar, Plaça de l'Olivar 4, Palma", "p": P_OLIVAR,
        },
        {
            "name": "Can Joan de s’Aigo", "short": "Hot chocolate since around 1700.",
            "label": "A sweet tradition", "h2": "Hot chocolate, three centuries on.", "address": "Carrer de Can Sanç, 10",
            "text": [
                "Head back down Carrer de Sant Miquel into the oldest streets of the city, to Carrer de Can Sanç.",
                "Can Joan de s’Aigo traces its origins to around 1700, when its founder had snow gathered in the Serra de Tramuntana and stored in ice houses, then mixed the meltwater with fruit juice. Its first true ice cream was almond, and the old almond mill is still on display among the marble tables, antique lamps and patterned tiles.",
                "Order a hot chocolate with an ensaimada or a quarto, or the almond ice cream, still a house speciality.",
            ],
            "note": "Glòria’s note: Open every day. On Christmas Eve, Palma comes here for chocolate and ensaimadas after Midnight Mass.",
            "photos": [PH_SAIGO],
            "maps": "Ca'n Joan de s'Aigo, Carrer de Can Sanç 10, Palma", "p": P_SAIGO,
        },
        {
            "name": "Colmado La Montaña", "short": "Sobrassada, hanging from the ceiling.",
            "label": "The island’s larder", "h2": "Taste before you buy.", "address": "Carrer de Jaume II, 27",
            "text": [
                "Turn west through Plaça del Marquès del Palmer to Carrer de Jaume II. Colmado La Montaña has sold Mallorcan produce here since 1941, when its founder cycled out to the farmhouses for the island’s best cheeses.",
                "Sobrassada became the shop’s speciality in 1960, and it still hangs from the ceiling in several styles. Ask to taste before you choose. This is also the place for Mallorcan cheeses, island olive oil, honey and liqueurs to take home.",
            ],
            "note": "Glòria’s note: Closed on Sundays. Opening hours vary, so check on the day.",
            "photos": [("colmado-la-montana-mallorcan-grocer-palma.jpg", "Colmado La Montaña, Mallorcan grocer in Palma since 1941", "Colmado La Montaña")],
            "maps": "La Montaña, Carrer de Jaume II 27, Palma", "p": [39.57059, 2.650842],
        },
        {
            "name": "La Pajarita", "short": "Chocolates and fine food since 1872.",
            "label": "Since 1872", "h2": "Two shops, one shopfront.", "address": "Carrer de Sant Nicolau, 2",
            "text": [
                "Go down Costa d’en Brossa and the steps of Pas d’en Quint to Carrer de Sant Nicolau. La Pajarita opened in 1872 and has been run by six generations of the Mulet family. It was the first shop to bring Moët & Chandon to Mallorca.",
                "Since 1972 it has been two sister shops behind one painted shopfront. In the bombonería, handmade chocolates, candied fruit and, at Christmas, turrón and marzipan. Next door, the delicatessen sells its own cold meats, ham, cheeses and wine.",
            ],
            "note": "Glòria’s note: Closed on Sundays and on Saturday afternoons.",
            "photos": [("la-pajarita-shopfront-palma.jpg", "The shopfront of La Pajarita in Palma", "La Pajarita")],
            "maps": "La Pajarita, Carrer de Sant Nicolau 2, Palma", "p": [39.570268, 2.648876],
        },
        {
            "name": "Bar Bosch", "short": "A llonguet on the turtle square.",
            "label": "A Palma institution", "h2": "A llonguet on the terrace.", "address": "Plaça del Rei Joan Carles I, 6",
            "text": [
                "Continue along Carrer de Can Brondo to Plaça del Rei Joan Carles I, the square locals call the turtle square, after the four turtles that carry its obelisk.",
                "On the corner, Bar Bosch opened in 1936 and turned ninety in 2026. Joan Miró and Miquel Barceló both signed its guest book. Take a table on the terrace and order a llonguet, Palma’s small bread roll. The house classic, the llagosta, is toasted with olive oil and tomato and usually filled with ham and cheese.",
                "Then sit back and watch the square for a while.",
            ],
            "note": "Glòria’s note: Open every day, from breakfast until late.",
            "photos": [],
            "maps": "Bar Bosch, Plaça del Rei Joan Carles I 6, Palma", "p": [39.571275, 2.647417],
        },
        {
            "name": "El Patio de Glòria", "short": "End with a drink at home.",
            "label": "Home, with a glass", "h2": "Finish at El Patio.", "address": "Carrer de Sant Jaume, 20",
            "text": [
                "Carrer de la Unió leads you back to Carrer de Sant Jaume and to El Patio de Glòria, the restaurant at the heart of the house, around the courtyard of a sixteenth-century Mallorcan manor house.",
                "Order a cocktail made with the house vermouth, or a board of Balearic cheeses with a glass of Mallorcan wine. And if you would like to stay for dinner, the kitchen cooks seasonal Mediterranean dishes with island produce.",
            ],
            "note": "Glòria’s note: For dinner, El Patio rests on Tuesdays and Wednesdays.",
            "photos": [("el-patio-courtyard-dining-palma.jpg", "The dining room of El Patio de Glòria in Palma", "El Patio de Glòria")],
            "links": [("Discover El Patio →", "el-patio.html")],
            "maps": "El Patio de Glòria, Carrer de Sant Jaume 20, Palma", "home": True,
            "script": "The best walks come full circle",
        },
    ],
    "note_h2": "Taste, slowly",
    "note": [
        "The walking itself takes little more than half an hour. With tastings, a little shopping and a sit-down at Can Joan de s’Aigo and Bar Bosch, allow three hours or so.",
        "Tuesday to Saturday is best, setting off around 10:00. On Sundays and public holidays the market and most of the shops are closed, and on Saturdays it is best to finish by early afternoon.",
    ],
    "next": nxt("first", "art", "morning", "palma"),
}

MORNING = {
    "key": "morning",
    "file": "palma-morning-walk.html",
    "card_query": "caf%C3%A9%20Palma%20old%20town",
    "title": "A slow morning in Palma · A walk from Glòria de Sant Jaume",
    "desc": "A slow morning from Glòria: breakfast at El Patio, the Olivar market, hot chocolate, a Gothic cloister, the Cathedral from the old walls and hidden courtyards.",
    "seo_name": "A slow morning in Palma",
    "hero": ("cafe-terraces-under-trees-palma.jpg", "Café terraces under the plane trees in Palma old town"),
    "hero_script": "Good mornings lead to beautiful days",
    "eyebrow": "Palma by Glòria · A morning in Palma",
    "h1": "A slow morning in Palma.",
    "sub": "Breakfast in the courtyard, the market at its liveliest, hot chocolate, a Gothic cloister, the Cathedral from the old walls and the hidden courtyards of the old town. Back at Glòria by lunchtime.",
    "intro": [
        "Palma is at its best in the morning. The light is soft on the stone, the market is in full voice and the old town’s courtyards are still cool and quiet.",
        "This walk is made for a morning without a plan. It begins with breakfast at El Patio and wanders through the old town at an easy pace, with plenty of reasons to stop: a coffee, a cloister, a view, a doorway left open.",
        "The walking is gentle and the stops are many. Take three or four unhurried hours, and you will be back at Glòria in time for lunch.",
    ],
    "intro_end": "Take your time over breakfast. Palma will wait.",
    "stops": [
        {
            "name": "Breakfast at El Patio", "short": "Start the day slowly.",
            "label": "A slow beginning", "h2": "Breakfast first, then the city.", "address": "Carrer de Sant Jaume, 20",
            "text": [
                "Begin in the courtyard at El Patio de Glòria, with breakfast, good coffee and no reason to hurry. Ask for a second coffee. The morning is yours.",
                "When you are ready, step out onto Carrer de Sant Jaume. The walk begins and ends at this door.",
            ],
            "note": "Glòria’s note: Breakfast is served every day from 8:00 to 11:00, and visitors not staying at the hotel are welcome too.",
            "photos": [("breakfast-table-courtyard-hotel-gloria-palma.jpg", "A breakfast table in the courtyard at Glòria, Palma", "Breakfast at El Patio"),
                       ("fresh-fruit-breakfast-el-patio-de-gloria.jpg", "Fresh fruit and coffee for breakfast at El Patio de Glòria", "Fresh fruit, slow coffee")],
            "links": [("Discover El Patio →", "el-patio.html")],
            "maps": "El Patio de Glòria, Carrer de Sant Jaume 20, Palma", "home": True,
        },
        {
            "name": "Mercat de l’Olivar", "short": "The market in full voice.",
            "label": "Market morning", "h2": "The market at its liveliest.", "address": "Plaça de l’Olivar, 4",
            "text": [
                "A short walk across La Rambla and along Carrer de Sant Miquel brings you to the Mercat de l’Olivar, Palma’s covered market since 1951. Mid-morning, it is at its liveliest.",
                "Walk the aisles of fish and seafood, island fruit and vegetables, cheeses and cold meats. Pick up dried fruit, nuts or a bottle of wine to take home, or stop at one of the bars inside, where oysters and cava are on offer.",
            ],
            "note": NOTE_OLIVAR,
            "photos": [],
            "maps": "Mercat de l'Olivar, Plaça de l'Olivar 4, Palma", "p": P_OLIVAR,
        },
        {
            "name": "Can Joan de s’Aigo", "short": "Chocolate, by way of a courtyard lane.",
            "label": "Chocolate & courtyards", "h2": "A narrow lane, a hot chocolate.", "address": "Carrer de Can Sanç, 10",
            "text": [
                "Walk back down Carrer de Sant Miquel to Plaça Major and on to Carrer de Can Savellà, one of the narrowest lanes in the old town and one of the richest in courtyards. At number 4, Can Vivot keeps a Baroque courtyard with an imperial staircase.",
                "The lane brings you to Carrer de Can Sanç and Can Joan de s’Aigo, which has served chocolate, ice cream and pastries since the early eighteenth century, when its founder brought snow down from the Tramuntana mountains. Sit at a marble table and order a hot chocolate with an ensaimada, or a coffee if you prefer.",
            ],
            "note": "Glòria’s note: Open every day. Can Vivot is a private house that is still lived in, and its courtyard can only be seen on guided visits booked in advance.",
            "photos": [PH_SAIGO],
            "maps": "Ca'n Joan de s'Aigo, Carrer de Can Sanç 10, Palma", "p": P_SAIGO,
        },
        {
            "name": "Basilica of Sant Francesc", "short": "A Gothic cloister and Ramon Llull.",
            "label": "A quiet cloister", "h2": "Ten quiet minutes in a cloister.", "address": "Plaça de Sant Francesc, 7",
            "text": [
                "A few steps along Carrer de Can Troncoso bring you to Plaça de Sant Francesc. The Franciscans began their church and convent here in 1281. The Baroque façade was rebuilt in the seventeenth century, after lightning destroyed the first one in 1580.",
                "Inside, the Gothic cloister, built between the fourteenth and sixteenth centuries, is one of the most peaceful places in Palma: slender columns, lobed arches and a painted wooden ceiling. In the church, look for the alabaster tomb of the philosopher Ramon Llull, from 1487.",
            ],
            "note": "Glòria’s note: Visits Monday to Saturday, with paid entry. A late-morning visit is the safest bet. No visiting hours on Sundays.",
            "photos": [],
            "maps": "Basílica de Sant Francesc, Plaça de Sant Francesc 7, Palma", "p": [39.568558, 2.652913],
        },
        {
            "name": "The Mirador of La Seu", "short": "The Cathedral, from the old walls.",
            "label": "The view", "h2": "The Cathedral, up close.", "address": "Carrer del Mirador",
            "text": [
                "From Sant Francesc, follow the quiet streets down to Carrer de la Portella, walk along the top of the old walls on Passeig de Dalt Murada and climb the steps to the Mirador terrace beside the Cathedral.",
                "From here you see the south side of La Seu at close range, its flying buttresses and the carved Portal del Mirador, with the bay beyond the walls. Gaudí came to Mallorca many times between 1902 and 1914 to work on its reform.",
                "The interior, with Gaudí’s light and Barceló’s ceramic chapel, deserves a visit of its own. Our art walk goes inside.",
            ],
            "note": "Glòria’s note: The Mirador terrace is public and free at any hour. If works in Parc de la Mar close the steps, reach the Mirador from Plaça de la Seu.",
            "photos": [PH_LASEU],
            "links": [("An art walk through Palma →", "palma-art-walk.html")],
            "maps": "Portal del Mirador, Catedral de Mallorca, Palma", "p": [39.567285, 2.647977],
            "via": [[39.5662125, 2.6505124], [39.5671651, 2.6473388]],   # plaça de la Portella y pie de las escales de La Seu (Dalt Murada)
            "script": "Some views deserve your complete attention",
        },
        {
            "name": "Carrer de l’Almudaina", "short": "Courtyards and a Gothic arch.",
            "label": "Hidden courtyards", "h2": "Look through the doorways.", "address": "Carrer de l’Almudaina, 9",
            "text": [
                "Walk up from the Cathedral to Carrer de l’Almudaina, a short lane of old houses. At number 7, Can Oms has a seventeenth-century courtyard divided into three spaces by Ionic columns. Next door, Can Bordils is one of the oldest manor houses in Palma, built in the thirteenth century on foundations from the Islamic period. Today it holds the Municipal Archive.",
                "At the far end of the lane you pass under the Arc de l’Almudaina, a Gothic arch on the site of one of the gates of the Roman city. Just beyond it, on Carrer d’en Morei, Can Oleza is a private house whose late seventeenth-century courtyard set the style for the courtyards of eighteenth-century Palma.",
            ],
            "note": "Glòria’s note: Can Bordils opens its courtyard for exhibitions on some weekday mornings. The other houses are private, so enjoy them from the street.",
            "photos": [("antique-doorbell-historic-house-palma.jpg", "An antique doorbell on a historic house in Palma", "An old doorbell in the old town")],
            "maps": "Can Bordils, Carrer de l'Almudaina 9, Palma", "p": [39.568528, 2.65018],
        },
        {
            "name": "Plaça de Cort", "short": "An olive tree five centuries old.",
            "label": "An old friend", "h2": "Say hello to the olive tree.", "address": "Plaça de Cort",
            "text": [
                "Walk up past Santa Eulàlia, the Gothic church where Jaume II was crowned king of Mallorca, and step inside if the doors are open. Carrer de la Cadena leads into Plaça de Cort, in front of Palma’s Town Hall.",
                "In the middle of the square stands an olive tree between five and six hundred years old. It was brought here in 1989 from an estate in Pollença, a gift from its owner to the city, and is now a protected tree. Walk around its trunk, some seven metres round, and see which shapes you find in it.",
            ],
            "photos": [],
            "maps": "Plaça de Cort, Palma", "p": [39.569613, 2.649966],
        },
        {
            "name": "Can Verí and Galeria Pelaires", "short": "One last courtyard, with art.",
            "label": "A last courtyard", "h2": "One last courtyard.", "address": "Carrer de Can Verí, 3",
            "text": [
                "Carrer de Sant Domingo leads to Carrer de Can Verí. Since 1990, Galeria Pelaires has filled this seventeenth-century house with contemporary art, and its courtyard is one of the exhibition spaces. Step in and see what is on.",
                "Then walk home along Carrer de Sant Nicolau. If the morning has gone too quickly, the café terraces under the plane trees of the Born are a few minutes from Glòria.",
            ],
            "note": NOTE_PELAIRES,
            "photos": [PH_PELAIRES],
            "maps": "Galeria Pelaires, Carrer de Can Verí 3, Palma", "p": [39.570069, 2.648292],
        },
    ],
    "note_h2": "A morning, not a marathon",
    "note": [
        "There is less than an hour of actual walking in this loop. Allow three to four hours from breakfast to your return, with stops.",
        "Tuesday to Friday is best. On Sundays the market, Sant Francesc and the gallery are closed, and on Mondays the gallery is closed too.",
    ],
    "next": nxt("first", "art", "flavours", "palma"),
}

WALKS = [ART, FLAVOURS, MORNING]

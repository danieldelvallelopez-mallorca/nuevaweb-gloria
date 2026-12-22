# Página de preguntas frecuentes (faq.html) para web y web2, con datos estructurados FAQPage.
# Fuentes (02/04-10-2026): FAQ oficial en cabauhotels.com/en/frequently-asked-questions-faqs-gloria-de-sant-jaume,
# elpatiodegloria.com, la carta del spa y los datos ya validados de la web. Si un dato cambia, se edita aquí y se ejecuta:
#   python tools/faq_build.py
import os, re, json, html

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
e = html.escape
BOOK = "rooms.html"

FAQ = [
 ("Your stay", [
  ("What time are check-in and check-out?",
   "Check-in is from 15:00 and check-out is until 12:00. If you arrive early or leave later, we will gladly keep your luggage. Late check-out can be requested, subject to availability."),
  ("How many rooms does Glòria have?",
   "Glòria de Sant Jaume has 14 rooms and suites, each one different, in five categories: Double Room, Deluxe Double Room, Junior Suite, Superior Junior Suite and Duplex Suite."),
  ("What is in the rooms?",
   "Every room has air conditioning, free high-speed Wi-Fi, a television, a safe, a hairdryer and a private bathroom."),
  ("Is there Wi-Fi?",
   "Yes. Wi-Fi is free and high-speed throughout the house."),
  ("Are children welcome?",
   "Yes. Children under two stay free, and children up to 13 can stay in some of our rooms. Tell us when you book and we will suggest the right room."),
  ("Are pets allowed?",
   "We are sorry, pets are not allowed at Glòria."),
  ("Can I smoke at the hotel?",
   "Smoking is only allowed on the rooftop terrace."),
 ]),
 ("Booking & payment", [
  ("Why book direct with Glòria?",
   "Booking on our website always gives you the best price and complimentary extras. Members of Cabau Circle, the Cabau Hotels loyalty programme, also enjoy additional advantages."),
  ("What is the cancellation policy?",
   "Flexible rates can be changed or cancelled free of charge up to 72 hours before arrival; later cancellations are charged at least the first night. Non-refundable rates are paid in full at the time of booking and cannot be refunded."),
  ("Which payment methods do you accept?",
   "Visa, Mastercard, American Express and Elo credit cards, debit cards, cash and bank transfer."),
  ("The dates I want are full. Is there anything I can do?",
   "Call us on +34 971 71 79 97 or write to us on WhatsApp: there are sometimes last-minute cancellations."),
 ]),
 ("Getting here", [
  ("Where is Glòria de Sant Jaume?",
   "At Carrer de Sant Jaume, 18, in the old town of Palma, next to the church of Sant Jaume. Passeig del Born is about five minutes on foot and the Cathedral about ten."),
  ("How do I get here from the airport?",
   "Palma airport is about 20 minutes away by taxi. We can also arrange a private transfer from 85 € each way."),
  ("Is there parking?",
   "The hotel has no parking of its own, but a private garage nearby offers a limited number of spaces at 40 € per day. Ask us to reserve one."),
  ("How far is the bus station?",
   "Palma's main bus and train station at Plaça d'Espanya is about ten minutes' walk away."),
 ]),
 ("El Patio de Glòria", [
  ("Can non-residents eat at El Patio?",
   "Yes. El Patio de Glòria, the restaurant at the heart of the house, welcomes hotel guests and visitors for breakfast, lunch, dinner and cocktails."),
  ("What are El Patio's opening hours?",
   "Breakfast every day from 8:00 to 11:00. Lunch from Thursday to Monday, 13:00 to 15:30, and dinner from Thursday to Monday, 19:00 to 22:30. The restaurant rests on Tuesdays and Wednesdays."),
  ("Is there live music?",
   "On scheduled evenings, live piano accompanies dinner from 20:00 to 22:00. The monthly programme is on the El Patio page."),
  ("How do I book a table?",
   "Online at elpatiodegloria.com, by phone on +34 971 71 79 97 or on WhatsApp +34 620 51 83 44. For groups of eight or more, please contact us directly."),
  ("Can I hold a private event at El Patio?",
   "Yes. The tea room seats up to 18 guests and the whole restaurant up to 60 seated or 70 for a standing reception, with group and celebration menus."),
 ]),
 ("Wellness", [
  ("What does the spa include?",
   "Beneath the house, the heated pool of the spa, a sauna, a steam bath and a contrast shower. Above it, a rooftop pool overlooking the Cathedral and the rooftops of Palma."),
  ("When is the spa open?",
   "Every day from 8:00 to 20:00. Pool, sauna and steam bath are included for hotel guests."),
  ("How do I book a massage or a facial?",
   "Treatments by Spa by Eric are booked through reception and carry an extra charge. The full menu, with massages, facials and rituals, is on the Wellness page."),
 ]),
 ("The house", [
  ("How old is the house?",
   "Glòria de Sant Jaume is a Mallorcan manor house dating from the 16th century, restored to keep its original hydraulic tiles, Santanyí stone, marés walls, wooden beams and marble."),
  ("Who runs Glòria?",
   "Glòria de Sant Jaume is a five-star boutique hotel of Cabau Hotels."),
  ("How can I contact the hotel?",
   "Phone +34 971 71 79 97, WhatsApp +34 620 51 83 44 or email info@gloriasantjaume.com."),
 ]),
]

LINKS = {  # enlace propio bajo algunas respuestas (pregunta → (texto, destino)); fuera del párrafo para que se traduzca entero
 "Why book direct with Glòria?": ("Check availability", "index.html#book"),
 "Is there live music?": ("This month's music", "el-patio.html#music"),
 "How do I book a table?": ("Book a table", "https://elpatiodegloria.com/reservas.html"),
 "How do I book a massage or a facial?": ("See the treatments", "wellness.html"),
 "How many rooms does Glòria have?": ("See the rooms", "rooms.html"),
}

def answer_html(q, a):
    s = f"<p>{e(a)}</p>"
    if q in LINKS:
        t, href = LINKS[q]
        ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
        book = " data-book" if href.endswith("#book") else ""
        s += f'<a class="link-arrow faq-link" href="{href}"{ext}{book}>{e(t)} →</a>'
    return s

def slug(t): return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

def body():
    out = ['<main class="legal-page faq-page">', '  <div class="legal-wrap">',
           '    <span class="eyebrow">Frequently asked questions</span>',
           '    <h1 class="careers-title">Before you arrive.</h1>',
           '    <p class="legal-intro">Everything guests usually ask us about staying at Glòria de Sant Jaume, a five-star boutique hotel in a 16th-century manor house in the old town of Palma. If your question is not here, write to us and we will answer personally.</p>',
           '    <nav class="faq-toc" aria-label="Topics">' + "".join(f'<a href="#{slug(g)}">{e(g)}</a>' for g, _ in FAQ) + '</nav>']
    for g, qs in FAQ:
        out.append(f'    <section class="faq-group" id="{slug(g)}">')
        out.append(f'      <h2>{e(g)}</h2>')
        for q, a in qs:
            out.append(f'      <details class="faq-item"><summary><h3>{e(q)}</h3></summary>{answer_html(q, a)}</details>')
        out.append('    </section>')
    out += ['    <div class="faq-more">',
            '      <h2>Still have a question?</h2>',
            '      <p>Call us on <a href="tel:+34971717997">+34 971 71 79 97</a>, write to us on <a href="https://wa.me/34620518344" target="_blank" rel="noopener" data-track="whatsapp">WhatsApp</a> or email <a href="mailto:info@gloriasantjaume.com">info@gloriasantjaume.com</a>.</p>',
            '      <div class="stack-cta"><a class="btn btn-dark" href="index.html#book" data-book>Check availability</a></div>',
            '    </div>', '  </div>', '</main>', '']
    return "\n".join(out)

def faq_jsonld():
    ents = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, qs in FAQ for q, a in qs]
    return json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ents}, ensure_ascii=False)

def strings():
    out = ["Frequently asked questions", "Before you arrive.", "Topics", "Still have a question?", "Check availability", "Call us on", ", write to us on", "or email"] + [t + " →" for t, _ in LINKS.values()]
    for g, qs in FAQ:
        out.append(g)
        for q, a in qs: out += [q, a]
    return out

def build(site):
    root = os.path.join(B, site)
    src = open(os.path.join(root, "careers.html"), encoding="utf-8").read()
    head, rest = src.split("</header>", 1)
    head += "</header>\n\n<!-- ================= PREGUNTAS FRECUENTES / FAQ ================= -->\n"
    foot = rest[rest.index("<!-- ================= FOOTER"):]
    head = re.sub(r"<title>.*?</title>", "<title>FAQ · Glòria de Sant Jaume, boutique hotel in Palma</title>", head, 1)
    head = re.sub(r'<meta name="description" content="[^"]*">',
                  '<meta name="description" content="Check-in times, parking, children, El Patio opening hours, the spa and how to get to Glòria de Sant Jaume, a five-star boutique hotel in Palma old town.">', head, 1)
    head = re.sub(r"<!--seo:start-->.*?<!--seo:end-->\s*", "", head, flags=re.S)
    head = head.replace('<link rel="stylesheet" href="css/careers.css?v=1">', '<link rel="stylesheet" href="css/careers.css?v=1">\n<link rel="stylesheet" href="css/faq.css?v=1">', 1)
    head = head.replace("</head>", f'<script type="application/ld+json" id="faq-ld">{faq_jsonld()}</script>\n</head>', 1)
    foot = re.sub(r'<script src="js/careers\.js[^"]*"[^>]*></script>\n?', "", foot)  # el formulario de CV no va aquí
    page = head + body() + foot
    open(os.path.join(root, "faq.html"), "w", encoding="utf-8").write(page)
    n = 0  # pie: "Frequently Asked Questions" abre ahora esta página
    for f in os.listdir(root):
        if f.endswith(".html"):
            p = os.path.join(root, f); s = open(p, encoding="utf-8").read()
            s2 = s.replace('<a href="#faq" data-concierge>Frequently Asked Questions</a>', '<a href="faq.html">Frequently Asked Questions</a>')
            if s2 != s: open(p, "w", encoding="utf-8").write(s2); n += 1
    print(site, "faq.html ok · footer links updated in", n, "pages")

if __name__ == "__main__":
    for site in ("site", "site-web2"): build(site)
    json.dump(strings(), open(os.path.join(B, "tools", "faq_strings.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(strings()), "strings to translate → tools/faq_strings.json")

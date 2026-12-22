# OBSOLETO (22-12-2026): NO EJECUTAR. palma-first-day.html y palma-48-hours.html se han editado a mano en site-web2
# después de generarlas con esto (cabecera, traducciones, repaso del 22-12). Volver a generarlas borraría ese trabajo.
# Los paseos nuevos (arte, sabores, mañana) salen de tools/palma_walks.py.
# Genera palma-first-day.html y palma-48-hours.html a partir de palma.html (cabecera/pie) y palma_content.py.
# uso: python palma_build.py <carpeta site>
import sys, os, re, html
sys.path.insert(0, os.path.dirname(__file__))
from palma_content import FIRST, H48, maps

SITE = sys.argv[1]
src = open(os.path.join(SITE, "palma.html"), encoding="utf-8").read()
head, rest = src.split("<!-- HERO -->", 1)
foot = rest[rest.index("<!-- FOOTER -->"):]
e = html.escape
EXT = ' target="_blank" rel="noopener"'

def page_head(title, desc):
    h = re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>", head, 1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(desc)}">', h, 1)
    h = h.replace('<link rel="stylesheet" href="css/concierge.css',
                  '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=La+Belle+Aurore&display=swap">\n'
                  '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">\n'
                  '<link rel="stylesheet" href="css/palma-guide.css?v=4">\n<link rel="stylesheet" href="css/concierge.css', 1)
    h = re.sub(r'<!--seo:start-->.*?<!--seo:end-->\s*', '', h, flags=re.S)  # cada guía lleva su propio bloque SEO (tools/seo_meta.py)
    return h

_I = 'width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
ICON_WALK = f'<svg {_I}><circle cx="13" cy="4" r="2"/><path d="M10 21l2-6 3 3v3M9 12l1-4 4 1 2 4M10 8l-3 3"/></svg>'
ICON_CLOCK = f'<svg {_I}><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
ICON_MAP = f'<svg {_I}><path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z"/><path d="M9 4v14M15 6v14"/></svg>'

def a(label, href, cls="link-arrow"):
    ext = EXT if href.startswith("http") else ""
    return f'<a class="{cls}" href="{e(href)}"{ext}>{e(label)} →</a>'

def fig(name, alt, eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<figure class="pg-fig"><div class="imgframe"><img {load} src="img/{name}.jpg" alt="{e(alt)}"></div>'
            f'<figcaption>{e(alt)}</figcaption></figure>')

# ------------------------------------------------------------------ FIRST DAY
def first_day():
    F = FIRST
    out = [page_head("The Palma you almost walked past · First 24 hours in Palma · Glòria de Sant Jaume",
                     "A first-day walk through Palma that begins and ends at Glòria de Sant Jaume: secret passages, Modernist façades, working bakeries and traditional shops."),
           "<!-- HERO -->",
           '<section class="page-hero phero pg-hero">',
           '  <img fetchpriority="high" class="bg" src="img/la-seu-palma-cathedral.jpg" alt="La Seu, Palma’s Cathedral">',
           '  <div class="hero-in">',
           f'    <span class="eyebrow" style="color:rgba(243,237,226,.85)">{e(F["eyebrow"])}</span>',
           f'    <h1>{e(F["title"])}</h1>',
           f'    <p class="sub">{e(F["lede"])}</p>',
           '    <div class="stack-cta"><a class="link-arrow" style="color:var(--cream);border-color:var(--line-light)" href="#walk">Start the walk ↓</a></div>',
           '  </div>',
           '  <span class="pg-script pg-script-hero" aria-hidden="true">Same city, a different story</span>',
           '</section>', "",
           '<section class="section pg-intro">', '  <div class="wrap">']
    out += [f'    <p>{e(p)}</p>' for p in F["intro"]]
    out += [f'    <p class="pg-intro-end">{e(F["intro_end"])}</p>',
            '    <div class="pg-rule" id="walk"><span>A walk from Glòria</span></div>',
            '  </div>', '</section>', "",
            '<section class="pg-maprow">', '  <div class="wrap pg-maprow-in">',
            '    <ol class="p48-list pg-maplist" data-route-list="first">' + "".join(
                f'<li data-stop="{st["n"]}"><span class="num">{int(st["n"])}</span><span><b>{e(st["kicker"])}</b><small>{e(st["h"])}</small></span></li>' for st in F["steps"]) + '</ol>',
            '    <div class="pg-mapbox"><div class="pg-map" data-route="first" role="img" aria-label="Map of the walk from Glòria"></div>'
            '<p class="pg-mapcap">Begins and ends at Glòria · 4.1 km on foot</p></div>',
            '  </div>', '</section>', "", '<section class="pg-steps">']
    for i, s in enumerate(F["steps"]):
        two = len(s["img"]) > 1
        media = "".join(fig(n, alt) for n, alt in s["img"])
        body = [f'<span class="eyebrow">{e(s["n"])} · {e(s["kicker"])}</span>', f'<h2>{e(s["h"])}</h2>']
        body += [f'<p>{e(p)}</p>' for p in s["p"]]
        if s.get("box"):
            k, h2, p = s["box"]
            body.append(f'<div class="pg-box"><span class="eyebrow">{e(k)}</span><h3>{e(h2)}</h3><p>{e(p)}</p></div>')
        if s.get("note"):
            body.append(f'<p class="pg-note">{e(s["note"])}</p>')
        links = []
        if s.get("link"): links.append(a(*s["link"]))
        if s.get("map"): links.append(a("On the map", maps(s["map"])))
        if links: body.append('<div class="pg-links">' + "".join(links) + '</div>')
        script = f'<span class="pg-script" aria-hidden="true">{e(s["script"])}</span>' if s.get("script") else ""
        flip = " flip" if i % 2 else ""
        out += [f'  <article class="pg-step{flip}" id="step-{s["n"]}">',
                f'    <div class="wrap pg-step-in">',
                f'      <div class="pg-media{" two" if two else ""}">{media}</div>',
                f'      <div class="pg-text">' + "".join(body) + script + '</div>',
                '    </div>', '  </article>']
    out.append('</section>')
    ev, nt = F["evening"], F["note"]
    out += ["", '<section class="section pg-evening">', '  <div class="wrap pg-evening-in">',
            '    <div>',
            f'      <span class="eyebrow" style="color:rgba(243,237,226,.75)">{e(ev["k"])}</span>',
            f'      <p class="pg-evening-p">{e(ev["p"])}</p>',
            f'      <p class="pg-evening-end">{e(ev["end"])}</p>',
            '      <div class="stack-cta pg-ctas"><a class="btn btn-ghost-light" href="wellness.html">Wellness</a><a class="btn btn-ghost-light" href="el-patio.html">El Patio</a></div>',
            '    </div>',
            f'    <blockquote class="pg-quote"><p>{e(ev["q1"])}</p><p>{e(ev["q2"])}</p></blockquote>',
            '  </div>', '</section>', "",
            '<section class="section pg-noteblock">', '  <div class="wrap pg-note-in">',
            f'    <div><span class="eyebrow">{e(nt["k"])}</span><h2>{e(nt["h"])}</h2></div>',
            '    <div>' + "".join(f'<p class="muted">{e(p)}</p>' for p in nt["p"]) + '</div>',
            '  </div>',
            '  <div class="wrap pg-next"><span class="eyebrow">Staying longer?</span>' + a("48 hours in Palma", "palma-48-hours.html") + a("Palma by Glòria", "palma.html") + '</div>',
            '</section>', "", foot]
    return "\n".join(out)

# ------------------------------------------------------------------ 48 HOURS
def h48():
    H = H48
    out = [page_head("48 hours in Palma · A city guide by Glòria de Sant Jaume",
                     "Two days, two walks, both beginning and ending at Glòria de Sant Jaume: the historic heart of Palma, and its markets, design and contemporary art."),
           "<!-- HERO -->",
           '<section class="page-hero phero p48-hero">',
           '  <img fetchpriority="high" class="bg" src="img/palma-cathedral-palms-parc-de-la-mar.jpg" alt="La Seu and the palms of Parc de la Mar">',
           '  <div class="hero-in">',
           f'    <span class="eyebrow" style="color:rgba(243,237,226,.85)">{e(H["eyebrow"])}</span>',
           f'    <h1>{e(H["title"])}</h1>',
           f'    <p class="p48-sub">{e(H["sub"])}</p>',
           f'    <p class="sub">{e(H["intro"])}</p>',
           f'    <p class="p48-tag">{e(H["tag"])}</p>',
           '    <div class="stack-cta pg-ctas"><a class="btn btn-ghost-light" href="#day-one">Explore day one ↓</a><a class="btn btn-ghost-light" href="#day-two">Explore day two ↓</a></div>',
           '  </div>', '</section>', "",
           '<section class="section p48-days">', '  <div class="wrap p48-days-in">']
    for d in H["days"]:
        n, alt = d["img"]
        out += ['    <div class="p48-day">',
                '      <div class="p48-day-text">',
                f'        <span class="eyebrow pg-dash">{e(d["k"])}</span>',
                f'        <h2>{e(d["h"])}</h2>',
                f'        <p class="muted">{e(d["d"])}</p>',
                f'        <ul class="p48-meta"><li>{ICON_WALK}<span>{e(d["stops_n"])}</span></li><li>{ICON_CLOCK}<span>{e(d["pace"])}</span></li><li>{ICON_MAP}<span>Includes map and directions</span></li></ul>',
                f'        <a class="btn btn-dark" href="#{d["id"]}">{e(d["cta"])} →</a>',
                '      </div>',
                f'      {fig(n, alt)}',
                '    </div>']
    out += ['  </div>', '</section>']
    for d in H["days"]:
        nums = [s for s in d["stops"] if not s.get("box")]
        rk = d["map"]
        lst = "".join(f'<li data-stop="{int(s["n"])}"><span class="num">{int(s["n"])}</span><span><b>{e(s["k"])}</b><small>{e(s["h"])}</small></span></li>' for s in nums)
        aside = fig(*d["aside_img"]) if d.get("aside_img") else f'<p class="pg-note">{e(d["aside_note"])}</p>'
        quote = f'<blockquote class="p48-quote">{e(d["quote"])}</blockquote>' if d.get("quote") else ""
        out += ["", f'<section class="section p48-walk" id="{d["id"]}">', '  <div class="wrap">',
                '    <div class="p48-over">',
                '      <div class="p48-col-list">',
                f'        <span class="eyebrow pg-dash">{e(d["k"])}</span>',
                f'        <h2>{e(d["h"])}</h2>',
                f'        <ol class="p48-list" data-route-list="{rk}">{lst}</ol>',
                f'        <div class="pg-ctas"><a class="btn btn-dark" href="#{d["id"]}-stops">View full itinerary ↓</a>{a("Google Maps", d["route"])}</div>',
                '      </div>',
                f'      <div class="p48-col-map"><div class="pg-map" data-route="{rk}" role="img" aria-label="Map of {e(d["k"])}"></div></div>',
                f'      <div class="p48-aside">{aside}{quote}</div>',
                '    </div>',
                f'    <div class="p48-stops" id="{d["id"]}-stops">']
        for s in d["stops"]:
            if s.get("box"):
                cta = ('<div class="pg-links">' + a(*s["cta"]) + '</div>') if s.get("cta") else ""
                out.append(f'      <div class="p48-stop pg-box"><span class="eyebrow">{e(s["k"])}</span>' + "".join(f'<p>{e(p)}</p>' for p in s["p"]) + cta + '</div>')
                continue
            body = f'<span class="num">{e(s["n"])}</span><span class="eyebrow">{e(s["k"])}</span><h3>{e(s["h"])}</h3>' + "".join(f'<p>{e(p)}</p>' for p in s["p"])
            if s.get("note"): body += f'<p class="pg-note">{e(s["note"])}</p>'
            if s.get("cta"): body += '<div class="pg-links">' + a(*s["cta"]) + '</div>'
            out.append(f'      <div class="p48-stop">{body}</div>')
        out += ['    </div>', '  </div>', '</section>']
    c = H["close"]
    out += ["", '<section class="section pg-next-sec">', '  <div class="wrap pg-next"><span class="eyebrow">Your first day in Palma</span>'
            + a("The Palma you almost walked past", "palma-first-day.html") + a("Palma by Glòria", "palma.html") + '</div>', '</section>', "",
            '<section class="page-hero pclose" style="margin-top:0;padding-top:0">',
            '  <img loading="lazy" decoding="async" class="bg" src="img/santa-clara-bell-tower-palma.jpg" alt="The bell tower of Santa Clara">',
            '  <div class="hero-in">',
            f'    <span class="eyebrow" style="color:rgba(243,237,226,.85)">{e(c["k"])}</span>',
            f'    <h2 style="color:var(--cream);font-size:clamp(2.2rem,5vw,3.4rem)">{e(c["h"])}</h2>',
            f'    <p class="sub" style="max-width:44ch">{e(c["p"])}</p>',
            f'    <div class="stack-cta"><a class="btn btn-ghost-light" href="rooms.html">{e(c["cta"])} →</a></div>',
            '  </div>', '</section>', "", foot]
    return "\n".join(out)

SCRIPTS = ('<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>\n'
           '<script src="js/palma-routes.js?v=1"></script>\n<script src="js/palma-map.js?v=1"></script>\n</body>')
open(os.path.join(SITE, "palma-first-day.html"), "w", encoding="utf-8").write(first_day().replace("</body>", SCRIPTS, 1))
open(os.path.join(SITE, "palma-48-hours.html"), "w", encoding="utf-8").write(h48().replace("</body>", SCRIPTS, 1))
print("ok")

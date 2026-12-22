"""Paseos de Palma desde Glòria (web2): genera las páginas de cada paseo, sus rutas a pie y los enlaces de palma.html.
Datos de los paseos: tools/palma_walks_data.py (WALKS). Rutas a pie: OSRM foot de routing.openstreetmap.de, de Glòria a Glòria.
Uso (desde la carpeta 'web gloria'):  python -I tools/palma_walks.py
Después: python -I tools/imgver.py site-web2  (versiona las fotos) y añadir las traducciones nuevas a js/i18n-data.js.

Cada parada lleva: name (lista y mapa), short, label (cejilla), h2, address, text[], note, photos[(archivo, alt, pie)],
links[(texto, url)], maps (búsqueda de Google Maps), p [lat, lon], script (frase manuscrita, opcional) y
home=True si es en la propia casa (sale en la lista y en el texto, pero no en el mapa) y via [[lat, lon], ...]
con puntos de paso sin marcador antes de la parada (para que la ruta dibujada siga las calles del texto)."""
import html, json, os, re, sys, time, urllib.parse, urllib.request

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "..", "site-web2")
sys.path.insert(0, HERE)
from palma_walks_data import WALKS  # noqa: E402

GLORIA = [39.573353, 2.648064]
OSRM = "https://routing.openstreetmap.de/routed-foot/route/v1/driving/"
GUIDE_CSS = "css/palma-guide.css?v=6"
e = html.escape


def read(p):
    with open(p, encoding="utf-8", newline="") as f:
        return f.read()


def write(p, s):
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)


def route(stops):
    """Ruta a pie Glòria → paradas fuera de casa → Glòria. Devuelve (km, línea [[lat, lon], ...])."""
    pts = [GLORIA]
    for s in stops:
        if not s.get("home"):
            pts += s.get("via", []) + [s["p"]]   # via: puntos de paso sin marcador, para que la línea siga el texto
    pts.append(GLORIA)
    url = OSRM + ";".join(f"{lon},{lat}" for lat, lon in pts) + "?overview=full&geometries=geojson&steps=false"
    req = urllib.request.Request(url, headers={"User-Agent": "GloriaWalkRoutes/1.0"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                d = json.load(r)
            if d.get("code") == "Ok":
                rt = d["routes"][0]
                line = [[round(lat, 6), round(lon, 6)] for lon, lat in rt["geometry"]["coordinates"]]
                legs = [round(leg["distance"]) for leg in rt["legs"]]
                return round(rt["distance"] / 1000, 1), line, legs
        except Exception as ex:  # el servicio público a veces tarda: reintento
            print("  reintento ruta:", ex)
        time.sleep(3 * (attempt + 1))
    raise SystemExit("no se pudo calcular la ruta")


def maps_link(stop):
    q = stop.get("maps") or f'{stop["name"]}, {stop.get("address", "")}, Palma'
    return "https://www.google.com/maps/search/?api=1&amp;query=" + urllib.parse.quote(q, safe="")


def step_html(i, s, flip):
    figs = "".join(
        f'<figure class="pg-fig"><div class="imgframe"><img loading="lazy" decoding="async" src="img/{f}" alt="{e(alt)}"></div>'
        f'<figcaption>{e(cap)}</figcaption></figure>' for f, alt, cap in s["photos"])
    if s["photos"]:
        media = f'<div class="pg-media{" two" if len(s["photos"]) > 1 else ""}">{figs}</div>'
    else:  # sin foto real de la parada: tarjeta con número y nombre, nunca una foto de otro sitio
        media = f'<div class="pg-media"><div class="pg-solo"><span class="n" aria-hidden="true">{i:02d}</span><span class="t">{e(s["name"])}</span></div></div>'
    addr = f'<p class="pg-addr" data-noi18n>{e(s["address"])}</p>' if s.get("address") else ""
    paras = "".join(f"<p>{e(p)}</p>" for p in s["text"])
    note = f'<p class="pg-note">{e(s["note"])}</p>' if s.get("note") else ""
    ext = ' target="_blank" rel="noopener"'
    links = "".join(f'<a class="link-arrow" href="{h}"{ext if h.startswith("http") else ""}>{e(t)}</a>'
                    for t, h in s.get("links", []))
    links += f'<a class="link-arrow" href="{maps_link(s)}" target="_blank" rel="noopener">On the map →</a>'
    script = f'<span class="pg-script" aria-hidden="true">{e(s["script"])}</span>' if s.get("script") else ""
    cls = "pg-step" + (" flip" if flip else "") + ("" if s["photos"] else " solo")
    return (f'  <article class="{cls}" id="step-{i:02d}">\n    <div class="wrap pg-step-in">\n      {media}\n'
            f'      <div class="pg-text"><span class="eyebrow">{i:02d} · {e(s["label"])}</span><h2>{e(s["h2"])}</h2>{addr}{paras}{note}'
            f'<div class="pg-links">{links}</div>{script}</div>\n    </div>\n  </article>\n')


def body(w, km, band):
    intro = "".join(f"    <p>{e(p)}</p>\n" for p in w["intro"])
    items = "".join(f'<li data-stop="{i}"><span class="num">{i}</span><span><b>{e(s["name"])}</b><small>{e(s["short"])}</small></span></li>'
                    for i, s in enumerate(w["stops"], 1))
    steps = "".join(step_html(i, s, i % 2 == 0) for i, s in enumerate(w["stops"], 1))
    nxt = "".join(f'<a class="link-arrow" href="{h}">{e(t)}</a>' for t, h in w["next"])
    note = "".join(f'<p class="muted">{e(p)}</p>' for p in w["note"])
    hscript = f'\n  <span class="pg-script pg-script-hero" aria-hidden="true">{e(w["hero_script"])}</span>' if w.get("hero_script") else ""
    return f"""<!-- HERO -->
<section class="page-hero phero pg-hero">
  <img fetchpriority="high" class="bg" src="img/{w['hero'][0]}" alt="{e(w['hero'][1])}">
  <div class="hero-in">
    <span class="eyebrow" style="color:rgba(243,237,226,.85)">{e(w['eyebrow'])}</span>
    <h1>{e(w['h1'])}</h1>
    <p class="sub">{e(w['sub'])}</p>
    <div class="stack-cta"><a class="link-arrow" style="color:var(--cream);border-color:var(--line-light)" href="#walk">Start the walk ↓</a></div>
  </div>{hscript}
</section>

<section class="section pg-intro">
  <div class="wrap">
{intro}    <p class="pg-intro-end">{e(w['intro_end'])}</p>
    <div class="pg-rule" id="walk"><span>A walk from Glòria</span></div>
  </div>
</section>

<section class="pg-maprow">
  <div class="wrap pg-maprow-in">
    <ol class="p48-list pg-maplist" data-route-list="{w['key']}">{items}</ol>
    <div class="pg-mapbox"><div class="pg-map" data-route="{w['key']}" role="img" aria-label="Map of the walk from Glòria"></div><p class="pg-mapcap">Begins and ends at Glòria · {km} km on foot</p></div>
  </div>
</section>

<section class="pg-steps">
{steps}</section>

{band}
<section class="section pg-evening">
  <div class="wrap pg-evening-in">
    <div>
      <span class="eyebrow" style="color:rgba(243,237,226,.75)">Your evening at Glòria</span>
      <p class="pg-evening-p">After a day of discovering Palma, return to Glòria and unwind in the spa. Later, enjoy a cocktail at the bar before settling in for dinner at El Patio de Glòria, accompanied by the gentle sound of live piano.</p>
      <p class="pg-evening-end">A lovely way to end the day, without leaving the house.</p>
      <div class="stack-cta pg-ctas"><a class="btn btn-ghost-light" href="wellness.html">Wellness</a><a class="btn btn-ghost-light" href="el-patio.html">El Patio</a></div>
    </div>
    <blockquote class="pg-quote"><p>There is no need to see everything in one day.</p><p>Palma will have more stories for you tomorrow.</p></blockquote>
  </div>
</section>

<section class="section pg-noteblock">
  <div class="wrap pg-note-in">
    <div><span class="eyebrow">A note from Glòria</span><h2>{e(w['note_h2'])}</h2></div>
    <div>{note}</div>
  </div>
  <div class="wrap pg-next"><span class="eyebrow">More walks from Glòria</span>{nxt}</div>
</section>

"""


def build_page(tpl, w, km):
    head, rest = tpl.split("<!-- HERO -->", 1)
    foot = rest[rest.index("<!-- FOOTER -->"):]
    band = re.search(r'<div class="tr-band"[^\n]*\n', rest).group(0)
    head = re.sub(r"<title>.*?</title>", f"<title>{e(w['title'])}</title>", head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(w["desc"])}">', head, count=1)
    head = re.sub(r'<link rel="stylesheet" href="css/palma-guide\.css\?v=\d+">\n', "", head)
    head = head.replace('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=La+Belle+Aurore',
                        f'<link rel="stylesheet" href="{GUIDE_CSS}">\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=La+Belle+Aurore', 1)
    head = re.sub(r"<!--seo:start-->.*?<!--seo:end-->\n", "", head, flags=re.S)
    return head + body(w, km, band) + foot


def seo(page, s, name, img, key):
    src = read(os.path.join(HERE, "seo_meta.py"))
    ns = {"__file__": os.path.join(HERE, "seo_meta.py")}
    exec(compile(src.split("\nfor site in (")[0], "seo_meta_defs", "exec"), ns)
    ns["PAGES"].setdefault(page, (name, img, "Article", {"trip": key}))
    return s.replace("</head>", ns["block"]("site-web2", page, s) + "</head>", 1)


def main():
    tpl = read(os.path.join(SITE, "palma-first-day.html"))
    rp = os.path.join(SITE, "js", "palma-routes.js")
    rsrc = read(rp)
    R = json.loads(rsrc[rsrc.index("=") + 1:].strip().rstrip(";"))
    for w in WALKS:
        km, line, legs = route(w["stops"])
        print(f'{w["key"]}: {km} km, {len(line)} puntos, tramos {legs}')
        R[w["key"]] = {"km": km, "line": line,
                       "stops": [{"n": str(i), "name": s["name"], "p": s["p"]}
                                 for i, s in enumerate(w["stops"], 1) if not s.get("home")]}
        page = build_page(tpl, w, km)
        page = seo(w["file"], page, w["seo_name"], w["hero"][0], w["key"])
        write(os.path.join(SITE, w["file"]), page)
        time.sleep(1)
    write(rp, rsrc[:rsrc.index("=") + 1] + " " + json.dumps(R, ensure_ascii=False, separators=(",", ":")) + ";\n")

    # Tarjetas de palma.html: cada guía lleva a su paseo
    p = os.path.join(SITE, "palma.html")
    s = read(p)
    for w in WALKS:
        old = re.search(r'<a class="link-arrow" href="https://www\.google\.com/maps/search/\?api=1&query=' + re.escape(w["card_query"])
                        + r'" target="_blank" rel="noopener" data-track="palma_guide">', s)
        if old:
            s = s.replace(old.group(0), f'<a class="link-arrow" href="{w["file"]}" data-track="palma_guide">', 1)
        elif f'href="{w["file"]}"' not in s:
            raise SystemExit("no encuentro la tarjeta de " + w["key"])
    write(p, s)
    print("ok palma.html")


if __name__ == "__main__":
    main()

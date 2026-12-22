# Solo baldosas limpias (1,2,3,4,5,6,8,9,12,15): 7,10,11,13,14 tienen trazos fuera del rombo.
# Separadores de baldosas del manual de marca (gráficos complementarios, tile-01…15) — uno por página, formas distintas.
import re, sys
B = "C:/Users/direc/OneDrive - Cabau Hotels/Escritorio/web gloria/"

def tile(root, n):
    s = open(root + f"img/tiles/tile-{n:02d}.svg", encoding="utf-8").read().strip()
    return s.replace("<svg ", '<svg aria-hidden="true" focusable="false" ', 1)

def d(root, n, size=""):
    return f'<span class="d{(" " + size) if size else ""}">{tile(root, n)}</span>'

def rule(root, shape, tiles):
    if shape == "trio":   # línea · 3 rombos · línea (como el de la portada)
        inner = d(root, tiles[0]) + d(root, tiles[1], "lg") + d(root, tiles[2])
    elif shape == "solo":  # un rombo grande entre dos líneas largas
        inner = d(root, tiles[0], "lg")
    elif shape == "five":  # cinco rombos, pequeños y grandes alternos
        inner = "".join(d(root, t, "lg" if i % 2 else "sm") for i, t in enumerate(tiles))
    elif shape == "pair":  # dos rombos enlazados
        inner = d(root, tiles[0]) + d(root, tiles[1])
    elif shape == "dots":  # rombo con puntos-rombo en los extremos de las líneas
        inner = '<i class="dot"></i>' + d(root, tiles[0]) + '<i class="dot"></i>'
    return f'<div class="tr-band" aria-hidden="true"><div class="tile-rule tr-{shape}">{inner}</div></div>\n'

PLAN = {  # página: (forma, baldosas, ancla antes de la que se inserta)
 "the-house.html":       ("trio", (4, 5, 6),         '<section class="page-hero hx-closing"'),
 "rooms.html":           ("solo", (9,),              '<!-- FOOTER'),
 "el-patio.html":        ("five", (8, 4, 9, 12, 15), '<section class="page-hero px-closing"'),
 "wellness.html":        ("pair", (3, 12),          None),
 "experiences.html":     ("dots", (15,),             None),
 "palma.html":           ("trio", (2, 9, 6),        '<section class="page-hero pclose"'),
 "palma-48-hours.html":  ("solo", (4,),             '<section class="page-hero pclose"'),
 "palma-first-day.html": ("five", (1, 3, 5, 8, 9),   '<section class="section pg-evening">'),
 "careers.html":         ("pair", (6, 12),           '<!-- FOOTER'),
 "privacy.html":         ("dots", (3,),              '<!-- FOOTER'),
 "legal.html":           ("dots", (2,),             '<!-- FOOTER'),
 "cookies.html":         ("dots", (6,),             '<!-- FOOTER'),
}
# páginas cuyo cierre no está identificado: antes del bloque de cierre genérico
FALLBACK = [r'<section class="page-hero [^"]*clos', r'<section class="closing', r'<!-- FOOTER', r'<footer']

for root_name in ("site", "site-web2"):
    root = B + root_name + "/"
    for page, (shape, tiles, anchor) in PLAN.items():
        p = root + page
        try:
            s = open(p, encoding="utf-8").read()
        except FileNotFoundError:
            continue
        s = re.sub(r'<div class="tr-band" aria-hidden="true">.*?</div></div>\n', "", s, flags=re.S)  # idempotente
        pos = s.find(anchor) if anchor else -1
        if pos < 0:
            for pat in FALLBACK:
                m = re.search(pat, s)
                if m: pos = m.start(); break
        assert pos > 0, (root_name, page)
        s = s[:pos] + rule(root, shape, tiles) + "\n" + s[pos:]
        open(p, "w", encoding="utf-8").write(s)
        print(root_name, page, shape)

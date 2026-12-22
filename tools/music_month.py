"""Genera la programación musical del mes en la web:
  · el-patio.html  → calendario completo  (<!-- MUSIC-PROGRAMME:START --> … END)
  · index.html     → avance del mes       (<!-- MUSIC-HOME:START --> … END)
  · js/music-data.js → datos para el concierge (qué suena esta noche)
Cada mes: editar YEAR / MONTH / ENTRIES / HIGHLIGHTS y ejecutar:  python tools/music_month.py"""
import calendar, datetime, html, json, os, re, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "site")
YEAR, MONTH = 2026, 10
TIME = "20:00 – 22:00"
CLOSED_WEEKDAYS = {1, 2}          # martes y miércoles: El Patio descansa

# día -> (artista, subtítulo opcional)
ENTRIES = {
    1: ("The 21st Century Foxes", "Elise & Enok"), 2: ("Sara", ""), 3: ("Michal", ""), 4: ("Miguel Ángel", ""),
    5: ("Sara", ""), 8: ("The Lioness Club", "Elise & Isa"), 9: ("Daltmurada", "Jazz quartet"), 10: ("Michal", ""),
    11: ("Miguel Ángel", ""), 12: ("Miguel Ángel", ""), 15: ("The Lioness Club", "Elise & Isa"), 16: ("Sara", ""),
    17: ("Michal", ""), 18: ("Javi", ""), 19: ("Miguel Ángel", ""), 22: ("The Lioness Club", "Elise & Isa"),
    23: ("Sara", ""), 24: ("Michal", ""), 25: ("Michal", "Special evening"), 26: ("Miguel Ángel", ""),
    29: ("The Lioness Club", "Elise & Isa"), 30: ("Isa", ""), 31: ("Michal", ""),
}
HIGHLIGHTS = {1: "Special evening", 9: "Jazz quartet", 18: "Guest evening", 25: "Special evening"}
RHYTHM = [("Thursday", "The Lioness Club"), ("Friday", "Sara"), ("Saturday", "Michal"),
          ("Sunday", "Miguel Ángel"), ("Monday", "Miguel Ángel")]

WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
WD_LONG = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
e = html.escape


def iso(day):
    return datetime.date(YEAR, MONTH, day).isoformat()


def highlight_cards(cls):
    out = ""
    for day, tag in HIGHLIGHTS.items():
        a, s = ENTRIES[day]
        wd = WD_LONG[datetime.date(YEAR, MONTH, day).weekday()]
        sub = s if s and s != tag else ""
        out += (f'<li class="{cls}" data-date="{iso(day)}"><span class="mp-num">{day}</span>'
                f'<span class="mp-wd">{wd}</span><span class="mp-artist">{e(a)}</span>'
                + (f'<span class="mp-sub">{e(sub)}</span>' if sub else "")
                + f'<span class="mp-tag">{tag}</span></li>')
    return out


def calendar_cells():
    first_wd, ndays = calendar.monthrange(YEAR, MONTH)
    cells = '<li class="mp-pad" aria-hidden="true"></li>' * first_wd
    for d in range(1, ndays + 1):
        wdi = datetime.date(YEAR, MONTH, d).weekday()
        if d in ENTRIES:
            a, s = ENTRIES[d]
            cls = "mp-cell is-special" if d in HIGHLIGHTS else "mp-cell"
            cells += (f'<li class="{cls}" data-date="{iso(d)}"><span class="mp-n">{d}</span><span class="mp-wd">{WD[wdi]}</span>'
                      f'<span class="mp-artist">{e(a)}</span>' + (f'<span class="mp-sub">{e(s)}</span>' if s else "") + "</li>")
        else:
            rest = "El Patio rests" if wdi in CLOSED_WEEKDAYS else ""
            cells += (f'<li class="mp-cell is-off" data-date="{iso(d)}"><span class="mp-n">{d}</span><span class="mp-wd">{WD[wdi]}</span>'
                      + (f'<span class="mp-sub">{rest}</span>' if rest else "") + "</li>")
    trail = (7 - (first_wd + ndays) % 7) % 7
    return cells + '<li class="mp-pad" aria-hidden="true"></li>' * trail


def build_patio():
    month = calendar.month_name[MONTH]
    rhythm = "".join(f'<li><span class="mp-wd">{d}</span><span class="mp-artist">{e(a)}</span></li>' for d, a in RHYTHM)
    head = "".join(f"<li>{w}</li>" for w in WD)
    return f'''<!-- MUSIC-PROGRAMME:START (generado por tools/music_month.py) -->
<section class="section mp" id="music">
  <div class="wrap">
    <header class="mp-head">
      <span class="eyebrow">Live at El Patio · {YEAR}</span>
      <p class="mp-month-name">{month}</p>
      <h2>A house of music.</h2>
      <p class="mp-lead">Every evening, live music accompanies dinner at El Patio, from {TIME}.</p>
    </header>
    <ol class="mp-cards">{highlight_cards("mp-card")}</ol>
    <details class="mp-full">
      <summary>See the full month</summary>
      <div class="mp-cal">
        <ul class="mp-grid-head" aria-hidden="true">{head}</ul>
        <ol class="mp-grid">{calendar_cells()}</ol>
      </div>
      <div class="mp-foot">
        <ul class="mp-rhythm">{rhythm}</ul>
        <p class="mp-note">Tuesday &amp; Wednesday · El Patio rests</p>
      </div>
    </details>
    <div class="stack-cta mp-cta"><a class="btn btn-light" href="#" data-elpatio-reserve>Reserve a table →</a></div>
  </div>
</section>
<!-- MUSIC-PROGRAMME:END -->'''


def build_home():
    """Lista compacta para la sección Música de la home (como el mockup de Lara):
    todas las noches del mes; site.js muestra solo las 3 próximas."""
    items = ""
    for d in sorted(ENTRIES):
        a, s = ENTRIES[d]
        wd = WD[datetime.date(YEAR, MONTH, d).weekday()]
        mon = calendar.month_abbr[MONTH]
        items += (f'<li data-date="{iso(d)}"><span class="mpn-date">{wd} {d} {mon}</span>'
                  f'<span class="mpn-artist">{e(a)}</span><span class="mpn-sub">{e(s)}</span>'
                  f'<span class="mpn-time">20:00</span></li>')
    return f'''<!-- MUSIC-HOME:START (generado por tools/music_month.py) -->
      <div class="mp-next">
        <ol class="mp-next-list">{items}</ol>
        <a class="link-arrow" href="el-patio.html#music">See the full programme →</a>
      </div>
      <!-- MUSIC-HOME:END -->'''


def build_data():
    data = {"year": YEAR, "month": MONTH, "time": TIME, "closedWeekdays": sorted(CLOSED_WEEKDAYS),
            "entries": {str(d): [a, s] for d, (a, s) in ENTRIES.items()},
            "highlights": {str(d): t for d, t in HIGHLIGHTS.items()}}
    return "/* generado por tools/music_month.py */\nwindow.GLORIA_MUSIC = " + json.dumps(data, ensure_ascii=False) + ";\n"


def put(path, marker, block, anchor):
    s = open(path, encoding="utf-8").read()
    pat = rf"<!-- {marker}:START.*?<!-- {marker}:END -->"
    if re.search(pat, s, flags=re.S):
        s = re.sub(pat, lambda m: block, s, flags=re.S)
    else:
        a = anchor(s)
        s = s[:a] + block + "\n\n" + s[a:]
    open(path, "w", encoding="utf-8").write(s)


def after_music_feature(s):
    i = s.index('class="section music-feature"')
    return s.index("</section>", i) + len("</section>\n\n")


def main():
    put(os.path.join(SITE, "el-patio.html"), "MUSIC-PROGRAMME", build_patio(),
        lambda s: s.index("<!-- 06+07 BREAKFAST / PRIVATE -->"))
    put(os.path.join(SITE, "index.html"), "MUSIC-HOME", build_home(), lambda s: s.index("<!-- MUSIC-HOME-SLOT -->"))
    put(os.path.join(SITE, "el-patio.html"), "MUSIC-PATIO", build_home().replace("MUSIC-HOME", "MUSIC-PATIO").replace('href="el-patio.html#music">See the full programme', 'href="#music">See the full programme'), lambda s: s.index("<!-- MUSIC-PATIO-SLOT -->"))
    open(os.path.join(SITE, "js", "music-data.js"), "w", encoding="utf-8").write(build_data())
    print("programa", MONTH, YEAR, "escrito en el-patio.html, index.html y js/music-data.js")


if __name__ == "__main__":
    main()

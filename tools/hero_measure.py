"""Mide la cabecera (hero) de cada página de web2 en varias pantallas e idiomas.

python -I hero_measure.py --base http://127.0.0.1:8765 --vp 1440x900,390x844 --lang en --out DIR [--shots]
Escribe DIR/heroes.json y saca una tabla por pantalla: alto de la cabecera, alto de la foto o vídeo,
y si el texto se sale (por abajo) o se mete debajo de la barra (por arriba).
"""
import argparse
import json
import os
import sys
import time

from playwright.sync_api import sync_playwright

PAGES = ["index", "rooms", "the-house", "el-patio", "wellness", "experiences", "palma",
         "palma-48-hours", "palma-first-day", "palma-art-walk", "palma-flavours-walk", "palma-morning-walk"]

MEASURE_JS = r"""
() => {
  const hero = document.querySelector('body > section.hero, body > section.page-hero, body > section.exp-hero, main section.hero, main section.page-hero, main section.exp-hero');
  if (!hero) return {missing: true};
  const r = hero.getBoundingClientRect();
  const header = document.getElementById('header');
  const hb = header ? header.getBoundingClientRect().bottom : 0;
  const media = hero.querySelector(':scope > video.bg, :scope > img.bg, :scope > .strip');
  const mr = media ? media.getBoundingClientRect() : null;
  const inner = hero.querySelector('.hero-in');
  let top = Infinity, bottom = -Infinity;
  const walk = (el) => {
    for (const c of el.children) {
      const cs = getComputedStyle(c);
      if (cs.display === 'none' || cs.visibility === 'hidden') continue;
      const cr = c.getBoundingClientRect();
      if (cr.height === 0 && cr.width === 0) continue;
      top = Math.min(top, cr.top); bottom = Math.max(bottom, cr.bottom);
    }
  };
  if (inner) walk(inner);
  const script = hero.querySelector('.pg-script-hero');
  const sr = script && getComputedStyle(script).display !== 'none' ? script.getBoundingClientRect() : null;
  const cs = getComputedStyle(hero);
  return {
    cls: hero.className,
    top: Math.round(r.top * 10) / 10, h: Math.round(r.height * 10) / 10, w: Math.round(r.width),
    mediaTag: media ? media.tagName.toLowerCase() + (media.className ? '.' + media.className.split(' ')[0] : '') : null,
    mh: mr ? Math.round(mr.height * 10) / 10 : null, mw: mr ? Math.round(mr.width) : null,
    mtop: mr ? Math.round((mr.top - r.top) * 10) / 10 : null,
    headerBottom: Math.round(hb),
    contentTop: Math.round(top), contentBottom: Math.round(bottom),
    overBottom: Math.round(bottom - r.bottom), underHeader: Math.round(hb - top),
    scriptBottom: sr ? Math.round(sr.bottom - r.bottom) : null,
    cssHeight: cs.height, cssMinHeight: cs.minHeight, padTop: cs.paddingTop, marginTop: cs.marginTop,
    vh: innerHeight, vw: innerWidth
  };
}
"""


def parse_vp(s):
    w, h = s.lower().split("x")
    return int(w), int(h)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="http://127.0.0.1:8765")
    ap.add_argument("--vp", required=True)
    ap.add_argument("--lang", default="en")
    ap.add_argument("--pages", default=",".join(PAGES))
    ap.add_argument("--out", required=True)
    ap.add_argument("--shots", action="store_true")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    os.makedirs(a.out, exist_ok=True)
    vps = [parse_vp(x) for x in a.vp.split(",")]
    langs = [x.strip() for x in a.lang.split(",")]
    pages = [x.strip() for x in a.pages.split(",")]
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for (w, h) in vps:
            mobile = w < 768
            for lang in langs:
                ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=1,
                                          is_mobile=mobile, has_touch=mobile)
                ctx.add_init_script(
                    "try{localStorage.setItem('gloria_consent', JSON.stringify({v:1, analytics:false, ts:Date.now()}));"
                    f"localStorage.setItem('gloria_lang', '{lang}');}}catch(e){{}}")
                page = ctx.new_page()
                for pg in pages:
                    url = f"{a.base.rstrip('/')}/{pg}.html?nc={int(time.time() * 1000)}"
                    res = {"page": pg, "vp": f"{w}x{h}", "lang": lang}
                    try:
                        page.goto(url, wait_until="load", timeout=60000)
                        page.evaluate("document.fonts.ready.then(()=>true)")
                        page.wait_for_timeout(350)
                        page.evaluate("scrollTo(0,0)")
                        page.wait_for_timeout(100)
                        res.update(page.evaluate(MEASURE_JS))
                        if a.shots:
                            page.screenshot(path=os.path.join(a.out, f"{pg}_{w}x{h}_{lang}.png"))
                    except Exception as e:  # noqa: BLE001 - se apunta en el resultado
                        res["error"] = repr(e)[:300]
                    results.append(res)
                ctx.close()
        browser.close()
    with open(os.path.join(a.out, "heroes.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)
    # tabla
    for (w, h) in vps:
        for lang in langs:
            rows = [r for r in results if r["vp"] == f"{w}x{h}" and r["lang"] == lang]
            hs = sorted({r.get("h") for r in rows if r.get("h") is not None})
            print(f"\n== {w}x{h} {lang}  altos distintos: {hs}")
            for r in rows:
                if r.get("error") or r.get("missing"):
                    print(f"  {r['page']:<22} ERROR {r.get('error') or 'sin cabecera'}")
                    continue
                flag = []
                if r["mh"] is not None and abs(r["mh"] - r["h"]) > 0.5:
                    flag.append(f"MEDIA {r['mh']}")
                if r["overBottom"] > -12:
                    flag.append(f"SE SALE {r['overBottom']}")
                if r["underHeader"] > -4:
                    flag.append(f"BAJO BARRA {r['underHeader']}")
                if r.get("scriptBottom") is not None and r["scriptBottom"] > 0:
                    flag.append(f"LETRA SALE {r['scriptBottom']}")
                if r["top"] != 0:
                    flag.append(f"TOP {r['top']}")
                print(f"  {r['page']:<22} h={r['h']:<7} media={r['mediaTag']}:{r['mh']}x{r['mw']} w={r['w']} "
                      f"txt={r['contentTop']}-{r['contentBottom']} {' '.join(flag)}")


if __name__ == "__main__":
    main()

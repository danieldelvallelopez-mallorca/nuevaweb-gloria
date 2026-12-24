"""Hoja de contactos: la primera pantalla de cada página, una al lado de otra, con una línea roja
en el borde inferior de la cabecera. python -I sheet.py BASE WxH salida.png [--lang en] [--cols 6] [--scale 0.3]"""
import argparse
import io
import sys
import time

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

PAGES = ["index", "rooms", "the-house", "el-patio", "wellness", "experiences", "palma",
         "palma-48-hours", "palma-first-day", "palma-art-walk", "palma-flavours-walk", "palma-morning-walk"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("vp")
    ap.add_argument("out")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--scale", type=float, default=0.3)
    ap.add_argument("--extra", type=float, default=0.25, help="parte de la pantalla siguiente que se ve bajo la cabecera")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    w, h = (int(x) for x in a.vp.lower().split("x"))
    shots = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        mobile = w < 768
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, is_mobile=mobile, has_touch=mobile)
        ctx.add_init_script(
            "try{localStorage.setItem('gloria_consent', JSON.stringify({v:1, analytics:false, ts:Date.now()}));"
            f"localStorage.setItem('gloria_lang', '{a.lang}');}}catch(e){{}}")
        pg = ctx.new_page()
        for name in PAGES:
            pg.goto(f"{a.base.rstrip('/')}/{name}.html?nc={int(time.time() * 1000)}", wait_until="load", timeout=60000)
            pg.wait_for_timeout(900)
            hero_h = pg.evaluate("""() => { const s = document.querySelector('section.hero, section.page-hero, section.exp-hero');
              const r = s.getBoundingClientRect(); return r.bottom; }""")
            clip_h = int(h * (1 + a.extra))
            png = pg.screenshot(full_page=True, clip={"x": 0, "y": 0, "width": w, "height": clip_h})
            im = Image.open(io.BytesIO(png)).convert("RGB")
            d = ImageDraw.Draw(im)
            d.line([(0, hero_h), (w, hero_h)], fill=(230, 20, 20), width=max(2, int(3 / a.scale / 2)))
            d.rectangle([0, 0, w - 1, h - 1], outline=(20, 120, 230), width=max(2, int(2 / a.scale / 2)))
            shots.append((name, hero_h, im))
            print(f"{name:<22} cabecera hasta {hero_h:.1f}px")
        b.close()
    tw, th = int(w * a.scale), int(int(h * (1 + a.extra)) * a.scale)
    rows = (len(shots) + a.cols - 1) // a.cols
    sheet = Image.new("RGB", (a.cols * (tw + 10) + 10, rows * (th + 34) + 10), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for i, (name, hh, im) in enumerate(shots):
        x, y = 10 + (i % a.cols) * (tw + 10), 10 + (i // a.cols) * (th + 34)
        sheet.paste(im.resize((tw, th)), (x, y + 22))
        d.text((x, y + 4), f"{name}  {hh:.0f}px", fill=(0, 0, 0))
    sheet.save(a.out)


if __name__ == "__main__":
    main()

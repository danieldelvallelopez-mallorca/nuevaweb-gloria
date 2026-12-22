"""Auditoría de web2.hotelgloria.es con Chromium sin interfaz (Playwright).

Uso:
  python -I w2audit.py --pages index,the-house --vp 1440x900,390x844 --lang en --out DIR [--full]
  --pages all  -> las 15 páginas públicas
  --base URL   -> otra raíz (p. ej. http://127.0.0.1:8765 para probar en local)

Por cada página, tamaño e idioma deja en DIR:
  <pag>_<w>x<h>_<lang>.json  medidas (cabecera, secciones, fotos, errores, textos sin traducir)
  <pag>_<w>x<h>_<lang>_top.png  captura de la primera pantalla
  <pag>_<w>x<h>_<lang>_full.png captura entera (solo con --full)
"""
import argparse
import json
import os
import sys
import time

from playwright.sync_api import sync_playwright

ALL_PAGES = [
    "index", "rooms", "el-patio", "wellness", "the-house", "experiences",
    "palma", "palma-48-hours", "palma-first-day", "contact", "faq",
    "careers", "legal", "privacy", "cookies",
]

MEASURE_JS = r"""
(lang) => {
  const r2 = (r) => ({x: Math.round(r.x), y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height)});
  const cs = (el) => getComputedStyle(el);
  const sel = (el) => {
    if (!el || el === document.body) return 'body';
    let s = el.tagName.toLowerCase();
    if (el.id) s += '#' + el.id;
    if (el.classList.length) s += '.' + [...el.classList].slice(0, 3).join('.');
    return s;
  };
  const path = (el) => { const p = []; let e = el; for (let i = 0; e && e !== document.body && i < 4; i++) { p.unshift(sel(e)); e = e.parentElement; } return p.join(' > '); };
  const out = {};
  out.title = document.title;
  out.htmlLang = document.documentElement.lang;
  out.cssVersions = [...document.querySelectorAll('link[rel=stylesheet]')].map(l => l.getAttribute('href'));
  out.jsVersions = [...document.querySelectorAll('script[src]')].map(s => s.getAttribute('src'));
  const de = document.documentElement;
  out.overflowX = {scrollWidth: de.scrollWidth, clientWidth: de.clientWidth};
  const offenders = [];
  if (de.scrollWidth > de.clientWidth + 1) {
    document.querySelectorAll('body *').forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.width && r.right > de.clientWidth + 1 && cs(el).position !== 'fixed') offenders.push({el: path(el), right: Math.round(r.right)});
    });
  }
  out.overflowOffenders = offenders.slice(0, 15);
  const header = document.getElementById('header');
  out.header = header ? {h: Math.round(header.getBoundingClientRect().height), cls: header.className} : null;
  out.nav = [...document.querySelectorAll('.main-nav a')].map(a => ({t: a.textContent.trim(), href: a.getAttribute('href'), active: a.classList.contains('active')}));
  out.mobileNav = [...document.querySelectorAll('.mm-links a')].map(a => a.textContent.trim());
  out.footerLinks = [...document.querySelectorAll('footer a')].map(a => ({t: a.textContent.trim(), href: a.getAttribute('href')}));
  const hero = document.querySelector('.hero, .page-hero, .exp-hero');
  if (hero) {
    const h1 = hero.querySelector('h1');
    const media = [...hero.querySelectorAll('video, img')].filter(m => m.getBoundingClientRect().width > 0).slice(0, 8);
    const inner = hero.querySelector('.hero-in, .container, .wrap, .inner') || (h1 && h1.parentElement);
    out.hero = {
      sel: sel(hero), box: r2(hero.getBoundingClientRect()),
      media: media.map(m => ({tag: m.tagName, src: (m.currentSrc || m.src || '').split('/').pop().split('?')[0], box: r2(m.getBoundingClientRect()), fit: cs(m).objectFit, pos: cs(m).objectPosition, loading: m.getAttribute('loading'), fetchpriority: m.getAttribute('fetchpriority'), poster: m.getAttribute('poster')})),
      h1: h1 ? {text: h1.innerText, box: r2(h1.getBoundingClientRect()), fontSize: cs(h1).fontSize, lineHeight: cs(h1).lineHeight, family: cs(h1).fontFamily, weight: cs(h1).fontWeight, ls: cs(h1).letterSpacing, color: cs(h1).color, align: cs(h1).textAlign} : null,
      inner: inner ? {sel: sel(inner), box: r2(inner.getBoundingClientRect())} : null,
      eyebrow: (hero.querySelector('.eyebrow') || {}).innerText || null,
      sub: (() => { const p = hero.querySelector('p'); return p ? {text: p.innerText.slice(0, 160), fontSize: cs(p).fontSize, box: r2(p.getBoundingClientRect())} : null; })(),
      ctas: [...hero.querySelectorAll('a')].map(a => ({t: a.innerText.trim(), href: a.getAttribute('href'), box: r2(a.getBoundingClientRect())})),
      overlayBefore: cs(hero, '::before').backgroundImage.slice(0, 160),
      alignItems: cs(hero).alignItems, justify: cs(hero).justifyContent,
    };
  }
  out.sections = [...document.querySelectorAll('body > section, body > main > section, body > footer')].map(s => {
    const eb = s.querySelector('.eyebrow');
    const h2 = s.querySelector('h2');
    const kids = [...s.querySelectorAll(':scope > *, :scope > .container > *, :scope > .wrap > *')].filter(k => k.getBoundingClientRect().height > 0).slice(0, 6);
    return {
      sel: sel(s), box: r2(s.getBoundingClientRect()),
      padT: cs(s).paddingTop, padB: cs(s).paddingBottom, bg: cs(s).backgroundColor,
      eyebrow: eb ? {text: eb.innerText.trim(), dataNum: eb.getAttribute('data-num'), before: cs(eb, '::before').content} : null,
      h2: h2 ? {text: h2.innerText.trim(), fontSize: cs(h2).fontSize, lh: cs(h2).lineHeight} : null,
      kids: kids.map(k => ({sel: sel(k), box: r2(k.getBoundingClientRect())})),
      imgs: s.querySelectorAll('img').length,
    };
  });
  const vh = innerHeight;
  out.images = [...document.querySelectorAll('img')].map(i => {
    const r = i.getBoundingClientRect();
    return {
      src: (i.currentSrc || i.src || '').split('/').pop(), alt: i.getAttribute('alt'),
      loading: i.getAttribute('loading'), fetchpriority: i.getAttribute('fetchpriority'),
      complete: i.complete, nw: i.naturalWidth, nh: i.naturalHeight,
      rw: Math.round(r.width), rh: Math.round(r.height), top: Math.round(r.top + scrollY),
      aboveFold: (r.top + scrollY) < vh, visible: r.width > 0 && r.height > 0 && cs(i).visibility !== 'hidden',
      broken: i.complete && i.naturalWidth === 0 && !!i.getAttribute('src'),
      inSel: path(i.parentElement),
    };
  });
  const seen = {};
  out.images.filter(i => i.visible).forEach(i => { const b = i.src.split('?')[0]; seen[b] = (seen[b] || 0) + 1; });
  out.duplicateImages = Object.entries(seen).filter(([k, v]) => v > 1).map(([k, v]) => ({src: k, n: v}));
  out.videos = [...document.querySelectorAll('video')].map(v => ({src: (v.currentSrc || '').split('/').pop(), poster: v.getAttribute('poster'), autoplay: v.autoplay, muted: v.muted, playsinline: v.playsInline, readyState: v.readyState, box: r2(v.getBoundingClientRect())}));
  // textos visibles sin traducción en el idioma activo
  const dict = (window.I18N_DATA || {})[lang] || {};
  const untranslated = [];
  const forbidden = [];
  const bad = /palac|palast|palais|palats|cistern|zistern|citern|aljib/i;
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {acceptNode(n) {
    const p = n.parentNode; if (!p) return NodeFilter.FILTER_REJECT;
    const t = p.nodeName.toLowerCase(); if (t === 'script' || t === 'style' || t === 'noscript') return NodeFilter.FILTER_REJECT;
    if (!n.nodeValue || !n.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
    return NodeFilter.FILTER_ACCEPT; }});
  let n;
  while ((n = w.nextNode())) {
    const core = n.nodeValue.trim();
    const p = n.parentNode;
    if (bad.test(core)) forbidden.push({text: core.slice(0, 160), el: path(p)});
    if (lang !== 'en' && /[A-Za-z]{3,}/.test(core) && !(p.closest && p.closest('.logo, .lang, .mm-langs, [data-noi18n]'))) {
      const vis = p.getClientRects().length > 0;
      if (!(core in dict) && !Object.values(dict).includes(core)) untranslated.push({text: core.slice(0, 160), el: path(p), visible: vis});
    }
  }
  ['alt', 'aria-label', 'title', 'placeholder'].forEach(a => document.querySelectorAll('[' + a + ']').forEach(el => { const v = el.getAttribute(a); if (v && bad.test(v)) forbidden.push({attr: a, text: v.slice(0, 160), el: path(el)}); }));
  out.untranslated = untranslated.slice(0, 200);
  out.untranslatedCount = untranslated.length;
  out.forbidden = forbidden;
  out.docHeight = de.scrollHeight;
  return out;
}
"""


def parse_vp(s):
    w, h = s.lower().split("x")
    return int(w), int(h)


def scroll_through(page):
    page.evaluate("""async () => {
      const step = Math.max(300, innerHeight * 0.8);
      for (let y = 0; y < document.documentElement.scrollHeight; y += step) { scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); }
      scrollTo(0, document.documentElement.scrollHeight); await new Promise(r => setTimeout(r, 300));
      document.querySelectorAll('img[loading=lazy]').forEach(i => { i.loading = 'eager'; });
      await Promise.all([...document.images].filter(i => !i.complete).map(i => new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 6000); })));
      scrollTo(0, 0); await new Promise(r => setTimeout(r, 400));
    }""")


def run_one(browser, base, pg, vp, lang, out, full):
    w, h = vp
    tag = f"{pg}_{w}x{h}_{lang}"
    mobile = w < 768
    ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=1,
                              is_mobile=mobile, has_touch=mobile)
    ctx.add_init_script(
        "try{localStorage.setItem('gloria_consent', JSON.stringify({v:1, analytics:false, ts:Date.now()}));"
        f"localStorage.setItem('gloria_lang', '{lang}');}}catch(e){{}}")
    page = ctx.new_page()
    errors, failed = [], []
    page.on("console", lambda m: errors.append(m.text[:300]) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append("pageerror: " + str(e)[:300]))
    page.on("response", lambda r: failed.append(f"{r.status} {r.url}") if r.status >= 400 else None)
    page.on("requestfailed", lambda r: failed.append(f"FAILED {r.url} {r.failure}"))
    url = f"{base}/{pg}.html?nc={int(time.time() * 1000)}"
    res = {"page": pg, "viewport": f"{w}x{h}", "lang": lang, "url": url}
    try:
        resp = page.goto(url, wait_until="domcontentloaded", timeout=60000)
        res["status"] = resp.status if resp else None
        res["finalUrl"] = page.url
        try:
            page.wait_for_load_state("load", timeout=40000)
        except Exception:
            res["loadTimeout"] = True
        try:
            page.wait_for_load_state("networkidle", timeout=15000)
        except Exception:
            pass
        page.wait_for_timeout(800)
        page.screenshot(path=os.path.join(out, tag + "_top.png"))
        scroll_through(page)
        res.update(page.evaluate(MEASURE_JS, lang))
        if full:
            page.screenshot(path=os.path.join(out, tag + "_full.png"), full_page=True)
    except Exception as e:  # noqa: BLE001 - se informa en el JSON
        res["error"] = repr(e)[:500]
    res["consoleErrors"] = errors[:30]
    res["failedRequests"] = [f for f in failed if "google" not in f][:30]
    with open(os.path.join(out, tag + ".json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    ctx.close()
    hero = res.get("hero") or {}
    print(f"{tag}: status={res.get('status')} hero={hero.get('box')} h1={((hero.get('h1') or {}).get('fontSize'))} "
          f"overflowX={res.get('overflowX')} broken={sum(1 for i in res.get('images', []) if i.get('broken'))} "
          f"untranslated={res.get('untranslatedCount')} forbidden={len(res.get('forbidden', []))} "
          f"console={len(errors)} failed={len(res['failedRequests'])} err={res.get('error', '')[:80]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", default="all")
    ap.add_argument("--vp", default="1440x900")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--out", required=True)
    ap.add_argument("--base", default="https://web2.hotelgloria.es")
    ap.add_argument("--full", action="store_true")
    a = ap.parse_args()
    pages = ALL_PAGES if a.pages == "all" else [p.strip() for p in a.pages.split(",") if p.strip()]
    vps = [parse_vp(v) for v in a.vp.split(",")]
    langs = [x.strip() for x in a.lang.split(",")]
    os.makedirs(a.out, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for pg in pages:
            for vp in vps:
                for lang in langs:
                    run_one(browser, a.base.rstrip("/"), pg, vp, lang, a.out, a.full)
                    sys.stdout.flush()
        browser.close()


if __name__ == "__main__":
    sys.exit(main())

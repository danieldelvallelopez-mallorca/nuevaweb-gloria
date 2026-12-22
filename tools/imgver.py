"""Añade ?v=<hash del contenido> a cada imagen/vídeo local referenciado en los HTML.
Si una foto cambia, cambia su enlace y los navegadores la vuelven a descargar (evita la caché de 30 días).
Uso: python tools/imgver.py   (desde la carpeta 'web gloria')"""
import sys, re, glob, hashlib, os
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "site")
def ver(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()[:8]
pat = re.compile(r'(src|poster|href)="((?:img|video)/[^"?#]+\.(?:jpg|jpeg|png|webp|svg|mp4))(?:\?v=[^"]*)?"')
for f in glob.glob(os.path.join(SITE, "*.html")):
    s = open(f, encoding="utf-8").read()
    def rep(m):
        p = os.path.join(SITE, m.group(2))
        return f'{m.group(1)}="{m.group(2)}?v={ver(p)}"' if os.path.exists(p) else m.group(0)
    n = pat.sub(rep, s)
    if n != s:
        open(f, "w", encoding="utf-8", newline="").write(n); print("versionado", os.path.basename(f))

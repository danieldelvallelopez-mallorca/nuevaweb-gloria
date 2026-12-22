"""Etalonaje 'Glòria cinematográfico' (web2): blancos marfil, ámbar y nogal,
turquesas apagados hacia verde petróleo, sombras profundas y cálidas, viñeta leve.
uso: python grade.py <entrada> <salida>   (o importar grade(img) -> img)"""
import sys
import numpy as np
from PIL import Image

def _lum(x):
    return 0.2126 * x[..., 0] + 0.7152 * x[..., 1] + 0.0722 * x[..., 2]

def grade(im, strength=1.0, vignette=True):
    a0 = np.asarray(im.convert("RGB")).astype(np.float32) / 255.0
    a = a0.copy()
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    # 1) agua/cielo: turquesa y azul -> petróleo apagado y algo más oscuro
    cool = np.clip((b - r) * 2.5, 0, 1)
    L = _lum(a)
    teal = np.stack([L * 0.62, L * 0.86, L * 0.84], -1)
    haze = np.stack([L * 0.90 + 0.06, L * 0.96 + 0.06, L * 1.02 + 0.06], -1)   # cielo: azul pálido brumoso, no verde
    sky = np.clip((b - g) * 5, 0, 1)[..., None]                 # azul puro = cielo; turquesa (g≈b) = agua
    teal = teal * (1 - sky) + haze * sky
    a = a * (1 - 0.62 * cool[..., None]) + teal * 0.62 * cool[..., None]
    # 2) temperatura cálida global
    a = a * np.array([1.045, 1.0, 0.885])
    # 3) saturación contenida
    L = _lum(a)[..., None]
    a = L + (a - L) * 0.80
    # 4) curva en S + exposición media algo más baja (más "cine")
    x = np.clip(a, 0, 1)
    x = np.power(x, 1.13)
    x = x + 0.16 * (x - 0.5) * (1 - np.abs(2 * x - 1))
    # blancos a marfil (nunca blanco puro), negros profundos cálidos
    x = 0.022 + x * (0.94 - 0.022)
    L = _lum(x)[..., None]
    sh = np.clip(1 - L * 2.2, 0, 1); hi = np.clip(L * 1.8 - 0.8, 0, 1)
    x = x + sh * np.array([0.020, 0.008, -0.010]) + hi * np.array([0.010, 0.000, -0.045])
    # 5) viñeta
    h, w = x.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    if vignette: x = x * (1 - 0.18 * np.clip(d - 0.45, 0, 1) ** 1.3)[..., None]
    out = a0 + (x - a0) * strength
    return Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8))

if __name__ == "__main__":
    grade(Image.open(sys.argv[1])).save(sys.argv[2], quality=90, subsampling=0)

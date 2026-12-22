# Herramientas de la web del Glòria (copia de seguridad)

Copia de `web gloria/tools` (fuera del repo). Esta rama no se despliega: Hostinger solo publica `web2` y `master`.

- `palma_walks.py` + `palma_walks_data.py`: generan los paseos de Palma (arte, sabores, mañana), sus rutas OSRM y los enlaces de `palma.html`.
- `seo_meta.py`: bloque SEO de cada página. Ejecutarlo entero toca `site` y `site-web2`.
- `imgver.py`: añade `?v=<hash>` a fotos, vídeos y SVG.
- `w2audit.py`: auditoría con Playwright (cabecera, fotos, textos sin traducir y palabras prohibidas).
- `faq_build.py` y `faq_*.json`: FAQ en 5 idiomas.
- `music_month.py`: programa de música del mes de El Patio. Se edita a mano cada mes.
- `palma/palma_build.py`: OBSOLETO, no ejecutar (ver su cabecera).
- `grade.py` + `gloria.cube`: etalonaje de fotos.

Actualizado el 22-12-2026.

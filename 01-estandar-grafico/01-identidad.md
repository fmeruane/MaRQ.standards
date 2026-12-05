# 01 · Identidad

Fuente: sitio web del estudio (`public_html`, `assets/site.css`, `assets/logo.svg`, `manifest.webmanifest`), versión 2026-12. Lo que procede de la web se marca como **[WEB]**; las extensiones a impreso/planos, `[SUPUESTO]`.

## 1. Logotipo

Composición: **símbolo** (tres "M" encadenadas en diagonal, trazo único, monocromo) + **nombre** "MERUANE ARQUITECTOS" en Barlow, mayúsculas, en dos líneas a la derecha del símbolo **[WEB]**.

Archivos en [`assets/logo/`](assets/logo/) (SVG vectorial, texto convertido a trazos, Barlow 400):

| Versión | Uso | Positivo (`#141515`) | Negativo (`#E9E9E6`) |
|---|---|---|---|
| Horizontal | Membrete, portadas, láminas, firma | `logo-horizontal-pos.svg` | `logo-horizontal-neg.svg` |
| Vertical | Portadas verticales, redes, carteles de obra | `logo-vertical-pos.svg` | `logo-vertical-neg.svg` |
| Símbolo | Favicon, cajetín, pie de página, avatar | `logo-simbolo-pos.svg` | `logo-simbolo-neg.svg` |

Generados con [`tools/generar_logo.py`](../tools/generar_logo.py) a partir del símbolo de la web y las proporciones de `site.css`. PDF/PNG para Office: exportar desde estos SVG.

Geometría del bloque **[WEB]**:
- Nombre en 2 líneas: `MERUANE` / `ARQUITECTOS`; la primera línea a 1,405× el cuerpo de la segunda; interlineado 0,93; tracking +0,04 em.
- El símbolo va de la altura de mayúsculas de la línea 1 a la línea base de la línea 2; separación símbolo–texto ≈ 0,42 em.

Reglas:
- Maestros en SVG + PDF vectorial; PNG solo para Office (300 ppp, fondo transparente).
- Color: solo Grafito o Papel (negativo). Nunca en acento ni en degradado.
- Área de respeto: altura de la línea 2 del nombre en los cuatro lados `[SUPUESTO]`.
- Tamaño mínimo del símbolo: 12 mm de ancho impreso / 48 px pantalla `[SUPUESTO]`.
- No deformar, rotar, contornear, sombrear ni recomponer el bloque.
- Marca única: **Meruane Arquitectos** (texto corrido, firmas, portadas). `MaRQ` no es marca: es solo el prefijo de archivos del estudio ([06-nomenclatura.md](06-nomenclatura.md#0-prefijo-marq)).

## 2. Color

Paleta **[WEB]** (variables CSS del sitio). Concepto: hormigón y grafito.

| Rol | Nombre | Variable web | HEX | RGB | Uso |
|---|---|---|---|---|---|
| Fondo | Papel | `--paper` | `#E9E9E6` | 233 233 230 | Fondo de presentaciones y láminas (pantalla) |
| Fondo 2 | Papel 2 | `--paper-2` | `#DCDCD8` | 220 220 216 | Bloques, cabeceras de tabla claras |
| Texto | Grafito | `--ink` | `#141515` | 20 21 21 | Texto, logo, líneas principales |
| Texto 2 | Grafito 2 | `--ink-2` | `#5A5D5B` | 90 93 91 | Texto secundario, pies, existente |
| Línea | Línea | `--line` | `#BDBDB9` | 189 189 185 | Filetes, líneas auxiliares, rellenos de corte |
| Acento | Acento | `--accent` | `#4F5A56` | 79 90 86 | Solo cotas, fechas, foco, etiquetas |
| Acento s/oscuro | Acento claro | `--accent-v` | `#C4C9C5` | 196 201 197 | Acento sobre fondos oscuros |
| Oscuro | Visor | `--viewer` | `#111212` | 17 18 18 | Fondos oscuros (visor de imágenes, separadores) |

Reglas:
- Documentos impresos: fondo **blanco** (papel real), no `#E9E9E6`, para evitar tinta en toda la hoja `[SUPUESTO]`.
- CMYK: `[PENDIENTE]` definir equivalentes con la imprenta; los valores RGB son la referencia.
- Contraste texto/fondo ≥ 4,5:1 (WCAG AA). El acento nunca porta información única.
- Planos: monocromo por defecto ([05-planos.md](05-planos.md#7-colores-de-estado)).
- Modo oscuro web **[WEB]**: papel `#131313`, texto `#ECECEA`, acento `#B4BAB6` (solo pantalla).

> Nota: en `site.css` el acento se comenta como "azul ultramar", pero `#4F5A56` es un gris verdoso. Se adopta el valor HEX.

## 3. Tipografía

| Rol | Familia | Pesos | Alternativa de sistema | Origen |
|---|---|---|---|---|
| Títulos y texto | **Barlow** | 300 · 400 · 500 · 600 · 700 | Roboto → Helvetica Neue → Arial | **[WEB]** |
| Etiquetas / datos (estilo "mono") | Barlow 500, MAYÚSCULAS, tracking +0,08 em | 500 | Roboto Mono | **[WEB]** |
| Planos (rotulación, cotas) | Barlow (o Arial Narrow si el software no la gestiona) | 400 | Arial | `[SUPUESTO]` |

Barlow y Roboto son libres (SIL OFL / Apache): instalar en todos los equipos.

Escala web de 6 pasos **[WEB]** (base 16 px): XL 28–44 · L 22–28 · M 17–19 · Base 16 · S 13 · Etiqueta 11,5 px.

Equivalente impreso `[SUPUESTO]` (pt): XL 24 · L 16 · M 12 · Base 10 · S 8 · Etiqueta 7 (mayúsculas).

Uso de mayúsculas **[WEB]**: nombre del estudio, títulos de sección, tipologías y nombres de proyecto. Texto corrido siempre en minúscula y frase.

## 4. Imágenes e iconografía

- Fotografía de obra: sin filtros, horizonte recto, crédito `© Autor, año` cuando no sea propia.
- Renders: sin marcas de agua del software; firma pequeña opcional.
- Iconos: trazo simple monocromo, grosor uniforme; set único `[PENDIENTE: elegir set]`.

## Preguntas

1. ¿Razón social en Chile (Meruane S.A.) y en España?
2. ¿Hay equivalentes CMYK/Pantone para impresión?
3. ¿Se confirma Barlow también para documentos y planos?

# 01 · Identidad

## 1. Logotipo

| Versión | Uso | Archivo |
|---|---|---|
| Principal (horizontal) | Portadas, cabeceras, láminas | `[PENDIENTE]` `marq_logo_h.svg` |
| Compacta (símbolo/monograma) | Cajetín, favicon, avatar, pie de página | `[PENDIENTE]` `marq_logo_s.svg` |
| Negativo | Fondos oscuros o fotográficos | `[PENDIENTE]` `marq_logo_h_neg.svg` |

Reglas:
- Formatos maestros: SVG + PDF vectorial. PNG solo para web/Office (300 ppp, fondo transparente).
- Área de respeto: altura de la "M" en los cuatro lados `[SUPUESTO]`.
- Tamaño mínimo: 25 mm impreso / 120 px pantalla (horizontal); 8 mm / 32 px (compacta) `[SUPUESTO]`.
- No: deformar, cambiar color fuera de la paleta, sombras, contornos, colocar sobre fondos con bajo contraste.
- Grafía en texto corrido: **MaRQ** `[VERIFICAR]` (mayúsculas/minúsculas tal cual el repo).

## 2. Color

Paleta base `[SUPUESTO]` — reemplazar por la del estudio si existe.

| Rol | Nombre | HEX | RGB | CMYK aprox. | Uso |
|---|---|---|---|---|---|
| Primario | Negro MaRQ | `#1A1A1A` | 26 26 26 | 0 0 0 95 | Texto, logo, líneas |
| Fondo | Blanco | `#FFFFFF` | 255 255 255 | 0 0 0 0 | Fondo general |
| Neutro 1 | Gris 70 | `#4D4D4D` | 77 77 77 | 0 0 0 80 | Texto secundario |
| Neutro 2 | Gris 30 | `#B3B3B3` | 179 179 179 | 0 0 0 35 | Líneas auxiliares, tablas |
| Neutro 3 | Gris 10 | `#EDEDED` | 237 237 237 | 0 0 0 8 | Fondos de tabla, bloques |
| Acento | `[PENDIENTE]` | `#______` | — | — | 1 dato o elemento por página como máximo |

Reglas:
- Contraste texto/fondo ≥ 4,5:1 (WCAG AA).
- El acento nunca porta información única (debe leerse en B/N).
- Planos: monocromo por defecto; color solo en planos de propuesta, demoliciones/obra nueva y coordinación (ver [05-planos.md](05-planos.md#colores-de-estado)).

## 3. Tipografía

| Rol | Familia propuesta `[SUPUESTO]` | Alternativa de sistema | Uso |
|---|---|---|---|
| Títulos | Inter / Helvetica Neue | Arial | Portadas, títulos, láminas |
| Texto | Inter | Arial | Documentos, planillas |
| Planos | Arial Narrow / ISOCPEUR | Arial | Rotulación, cotas, cajetín |
| Monoespaciada | JetBrains Mono | Consolas | Códigos, tablas técnicas |

Criterio: familias libres o de sistema para que cualquier colaborador (Chile/España, consultores externos) abra los archivos sin sustituciones.

Escala tipográfica (documentos, pt): 24 / 16 / 12 / 10 / 8. Interlineado 1,2–1,4.

## 4. Imágenes e iconografía

- Fotografía de obra: sin filtros, horizonte recto, crédito `© Autor, año` cuando no sea propia.
- Renders: sin marcas de agua del software; firma pequeña opcional.
- Iconos: trazo simple monocromo, grosor uniforme; set único `[PENDIENTE: elegir set]`.

## Preguntas

1. ¿Existe logo vectorial? ¿Versiones horizontal / símbolo / negativo?
2. ¿Hay colores corporativos definidos (HEX/Pantone)? ¿Color de acento?
3. ¿Tipografías en uso hoy (licencias)? ¿Se acepta Inter o similar libre?
4. ¿Cómo se escribe el nombre en texto corrido: MaRQ, MARQ, marq…? ¿Razón social distinta en Chile y España?

# 04 · Planillas

Aplica a: cuadros de superficies, presupuestos/mediciones, programas, honorarios, control de horas, listados de planos.

## 1. Estructura del libro

| Hoja | Contenido |
|---|---|
| `00_PORTADA` | Proyecto, código, versión, fecha, autor, descripción, control de cambios |
| `01_…` a `nn_…` | Hojas de trabajo, una por tema |
| `DATOS` / `PARAM` | Parámetros (UF, IVA, coeficientes, tarifas) — nunca constantes escritas en fórmulas |
| `LISTAS` | Valores de validación (desplegables) |

## 2. Formato

| Elemento | Formato |
|---|---|
| Fuente | Texto (Inter/Arial) 10 pt; cabeceras 10 pt bold |
| Cabecera de tabla | Fondo Negro MaRQ, texto blanco; fijar paneles |
| Celdas de entrada | Fondo amarillo claro `#FFF6D5` `[SUPUESTO]` — único lugar editable |
| Celdas de fórmula | Sin fondo; protegidas |
| Totales | Bold, filete superior 1 pt |
| Alertas | Texto rojo `#C0392B` mediante formato condicional |
| Bordes | Solo horizontales, Gris 30 |

## 3. Datos

- Superficies con 2 decimales (m²); importes sin decimales en CLP, 2 decimales en € y UF.
- Una tabla = un rango con nombre/tabla estructurada; sin celdas combinadas en zonas de datos.
- 🇨🇱 Cuadro de superficies según formulario DOM/OGUC (útil, común, terrazas 50 %, etc.) `[VERIFICAR criterio vigente]`.
- 🇪🇸 Superficies útil y construida según criterio de normativa urbanística municipal / CTE; mediciones por capítulos (estructura tipo base de precios, p. ej. BEDEC/CYPE) `[PENDIENTE: base de precios usada]`.

## 4. Impresión

Área de impresión definida, A4 horizontal, ajuste a 1 página de ancho, cabecera/pie igual que documentos.

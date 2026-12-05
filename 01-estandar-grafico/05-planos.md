# 05 · Planos

Software base: Revit (versiones 2024–2026 instaladas en el equipo del estudio) + AutoCAD/DWG para intercambio; Twinmotion para visualización. Versión de trabajo `[PENDIENTE]`.

## 1. Formatos

Serie ISO A (ISO 216 / ISO 5457; 🇨🇱 NCh 13 equivalente `[VERIFICAR]`).

| Formato | mm | Uso tipo |
|---|---|---|
| A0 | 841 × 1189 | Emplazamiento grandes proyectos |
| A1 | 594 × 841 | **Formato estándar de proyecto** `[SUPUESTO]` |
| A2 | 420 × 594 | Detalles, proyectos pequeños |
| A3 | 297 × 420 | Juego reducido (A1 al 50 %), obra, revisiones |
| A4 | 210 × 297 | Fichas, detalles sueltos, anexos |

- Orientación horizontal; cajetín abajo a la derecha (ISO 7200).
- Margen: 20 mm lado de archivo (izq.), 10 mm resto (ISO 5457).
- Marcas de centrado, reglilla métrica de 100 mm y cuadrícula de referencia (A, B, C… / 1, 2, 3…) en el borde.
- Formatos alargados solo si lo exige el proyecto (evitarlos).
- Plegado a A4 dejando el cajetín visible (UNE 1027 🇪🇸 `[VERIFICAR]`).
- Diseñar las láminas A1 para que sean legibles reducidas a A3 (texto mínimo 2,5 mm en A1 → 1,8 mm en A3).

## 2. Cajetín

Ancho 180 mm (cabe en A4 plegado), altura variable. Campos:

| Zona | Campos |
|---|---|
| Identificación estudio | Logo, nombre, dirección, web |
| Proyecto | Nombre, dirección/emplazamiento, código de proyecto |
| Cliente | Mandante 🇨🇱 / Promotor 🇪🇸 |
| Lámina | Título, código de plano, escala(s), formato, fecha, fase |
| Revisión | Revisión actual + tabla de revisiones (rev. · fecha · descripción · por) |
| Responsables | Dibujó · Revisó · Aprobó |
| Firmas 🇨🇱 | Arquitecto (nombre, RUT), Propietario (nombre, RUT), Revisor Independiente / Calculista si aplica; espacio timbre DOM |
| Firmas 🇪🇸 | Arquitecto (nombre, nº colegiado y Colegio), espacio para visado colegial |
| Notas | Norte, "Cotas en metros salvo indicación", "No medir sobre plano" |

Plantillas: `[PENDIENTE]` `MaRQ_Cajetin_A1_CL.rfa` / `MaRQ_Cajetin_A1_ES.rfa` (+ equivalentes DWG).

## 3. Escalas

ISO 5455. Normalizadas: 1:1, 1:2, 1:5, 1:10, 1:20, 1:50, 1:100, 1:200, 1:500, 1:1000, 1:2000, 1:5000.

| Contenido | Escala |
|---|---|
| Situación / localización | 1:2000 – 1:5000 |
| Emplazamiento | 1:200 – 1:500 |
| Plantas, alzados, secciones generales | 1:100 (1:50 en proyecto de ejecución / vivienda) |
| Plantas de detalle, escaleras, baños | 1:20 – 1:50 |
| Detalles constructivos | 1:5 – 1:10 (1:2 – 1:1 carpinterías) |

- Escala numérica + gráfica en toda lámina; en láminas con varias escalas, escala bajo cada dibujo y "Escalas indicadas" en cajetín.
- 🇨🇱 Comprobar escalas exigidas por la DOM respectiva para permiso (OGUC art. 5.1.6) `[VERIFICAR]`.

## 4. Líneas

Serie de grosores ISO 128 (mm): 0,13 · 0,18 · 0,25 · 0,35 · 0,50 · 0,70 · 1,00 · 1,40 · 2,00. Relación entre grosores ≥ 2:1 entre fino y grueso.

Grosores para láminas a 1:50 / 1:100 `[SUPUESTO]`:

| Elemento | Tipo | 1:50 | 1:100 |
|---|---|---|---|
| Elementos cortados (muros, losas, pilares) | Continua | 0,50 | 0,35 |
| Elementos en vista cercanos | Continua | 0,25 | 0,18 |
| Elementos en vista lejanos / mobiliario | Continua | 0,18 | 0,13 |
| Ocultos / proyecciones superiores | Trazos | 0,18 | 0,13 |
| Ejes, simetrías | Trazo-punto | 0,13 | 0,13 |
| Cotas y texto | Continua | 0,13 | 0,13 |
| Línea de terreno en sección | Continua | 0,70 | 0,50 |
| Límite de propiedad / línea oficial | Trazo-dos puntos | 0,35 | 0,35 |
| Rasantes / distanciamientos 🇨🇱 | Trazo-punto | 0,25 | 0,25 |

Rellenos de corte: sólido Línea (1:100) o tramas por material (1:50 o menor).

## 5. Texto y cotas

- Rotulación ISO 3098: alturas 1,8 · 2,5 · 3,5 · 5 · 7 · 10 mm.
  - Cotas / notas: 2,5 mm · nombres de recintos: 2,5–3,5 mm · títulos de dibujo: 5 mm · título de lámina: 7 mm.
- Unidades: metros con 2 decimales en planta (`3,45`); mm en detalles (`120`). Indicarlo en cajetín.
- Flecha: trazo oblicuo (tick) en arquitectura `[SUPUESTO]`.
- Niveles: `NPT +3,20` 🇨🇱 / `+3,20` cota de acabado 🇪🇸; cota ±0,00 definida en cada proyecto.
- Recinto: nombre + nº + superficie útil (m², 2 dec.).

## 6. Simbología y anotación

Norte, referencias de corte/elevación/detalle, etiquetas de puertas/ventanas, niveles, rejilla de ejes (A-B-C horizontal / 1-2-3 vertical), escala gráfica. Biblioteca única `[PENDIENTE]` (familias de anotación Revit + bloques DWG).

## 7. Colores de estado

| Estado | Color | Uso |
|---|---|---|
| Existente | Grafito 2 | Rehabilitación |
| Demoler | Amarillo `#F2C200` 🇪🇸 / trazos rojo 🇨🇱 `[VERIFICAR práctica habitual]` | Planos de demolición |
| Obra nueva | Rojo `#C0392B` o negro relleno | Planos de propuesta/estado reformado |
| Modificación (revisión) | Nube de revisión + triángulo con nº | Toda revisión emitida |

## 8. Capas (DWG) / organización del modelo (Revit)

DWG: ISO 13567, campos obligatorios `Agente(2)-Elemento(6)-Presentación(2)`, con elemento según clasificación `[PENDIENTE: Uniclass 2015 / propia]`.

Ejemplos `[SUPUESTO]`:
```
A-MURO__-E   Arquitectura · muros · elemento
A-MURO__-T   Arquitectura · muros · texto
A-PUERTA-E
A-COTAS_-D
A-TEXTO_-T
S-PILAR_-E   Estructuras
```

Revit:
- Plantillas de vista por tipo (Planta 1:100, Planta 1:50, Sección, Detalle, Presentación).
- Estilos de objeto y grosores de pluma alineados con la tabla del §4.
- Worksets: `A-Envolvente`, `A-Interior`, `A-Mobiliario`, `Z-Vinculos`, `Z-Niveles_Ejes`.
- Parámetros de proyecto para cajetín (código, fase, revisión, firmas por país).

Exportación DWG: tabla de correspondencia categoría Revit → capa ISO 13567 versionada en el repo.

## 9. Juego de planos — orden y códigos

Disciplinas (prefijo): `G` General · `A` Arquitectura · `D` Detalles · `S` Estructura · `I` Instalaciones (`IE` eléctrica, `IS` sanitaria, `IC` clima, `IG` gas) · `P` Paisajismo.

Serie dentro de arquitectura: `A-0xx` emplazamiento/generales · `A-1xx` plantas · `A-2xx` alzados · `A-3xx` secciones · `A-4xx` plantas detalle · `A-5xx` detalles · `A-6xx` cuadros (puertas, ventanas, terminaciones) · `A-9xx` demoliciones/existente.

## 10. Entrega

- PDF vectorial (1 lámina = 1 página o juego compilado con marcadores), escala 1:1 al formato.
- DWG/RVT solo bajo protocolo de intercambio; IFC 4 para coordinación BIM.
- 🇨🇱 DOM en Línea: PDF firmados según requisitos de la DOM `[VERIFICAR]`.
- 🇪🇸 Visado / tramitación telemática: PDF firmados digitalmente (firma electrónica cualificada) `[VERIFICAR requisitos del Colegio]`.

## Preguntas

1. ¿Software real: Revit, ArchiCAD, AutoCAD? ¿Versión? ¿Ya hay plantilla (.rte/.dwt)?
2. ¿Formato estándar de lámina: A1? ¿Usan formatos alargados?
3. ¿Hay cajetín actual que conservar? ¿Mismo cajetín para Chile y España o dos?
4. ¿Clasificación de capas/elementos preferida (ISO 13567 simple, Uniclass, propia)?

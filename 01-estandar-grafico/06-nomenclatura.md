# 06 · Nomenclatura de proyectos y archivos

Base: ISO 19650-2. El estudio ya la usa en proyectos BIM con mandante (p. ej. `CAPJ-ARIC02-BIM-ZZ-ZZ-MO-0001-ARQ`): cuando el mandante imponga su convención, manda la suya; para proyectos propios se usa la versión simplificada siguiente `[SUPUESTO]`.

## 0. Prefijo MaRQ

`MaRQ` identifica archivos propios del estudio. No es marca (la marca es Meruane Arquitectos) y no aparece en documentos de cara al cliente.

| Uso | Ejemplo |
|---|---|
| Recursos del estudio (plantillas, familias, bloques, estilos) | `MaRQ_Cajetin_A1_CL.rfa`, `MaRQ_Plantilla_Informe.dotx` |
| Campo *Originador* en nombres ISO 19650 | `26CL-03-MaRQ-ZZ-01-M3-A-0001` `[SUPUESTO]` |

## 1. Código de proyecto

```
AASS-PP
```
- `AA` año de inicio · `SS` país (`CL` / `ES`) · `PP` correlativo del año.
- Ejemplo: `26CL-03` (tercer proyecto iniciado en 2026 en Chile).

## 2. Nombre de archivo

```
[Proyecto]_[Fase]_[Disciplina]-[Tipo]-[Número]_[Descripción]_[Rev].[ext]
```

| Campo | Valores |
|---|---|
| Proyecto | `26CL-03` |
| Fase | `AP` anteproyecto · `PB` 🇪🇸 proyecto básico / 🇨🇱 permiso · `PE` proyecto de ejecución · `LI` licitación · `OB` obra · `AB` as-built / final de obra |
| Disciplina | `G`, `A`, `D`, `S`, `I*`, `P` (ver 05-planos §9) |
| Tipo | `PL` plano · `MM` memoria · `ET` especificaciones · `PR` presupuesto · `PS` planilla · `IN` informe · `PT` presentación · `CT` carta · `AC` acta · `MD` modelo |
| Número | 3 dígitos (`101`) |
| Descripción | CamelCase o guiones, sin tildes, ñ, espacios ni símbolos |
| Rev | `P01`, `P02`… preliminares/borradores · `C01`, `C02`… emitidas/contractuales |

Ejemplos:
```
26CL-03_PB_A-PL-101_PlantaPrimerPiso_C02.pdf
26ES-01_PE_A-MM-001_MemoriaConstructiva_P03.docx
26ES-01_PE_A-PR-001_Mediciones_C01.xlsx
```

## 3. Fechas en nombres

Solo cuando no hay revisión (actas, cartas): prefijo `AAAAMMDD_`. Ej.: `20261205_26CL-03_AC_ReunionCliente.pdf`.

## 4. Estructura de carpetas por proyecto `[SUPUESTO]`

```
26CL-03_NombreCorto/
├── 00_ADMIN        contratos, honorarios, facturas
├── 01_ANTECEDENTES levantamiento, topografía, normativa (CIP / informe urbanístico)
├── 02_TRABAJO      modelos y archivos vivos (WIP)
├── 03_COMPARTIDO   enviado a/recibido de consultores (Shared)
├── 04_EMITIDO      entregas oficiales por fecha (Published), solo PDF
├── 05_OBRA         libro de obra, RFI, fotos
└── 99_ARCHIVO      superado
```

## Preguntas

1. ¿Existe ya un sistema de códigos de proyecto? ¿Se debe mantener la numeración histórica?
2. ¿Dónde viven los archivos: servidor, Dropbox, Google Drive, OneDrive?
3. ¿Fases que usan habitualmente en cada país?

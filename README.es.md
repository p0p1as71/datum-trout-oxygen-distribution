# DATUM LAB — Distribución del oxígeno en canales de trucha arcoíris (L02)

**Zenodo · v0.2.3** [10.5281/zenodo.25421566](https://doi.org/10.5281/zenodo.25421566)

## Preprint ilustrado v0.2.3 · 2026-12-18

[English PDF](manuscript/DATUM_L02_Article_EN_v0.2.3.pdf) · [PDF español](manuscript/DATUM_L02_Article_ES_v0.2.3.pdf) · [Suplemento / Supplement](manuscript/DATUM_L02_Supplement_ES_EN_v0.2.3.pdf)

Ediciones separadas por idioma. Investigación exploratoria sin validación de campo ni revisión por pares. Versiones anteriores a continuación.

[English](README.md)

**Autor:** Ricardo Rubio Albacete · DATUM LAB · [ORCID](https://orcid.org/0009-0000-2425-584X)

## Preprint exploratorio v0.2.1 — 17-12-2026

[PDF bilingüe](manuscript/DATUM_L02_Preprint_ES_EN_v0.2.1.pdf) · [Texto fuente](manuscript/DATUM_L02_Preprint_ES_EN_v0.2.1.md) · [Derechos y difusión](publication/RIGHTS_AND_RELEASE.md) · [Manifiesto SHA-256](publication/PUBLICATION_MANIFEST.json).

El autor autorizó su difusión como preprint exploratorio el 17-12-2026. No revisado por pares ni validado en campo; no es una consigna operacional. El texto original está bajo CC BY 4.0, el software MIT; los datos de terceros conservan sus derechos.

## Candidato editorial histórico v0.2 (17-12-2026)

[Manuscrito bilingüe revisado](manuscript/DATUM_L02_Candidate_ES_EN_v0.2.md) · [Revisión crítica](review/REVIEW_ES_EN.md) · [Manifiesto de auditoría](review/REVIEW_MANIFEST.json).

Recurrencia independiente confirma 432 configuraciones y 2.952 puntos de perfil; refinamiento posterior N80/N160 conserva 17/72 escenarios. Sin validación de campo. Los resultados previos quedan intactos; el candidato actual sustituye interpretaciones editoriales anteriores, no las evidencias congeladas. Candidato histórico, sustituido por v0.2.1 arriba.

## Pregunta y hallazgos preliminares

¿Puede la salida mezclada ocultar mínimos espaciales de OD? El piloto **sintético** estacionario de dos capas (L02-E01) ensayó 72 escenarios a seis resoluciones (432 configuraciones). A 40 celdas, 17/72 escenarios presentaban una salida mezclada igual o superior a 5 mg/L y un mínimo local por debajo de 5 mg/L. Máxima diferencia salida menos mínimo: 4,431 mg/L. Las 72 diferencias entre N20 y N40 del mínimo fueron inferiores a 0,1 mg/L (máximo 0,02101); residuo relativo máximo de balance 1,032e-14. Esto es consistencia numérica de un modelo simplificado, no evidencia biológica. Véanse [escenarios](pilot/L02_scenarios.csv) y [auditoría anterior](pilot/audit_existing.json).

## Exploración de extremos con datos externos (Royer E02)

29 días (3–31 de julio de 2019), 696 parejas por hora nominal, ninguna sin correspondencia. IN presenta +18 s respecto de OUT; se preservan las marcas originales. No se presupone simultaneidad física ni causa del desfase.

| Oxígeno disuelto (mg/L) | Mínimo | Media | Máximo |
|---|---:|---:|---:|
| Entrada | 6,01 | 9,203046 | 10,20 |
| Salida | 6,16 | 9,536207 | 10,89 |
| Entrada - salida | -3,69 | -0,333161 | 3,74 |

La salida supera a la entrada en 549 parejas, es menor en 141 e igual en 6. Son observaciones de dos extremos, sin medición interior, ajuste por tiempo de tránsito, transferencia de masa ni estimación independiente de respiración. No validan ni calibran los mínimos espaciales del modelo. Los ejercicios sintético y observacional permanecen separados.

## Dataset Royer: reproducción

Para nuevas ejecuciones, [variante portátil](royer/royer_exploratory_portable.py) con `--source` y `--output-root` obligatorios. Se conserva el script histórico por trazabilidad; la variante portátil no se ha vuelto a ejecutar con el ZIP fuente.

Obtener el ZIP original de Edouard Royer (2022), *Royer & Pastres, Kalman Filter applied to Oxygen estimation in Land-based Aquaculture*, Zenodo v1: [10.5281/zenodo.7309038](https://doi.org/10.5281/zenodo.7309038) (MD5 publicado `f7571e6edc47bb8421205ce2161b0f20`; CC BY 4.0 según procedencia original). Artículo relacionado [10.1007/s10499-022-01028-w](https://doi.org/10.1007/s10499-022-01028-w). No se redistribuyen el ZIP fuente, las filas emparejadas ni los pronósticos individuales. El resumen incluido es un derivado de DATUM LAB, no un resultado original de los autores.

Ejecutar en un entorno con NumPy, pandas, pyarrow y DuckDB (Python normal, no optimizado):

```bash
python royer/royer_exploratory_v02.py --source /ruta/al/royer.zip --output-root /ruta/a/directorio-existente
python royer/audit_royer.py /ruta/al/directorio-de-ejecucion --code royer/royer_exploratory_v02.py
```

Se conserva el código exacto v0.2, incluidos sus valores por defecto históricos, para mantener su huella SHA-256; especificar siempre las rutas explícitamente. Véanse la [evidencia original](royer/evidence.json), la [auditoría independiente del CSV](royer/audit_royer.json) y los [18 casos agregados](royer/summary.csv). La ejecución del 2026-12-16 registró equivalencia Arrow y DuckDB; el 2026-12-17 se verificaron las seis huellas CSV/Parquet y se recalcularon todas las predicciones y métricas a partir de los CSV aportados (diferencia máxima de predicción: 4,88e-11 mg/L). El ZIP original no se aportó a esta revisión, Parquet no se decodificó independientemente aquí y las versiones de dependencias de la ejecución original no constan en su evidencia; no se declara reproducibilidad externa.

## Manuscrito integrado y datos de campo pendientes

Véase el [manuscrito exploratorio bilingüe](MANUSCRIPT_ES_EN.md), con las ecuaciones del modelo sintético, sus resultados numéricos y el contraste de extremos de Royer. Un estudio espacial pertinente (Trujillo-Rogel et al., 2026) declara disponibilidad de datos previa solicitud razonable; no se han obtenido observaciones espaciales originales. La validación de mínimos interiores sigue pendiente.

## Reproducción y evidencias

Se preservan el [protocolo congelado del piloto sintético conjunto](pilot/PROTOCOL_ES_EN.md), las [fuentes](pilot/SOURCES_ES_EN.md), el [código](pilot/run.py) y el [manifiesto de ejecución](pilot/evidence.json). Ejecutar los tres pilotos conjuntamente con `python pilot/run.py --output-root <directorio-existente>` en un entorno con NumPy, pandas y matplotlib. Arrow/DuckDB solo se usan si están disponibles. La ejecución original registró repetición determinista; el 2026-12-17 se cotejaron las huellas de las nueve tablas CSV y seis figuras. Este borrador contiene las tablas de resumen/escenarios pertinentes; el resto se puede regenerar y el archivo original completo permanece en DATUM LAB. No se utilizan datos empresariales.

## Estado científico

Investigación exclusivamente exploratoria. No se declara aceptación científica, consigna operativa, despliegue ni validación de campo independiente. La autorización de publicación se limita al preprint v0.2.1. Las fuentes de terceros conservan sus derechos respectivos. El software original se rige por la licencia MIT del repositorio.

[L01 — Biometric sampling](https://github.com/p0p1as71/datum-trout-biometric-sampling) · [L01 preprint](https://doi.org/10.5281/zenodo.25167461)

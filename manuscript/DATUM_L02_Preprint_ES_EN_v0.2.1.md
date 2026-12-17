# L02 — Representatividad del oxígeno de salida y mínimos espaciales en canales de trucha / Representativeness of outlet oxygen and spatial minima in trout raceways
**Ricardo Rubio Albacete · DATUM LAB** · 2026-12-17 · Preprint exploratorio v0.2.1 — difusión autorizada, sin validación de campo / release-authorized exploratory preprint, no field validation.

**ORCID:** [0009-0000-2425-584X](https://orcid.org/0009-0000-2425-584X) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (texto original / original manuscript).

## Español

### Resumen
Un medio acuático con mezcla incompleta puede presentar concentraciones locales inferiores a la media de salida. Se estudia un modelo estacionario de dos capas (E01) y se examinan mediciones horarias publicadas de entrada y salida de una granja de trucha arcoíris (E02). De 72 escenarios sintéticos a máxima resolución, 17 presentan salida mezclada >=5 mg/L junto con un mínimo local <5 mg/L. El contraste con 696 parejas de Royer permite describir diferencias entre extremos pero no observar mínimos interiores. Se demuestra una limitación matemática de representatividad dentro del modelo; no se valida la distribución espacial real ni se propone una consigna operacional.

### Método E01: balance simplificado
El modelo divide el caudal total Q=10 L/s en capas superior (65%) e inferior (35%), biomasa hipotética B=564 kg, entrada sintética C_in=8 mg/L. La demanda específica r toma 100,160,220 mg/kg/h; se distribuye entre capas (35% o 80% inferior), longitudinalmente uniforme o concentrada aguas arriba. Se ensayan tres niveles de mezcla y dos aportes sintéticos a mitad del canal. 72 combinaciones físicas en seis resoluciones (N=1,2,5,10,20,40; 432 configuraciones); no se estiman parámetros del metabolismo de peces. Modelo lineal de balance de masa por celda, no CFD, sin dinámica temporal ni reaireación.

Sea q_1 y q_2 el caudal de cada capa, m el intercambio por celda, c_j el OD de salida de la celda para cada capa, J_j la inyección y S_j su demanda (mg/s). Resolver simultáneamente:

    (q1 + m)c1 - m c2 = q1 c1_previa + J1 - S1
    -m c1 + (q2 + m)c2 = q2 c2_previa + J2 - S2

Al sumar ambas ecuaciones el intercambio se cancela. Para el canal completo, el balance total fija la salida mezclada de forma independiente de la distribución interna del consumo y mezcla:

    C_mix = C_in + A - B r / (3600 Q)

donde A es aporte equivalente en mg/L. Este cálculo está condicionado a los supuestos del modelo. El mismo valor medio de salida puede acompañar mínimos distintos, porque la concentración local depende de la distribución entre capas y de la mezcla. La variable de interés es C_mix - C_min, no un diagnóstico de hipoxia real.

### Método E02: observación de extremos
Fuente Edouard Royer (2022), Zenodo DOI 10.5281/zenodo.7309038. Se conservan originales y huellas; v0.2 exige 696 registros únicos de cada serie, cadencia de una hora y desfase constante de 18 s (IN +18 s frente a OUT). Se utiliza una clave derivada de hora nominal, sin corregir físicamente relojes ni asumir simultaneidad. No se ajusta E01 con estos datos; E02 es descripción independiente de extremos y carece de datos espaciales interiores.

### Resultados
E01: 72/72 escenarios físicamente no negativos en N40; 17/72 muestran salida >=5 y mínimo <5 mg/L; máxima diferencia de salida mezclada menos mínimo 4,4314 mg/L. Todas las diferencias N20–N40 del mínimo fueron <0,1 mg/L (máximo 0,021006 mg/L); máximo residuo relativo de balance 1,0318e-14. Son resultados de consistencia numérica y sensibilidad al escenario, no frecuencias de ocurrencia en granjas.

| E02 (mg/L) | Mínimo | Media | Máximo |
|---|---:|---:|---:|
| IN | 6,01 | 9,203046 | 10,20 |
| OUT | 6,16 | 9,536207 | 10,89 |
| IN − OUT | −3,69 | −0,333161 | 3,74 |

549 parejas OUT > IN, 141 IN > OUT, 6 iguales. No se puede deducir respiración neta ni causa a partir de diferencias de concentración sin balance con caudal, aportes, tránsito y validación de instrumentos. No se calcula mínimo interior.

### Comprobación matemática adicional (posterior al piloto)

Una recurrencia independiente y agregación SQLite reproduce 432 configuraciones y 2.952 valores de perfil, con diferencias máximas inferiores a 5e−12 mg/L frente al CSV redondeado. Con salida 5,553333 mg/L, el escenario de reparto inferior 35% tiene mínimo 5,553333 mg/L y el escenario equivalente de reparto inferior 80% tiene mínimo 1,121905 mg/L. Ambos con intercambio cero, aporte 1 mg/L, demanda uniforme 220 mg/kg/h. Refinar a 80 y 160 celdas conserva 17/72 escenarios. Es un contraejemplo idealizado, no magnitud de campo; la ubicación discreta de aporte cambia con la malla. Véase revisión técnica al final.

### Discusión y siguiente puerta científica
El modelo ilustra por qué una salida mezclada no identifica extremos espaciales. La evidencia externa de Royer es real, pero no aporta verdad de mínimos internos. Trujillo-Rogel et al. (2026) desarrollan un enfoque de respirometría in situ y CFD: su artículo indica que los datos se solicitan al autor correspondiente. No se ha adquirido ese conjunto. El contraste de campo requiere perfiles simultáneos a varias posiciones/profundidades, ubicación conocida, condiciones operativas y control instrumental; no estimar mínimos interiores a partir de dos extremos ni usar perfiles de otro modelo como si fuesen observaciones de campo. El umbral 5 mg/L es ilustrativo.

### Evidencias y reproducción
E01: `pilot/run.py`, protocolo, `pilot/L02_scenarios.csv`, manifiesto de huellas y auditoría; repetición determinista de la simulación original. E02: `royer/royer_exploratory_v02.py`, DOI y hashes en evidencia, ejecución local con comprobación Arrow/DuckDB registrada; la auditoría posterior verificó seis huellas y recalculó resultados CSV, no volvió a decodificar Parquet. El ZIP original no estuvo presente en la auditoría independiente. No se redistribuyen observaciones originales ni se utiliza información de empresas.

## English

### Abstract
Incomplete mixing may cause local concentrations below the mixed outlet. A steady two-layer synthetic model (E01) and published hourly rainbow trout inlet/outlet observations (E02) are examined separately. At finest resolution, 17 of 72 scenarios had mixed outlet >=5 mg/L while a local minimum was <5 mg/L. The model establishes a mathematical representativeness limitation, not field validation or an operational threshold.

### Methods
E01: Q=10 L/s split 65%/35%, hypothetical biomass 564 kg, synthetic inlet 8 mg/L, specific demand r=100/160/220 mg/kg/h, bottom demand share 35%/80%, uniform/upstream-concentrated demand, three exchange levels and two mid-channel oxygen addition scenarios; six numerical resolutions (432 configurations). Linear steady mass balances for both layers are shown above. Mixing terms cancel when summed, giving the overall mixed outlet C_in + A − B r/(3600 Q). Spatial minima depend on local demand distribution and exchange, whereas the mixed outlet follows the total balance. No CFD, time-dependent kinetics, atmospheric exchange or biological calibration.

E02: Royer dataset (2022), 696 unique pairs sampled at nominal hourly resolution, IN offset +18 seconds relative to OUT. Original timestamps retained; common nominal-hour key, not physical simultaneous measurement. Inlet/outlet only; not used to calibrate E01.

### Results
72/72 finest scenarios physically nonnegative. 17/72 mixed outlet >=5 with minimum <5 mg/L; maximum difference 4.4314 mg/L. All N20/N40 minimum differences <0.1 mg/L (maximum 0.021006), relative mass residual at most 1.0318e-14. These are scenario results, not prevalence estimates. Royer IN mean 9.203046, OUT mean 9.536207, difference −0.333161 mg/L (IN−OUT), ranges above; OUT higher in 549 pairs, IN higher in 141, 6 equal.

### Additional mathematical check (post hoc)
Independent recurrence and SQLite aggregation reproduce 432 configurations and 2,952 profile points within 5e−12 mg/L of rounded CSV outputs. Under zero exchange, 1 mg/L equivalent addition and uniform 220 mg/kg/h demand, 35% and 80% bottom demand share yield the same mixed outlet (5.553333 mg/L) but minima 5.553333 and 1.121905 mg/L. N80/N160 refinement retains 17/72 cases. Idealized counterexample, not a field magnitude; discrete injection position depends on mesh.

### Discussion
A mixed outlet does not identify spatial minima in the simplified model. Endpoint observations neither demonstrate nor refute actual spatial masking. Transit time, flow, supplementation, mixing and probe accuracy remain unknown for this calculation. Field validation needs spatially resolved simultaneous observations and operational/calibration evidence. Trujillo-Rogel et al. (2026) report relevant spatial research but their article states data available on reasonable request; no data acquired. The illustrative threshold is not an operating recommendation. Model extrapolation and data access are open scientific gates.

### Sources and reproducibility
- Royer, E. (2022). *Royer & Pastres, Kalman Filter applied to Oxygen estimation in Land-based Aquaculture*, Zenodo v1. [10.5281/zenodo.7309038](https://doi.org/10.5281/zenodo.7309038); related paper [10.1007/s10499-022-01028-w](https://doi.org/10.1007/s10499-022-01028-w).
- Trujillo-Rogel et al. (2026). *A Methodology for Evaluating the Distribution of Dissolved Oxygen in Aquaculture Ponds: An Approach Based on In Situ Respirometry and Computational Fluid Dynamics*. [10.3390/aquacj6010001](https://doi.org/10.3390/aquacj6010001).
- Frozen pilot protocol and evidence in `pilot/`; Royer v0.2 code, evidence and independent CSV audit in `royer/`. Original source ZIP not redistributed or supplied to the later reviewer. Source execution recorded Arrow/DuckDB equivalence; later audit verified all six file hashes and recalculated CSV predictions and summaries, but did not decode Parquet independently. No field validation; the original audit preceded publication authorization.


## Reproducción portátil / Portable reproduction

La variante `royer/royer_exploratory_portable.py` exige rutas explícitas para entrada y salida, sin cambiar cálculos, y la ejecución nueva registra su propia huella. La versión histórica v0.2 y su evidencia conservan sus hashes originales. / The portable runner requires explicit input and output paths; only CLI defaults changed, and new runs record their own code hash. Historical v0.2 and its evidence remain unchanged.

## Declaración editorial / Editorial statement

Trabajo exploratorio de DATUM LAB, con asistencia de IA en diseño, código, ejecución, revisión y redacción. El autor autorizó su difusión como preprint exploratorio el 17 de diciembre de 2026. No ha pasado revisión por pares ni aceptación científica de campo. No contiene datos empresariales privados; las observaciones originales de terceros no se incluyen en el documento. Texto original: CC BY 4.0; código: MIT. Los datos de terceros conservan sus propios derechos y no se redistribuyen. / AI assisted design, code, execution, review and drafting. The author authorized distribution as an exploratory preprint on 17 December 2026. Not peer-reviewed or scientifically accepted for field use. No private employer data; third-party observations are not included. Original manuscript: CC BY 4.0; code: MIT. Third-party data retain their own rights and are not redistributed.

---

## Anexo histórico / Historical appendix

El dictamen de revisión v0.2 se conserva sin alterar como evidencia del estado previo a la autorización de difusión. Las referencias a aprobación o licencia pendientes en ese dictamen son históricas, no el estado editorial de v0.2.1. No se modifican cálculos ni limitaciones. / The v0.2 review is preserved unchanged as evidence of pre-release status. Its pending authorization and licensing statements are historical, not the editorial status of v0.2.1. Calculations and scientific limitations are unchanged.

## L02 — Revisión crítica v0.2 / Critical review v0.2

17 de diciembre de 2026 · DATUM LAB · Revisión asistida por IA, no revisión por pares ni aprobación del autor. / AI-assisted review, neither peer review nor author approval.

## Español
- **Integridad numérica:** la recurrencia independiente en media ponderada M y diferencia D=C1−C2 se deduce sumando y restando los balances originales. Por celda, M cambia por aporte menos demanda/Q; D se actualiza mediante (D_anterior + S2/q2 − S1/q1)/(1+m(1/q1+1/q2)). Se recalcularon 432 configuraciones y 2.952 puntos de perfil, con diferencias máximas 4,94e−12 y 4,99e−12 mg/L respecto a CSV redondeado. La consulta SQL SQLite independiente confirma 17/72 escenarios y diferencia máxima 4,43142857143 mg/L. No equivale a una comparación independiente con datos de granja.
- **Contraejemplo:** a demanda 220 mg/kg/h, ubicación uniforme, intercambio cero y aporte equivalente 1 mg/L, el reparto inferior 35% produce salida y mínimo 5,553333 mg/L; el reparto inferior 80% produce la misma salida pero mínimo 1,121905 mg/L. La falta de mezcla es un escenario idealizado. No extrapolar las magnitudes a una instalación.
- **Sensibilidad posterior:** N80 y N160 mantienen 17/72; máxima diferencia N40→N80 0,010807 mg/L y N80→N160 0,005482 mg/L. La refinación no acredita exactitud en un continuo físico: la ubicación discreta de la inyección también cambia con la malla. No es ensayo preregistrado.
- **Originales:** se mantienen intactos E01/E02. E02 conserva la auditoría CSV, pero no se obtuvo durante esta fase el ZIP original de Royer ni se decodificó Parquet de forma independiente. La evidencia de extremos no valida un mínimo interior. El artículo espacial de Trujillo-Rogel et al. declara datos previa solicitud; no se han obtenido ni se ha contactado a sus autores.
- **Dictamen:** apto como candidato a preprint exploratorio matemático (no validación de campo). No se aprueba hipótesis cuantitativa de una granja, umbral operativo ni despliegue. Pendientes: verificación independiente del ZIP/Parquet, revisión de autoría/licencias y autorización explícita de difusión.

## English
Independent weighted-mean and layer-difference recurrence reproduced all 432 configurations and 2,952 profile points (maximum differences 4.94e−12 and 4.99e−12 mg/L against rounded outputs); SQLite independently checked 17/72 and maximum 4.43142857143 mg/L. The recurrence for difference is (D_previous + S2/q2 − S1/q1)/(1+m(1/q1+1/q2)). At 220 mg/kg/h, uniform demand, zero exchange and 1 mg/L equivalent addition, bottom demand shares 35% and 80% yield the same mixed outlet (5.553333 mg/L) but minima 5.553333 and 1.121905 mg/L. Idealized counterexample only. Post-hoc N80/N160 refinement retains 17/72; maximum changes 0.010807 and 0.005482 mg/L respectively. Discrete injection placement depends on mesh, so this is not physical validation or a continuum error bound. No original data or frozen calculations were altered. Royer original ZIP and independent Parquet decode remain unavailable; endpoint data cannot validate internal minima. Relevant spatial observations available on request have not been obtained; no author contacted. Eligible as an exploratory mathematical preprint candidate only; author approval, rights review and explicit release authorization remain pending.

## Reproducción / Reproduction
From repository root, run `python pilot/run.py --output-root .` (NumPy, pandas, matplotlib); use its NEW output directory in `python review/check_l02.py <new-run>/L02_scenarios.csv --profiles <new-run>/L02_profiles.csv`. The audit JSON in `review/` used the preserved original CSVs; expect numerical agreement, not necessarily identical file hashes across dependency versions. SQLite is an additional aggregate check, not an Arrow/DuckDB check. See `review/check_l02.json` and `review/REVIEW_MANIFEST.json`.

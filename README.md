# DATUM LAB — Oxygen distribution in rainbow trout raceways (L02)

**Zenodo · v0.2.3** [10.5281/zenodo.25421566](https://doi.org/10.5281/zenodo.25421566)

## Illustrated preprint v0.2.3 · 2026-12-18

[English PDF](manuscript/DATUM_L02_Article_EN_v0.2.3.pdf) · [PDF español](manuscript/DATUM_L02_Article_ES_v0.2.3.pdf) · [Suplemento / Supplement](manuscript/DATUM_L02_Supplement_ES_EN_v0.2.3.pdf)

Separate language editions. Exploratory, without field validation or peer review. Earlier editions below.

[Castellano](README.es.md)

**Author:** Ricardo Rubio Albacete · DATUM LAB · [ORCID](https://orcid.org/0009-0000-2425-584X)

## Exploratory preprint v0.2.1 — 2026-12-17

[Bilingual PDF](manuscript/DATUM_L02_Preprint_ES_EN_v0.2.1.pdf) · [Source manuscript](manuscript/DATUM_L02_Preprint_ES_EN_v0.2.1.md) · [Rights and release](publication/RIGHTS_AND_RELEASE.md) · [SHA-256 manifest](publication/PUBLICATION_MANIFEST.json).

Author authorized dissemination as an exploratory preprint on 2026-12-17. Not peer-reviewed or field-validated; not an operational recommendation. Original text CC BY 4.0; code MIT; third-party data retain their rights.

## Historical editorial candidate v0.2 (2026-12-17)

[Revised bilingual manuscript](manuscript/DATUM_L02_Candidate_ES_EN_v0.2.md) · [Critical review](review/REVIEW_ES_EN.md) · [Audit manifest](review/REVIEW_MANIFEST.json).

Independent recurrence confirms 432 configurations and 2,952 profile points; post-hoc N80/N160 refinement retains 17/72 scenarios. No field validation. Earlier pilot and external experiment outputs remain unchanged; this candidate supersedes prior editorial interpretations, not the frozen evidence. Historical candidate, superseded by v0.2.1 above.

## Research question and preliminary findings

Can mixed outlet DO conceal a spatial minimum? The **synthetic** steady two-layer pilot (L02-E01) tested 72 scenarios at six numerical resolutions (432 configurations). At 40 cells, 17/72 scenarios had a mixed outlet at least 5 mg/L and a local minimum below 5 mg/L. Maximum outlet minus minimum: 4.431 mg/L. All 72 N20/N40 differences in minimum were below 0.1 mg/L (maximum 0.02101); maximum relative mass-balance residual 1.032e-14. This is numerical consistency of a simplified model, not biological evidence. See [scenarios](pilot/L02_scenarios.csv) and [prior audit](pilot/audit_existing.json).

## External endpoint exploration (Royer E02)

29 days (3–31 July 2019), 696 nominal-hour pairs, no unmatched rows. IN timestamps have a constant +18 s relative to OUT; the original timestamps are preserved. No physical simultaneity or clock cause assumed.

| Dissolved oxygen (mg/L) | Minimum | Mean | Maximum |
|---|---:|---:|---:|
| Inlet | 6.01 | 9.203046 | 10.20 |
| Outlet | 6.16 | 9.536207 | 10.89 |
| Inlet - outlet | -3.69 | -0.333161 | 3.74 |

In 549 pairs outlet was higher, 141 lower, 6 equal. The observations concern two endpoints only. No interior measurements, flow-time alignment, mass transfer or independent respiration estimate; neither model calibration nor validation of a spatial minimum follows. The synthetic and observational exercises remain separate.

## Royer dataset: reproduction

For new runs, use the [portable variant](royer/royer_exploratory_portable.py) with required `--source` and `--output-root`. Historical script preserved for traceability; portable variant has not been rerun with the original ZIP.

Obtain the original ZIP from Edouard Royer (2022), *Royer & Pastres, Kalman Filter applied to Oxygen estimation in Land-based Aquaculture*, Zenodo v1: [10.5281/zenodo.7309038](https://doi.org/10.5281/zenodo.7309038) (published MD5 `f7571e6edc47bb8421205ce2161b0f20`; CC BY 4.0 as recorded in original provenance). Related paper [10.1007/s10499-022-01028-w](https://doi.org/10.1007/s10499-022-01028-w). The original ZIP, paired rows and individual forecasts are not redistributed here. The included summary is a DATUM LAB derivative, not the authors' original results.

Run in an environment with NumPy, pandas, pyarrow and DuckDB (normal Python, not optimized mode):

```bash
python royer/royer_exploratory_v02.py --source /path/to/royer.zip --output-root /path/to/existing-output-directory
python royer/audit_royer.py /path/to/generated-run-directory --code royer/royer_exploratory_v02.py
```

The exact v0.2 source code, including its legacy defaults, is preserved to match its recorded SHA-256; always specify paths explicitly. See [original execution evidence](royer/evidence.json), [independent CSV audit](royer/audit_royer.json) and [18 aggregate cases](royer/summary.csv). Original run on 2026-12-16 reported Arrow roundtrip and DuckDB bidirectional equality; independent review on 2026-12-17 verified all six CSV/Parquet file hashes and recalculated every prediction and metric from supplied CSVs (maximum prediction difference 4.88e-11 mg/L). Original ZIP not supplied to this review, Parquet not independently decoded here; original runtime package versions not in evidence; no claim of external reproducibility.

## Integrated manuscript and field-data gate

See the [bilingual exploratory manuscript](MANUSCRIPT_ES_EN.md), containing the synthetic model equations, its numerical results and the Royer endpoint comparison. A directly relevant spatial study (Trujillo-Rogel et al., 2026) reports data availability upon reasonable request; no spatial raw observations have been obtained. Field validation of the interior minimum remains pending.

## Reproduction and evidence

The frozen [joint synthetic pilot protocol](pilot/PROTOCOL_ES_EN.md), [sources](pilot/SOURCES_ES_EN.md), [code](pilot/run.py), and [execution manifest](pilot/evidence.json) are preserved. Run all three synthetic pilots together with `python pilot/run.py --output-root <existing-directory>` in an environment with NumPy, pandas and matplotlib. Arrow/DuckDB are used only if available. The original run reported deterministic repeat; hashes of all nine CSV tables and six figures were independently matched on 2026-12-17. This draft contains only the relevant summary/scenario tables; other artifacts can be regenerated; the full original archive remains in DATUM LAB. No employer data are used.

## Scientific status

Exploratory research only. No scientific acceptance, operational threshold, deployment or independent field validation is claimed. Release authorization applies only to the v0.2.1 exploratory preprint. Third-party sources retain their respective rights. Original software is covered by the repository MIT license.

[L01 — Biometric sampling](https://github.com/p0p1as71/datum-trout-biometric-sampling) · [L01 preprint](https://doi.org/10.5281/zenodo.25167461)

# Analysis protocol and data contract

> English translation of [`PROTOCOLO.md`](PROTOCOLO.md). If the two versions differ, the Spanish original prevails. Column names and category values are kept in Spanish because they are the literal values used in the data files and the code.

**Pre-specification date:** 25 September 2026, before the extraction of the pending theses.
**Scope:** modelling of previously published data. No primary data are collected and no animals are handled.

## 1. File structure and ownership

Each file has a single module that writes it. A module that needs a quantity computed by another reads it from that module's output; it does not recompute it.

```
datos/extraccion_seroprevalencia_canina_peru.csv   input of m1
datos/serrano2020_celdas.csv                        input of m2
salidas/m1_base_*                                   written by m1
salidas/m2_mult_*                                   written by m2 (reads salidas/m1_base_agrupada.csv)
```

## 2. Schema of the extraction file

Columns, in this order. They are not added, renamed or reordered without recording it in this protocol.

| column | type | values |
|---|---|---|
| `estudio` (study) | text | `Surname_YYYY` |
| `anio_publicacion` (publication year) | integer | YYYY |
| `anio_muestreo` (sampling year) | text | YYYY, `YYYY-YYYY` or `NR` |
| `region` | text | department, or comma-separated list |
| `localidad` (locality) | text | free |
| `macro_region` | categorical | `costa` (coast) · `sierra` (highlands) · `selva` (rainforest) · `multiregion` |
| `poblacion` (population) | categorical | `con dueno` (owned) · `callejero` (stray) · `albergue` (shelter) · `sospechosos clinicos` (clinical suspects) · `mixta` (mixed) · `NR` |
| `diseno` (design) | text | free, starting with the type |
| `corte_MAT` (MAT cut-off) | categorical | `1:50` · `1:100` · `1:200` · `1:400` · `NR` |
| `positivos` (positives) | integer or empty | empty = not extracted |
| `n` | integer | mandatory |
| `prevalencia_reportada` (reported prevalence) | decimal or empty | in %, as reported by the source |
| `fuente_verificada` (verified source) | text | citation, locator and access mode (abstract / full text); SHA-256 of the PDF when it was reviewed |
| `fecha_consulta` (date accessed) | date | YYYY-MM-DD |
| `incluir_base` (include in baseline) | categorical | `si` (yes) · `no` · `pendiente` (pending) · `sensibilidad` (sensitivity) |
| `nota` (note) | text | every inconsistency, in capitals at the start |
| `tipo_publicacion` (publication type) | categorical | `revisado por pares` (peer-reviewed) · `tesis` (thesis) · `informe tecnico` (technical report) · `NR` |

Content rules:

1. `positivos` and `n` are raw counts. If the source gives only a percentage, the count is reconstructed and checked to be an integer; if it is not, this is recorded.
2. `prevalencia_reportada` is the source's figure, even if it contradicts `positivos/n`. Both are kept and the discrepancy is recorded.
3. `incluir_base = pendiente` means located but not extracted. A pending row is never deleted: the search count is read from the file itself.
4. `incluir_base = sensibilidad`: the study does not enter the baseline because of non-population-based sampling (selection by clinical status or by human serological status), but it is added in sensitivity analyses, individually and jointly.
5. An excluded study has `incluir_base = no` and the reason in `nota`, starting with `EXCLUIDO:` (excluded).
6. Methodological reservations about a study (for example, lapsed vaccination assessed at 1:100; sex imbalance) are recorded in `nota` with the prefix `PINZAS` (caveats).

## 3. Pre-specified analysis plan (m1)

1. Logit transformation of each proportion; variance 1/x + 1/(n − x); continuity correction of +0.5 only if x = 0 or x = n.
2. Random effects; τ² by REML (main) and DerSimonian-Laird (sensitivity).
3. 95% CI of the pooled effect by Hartung-Knapp (t with k − 1 df, rescaled variance), without truncation; the normal CI is reported alongside. If in any analysis the Hartung-Knapp CI were narrower than the normal one, the truncated variant would be proposed as an amendment to this protocol.
4. 95% prediction interval (Riley et al. 2011), t with k − 2 df.
5. Heterogeneity: Q, I², τ², H.
6. Influence: sequential exclusion of each study.
7. Pre-specified subgroups: macro-region; publication type; MAT cut-off; population; sampling period (< 2015 / ≥ 2015). A subgroup is analysed only with ≥ 2 levels of ≥ 2 studies each; `NR` is not a level. Test by between-group Q with a common τ².
8. Sensitivity: individual and joint inclusion of the `sensibilidad` studies; exclusion of n < 10.
9. No funnel plot or Egger's test with k < 10.
10. No El Niño scenarios in m1.

## 4. Pre-specified analysis plan (m2)

1. Cells from Serrano-Martínez et al. 2020 (Tables 1–3). Each cell must reproduce its published PR; otherwise the program stops.
2. PR → OR conversion in the source population. Boundary: with p₂₀₁₄ = 16.7%, any PR > 6.00 yields a prevalence > 1.
3. Monte Carlo with 200,000 iterations and seed 20260925: PR lognormal fitted to the published CI; p₂₀₁₄ with a Jeffreys Beta. The fraction of impossible iterations and the distribution of the OR conditional on the admissible region are reported.
4. Scenario-based inference: the conditional OR is applied to the predictive distribution of m1 (read from `salidas/m1_base_agrupada.csv`, row `principal`/`REML`, with the predictive deviation derived from the prediction interval published by m1 and drawn with t on k − 2 df, the same law as that interval), not to its CI.
5. Sensitivity to the order in which the random variables are generated: reported.

## 5. Reproducibility

- Single seed: 20260925. Generator `numpy.random.default_rng`.
- Each program prints the seed, the input file and its SHA-256, and stops if the digest does not match `HASH_ESPERADO`. Whoever modifies a data file updates the constant and this protocol in the same change.
- Text outputs with explicit LF line endings and literal `/` in paths, comparable byte for byte across systems. Comparisons between environments are made by digest, never by size.
- PNG files are excluded from the digest comparison.
- A module is reproduced when it runs in two independent environments and its text outputs give the same SHA-256.

## 6. Handling an incompatible cell in the source

Table 2 of Serrano-Martínez et al. 2020 records 12 positives for 2015. Four checks internal to the article itself require 19: (a) the printed percentages (21.1% and 78.9%) with 71 negatives imply n = 90 and 19 positives; (b) Table 1 states n = 90 for 2015; (c) the column totals are 93 and 178 out of 271, which cannot be reached with 12; (d) the published bivariate PR, 1.27, results from (19/90)/(9/54). Editorial decision of 25 September 2026: the text cites the printed figure; the calculation uses 19. The cell is involved only in the validation; the transportability analysis does not depend on it.

## 7. Cross-verification

Each module was verified by independent reimplementation of the calculation, without access to the module's code: REML by bounded optimisation of the restricted likelihood against the program's fixed point; Monte Carlo rebuilt from the parameters printed in the header. Agreement to six decimal places in both cases. Log of issues resolved during development: erroneous application of a prevalence ratio as an odds ratio (corrected before the first output); m1→m2 interface with column names that had not been agreed (corrected; the names are recorded in section 1); reading of a source cell (section 6).

## 8. History

- 25-09-2026 — pre-specification; data contract; m2 reproduced in two environments.
- 25-09-2026 — m1 reproduced; cross-audit; m1→m2 interface corrected; schema amendments (`tipo_publicacion`, `sensibilidad`).
- 26-09-2026 — extraction closed (12 identified, 10 extracted, 8 in baseline, 2 in sensitivity, 1 excluded, 1 not extracted); m2 predictive draw with t on k − 2; version 1.0.

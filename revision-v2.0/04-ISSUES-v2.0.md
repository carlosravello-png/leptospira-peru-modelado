# Issues para el milestone v2.0 — leptospira-peru-modelado

Preparados el 4-dic-2026 a partir de la auditoría externa que pegó Carlos, verificada con cálculo propio (las cifras recalculadas van en cada issue). Ninguna corrección aplicada.
v1.1 = correcciones editoriales (issues #1–#13). v2.0 = método, datos y contenido clínico.
Etiquetas nuevas: `statistics`, `data`, `clinical`.

---

## 1. [v2.0] m2 Monte Carlo treats the PR and p2014 as independent and double-counts the 2014 variance
Labels: `statistics`, `code`, `manuscript`

**Where:** `src/m2_multiplicador.py` lines 206–208; abstract, §2.5, §3.5, Figure 2, Table 5.

**What the code does now**
```python
rp_s  = rng.lognormal(mu_rp, sd_rp, SORTEOS)
p14_s = rng.beta(x14 + 0.5, n14 - x14 + 0.5, SORTEOS)
p17_s = rp_s * p14_s
```
The adjusted PR already contains p̂2014 in its denominator, so log PR̂ and log p̂2014 are negatively correlated. Var(log p̂2014) = (1 − 9/54)/9 = 0.0926 is 81.6% of Var(log PR̂) = 0.1135 (SD 0.3369 from the published CI 1.61–6.03). Sampling them independently counts that variance twice.

**Evidence (recomputed on 4-dic-2026, 200,000 draws, seed 20260925)**

| | Independent (v1.0) | log p2017 independent of log p2014, Var(log p2017) = Var(log PR) − Var(log p2014) |
|---|---|---|
| Impossible draws (p2017 ≥ 1) | 6.73% | 0.0000% (z = 4.55) |
| Transportable OR, median (95% interval) | 5.14 (1.81–53.80) | 5.43 (2.13–14.35) |

The deterministic argument still holds: the published upper limit 6.03 exceeds 1/p2014 = 6.00. What changes is the 6.73% figure and the width of the OR interval.

**Proposal:** model the joint uncertainty (as above, or from the 2×2 cells with a delta-method / bivariate approach). Regenerate `salidas/m2_*`, Figure 2, Table 5, abstract and §3.5. Update `SHA256SUMS`.

---

## 2. [v2.0] m1 subgroup test uses the global tau2 instead of the residual tau2
Labels: `statistics`, `code`, `manuscript`

**Where:** `src/m1_base.py` (`tau2_comun = principal["tau2"]`); §2.4, §3.3, Table 3.

The between-group Q uses τ² = 0.857 from the unstratified model. The standard mixed-effects approach (meta-regression with a moderator; residual τ²; Knapp-Hartung F test) gives:

| Subgroup | v1.0 (global τ²) | Residual τ² | QM (p) | KH F (p) |
|---|---|---|---|---|
| Macro-region | Q 0.10 (0.756) | 1.013 | 0.09 (0.764) | F(1,6) 0.09 (0.769) |
| Publication type | Q 3.67 (0.055) | 0.453 | 6.29 (0.012) | F(1,6) 6.96 (0.039) |
| Sampling period | Q 5.65 (0.017) | 0.254 | 15.53 (0.0001) | F(1,4) 19.69 (0.011) |

The sentence in §3.3, «did not reach conventional significance», no longer holds. The result is fragile: if Rondón 2018 is coded as peer-reviewed (see the Rondón issue), QM = 1.05, p = 0.305.

**Proposal:** switch to the mixed-effects test and **declare it as a deviation from the protocol** («τ² común», 25-sep-2026), keeping the original result in a supplementary table.

---

## 3. [v2.0] Report the DL tau2 and prediction interval, and define I2
Labels: `statistics`, `manuscript`

§3.2 says that with DerSimonian-Laird «the estimate was identical (60.1%; HK CI 39.9–77.4)». True for the estimate and the CI, but τ² changes from 0.857 to 0.697 and the 95% PI from 11.8–94.4% to 14.4–93.1% (`salidas/m1_base_agrupada.csv`). I² = 93.9% is the Q-based I²; state it, or also report the REML-based value.

---

## 4. [v2.0] Table 5 mislabels marginal percentiles and calls a predictive interval a CI
Labels: `statistics`, `manuscript`

**Where:** Table 5, §3.5 (p. 8–9).

Column 4 is not the OR applied to column 3: in the code it is `np.percentile(pf, [2.5, 50, 97.5])`, the marginal percentiles of the full simulation, in which both the baseline and the OR vary. Placing them in rows labelled «lower limit of the 95% PI» misleads. The text calls 36.4–99.5% a «95% CI»; it is a predictive interval.

**Proposal:** relabel the table as «percentiles of the predictive distribution after an event». Add sensitivity runs with the coastal baseline (57.6%, PI 2.6–98.6) and the peer-reviewed baseline (37.3%).

---

## 5. [v2.0] Secular trend 2014–2016 confounds the 2017 effect
Labels: `statistics`, `manuscript`, `decision`

Serrano-Martínez 2020 (PDF, Table 2): 2016 already at 46.5% (adjusted PR 2.62) before the 2017 event. 2017 vs 2016: 18/26 (69.2%) vs 47/101 (46.5%), crude PR 1.49, Fisher p = 0.048, Yates χ² p = 0.065; ratio of adjusted PRs 3.11/2.62 = 1.19. §4.2 mentions the secular trend but does not quantify it. Using 2014 as the reference attributes the whole 2014–2016 rise to the event.

**Proposal:** add a sensitivity analysis with 2016 as the reference, quantify the trend in §4.2, and align the abstract and conclusions with the caution m2 writes in its own report (`salidas/m2_mult_resultados.md`): «que el OR de un año tipo Niño costero en perros sospechosos de Lima aplica a otra población en otro sitio. Eso no está demostrado por nada.»

---

## 6. [v2.0] Serrano 2020: adjusted CI for 2016 is asymmetric (possible typo)
Labels: `references`, `data`

Original PDF (Table 2): adjusted «2.62 1.39-4.29 0.003»; bivariate «2.79 1.48-5.26», which is symmetric on the log scale (geometric mean 2.79). The geometric mean of 1.39–4.29 is 2.44, not 2.62; an upper limit of 4.92 would give 2.615. **Hypothesis, not confirmed.** Cite as published and note it in Appendix B, or ask the authors. It does not enter the transportability analysis, but it matters for the issue on the 2014–2016 trend.

---

## 7. [v2.0] Serrano-Martínez 2020 is not among the identified studies
Labels: `data`, `decision`

Serrano 2020 (271 clinically suspect dogs in Lima, 2014–2017, 93/271) meets the same criteria as Siuce 2015, which is in the identified list and in the sensitivity analysis. It is used only for m2. Either list it among the identified studies (sensitivity, like Siuce) or state why not. Note: it uses a 1:400 cut-off for vaccinated dogs or dogs of unknown status.

---

## 8. [v2.0] §2.2 misreports which studies were read in full text
Labels: `data`, `manuscript`

§2.2 lists García 2016 as the only abstract-only thesis. The CSV `fuente_verificada` column shows that Atalaya 2023 («RENATI 2391792 (resumen)»), Rondón 2018 («ResearchGate (resumen)») and Siuce 2015 («resumen y metodos») were also read from abstracts. Fix the text, or obtain the full texts.

---

## 9. [v2.0] Rondón 2018: thesis or published article? Unresolved
Labels: `data`, `decision`

CSV note: «el dato numerico se leyo del resumen de una version publicada derivada (ResearchGate). Conciliar con la tesis cuando se abra». The coding changes the subgroup result (p 0.012 → 0.305). Locate the thesis (UAP) and the published version, and decide on the coding with the source in hand.

---

## 10. [v2.0] Céspedes 2004: 181/374 vs reported 52.2%
Labels: `data`

181/374 = 48.4%; the article reports 52.2%, and 181/347 = 52.16%. A possible 374/347 transposition, or 347 valid sera out of 374 sampled. Check the original full text before changing anything.

---

## 11. [v2.0] García 2016 cut-off described as «títulos mayores 1:100»
Labels: `data`

Coded as `1:100`. «Mayores» could mean > 1:100 (≥ 1:200). Note the ambiguity in the CSV and in Table 1, or confirm from the full text.

---

## 12. [v2.0] CSV values outside the protocol schema
Labels: `data`, `code`

`Salmon_2019`: `macro_region = mixta` (allowed: costa · sierra · selva · multiregion); `localidad = multiregion`. `Huerta_2013`: `poblacion = casos y controles` (not in the schema) and `fecha_consulta` empty. Fix, update `HASH_ESPERADO` and `SHA256SUMS`, and record the change in the protocol.

---

## 13. [v2.0] m1 output says it is not a final result
Labels: `data`, `code`

`salidas/m1_base_resultados.md`, line 9: «Pendientes: Romero_2014. Todo lo que sigue cambiara cuando entren. No es un resultado final.» Obtain Romero 2014 (UNP repository, login required), or close it as «located, not extracted» and change the wording.

---

## 14. [v2.0] Update the search to 2024–2026 and complete PRISMA 2020
Labels: `manuscript`, `decision`

Related to the v1.1 issue on the subtitle. The window is 2003–2023 while 2025 references are cited. Add search strings per database, the date of the last search, a PRISMA flow diagram and the checklist. Do not describe the protocol as prospectively registered: declare its date (25-sep-2026) as it is.

---

## 15. [v2.0] Formal risk-of-bias assessment and second reviewer
Labels: `manuscript`, `data`

The «PINZAS» notes do not replace a structured tool (e.g. the JBI checklist for prevalence studies). Add a risk-of-bias table. Screening and extraction by two independent reviewers, with discrepancies resolved, or declare single-reviewer extraction as a limitation.

---

## 16. [v2.0] Clinical: a single MAT titre does not show recent infection
Labels: `clinical`, `manuscript`

§4.4: MAT antibodies persist; one titre after flooding cannot separate recent from past exposure. Specify the criteria for recent infection (paired sera, high single titre in unvaccinated dogs, IgM, PCR) and the cross-reaction and paradoxical-reaction caveat for reading MAT by serogroup. **Each criterion needs a cited source before it is written.**

---

## 17. [v2.0] Clinical: vaccination recommendation and Varillal (serogroup Iquitos)
Labels: `clinical`, `manuscript`

The derived implication recommends vaccinating before El Niño. Varillal (*L. licerasiae*), the predominant serovar in coastal dogs according to the paper, is probably not covered by canine vaccines. **Verify the composition of the vaccines sold in Peru** before stating it, and qualify the recommendation.

---

## 18. [v2.0] Clinical: keeping the positive dog alive needs biosafety, treatment and named authorities
Labels: `clinical`, `manuscript`

§4.4 step 3 does not address urinary shedding, biosafety and PPE, antimicrobial treatment of carriers, or the practicalities in a disaster area. Step 4 should name the Peruvian bodies (e.g. SENASA, DIRESA/GERESA, CDC-MINSA). **Sources required for each point.**

---

## 19. [v2.0] §3.4: García 2016 is in the rainforest, not on the coast
Labels: `manuscript`

«…was unable to detect the predominant coastal serogroup»: García 2016 is in Madre de Dios. Rephrase so it applies to the rainforest (Varillal was first isolated in Iquitos).

---

## 20. [v2.0] §4.2: the thermal-mechanism sentence does not follow
Labels: `manuscript`

«…exclude temperature and humidity from the model because of collinearity with season, so the effect they measure is thermal in nature». Season absorbs the seasonal gradient; the year term captures the inter-annual anomaly. Rewrite.

---

## 21. [v2.0] Figures in the article are not produced by the repository code
Labels: `code`

The published Figures 1 and 2 (ES/EN/FR) come from a separate script (`figuras_i18n.py`, with absolute paths, in the private folder). Add a clean figure script to the repository.

---

## 22. [v2.0] Rounding: Pacheco 2015 56.2% vs 56.3%
Labels: `manuscript`, `code`

45/80 = 56.25%. Table 1 prints 56.3; `m1_base_resultados.md` prints 56.2 (Python rounds half to even). Use one rule.

---

## 23. [v2.0] Blinded version and preprint declaration for submission
Labels: `manuscript`, `decision`

For double-blind review: a version without names, CMVP, ORCID, footer DOI, contributions or ref. 23, and an anonymised data link. The cover letter declares the Zenodo preprint. Depends on the journal chosen (v1.1 issue on the target journal).

---

## 24. [v2.0] Merge the Derived implication section into the Discussion
Labels: `manuscript`

It repeats the last bullet of the Conclusions. Move it into the Discussion, with the vaccine caveat, and end on the Conclusions.

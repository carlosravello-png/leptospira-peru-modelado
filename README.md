# leptospira-peru-modelado

**English** · [Español](#español)

Reproducible modelling of *Leptospira* spp. seroprevalence in dogs in Peru (2003–2023) and transportability analysis of the effect of the 2017 coastal El Niño event.

| | |
|---|---|
| Article | Camacho García JY. *The free-roaming dog as a sentinel of human leptospirosis after the coastal El Niño event: an inference from the Peruvian evidence.* Zoovet Travel Technical Series, 2026. Preprint, v1.0. https://doi.org/10.5281/zenodo.23023822 |
| Code and data (this repository, archived) | Ravello Joo CE. *leptospira-peru-modelado* v1.0 [software]. Zenodo, 2026. https://doi.org/10.5281/zenodo.23024275 |
| Repository (working copy) | https://github.com/carlosravello-png/leptospira-peru-modelado |
| Organisation | Zoovet Travel, Peru · ROR [04wdf5p60](https://ror.org/04wdf5p60) |
| Authors | Jessica Ysabel Camacho García · ORCID [0009-0002-6837-5311](https://orcid.org/0009-0002-6837-5311) — Carlos Eduardo Ravello Joo · ORCID [0009-0007-5631-7436](https://orcid.org/0009-0007-5631-7436) |

The purpose of this repository is that anyone can reproduce every number in the article and verify it by cryptographic digest.

> **Revision in progress (v2.0).** An external audit of v1.0 is being addressed. The state of the work, the decisions taken and the open questions are in [`revision-v2.0/`](revision-v2.0/README.md). v1.0 below remains the archived version.

> **Language note.** The article is available in English, Spanish and French. The code, its comments, the file and column names and the generated reports are in Spanish, as originally written; they are not translated so that their digests stay identical to the archived version. The analysis protocol is available in both languages: [`PROTOCOL.md`](PROTOCOL.md) (English translation) and [`PROTOCOLO.md`](PROTOCOLO.md) (original, authoritative).

## Main results (from the article)

- 12 studies identified, 10 with extractable data, 8 in the baseline (n = 993 owned dogs).
- Pooled seroprevalence 60.1% (Hartung-Knapp 95% CI 39.9–77.4), I² = 93.9%, 95% prediction interval 11.8–94.4%. The Peruvian evidence does not support a single national estimate.
- The 2017 prevalence ratio from Lima (3.11; 95% CI 1.61–6.03) cannot be used as a point multiplier: 6.73% of plausible combinations give prevalences above one. Converted to an odds ratio and propagated by Monte Carlo, the effect is positive over the whole range (2.5th percentile 1.81; median 5.14).
- Scenario-based inference for free-roaming dogs in an endemic coastal area after a coastal El Niño year: at least 36.4% (conservative) and 89.4% (central) seropositive. These are inferred values, not measurements.

## Structure

```
datos/
  extraccion_seroprevalencia_canina_peru.csv   extraction of the 12 identified studies (schema in PROTOCOL.md §2)
  serrano2020_celdas.csv                        cells from Serrano-Martínez et al. 2020, Tables 1–3
src/
  m1_base.py           meta-analysis of proportions: REML, Hartung-Knapp, Riley prediction interval,
                       leave-one-out, subgroups, sensitivity analyses
  m2_multiplicador.py  PR → OR conversion, arithmetic boundary, Monte Carlo (200,000 iterations),
                       scenario-based inference
salidas/               outputs written by the programs; never edited by hand
manuscript/            the article as published on Zenodo (PDF) and its editable source (DOCX), EN · ES · FR
PROTOCOL.md            pre-specified analysis plan (25 Sep 2026), data contract and reproducibility rules (EN)
PROTOCOLO.md           the same, original Spanish version
SHA256SUMS             digests of the data, code, text outputs and published PDFs
requirements.txt       minimum versions (as archived in v1.0)
requirements-lock.txt  exact versions used by the automated check
CITATION.cff           how to cite this repository
CHANGELOG.md           version history
```

## How to reproduce

Requirements: Python ≥ 3.11.

```
pip install -r requirements-lock.txt      # or requirements.txt for minimum versions
python src/m1_base.py
python src/m2_multiplicador.py
```

Run both programs from the repository root, in that order (`m2` reads `salidas/m1_base_agrupada.csv`). Each program prints the seed (20260925), its input file and the file's SHA-256, and stops if the digest does not match the value declared in its `HASH_ESPERADO` constant.

## How to verify

Linux and macOS:

```
sha256sum -c SHA256SUMS
```

Windows (PowerShell), one file at a time:

```
Get-FileHash salidas\m1_base_resultados.md -Algorithm SHA256
```

Text outputs are written with LF line endings and `/` in paths, so they are byte-for-byte comparable across operating systems. The `.gitattributes` file stops Git from converting line endings on checkout, which would otherwise change the digests on Windows. PNG figures are excluded from the comparison because font rendering differs between systems.

Every push and pull request runs the GitHub Actions workflow [`reproduce.yml`](.github/workflows/reproduce.yml). It installs the locked versions, runs both modules from scratch and checks every digest in `SHA256SUMS`.

The text outputs have been reproduced with identical digests in three independent environments:

| Environment | Python | NumPy | pandas | SciPy | matplotlib |
|---|---|---|---|---|---|
| Windows 11 | 3.13.5 | 2.3.3 | 2.3.3 | 1.18.1 | 3.10.7 |
| Linux | 3.11.15 | 2.4.4 | 3.0.2 | 1.17.1 | 3.10.9 |
| Linux (4 Dec 2026) | 3.11.18 | 2.4.4 | 3.0.2 | 1.17.1 | 3.10.9 |

In addition, each module was checked by independent reimplementation of the calculation (REML by optimisation of the restricted likelihood against the fixed-point algorithm; Monte Carlo rebuilt from the printed parameters), with agreement to six decimal places.

## Primary sources

The source documents are not redistributed. Each one is identified in the `fuente_verificada` column of the extraction file by its locator (DOI, repository handle or RENATI/ALICIA record) and, where a PDF was reviewed, by its SHA-256. Serrano-Martínez et al. 2020: https://doi.org/10.15381/rivep.v31i4.19018.

## Archiving and versions

Long-term source code preservation (Software Heritage): [`swh:1:dir:41f258a8e61a5af40aabb2277bc0c2efd95aadf9`](https://archive.softwareheritage.org/swh:1:dir:41f258a8e61a5af40aabb2277bc0c2efd95aadf9;origin=https://github.com/carlosravello-png/leptospira-peru-modelado;visit=swh:1:snp:06660c61d7c72324ec6d0592289e76b7fdcbee6c;anchor=swh:1:rev:f1f82cc22bcd85aaef406f1c9f28fe268f3d1542)

GitHub is the working copy. Each release is archived on Zenodo as a new version of the same record, so all versions share the concept DOI [10.5281/zenodo.23024274](https://doi.org/10.5281/zenodo.23024274) and each has its own version DOI. Cite the DOI, not the GitHub URL.

## Development

Developed with the help of AI coding assistants. All logic was verified by independent reimplementation and reproduced in independent environments with identical results. Method decisions are recorded, with their dates, in the protocol.

## Licence

- Code (`src/`): MIT. See [`LICENSE`](LICENSE).
- Data (`datos/`), outputs (`salidas/`) and the article (`manuscript/`): CC BY 4.0. See [`LICENSE-DATA.md`](LICENSE-DATA.md). Reuse is allowed with attribution.

## How to cite

See [`CITATION.cff`](CITATION.cff). Suggested format:

> Ravello Joo CE. (2026). *leptospira-peru-modelado*: modelado reproducible de la seroprevalencia de *Leptospira* en perros del Perú y transportabilidad del efecto de El Niño costero (v1.0) [software]. Zenodo. https://doi.org/10.5281/zenodo.23024275

For the findings, cite the article: https://doi.org/10.5281/zenodo.23023822

---

## Español

Modelado reproducible de la seroprevalencia de *Leptospira* spp. en perros del Perú (2003–2023) y análisis de transportabilidad del efecto de El Niño costero de 2017.

| | |
|---|---|
| Artículo | Camacho García JY. *El perro de vida libre como centinela de leptospirosis humana tras el evento El Niño costero: inferencia a partir de la evidencia peruana.* Serie Técnica Zoovet Travel, 2026. Preprint, v1.0. https://doi.org/10.5281/zenodo.23023822 |
| Código y datos (este repositorio, archivado) | Ravello Joo CE. *leptospira-peru-modelado* v1.0 [software]. Zenodo, 2026. https://doi.org/10.5281/zenodo.23024275 |
| Repositorio (copia de trabajo) | https://github.com/carlosravello-png/leptospira-peru-modelado |
| Organización | Zoovet Travel, Perú · ROR [04wdf5p60](https://ror.org/04wdf5p60) |
| Autores | Jessica Ysabel Camacho García · ORCID [0009-0002-6837-5311](https://orcid.org/0009-0002-6837-5311) — Carlos Eduardo Ravello Joo · ORCID [0009-0007-5631-7436](https://orcid.org/0009-0007-5631-7436) |

El objetivo del repositorio es que cualquier persona pueda reproducir cada número del artículo y verificarlo por resumen criptográfico.

> **Revisión en curso (v2.0).** Se está atendiendo una auditoría externa de la v1.0. El estado del trabajo, las decisiones tomadas y las preguntas abiertas están en [`revision-v2.0/`](revision-v2.0/README.md). La v1.0 que se describe abajo sigue siendo la versión archivada.

> **Nota de idioma.** El artículo está en inglés, español y francés. El código, sus comentarios, los nombres de ficheros y columnas y los informes generados están en español, como se escribieron; no se traducen para que sus resúmenes sigan siendo idénticos a los de la versión archivada. El protocolo está en los dos idiomas: [`PROTOCOLO.md`](PROTOCOLO.md) (original, el que manda) y [`PROTOCOL.md`](PROTOCOL.md) (traducción al inglés).

## Resultados principales (del artículo)

- 12 estudios identificados, 10 con datos extraíbles y 8 en la línea de base (n = 993 perros con dueño).
- Seroprevalencia agrupada del 60,1 % (IC 95 % de Hartung-Knapp 39,9–77,4), I² = 93,9 %, intervalo de predicción del 95 % 11,8–94,4 %. La evidencia peruana no permite una cifra nacional única.
- La razón de prevalencias de 2017 en Lima (3,11; IC 95 % 1,61–6,03) no sirve como multiplicador puntual: el 6,73 % de las combinaciones plausibles da prevalencias mayores que uno. Convertida en *odds ratio* y propagada por Monte Carlo, el efecto es positivo en todo el rango (percentil 2,5 = 1,81; mediana 5,14).
- Inferencia por escenarios para perros de vida libre en una zona costera endémica tras un año de El Niño costero: al menos 36,4 % (conservador) y 89,4 % (central) seropositivos. Son valores inferidos, no medidos.

## Estructura

```
datos/
  extraccion_seroprevalencia_canina_peru.csv   extracción de los 12 estudios identificados (esquema en PROTOCOLO.md §2)
  serrano2020_celdas.csv                        celdas de Serrano-Martínez et al. 2020, cuadros 1–3
src/
  m1_base.py           metaanálisis de proporciones: REML, Hartung-Knapp, intervalo de predicción de Riley,
                       exclusión secuencial, subgrupos, sensibilidad
  m2_multiplicador.py  conversión RP → OR, frontera aritmética, Monte Carlo (200 000 iteraciones),
                       inferencia por escenarios
salidas/               generadas por los programas; no se editan a mano
manuscript/            el artículo tal como está publicado en Zenodo (PDF) y su fuente editable (DOCX), EN · ES · FR
PROTOCOLO.md           plan de análisis preespecificado (25-09-2026), contrato de datos y reglas de reproducibilidad
PROTOCOL.md            el mismo, traducido al inglés
SHA256SUMS             resúmenes de datos, código, salidas de texto y PDF publicados
requirements.txt       versiones mínimas (las archivadas en la v1.0)
requirements-lock.txt  versiones exactas que usa la comprobación automática
CITATION.cff           cómo citar este repositorio
CHANGELOG.md           historial de versiones
```

## Cómo reproducir

Requisitos: Python ≥ 3.11.

```
pip install -r requirements-lock.txt      # o requirements.txt para versiones mínimas
python src/m1_base.py
python src/m2_multiplicador.py
```

Los dos programas se ejecutan desde la raíz del repositorio, en ese orden (`m2` lee `salidas/m1_base_agrupada.csv`). Cada uno imprime la semilla (20260925), el fichero de entrada y su SHA-256, e interrumpe la ejecución si el resumen no coincide con el declarado en la constante `HASH_ESPERADO`.

## Cómo verificar

Linux y macOS:

```
sha256sum -c SHA256SUMS
```

Windows (PowerShell), fichero por fichero:

```
Get-FileHash salidas\m1_base_resultados.md -Algorithm SHA256
```

Las salidas de texto se escriben con salto de línea LF y rutas con `/`, de modo que son comparables byte a byte entre sistemas. El fichero `.gitattributes` impide que Git convierta los saltos de línea al descargar, lo que en Windows cambiaría los resúmenes. Las figuras PNG quedan fuera de la comparación porque el renderizado de fuentes difiere entre sistemas.

Cada *push* y cada *pull request* ejecutan el flujo de GitHub Actions [`reproduce.yml`](.github/workflows/reproduce.yml): instala las versiones fijadas, corre los dos módulos desde cero y comprueba todos los resúmenes de `SHA256SUMS`.

Las salidas de texto se han reproducido con resúmenes idénticos en tres entornos independientes:

| Entorno | Python | NumPy | pandas | SciPy | matplotlib |
|---|---|---|---|---|---|
| Windows 11 | 3.13.5 | 2.3.3 | 2.3.3 | 1.18.1 | 3.10.7 |
| Linux | 3.11.15 | 2.4.4 | 3.0.2 | 1.17.1 | 3.10.9 |
| Linux (4-12-2026) | 3.11.18 | 2.4.4 | 3.0.2 | 1.17.1 | 3.10.9 |

Además, cada módulo se verificó por reimplementación independiente del cálculo (REML por optimización de la verosimilitud restringida frente a punto fijo; Monte Carlo reconstruido a partir de los parámetros impresos), con coincidencia a seis decimales.

## Fuentes primarias

Los documentos fuente no se redistribuyen. Se identifican en la columna `fuente_verificada` del fichero de extracción con su localizador (DOI, handle de repositorio o registro RENATI/ALICIA) y, cuando se revisó un PDF, con su SHA-256. Serrano-Martínez et al. 2020: https://doi.org/10.15381/rivep.v31i4.19018.

## Archivo y versiones

Preservación permanente del código fuente (Software Heritage): [`swh:1:dir:41f258a8e61a5af40aabb2277bc0c2efd95aadf9`](https://archive.softwareheritage.org/swh:1:dir:41f258a8e61a5af40aabb2277bc0c2efd95aadf9;origin=https://github.com/carlosravello-png/leptospira-peru-modelado;visit=swh:1:snp:06660c61d7c72324ec6d0592289e76b7fdcbee6c;anchor=swh:1:rev:f1f82cc22bcd85aaef406f1c9f28fe268f3d1542)

GitHub es la copia de trabajo. Cada versión publicada se archiva en Zenodo como nueva versión del mismo registro, de modo que todas comparten el DOI de concepto [10.5281/zenodo.23024274](https://doi.org/10.5281/zenodo.23024274) y cada una tiene su DOI de versión. Se cita el DOI, no la URL de GitHub.

## Desarrollo

Desarrollado con herramientas de asistencia a la programación con IA. Toda la lógica se verificó por reimplementación independiente y se reprodujo en entornos independientes con resultados idénticos. Las decisiones de método constan, con su fecha, en el protocolo.

## Licencia

- Código (`src/`): MIT. Véase [`LICENSE`](LICENSE).
- Datos (`datos/`), salidas (`salidas/`) y artículo (`manuscript/`): CC BY 4.0. Véase [`LICENSE-DATA.md`](LICENSE-DATA.md). Pueden reutilizarse citando la fuente.

## Cómo citar

Véase [`CITATION.cff`](CITATION.cff). Formato sugerido:

> Ravello Joo CE. (2026). *leptospira-peru-modelado*: modelado reproducible de la seroprevalencia de *Leptospira* en perros del Perú y transportabilidad del efecto de El Niño costero (v1.0) [software]. Zenodo. https://doi.org/10.5281/zenodo.23024275

Para los hallazgos, cite el artículo: https://doi.org/10.5281/zenodo.23023822

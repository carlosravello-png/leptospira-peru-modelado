# Búsqueda exploratoria — Claude in Chrome (4-dic-2026)

> **Búsqueda exploratoria, no preespecificada.** Se hizo antes de escribir la estrategia (`01-ESTRATEGIA-PRISMA-2026-12-04.md`). Gemini repitió las mismas cadenas el mismo día, conociendo estos resultados, así que no cuenta como búsqueda independiente. La búsqueda formal se repetirá según la estrategia, y de esa salen el diagrama PRISMA y los conteos. Las verificaciones posteriores en la fuente original están en `03-CIERRE-DATOS-v2.0-2026-12-04.md`: Carlos Erazo 2023 es 48/55, no 82,3 %, y Céspedes 2003 (Manu) es un estudio que esta búsqueda pasó por alto.

Objetivo: estudios de seroprevalencia de *Leptospira* en perros del Perú, publicados entre 2003 y 2026. Se cruza con los 12 estudios ya identificados en la v1.0.
Todas las búsquedas: 4-dic-2026, desde Chrome. Cribado por título y resumen, hecho por una sola persona (Claude); falta la confirmación de un segundo revisor.

## Registro por base

| Base | Cadena exacta | Registros | Pertinentes nuevos |
|---|---|---|---|
| PubMed (E-utilities) | `(leptospir*[tiab] OR Leptospirosis[mh] OR Leptospira[mh]) AND (Peru[tiab] OR Peruvian[tiab] OR Peru[mh]) AND 2003:2026[dp]` | 65 | 0 (el único canino es Salmon-Mulanovich 2019, ya incluido) |
| Europe PMC | `TITLE_ABS:(leptospir*) AND TITLE_ABS:(dog OR dogs OR canine OR canines OR perro OR perros OR canino OR caninos OR canes) AND TITLE_ABS:(Peru OR Perú OR peruvian OR peruana OR peruano) AND PUB_YEAR:[2003 TO 2026]` | 2 | 0 |
| OpenAlex | `title_and_abstract.search: (leptospira OR leptospirosis OR leptospiras) AND (dog OR dogs OR canine OR canines OR perro OR perros OR canino OR caninos OR canes) AND (Peru OR Perú OR peruvian OR peruana OR peruano OR Lima OR Piura OR Iquitos OR Loreto)`, filtro `publication_year:2003-2026` | 34 | 2 (ver abajo) |
| SciELO (search.scielo.org) | `leptospir* AND (perro* OR canin* OR canes OR dog*) AND (peru* OR perú)` | 17 | 0 (el artículo de Corosha 2023 también sale aquí) |
| LILACS / BVS (pesquisa.bvsalud.org) | `leptospir* AND (perro* OR canin* OR canes OR dog*) AND (peru* OR perú)` | 136 (60 de MEDLINE, 76 de otras bases) | 0 por título |
| ALICIA (CONCYTEC), tesis | 7 búsquedas: «leptospira perros» 14, «leptospira caninos» 9, «leptospira canes» 3, «leptospirosis canina» 5, «leptospira canis familiaris» 2, «leptospira perro» 14, «leptospirosis perros» 16 | 24 únicos | 2 (ver abajo) |
| Crossref | `query.bibliographic`: «leptospira perros Peru», «… caninos …», «… canes …», «leptospira dogs Peru»; desde 2003 | 4 × 40 | 0 peruanos (México, Colombia, Ecuador) |

Sin buscar: Google Scholar (control anti-bots), RENATI, repositorios de cada universidad, RIVEP y RPMESP en sus propios sitios.

## Hallazgos nuevos

**A incluir (a decidir con Carlos y Jessica):**
1. **Modesto Vela JE. 2025.** Tesis de bachiller, UNMSM. «Frecuencia de anticuerpos contra Leptospira spp. en perros domésticos como potenciales centinelas de salud en comunidades nativas del Parque Nacional del Manu (PNM)». https://hdl.handle.net/20.500.12672/27554 (asesora: Quevedo Urday MJ). Resumen: MAT en el INS, «serorreactividad de 88.64% (39/44)»; Sejroe 30/44, Iquitos 27/44, Icterohaemorrhagiae 27/44, Canicola 15/44. Perros con dueño, selva. Corte sin confirmar.
2. **Wong Rojas CA. 2024.** Tesis de bachiller, UNMSM. «Seroprevalencia de Leptospira spp. en perros de un albergue en el distrito de Pachacamac en Lima – Perú». https://hdl.handle.net/20.500.12672/23788 (asesor: Siuce Moreno JJ). Resumen: «86 muestras … MAT con 20 serovares … títulos ≥ 1/100 … seroprevalencia del 79.07%» (= 68/86); Iquitos 38/86. Población de albergue: ¿base o sensibilidad?

**Cambia un estudio ya incluido:**
3. **Carlos N, Rondón Vario K, Montoya Pazos N, Castillo H, Puray Chávez N, Cornejo Fernández FM. 2023.** «Canes domésticos como reservorio de Leptospira spp y Toxoplasma gondii en una comunidad campesina del Bosque nuboso del noreste de Perú». Rev Inv Vet Perú 34(4). doi:10.15381/rivep.v34i4.24606. Resumen: Corosha, 55 muestras MAT, «seroprevalencia de Leptospira spp fue de 82.3%», río 94.9% frente a 68.8%. **Es la versión publicada de Rondón 2018**, la que el CSV citaba vía ResearchGate. Resuelve el issue de Rondón: pasa a «revisado por pares» con esta referencia. El 82.3% de 55 sigue sin dar un número entero (el CSV usa 45).

**Candidato a sensibilidad (sospechosos clínicos, como Siuce):**
4. **Gutiérrez García KC. 2014.** Tesis, UPCH. «Detección de anticuerpos para serogrupos de Leptospira spp. mediante el Test de Microaglutinación (MAT) en pacientes caninos con diagnóstico clínico presuntivo…». http://repositorio.upch.edu.pe/handle/upch/1101. Resumen: «18.2% (6/33)», MAT en el IMT Alexander von Humboldt.

**Excluidos, con motivo:**
- Díaz Ortiz RG. 2019. Tesis, UPCH (hdl 20.500.12866/6686): qPCR en orina, 15% de leptospiruria en perros de Belén, Iquitos. No es MAT; útil para la discusión (eliminación renal).
- Quevedo Urday M. 2018. Tesis, UNMSM: perros de Távara Pasapera, 45/80, la misma muestra que Pacheco 2015. Duplicado.
- Bárcena Flores LF. 2018. Tesis, UNALM: personas de Santa Clara, Iquitos. Útil para la discusión: contacto con perros OR = 11.273.
- Estudio sueco de la SLU, 2013 («Leptospirosis in dogs in Lima»): seguimiento clínico antes y después del tratamiento, no prevalencia.
- Clínica 2021, casos clínicos 2023, Ayacucho 2024 (personas), Cuba: fuera de criterio.

## Pendiente
- Leer el texto completo de los nuevos (corte del MAT, año de muestreo, diseño).
- Segundo revisor.
- Las búsquedas de Gemini, para unirlas y quitar duplicados.
- Google Scholar, RENATI y los repositorios de cada universidad.

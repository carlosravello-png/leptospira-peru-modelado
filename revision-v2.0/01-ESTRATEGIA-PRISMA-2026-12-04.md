# Estrategia de revisión sistemática — art20 leptospira (v2.0)

**Fecha de redacción:** 4 de diciembre de 2026
**Estado:** borrador. **La sección 5 queda sustituida por `03-CIERRE-DATOS-v2.0-2026-12-04.md` §3.5** (cribado por duplicado: Carlos y un segundo revisor por definir). Además, falta la aprobación de los autores (Jessica Y. Camacho García y Víctor J. Camacho Paz). Hasta entonces no se congela el CSV ni se recalcula nada.
**Alcance:** sustituye la búsqueda de la v1.0, que usó Santana 2025 como índice y no fue sistemática (manuscrito §2.2).

> **Declaración de orden.** Esta estrategia se redactó el 4-dic-2026, **después** de una búsqueda exploratoria hecha ese mismo día. No se presenta como preespecificada respecto a esa búsqueda: así se declara en Métodos. Antes de cerrar el CSV v2.0 la búsqueda se vuelve a correr ajustada a este documento (punto 10).

---

## 1. Pregunta (formato de prevalencia: Condición · Contexto · Población)

- **Condición:** anticuerpos contra *Leptospira* spp. detectados por prueba de microaglutinación (MAT).
- **Contexto:** Perú; estudios publicados o depositados entre 2003 y 2026.
- **Población:** perros (*Canis lupus familiaris*).
- **Medida:** seroprevalencia (positivos / examinados) a partir de conteos crudos.

## 2. Criterios de elegibilidad

**Inclusión (cualquier rama):** diseño transversal o serie con denominador; perros en el Perú; diagnóstico por MAT; conteos crudos extraíbles (positivos y total), o un porcentaje que permita reconstruir un conteo entero.

**Línea de base:** además de lo anterior, población canina **no seleccionada** por estado clínico del perro, por estado serológico o clínico de personas, ni institucionalizada; y **texto completo verificado** (regla 3.1).

**Solo sensibilidad:**
- sospechosos clínicos (perros remitidos por clínica o laboratorio);
- hogares elegidos por el estado clínico o serológico de personas;
- población institucionalizada (albergues);
- estudios que cumplen todo salvo el texto completo (solo resumen).

**Exclusión:** casos y controles; series sin denominador; diagnóstico solo por PCR, qPCR o cultivo (útiles para la Discusión, no para la prevalencia); duplicados de la misma muestra (se conserva la versión más completa); estudios fuera del Perú; otras especies.

## 3. Regla de calidad — aplica a TODOS los estudios, tesis y artículos por igual

1. **Texto completo obligatorio para entrar en la línea de base.** Si solo hay resumen, el estudio va a sensibilidad.
2. **Ficha de seis puntos, leída a texto completo:**
   1. corte del MAT y fracción de positivos en la dilución mínima (1:100 frente a ≥ 1:400);
   2. estado vacunal y si se excluyeron perros vacunados o con vacuna vencida;
   3. si el panel incluye Varillal (serogrupo Iquitos);
   4. laboratorio (INS o universidad);
   5. diseño del muestreo (censo, aleatorio o conveniencia) y balance de la muestra;
   6. **año real de muestreo**, distinto del año de sustentación o publicación.
3. **Cuadre aritmético tabla por tabla.** Toda incoherencia se anota junto al dato; si la fuente se contradice, se cita la cifra impresa y se calcula con la que el propio documento exige, mostrando los controles (precedentes: Serrano 2015, Céspedes 2004, Carlos Erazo 2023).
4. **Riesgo de sesgo con la lista JBI para estudios de prevalencia, igual para todos.** Sustituye las notas «PINZAS», que en la v1.0 solo se aplicaban a las tesis.
5. **Sensibilidades preespecificadas:** (a) solo artículos revisados por pares; (b) solo estudios con texto completo verificado; (c) exclusión de n < 10 (heredada de la v1.0); (d) inclusión individual y conjunta de los estudios de la rama de sensibilidad.

## 4. Fuentes y cadenas (búsqueda consolidada del 4-dic-2026)

Se declara como **una sola búsqueda**: las dos ejecuciones (Claude y Gemini) usaron las mismas cadenas en PubMed, Europe PMC y SciELO, y la segunda conocía los resultados de la primera. No son búsquedas independientes.

| Fuente | Cadena | Registros |
|---|---|---|
| PubMed | `(leptospir*[tiab] OR Leptospirosis[mh] OR Leptospira[mh]) AND (Peru[tiab] OR Peruvian[tiab] OR Peru[mh]) AND 2003:2026[dp]` | 65 |
| Europe PMC | `TITLE_ABS:(leptospir*) AND TITLE_ABS:(dog OR dogs OR canine OR canines OR perro OR perros OR canino OR caninos OR canes) AND TITLE_ABS:(Peru OR Perú OR peruvian OR peruana OR peruano) AND PUB_YEAR:[2003 TO 2026]` | 2 |
| SciELO | `leptospir* AND (perro* OR canin* OR canes OR dog*) AND (peru* OR perú)` | 17 |
| LILACS / BVS | misma cadena que SciELO | 136 (60 MEDLINE, 76 otras) |
| OpenAlex | `title_and_abstract.search` leptospira/leptospirosis × perro/dog/canino × Perú y ciudades; 2003–2026 | 34 |
| Crossref | `query.bibliographic` × 4 variantes; desde 2003 | 4 × 40 |
| ALICIA (CONCYTEC) | «leptospira perros», «leptospira caninos», «leptospira canes», «leptospirosis canina», «leptospira canis familiaris», «leptospira perro», «leptospirosis perros» | 24 únicos |
| Repositorio UPCH | `leptospira` | 55 |

**No obtenibles el 4-dic-2026:** RENATI (desafío anti-bot), repositorio UAP (HTTP 500), Google Scholar (control anti-bots). **No buscados:** repositorios de cada universidad salvo UPCH; los sitios propios de RIVEP y RPMESP. Se declaran como limitación.

## 5. Cribado y extracción

- **Cribado y extracción por duplicado:** Jessica y Carlos, cada uno por separado y sin ver el trabajo del otro. Se registra el acuerdo (número de discrepancias, y kappa si procede) y cómo se resolvió cada desacuerdo.
- **Capa de verificación con IA:** dos herramientas (Claude y Gemini) hacen la ficha de cada PDF a ciegas una de la otra. En Métodos se declara como extracción asistida por IA, cotejada y verificada por los autores. **No sustituye** a la extracción humana por duplicado.
- **Autoría:** si Carlos actúa como segundo revisor, esa es una contribución intelectual que entra en la decisión de autoría (pendiente).

## 6. Verificado en fuente primaria el 4-dic-2026

| Estudio | Dato | Fuente y cómo se verificó | Estado |
|---|---|---|---|
| Céspedes 2004 (RPMESP 21(2):62–70) | **181/347 = 52,2 %**. El texto dice 374; la Tabla 5 (p. 68) suma 153 + 47 + 92 + 55 = 347, y solo 347 da 52,2 %. Muestreo oct-2001, corte ≥ 1:100 | SciELO HTML (texto) y PDF (Tabla 5, extracción de texto; el visor no permitió verla en pantalla) | Confirmado. Se cita 374 y se calcula con 347 |
| Carlos Erazo et al. 2023 (RIVEP 34(4):e24606), antes «Rondón 2018» | **48/55 = 87,3 %**. El texto imprime «82.3% (48/55)» y las conclusiones, 83,3 %. Con los subgrupos por acceso al río (94,9 % y 68,8 %), la única combinación posible es 37/39 + 11/16 = 48. Agosto 2018, corte ≥ 1:100, 6 serovares sin Varillal, MAT en UNMSM, muestreo por conveniencia | SciELO HTML, texto completo | Confirmado. Pasa a revisado por pares |
| Céspedes et al. 2003 (RPMESP 20(4):180–185), Manu | **18/27 = 66,7 %**. Corte 1:200; un perro por vivienda de personas con fiebre; por localidad 3/3 + 8/11 + 3/5 + 4/8 = 18/27 | SciELO HTML, texto completo | Confirmado. **Sensibilidad** (hogares condicionados al estado clínico humano). Estudio nuevo; faltaba en la búsqueda de Claude |
| Salmón-Mulanovich 2019 (PMC6553916) | 44/53 = 83,0 % (Tabla 6, sin columna de sitio). Leptospira se estudió solo en Puerto Maldonado y Tumbes, y los animales vienen de «un sitio» por patógeno. El texto apunta a Puerto Maldonado, pero no lo afirma en una frase explícita | PMC, texto completo | «multiregion» es incorrecto. El sitio es **probable, no confirmado** |
| Atalaya Ruiz 2023 (UNMSM, hdl 20.500.12672/19376) | 65/104 = 62,50 %; Iquitos 59/104, Icterohaemorrhagiae 13/104, Canicola 12/104, Hurstbridge 11/104 | Resumen en Cybertesis | Conteos confirmados. **Febrero 2021 y «104 de 159»: sin confirmar** hasta leer el PDF |

## 7. Clasificación provisional (no congelada)

**Candidatos a línea de base**, sujetos a la regla 3:
Céspedes 2004 (181/347) · Céspedes 2007 (67/241) · Sacsaquispe 2003 (1/3) · Carlos Erazo 2023 (48/55) · Pacheco 2015 (45/80) · Baldoceda 2019 (93/106) · Atalaya 2023 (65/104, pendiente del PDF) · Modesto Vela 2025 (39/44, pendiente del PDF).

**Rama de sensibilidad:**
- Hogares condicionados a personas: Salmón-Mulanovich 2019 (44/53) y Céspedes 2003 (18/27).
- Albergue: Wong Rojas 2024 (68/86, pendiente del PDF; posible título vacunal si vacunan al ingreso).
- Sospechosos clínicos: Siuce 2015 (177/305), Gutiérrez García 2014 (6/33) y Serrano-Martínez 2020 (93/271; además alimenta m2).
- Solo resumen: García 2016 (17/30), por la regla 3.1, mientras el repositorio UAP siga caído.

**No recuperado:** Romero 2014 (UNP, tras autenticación). **Excluidos:** Huerta 2013 (casos y controles); Díaz Ortiz 2019 y Eca Avila 2018 (qPCR en orina); Sedano 2016 (qPCR); Quevedo 2018 (misma muestra que Pacheco 2015); Siuce 2014 (tesis original de Siuce 2015); Bárcena 2018 (personas); Centeno 2023 (sin denominador); Santana 2025 (revisión de alcance); estudios fuera del Perú y de otras especies.

## 8. Decisiones pendientes (Jessica y Carlos)

1. Aprobar este documento: criterios, regla de seis puntos y sensibilidades.
2. Wong Rojas 2024: ¿se confirma la rama de sensibilidad?
3. Serrano-Martínez 2020: ¿entra en la rama de sensibilidad del metaanálisis además de alimentar m2?
4. Modesto Vela 2025: entra en la base solo si su PDF supera la regla 3.
5. Autoría (punto 5).

## 9. Pendientes de verificación

- PDFs de Atalaya 2023, Modesto Vela 2025, Wong Rojas 2024 y Gutiérrez García 2014: ficha de seis puntos, cuadre aritmético y JBI, con extracción a ciegas en dos herramientas.
- Salmón 2019: la frase que fije el sitio de muestreo animal.
- Huerta 2013: las páginas (Gemini da 24(1):111–117; el CSV, 24:102–107).
- Ref. 22: autores y páginas (Gemini propone Fernandez C, Lubar AA, Vinetz JM, Matthias MA, 2018, pp. 275–280; sin verificar).
- Sacsaquispe 2003: páginas (Gemini da 20(1):39–40; sin verificar).

## 10. Orden de trabajo

1. Aprobación de este documento.
2. Nueva ejecución de la búsqueda ajustada a la sección 4, con fecha, para el diagrama de flujo PRISMA.
3. Cribado por duplicado (Jessica y Carlos).
4. Auditoría de los PDFs pendientes (sección 9).
5. CSV v2.0 congelado, con tabla JBI y hash actualizado en `HASH_ESPERADO` y en el protocolo en el mismo cambio.
6. Recién entonces se corrigen m1 (τ² intragrupo en Q entre grupos; I² coherente con REML) y m2 (covarianza entre log RP y log p2014; rotulación de la Tabla 5). Carlos corre los scripts.

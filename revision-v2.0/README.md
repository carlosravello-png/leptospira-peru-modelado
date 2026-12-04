# Revisión v2.0 — estado del trabajo

**English summary.** Working folder for version 2.0. It records an external audit of v1.0 carried out on 4 December 2026, the corrected and verified data, the decisions taken and the open questions. **Nothing in `datos/`, `src/` or `salidas/` has changed yet**: v1.0 remains the archived, reproducible version. These documents are in Spanish.

---

Esta carpeta existe para que cualquier persona o IA que llegue al proyecto sepa en qué punto está **sin empezar de cero**. Los datos, el código y las salidas de la v1.0 **no se han tocado**. Lo que hay aquí es el expediente de la revisión.

## Qué leer y en qué orden

| # | Archivo | Para qué |
|---|---|---|
| 1 | Este README | Estado, decisiones y pendientes |
| 2 | `03-CIERRE-DATOS-v2.0-2026-12-04.md` | **El documento que manda.** Fichas de las tesis leídas, matriz de estudios v2.0, enmiendas propuestas al protocolo, orden para retomar |
| 3 | `01-ESTRATEGIA-PRISMA-2026-12-04.md` | Pregunta, criterios de elegibilidad, regla de calidad, fuentes y cadenas de búsqueda |
| 4 | `02-BUSQUEDA-EXPLORATORIA-2026-12-04.md` | Registro de la búsqueda exploratoria (no preespecificada) |
| 5 | `04-ISSUES-v2.0.md` | Texto de los 24 issues de método y datos, con las cifras recalculadas |
| 6 | `Revision-art20-preguntas-autores-2026-12-04.pdf` | Documento enviado a los autores con 13 preguntas, sobre todo clínicas y de enfoque |

## Roles

- **Dra. Jessica Y. Camacho García:** autora principal y de correspondencia. Lo médico-veterinario, el enfoque, la Discusión y las conclusiones.
- **Dr. Víctor J. Camacho Paz:** coautor. Interpretación y revisión desde la vigilancia de zoonosis.
- **Carlos E. Ravello Joo:** curaduría de datos (búsqueda y verificación de fuentes, extracción, CSV, código, reproducibilidad). **No interviene en la parte médico-veterinaria.** Figura en Contribuciones. Es quien corre los scripts y genera los hashes.
- Herramientas de IA (Claude, Gemini): extracción y verificación asistidas. Todo dato se comprobó en la fuente original y se declara así en Métodos.

## Decisiones tomadas (4-dic-2026)

1. **PRISMA 2020 completo** (opción b del issue v1.1 #5). Estrategia escrita; la búsqueda formal se repite según ella.
2. **Una sola búsqueda consolidada.** Las ejecuciones de Claude y Gemini no son independientes.
3. **Regla de calidad igual para tesis y artículos:** texto completo obligatorio para entrar en el cálculo principal; ficha de 6 puntos; evaluación JBI de prevalencia.
4. **Datos corregidos en la fuente original:**
   - **Céspedes 2004:** 181/347 (la Tabla 5, p. 68, suma 347; el texto dice 374). Se cita 374 y se calcula con 347.
   - **Rondón 2018 → Carlos Erazo et al. 2023** (RIVEP 34(4):e24606, doi:10.15381/rivep.v34i4.24606): 48/55 = 87,3 %, muestreo de agosto de 2018, revisado por pares. El texto imprime 82,3 %; los subgrupos por acceso al río solo cuadran con 48.
   - **Salmón-Mulanovich 2019:** no es multirregión; los perros vienen de un solo sitio, probablemente Puerto Maldonado (sin confirmar en el texto).
5. **Matriz v2.0 acordada, no congelada:** 8 estudios en el cálculo principal (n = 980) y 7 en el análisis de control. Ver `03-…` §2.
6. **Estudios nuevos:** Céspedes 2003 (Manu, 18/27) y Wong Rojas 2024 (albergue, 68/86) van al control; Modesto Vela 2025 (Manu, 39/44) entra en el cálculo principal; Gutiérrez García 2014 (6/33, sin texto completo) va al control.
7. **Las enmiendas al protocolo** van en una sección nueva («Enmienda v2.0») debajo del original del 25-09-2026, con la fecha real en que se escriban y declarando que los autores conocían los resultados de la v1.0.

## Pendiente, en orden

1. **Respuestas de los autores** al PDF de preguntas, en especial si El Niño sigue como tesis central o pasa a análisis exploratorio.
2. **Enmienda v2.0 fechada** en `PROTOCOLO.md` y `PROTOCOL.md`.
3. **Búsqueda formal** según la estrategia, y diagrama PRISMA.
4. **Cribado por duplicado:** Carlos y un segundo revisor por definir.
5. **CSV v2.0 congelado**, con `HASH_ESPERADO` y `SHA256SUMS` actualizados en el mismo commit.
6. **m1 corregido.** m2 solo después de decidir el enfoque de El Niño.
7. Manuscrito v2.0 y archivo de la nueva versión en Zenodo.

## Estado de los issues (4-dic-2026)

Ninguno está cerrado: se cierran con el commit que aplica la corrección. La numeración de la v2.0 es la de `04-ISSUES-v2.0.md`.

| Estado | Issues |
|---|---|
| Resueltos en evidencia, falta aplicarlos | v2.0 #9 (Rondón), #10 (Céspedes 347), #8 (lectura por resumen), #7 (Serrano al control); v1.1 #3 (salvo García 2016) |
| Decididos, falta aplicarlos | v1.1 #11 (statsmodels); v2.0 #12 (esquema del CSV) |
| En curso | v1.1 #5 y v2.0 #14 (PRISMA); v2.0 #15 (riesgo de sesgo) |
| Esperan a los autores | v2.0 #5 (tendencia 2014–2016, enfoque de El Niño), #16–#18 (clínicos); v1.1 #9 (autoría) |
| Sin empezar | v2.0 #1–#4, #6, #11, #13, #19–#24; v1.1 #1, #2, #4, #6–#8, #10, #12, #13 |

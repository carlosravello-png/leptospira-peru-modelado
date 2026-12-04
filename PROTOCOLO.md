# Protocolo de análisis y contrato de datos

**Fecha de preespecificación:** 25 de septiembre de 2026, con anterioridad a la extracción de las tesis pendientes.
**Alcance:** modelado sobre datos ya publicados. No se recogen datos primarios ni se manipulan animales.

## 1. Estructura y propiedad de los ficheros

Cada fichero tiene un único módulo que lo escribe. Un módulo que necesite una cantidad calculada por otro la lee de su salida; no la recalcula.

```
datos/extraccion_seroprevalencia_canina_peru.csv   entrada de m1
datos/serrano2020_celdas.csv                        entrada de m2
salidas/m1_base_*                                   escritas por m1
salidas/m2_mult_*                                   escritas por m2 (lee salidas/m1_base_agrupada.csv)
```

## 2. Esquema del fichero de extracción

Columnas, en este orden. No se añaden, renombran ni reordenan sin dejar constancia en este protocolo.

| columna | tipo | valores |
|---|---|---|
| `estudio` | texto | `Apellido_AAAA` |
| `anio_publicacion` | entero | AAAA |
| `anio_muestreo` | texto | AAAA, `AAAA-AAAA` o `NR` |
| `region` | texto | departamento, o lista separada por comas |
| `localidad` | texto | libre |
| `macro_region` | categórica | `costa` · `sierra` · `selva` · `multiregion` |
| `poblacion` | categórica | `con dueno` · `callejero` · `albergue` · `sospechosos clinicos` · `mixta` · `NR` |
| `diseno` | texto | libre, empezando por el tipo |
| `corte_MAT` | categórica | `1:50` · `1:100` · `1:200` · `1:400` · `NR` |
| `positivos` | entero o vacío | vacío = no extraído |
| `n` | entero | obligatorio |
| `prevalencia_reportada` | decimal o vacío | en %, tal como la reporta la fuente |
| `fuente_verificada` | texto | cita, localizador y modo de acceso (resumen / texto completo); SHA-256 del PDF cuando se revisó |
| `fecha_consulta` | fecha | AAAA-MM-DD |
| `incluir_base` | categórica | `si` · `no` · `pendiente` · `sensibilidad` |
| `nota` | texto | toda inconsistencia, en mayúsculas al inicio |
| `tipo_publicacion` | categórica | `revisado por pares` · `tesis` · `informe tecnico` · `NR` |

Reglas de contenido:

1. `positivos` y `n` son conteos crudos. Si la fuente solo da un porcentaje, se reconstruye el conteo y se comprueba que da entero; si no da entero, se anota.
2. `prevalencia_reportada` es la cifra de la fuente, aunque contradiga `positivos/n`. Las dos conviven y la discrepancia se anota.
3. `incluir_base = pendiente` significa localizado pero no extraído. Nunca se borra una fila pendiente: el recuento de la búsqueda se lee del propio fichero.
4. `incluir_base = sensibilidad`: el estudio no entra en la línea de base por muestreo no poblacional (selección por estado clínico o por estado serológico humano), pero se agrega en análisis de sensibilidad, uno a uno y conjuntamente.
5. Un estudio excluido lleva `incluir_base = no` y el motivo en `nota`, empezando por `EXCLUIDO:`.
6. Las reservas metodológicas sobre un estudio (por ejemplo, vacunación vencida evaluada a 1:100; desequilibrio de sexos) se consignan en `nota` con el prefijo `PINZAS`.

## 3. Plan de análisis preespecificado (m1)

1. Transformación logit de cada proporción; varianza 1/x + 1/(n − x); corrección de continuidad +0,5 solo si x = 0 o x = n.
2. Efectos aleatorios; τ² por REML (principal) y DerSimonian-Laird (sensibilidad).
3. IC 95 % del efecto agrupado por Hartung-Knapp (t con k − 1 gl, varianza reescalada), sin truncamiento; se reporta el IC normal al lado. Si en algún análisis el IC de Hartung-Knapp resultara más estrecho que el normal, se plantearía la variante truncada como enmienda a este protocolo.
4. Intervalo de predicción del 95 % (Riley et al. 2011), t con k − 2 gl.
5. Heterogeneidad: Q, I², τ², H.
6. Influencia: exclusión secuencial de cada estudio.
7. Subgrupos preespecificados: macrorregión; tipo de publicación; corte del MAT; población; periodo de muestreo (< 2015 / ≥ 2015). Un subgrupo se analiza solo con ≥ 2 niveles de ≥ 2 estudios; `NR` no es un nivel. Contraste por Q entre grupos con τ² común.
8. Sensibilidad: inclusión individual y conjunta de los estudios `sensibilidad`; exclusión de n < 10.
9. Sin gráfico de embudo ni prueba de Egger con k < 10.
10. Sin escenarios de El Niño en m1.

## 4. Plan de análisis preespecificado (m2)

1. Celdas de Serrano-Martínez et al. 2020 (cuadros 1–3). Cada celda debe reproducir su RP publicada; de lo contrario el programa se interrumpe.
2. Conversión RP → OR en la población de origen. Frontera: con p₂₀₁₄ = 16,7 %, toda RP > 6,00 produce una prevalencia > 1.
3. Monte Carlo con 200 000 iteraciones y semilla 20260925: RP lognormal ajustada al IC publicado; p₂₀₁₄ con Beta de Jeffreys. Se reporta la fracción de iteraciones imposibles y la distribución del OR condicional a la región admisible.
4. Inferencia por escenarios: el OR condicional se aplica a la distribución predictiva de m1 (leída de `salidas/m1_base_agrupada.csv`, fila `principal`/`REML`, con la desviación predictiva derivada del intervalo de predicción publicado por m1 y sorteada con t de k − 2 gl, la misma ley de ese intervalo), no a su IC.
5. Sensibilidad al orden de generación de las variables aleatorias: se reporta.

## 5. Reproducibilidad

- Semilla única: 20260925. Generador `numpy.random.default_rng`.
- Cada programa imprime semilla, fichero de entrada y SHA-256, y se interrumpe si el resumen no coincide con `HASH_ESPERADO`. Quien modifique un fichero de datos actualiza la constante y este protocolo en el mismo cambio.
- Salidas de texto con salto de línea LF explícito y rutas con `/` literal, comparables byte a byte entre sistemas. Las comparaciones entre entornos se hacen por hash, nunca por tamaño.
- Los PNG quedan fuera de la comparación por hash.
- Un módulo está reproducido cuando corre en dos entornos independientes y sus salidas de texto dan el mismo SHA-256.

## 6. Tratamiento de una celda incompatible en la fuente

El cuadro 2 de Serrano-Martínez et al. 2020 consigna 12 positivos para 2015. Cuatro controles internos al propio artículo requieren 19: (a) los porcentajes impresos (21,1 % y 78,9 %) con 71 negativos implican n = 90 y 19 positivos; (b) el cuadro 1 declara n = 90 para 2015; (c) los totales de columna son 93 y 178 sobre 271, que con 12 no se alcanzan; (d) la RP bivariada publicada, 1,27, resulta de (19/90)/(9/54). Decisión editorial del 25 de septiembre de 2026: en el texto se cita la cifra impresa; en el cálculo se emplea 19. La celda interviene solo en la validación; el análisis de transportabilidad no depende de ella.

## 7. Verificación cruzada

Cada módulo fue verificado por reimplementación independiente del cálculo, sin acceso al código del módulo: REML por optimización acotada de la verosimilitud restringida frente al punto fijo del programa; Monte Carlo reconstruido a partir de los parámetros impresos en la cabecera. Coincidencia a seis decimales en ambos casos. Registro de incidencias resueltas durante el desarrollo: aplicación errónea de una razón de prevalencias como *odds ratio* (corregida antes de la primera salida); interfaz m1→m2 con nombres de columna no acordados (corregida; los nombres constan en la sección 1); lectura de una celda de la fuente (sección 6).

## 8. Historial

- 25-09-2026 — preespecificación; contrato de datos; m2 reproducido en dos entornos.
- 25-09-2026 — m1 reproducido; auditoría cruzada; corrección de la interfaz m1→m2; enmiendas al esquema (`tipo_publicacion`, `sensibilidad`).
- 26-09-2026 — extracción cerrada (12 identificados, 10 extraídos, 8 en base, 2 en sensibilidad, 1 excluido, 1 no extraído); predictiva de m2 con t de k − 2; versión 1.0.

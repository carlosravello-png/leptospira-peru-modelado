# m2 — multiplicador (Serrano-Martínez 2020)

Semilla `20260925` · 200,000 sorteos · entrada `datos/serrano2020_celdas.csv` · sha256 `4add776474228163`

**Fuente primaria.** Serrano-Martinez E, Burga C C, Hinostroza M E, Zuniga F R. 2020. Influencia de las estaciones climaticas en la presencia de leptospirosis canina en el norte y centro de Lima, Peru. Rev Inv Vet Peru 31(4): e19018. DOI `10.15381/rivep.v31i4.19018`. Consultada el 2026-09-25: PDF editorial, Cuadros 1, 2 y 3 leidos directamente.

## Veredicto

**NO UTILIZABLE como multiplicador puntual.** IC95% del OR = 1.81 – 53.80 (razón 29.8), con **6.73 % de sorteos aritméticamente imposibles**. La mediana 5.14 es una **mediana condicional**: se calcula solo sobre los sorteos posibles.

## Celdas de origen

| estrato | pos/n | p | RP calculada | RP publicada |
|---|---|---|---|---|
| 2015 | 19/90 | 21.1 % | 1.27 | 1.27 |
| 2016 | 47/101 | 46.5 % | 2.79 | 2.79 |
| 2017 | 18/26 | 69.2 % | 4.15 | 4.15 |
| primavera-verano | 59/132 | 44.7 % | 1.83 | 1.83 |

Referencias: 2014 = 9/54 (16.7 %); otoño-invierno = 34/139.

## Conversión

- RP cruda 4.15 · OR crudo 11.25
- RP ajustada 3.11 → p2017 implicada 51.8 % → **OR implicado 5.38**
- Frontera: con p2014 = 16.7 %, cualquier RP > 6.00 da p > 1. El límite superior publicado es 6.03.

## Monte Carlo

| percentil | OR |
|---|---|
| 2,5 | 1.81 |
| 25 | 3.40 |
| 50 | 5.14 |
| 75 | 8.70 |
| 90 | 16.95 |
| 95 | 29.63 |
| 97,5 | 53.80 |
| 99 | 128.10 |

## Supuestos del transporte y sus límites

Tres cosas que este módulo hace y que sus datos no sostienen del todo. Ninguna cambia el veredicto; las tres tienen que viajar con él.

1. **La conversión mezcla dos cuadros.** Toma la RP *ajustada* del Cuadro 3 y la aplica sobre la base *cruda* de 2014 del Cuadro 2. Una RP ajustada se aplica, en rigor, a la prevalencia esperada bajo el modelo, no a la observada. Es una aproximación, es la única posible con lo publicado, y se declara como tal.
2. **La mediana es condicional.** Descartar los sorteos con p ≥ 1 condiciona la distribución del OR a la región posible. Reportar la fracción imposible es correcto; llamar «mediana» a secas a la mediana de lo que queda, no. Es 5.14 **condicional a la región [0,1)**.
3. **Que el IC publicado cruce la frontera no es un error de Serrano.** Es una propiedad conocida de la regresión de Poisson con errores estándar robustos, que no respeta el límite [0,1] de una prevalencia; un modelo log-binomial habría acotado el intervalo. El desbordamiento mide la incompatibilidad entre ese estimador y el transporte que queremos hacer, no un fallo de los autores.

**Sensibilidad al orden de sorteo.** Este módulo sortea la RP y después p2014: 6.73 % imposibles, mediana 5.14. Con el orden inverso, mismo modelo y misma semilla: 6.78 % y 5.15. Si un día los decimales cambian, mírese el orden antes que la versión de NumPy.

## La cifra de 2015: se cita el 12, se calcula con 19

Decisión editorial (25-09-2026): en el texto se cita lo que Serrano imprime; en el cálculo entra la cifra que su propio cuadro exige. El detalle vive aquí.

**Estrato `2015`.** ERRATA CITADA. Se cita el 12 y se calcula con 19. Serrano et al. 2020 imprimen 12 positivos para 2015 en su Cuadro 2. Esa cifra no es compatible con el resto de su propio cuadro, asi que aqui el calculo usa 19 y el 12 se cita tal como esta publicado. Por que 19, con cuatro controles internos al articulo: (a) el mismo Cuadro 2 imprime 21.1 y 78.9 por ciento con 71 negativos, y 71/0.789 = 90, cuyo 21.1 por ciento es 19; (b) el Cuadro 1 declara n = 90 para 2015; (c) los totales de columna son 93 positivos y 178 negativos sobre 271 perros, y con 12 los positivos por ano suman 86 y los perros 264; (d) la RP bivariada publicada 1.27 sale de (19/90)/(9/54) = 1.267, mientras que 12/83 daria 0.87. Decision editorial del 25-09-2026: se cita la cifra impresa y se calcula con la que el cuadro exige.


## Avisos que viajan con el dato

- 2017 son **18 positivos sobre 26 perros**.
- `2014`: verificado por pdf_editorial. Categoria de referencia del modelo. Cuadro 2 imprime 9 (16.7) y 45 (83.3); Cuadro 1 declara n=54.
- `2015`: verificado por pdf_editorial. Ver la sección de errata.
- `2016`: verificado por pdf_editorial. Cuadro 2 imprime 47 (46.5) y 54 (53.5).
- `2017`: verificado por pdf_editorial. ANO DEL NINO COSTERO. Solo 26 perros. Cuadro 2 imprime 18 (69.3) y 8 (30.7).
- `primavera-verano`: verificado por pdf_editorial. Cuadro 2 imprime 59 (44.7) y 73 (55.3).
- `otono-invierno`: verificado por pdf_editorial. Categoria de referencia del modelo. Cuadro 2 imprime 34 (24.5) y 105 (75.5).
- La población de Serrano son perros clínicamente sospechosos remitidos a laboratorio: la RP por año mezcla exposición real con cambios en quién se muestrea.
- El mecanismo de Lima es térmico y de humedad (los autores retiran temperatura y humedad del modelo por colinealidad con la estación). El de Trujillo es hídrico.

## Anexo — transporte a un sitio nuevo

La base de partida es la **distribución predictiva** de m1, no su intervalo de confianza: el sitio al que se transporta no es ninguno de los estudios agrupados. La `sd` predictiva se lee del intervalo de predicción que publica m1 (regla 1.6, no se recalcula) y los sorteos usan t de k−2 gl, la misma ley de ese intervalo; el control `sqrt(tau² + se²)` da 0.9907 frente a 0.9907 leído.

| cantidad | mediana | IC95 % |
|---|---|---|
| base predictiva en sitio nuevo | 60.1 % | 11.9 – 94.4 |
| tras un año tipo Niño costero | 89.4 % | 36.4 – 99.5 |

**63 puntos porcentuales de ancho.** El resultado se reporta con su intervalo completo: acota un rango y una dirección, no afirma un valor puntual.

Hereda los tres supuestos de la sección anterior, y uno más: que el OR de un año tipo Niño costero en perros sospechosos de Lima aplica a otra población en otro sitio. Eso no está demostrado por nada.

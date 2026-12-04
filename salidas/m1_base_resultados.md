# m1 - base: seroprevalencia canina peruana (publicaciones 2003-2023; muestreos 1999-2019 (2 sin fecha))

Entrada `datos/extraccion_seroprevalencia_canina_peru.csv` - sha256 `cefd58f97640be1b` - preespecificacion 2026-09-25 - sin sorteos

## Recuento de la busqueda (leido del CSV)

identificados 12 - extraidos 10 - incluidos en la base 8 - solo sensibilidad 2 - excluidos 1 - pendientes 1

**Pendientes:** Romero_2014. Todo lo que sigue cambiara cuando entren. No es un resultado final.

## Veredicto

**La evidencia incluida NO se agrega en una cifra utilizable.** I2 = 93.9%, tau2 = 0.857, intervalo de prediccion 11.8-94.4%, y la agrupada se mueve entre 54.3% y 65.6% al quitar un solo estudio. La cifra agrupada se reporta como demostracion de heterogeneidad, no como estimacion (contrato 2.2 y 2.3).

## Estudios incluidos

| estudio | region | poblacion | corte | pos/n | p % | peso REML % | cc |
|---|---|---|---|---|---|---|---|
| Cespedes_2004 | Ucayali | con dueno | 1:100 | 181/374 | 48.4 | 14.4 |  |
| Cespedes_2007 | Lima | con dueno | 1:100 | 67/241 | 27.8 | 14.2 |  |
| Atalaya_2023 | Lambayeque | con dueno | 1:100 | 65/104 | 62.5 | 13.9 |  |
| Rondon_2018 | Amazonas | con dueno | NR | 45/55 | 81.8 | 12.7 |  |
| Sacsaquispe_2003 | Piura | con dueno | 1:100 | 1/3 | 33.3 | 5.3 |  |
| Baldoceda_2019 | Lima | con dueno | 1:100 | 93/106 | 87.7 | 13.2 |  |
| Garcia_2016 | Madre de Dios | con dueno | 1:100 | 17/30 | 56.7 | 12.6 |  |
| Pacheco_2015 | Piura | con dueno | 1:100 | 45/80 | 56.2 | 13.7 |  |

cc = correccion de continuidad aplicada (solo x=0 o x=n). Prevalencia cruda de la suma: 51.8%.

Los anos del titulo son de publicacion; los de muestreo van en la columna del CSV y son los que importan para un articulo cuyo eje es el clima en el tiempo.

**Sobre el estudio mas pequeno.** Sacsaquispe_2003 tiene n=3 y recibe el 5.3% del peso. Es lo que hace un modelo de efectos aleatorios cuando tau2 (0.857) es grande frente a la varianza muestral de cada estudio: los pesos 1/(v_i+tau2) se aplanan y un estudio diminuto pesa casi como uno grande. No es un error; es la razon por la que la sensibilidad n>=10 se reporta al lado.

## Efecto agrupado

- REML + Hartung-Knapp (principal): k=8, n=993: p=60.1% (IC95% HK 39.9-77.4; IC normal 43.0-75.0); IP95% 11.8-94.4; tau2=0.857, I2=93.9%, Q=115.56 (gl 7, p=0.000)
- DerSimonian-Laird (sensibilidad): k=8, n=993: p=60.1% (IC95% HK 39.9-77.4; IC normal 44.5-73.9); IP95% 14.4-93.1; tau2=0.697, I2=93.9%, Q=115.56 (gl 7, p=0.000)

El IC normal se muestra al lado del HK para que se vea cuanto subestima con k pequeno. HK puro, sin max(1, .): en ningun analisis el HK sale mas estrecho que el normal.

## Influencia (leave-one-out, REML/HK)

| sin estudio | k | p % | IC95 HK % | IP95 % | I2 % |
|---|---|---|---|---|---|
| Cespedes_2004 | 7 | 61.9 | 38.2-81.1 | 9.4-96.2 | 94.8 |
| Cespedes_2007 | 7 | 65.6 | 46.7-80.5 | 19.0-93.9 | 89.6 |
| Atalaya_2023 | 7 | 59.6 | 35.5-79.9 | 8.1-96.1 | 94.5 |
| Rondon_2018 | 7 | 56.2 | 34.9-75.4 | 9.7-93.9 | 93.8 |
| Sacsaquispe_2003 | 7 | 61.6 | 39.4-79.8 | 10.6-95.6 | 94.8 |
| Baldoceda_2019 | 7 | 54.3 | 36.4-71.2 | 13.4-90.2 | 91.3 |
| Garcia_2016 | 7 | 60.5 | 36.5-80.3 | 8.6-96.1 | 94.8 |
| Pacheco_2015 | 7 | 60.6 | 36.5-80.5 | 8.5-96.2 | 94.7 |

## Subgrupos preespecificados

| subgrupo | estado | Q_between | p |
|---|---|---|---|
| macrorregion | corre | 0.10 | 0.756 |
| tipo de publicacion | corre | 3.67 | 0.055 |
| corte MAT | no se corre |  |  |
| poblacion | no se corre |  |  |
| periodo de muestreo | corre | 5.65 | 0.017 |

- macrorregion: costa: k=5, n=534: p=57.6% (IC95% HK 24.3-85.2; IC normal 32.2-79.6); IP95% 2.6-98.6; tau2=1.236, I2=95.8%, Q=95.70 (gl 4, p=0.000)
- macrorregion: selva: k=3, n=459: p=63.1% (IC95% HK 18.0-93.0; IC normal 40.1-81.3); IP95% 0.0-100.0; tau2=0.596, I2=89.4%, Q=18.79 (gl 2, p=0.000)
- tipo de publicacion: tesis: k=5, n=375: p=70.9% (IC95% HK 47.9-86.5; IC normal 55.1-82.8); IP95% 15.8-96.9; tau2=0.526, I2=86.5%, Q=29.55 (gl 4, p=0.000)
- tipo de publicacion: revisado por pares: k=3, n=618: p=37.3% (IC95% HK 13.9-68.8; IC normal 21.9-55.8); IP95% 0.0-100.0; tau2=0.304, I2=92.1%, Q=25.32 (gl 2, p=0.000)
- periodo de muestreo: <2015: k=4, n=698: p=42.7% (IC95% HK 22.8-65.3; IC normal 28.1-58.7); IP95% 4.3-92.6; tau2=0.320, I2=90.6%, Q=31.99 (gl 3, p=0.000)
- periodo de muestreo: >=2015: k=2, n=161: p=85.5% (IC95% HK 24.3-99.1; IC normal 79.0-90.2); IP95% nd-nd; tau2=0.003, I2=2.3%, Q=1.02 (gl 1, p=0.312)

Regla: un subgrupo solo corre con >=2 niveles de >=2 estudios. Con k=8 la mayoria no corre y se declara.

## Sensibilidad

- sensibilidad: + Siuce_2015: k=9, n=1298: p=59.8% (IC95% HK 42.6-75.0; IC normal 45.0-73.1); IP95% 14.9-92.7; tau2=0.727, I2=93.4%, Q=121.10 (gl 8, p=0.000)
- sensibilidad: + Salmon_2019: k=9, n=1046: p=63.2% (IC95% HK 44.4-78.7; IC normal 47.0-76.9); IP95% 13.9-94.8; tau2=0.883, I2=94.0%, Q=133.58 (gl 8, p=0.000)
- sensibilidad: + todos los de sensibilidad: k=10, n=1351: p=62.6% (IC95% HK 46.2-76.6; IC normal 48.3-75.0); IP95% 16.5-93.4; tau2=0.769, I2=93.5%, Q=137.44 (gl 9, p=0.000)
- sensibilidad: solo n>=10: k=7, n=990: p=61.6% (IC95% HK 39.4-79.8; IC normal 43.7-76.8); IP95% 10.6-95.6; tau2=0.890, I2=94.8%, Q=115.23 (gl 6, p=0.000)
- Funnel plot y prueba de Egger: no se hacen con k<10. Declarado, no omitido.

## Lo que este modulo NO hace

- No estima una seroprevalencia nacional (2.2).
- No proyecta escenarios de El Nino (2.3: los escenarios del modelo original no van).
- No usa en la base los estudios marcados `sensibilidad` (muestreo no poblacional): Siuce_2015, Salmon_2019.
- No usa Huerta 2013: caso-control.

## Avisos que viajan con el dato

- `Cespedes_2004`: INCONSISTENCIA EN LA FUENTE: 181 positivos sobre 374 canes = 48.4%, pero el articulo reporta 52.2%. Santana 2025 codifica n=181 (error: 181 son los positivos). Se usa 181/374 y se marca.
- `Siuce_2015`: SENSIBILIDAD, no base: perros con diagnostico presuntivo de leptospirosis remitidos por clinicas. Sesgo de seleccion hacia enfermos.
- `Rondon_2018`: 82.3% de 55 no da entero (45/55=81.8%; 46/55=83.6%). Se usa 45 y se marca. Perros con acceso al rio 94.9% vs sin acceso 68.8% (p<0.05). tipo_publicacion=tesis porque Santana 2025 la lista como tesis UAP; el dato numerico se leyo del resumen de una version publicada derivada (ResearchGate). Conciliar con la tesis cuando se abra.
- `Baldoceda_2019`: Texto completo: 93/106 confirmado, aritmetica interna cuadra (61+45=106; 93+13=106). MAT en el INS, panel de 24 serogrupos con Varillal, corte >=1:100. Anio de muestreo 2019 INFERIDO ('verano del presente anio', acta 19-11-2019). PINZAS: entraron perros con vacunacion vencida >1 anio evaluados a 1:100 (Serrano usa 1:400 para ese caso); 77 de 133 reacciones estan en 1:100 y solo 19 en >=1:400: el 87.7% es generoso. Serogrupo dominante Iquitos/Varillal 54/133 (no vacunal); Canicola 5/133. Las frecuencias del Cuadro 2 son sobre 133 reacciones, no sobre 93 perros. Clinica privada: muestra de conveniencia.
- `Salmon_2019`: SENSIBILIDAD, no base: hogares elegidos por serostatus humano (seropositivos y controles), muestreo animal agosto 2014 en cuatro sitios, 24 serovares. 44/53 tomado del cuadro 6 del texto completo. El resumen dice que no hubo asociacion entre infeccion animal y serostatus humano.
- `Garcia_2016`: SOLO RESUMEN: texto completo no accesible. PANEL MAT DE SOLO 5 SEROVARES (Bratislava, Canicola, Grippotyphosa, Icterohaemorrhagiae, Pomona): sin Varillal ni Iquitos, que dominan en Baldoceda (54/133) y Pacheco (38/45): subestima. Corte descrito como 'titulos mayores 1:100'. MAT en UNMSM. Anio de muestreo NR.
- `Pacheco_2015`: Texto completo: 45/80 confirmado, suma por localidad, sexo y edad cuadra. Corte 1:100 confirmado (p. 29). Muestreo 2009-2012 (p. 23). Panel Instituto Pasteur de 27 serovares con Varillal; MAT en UNMSM, no en el INS. Varillal 38/45 seropositivos (84.4%), titulos hasta 1:1600. Icterohaemorrhagiae: 0/45 seropositivos (texto completo; el serogrupo SI estaba en el panel). PINZAS: 73 machos y 7 hembras sin explicacion. Los 11 zorros vienen de un proyecto anterior y no entran.
- `Romero_2014`: PENDIENTE: el resumen publico no trae positivos ni n; el PDF esta tras login del repositorio UNP. Corte 1:400 y n=91 segun cuadro 2 de Santana 2025, sin confirmar. Localizada, no extraida.
- `Huerta_2013`: EXCLUIDO: diseno caso-control, no estima prevalencia poblacional.
- Ningun estudio incluido es de La Libertad.


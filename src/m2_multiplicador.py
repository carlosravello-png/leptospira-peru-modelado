# -*- coding: utf-8 -*-
"""
m2_multiplicador.py — proyecto leptospira-peru-modelado
================================================================================
QUE HACE
  Convierte la razon de prevalencias por ano de Serrano-Martinez et al. 2020
  (perros de Lima, MAT, n=271) en un odds ratio transportable, y CUANTIFICA
  hasta que punto ese transporte es o no defendible.

  La respuesta corta del modulo, adelantada para que nadie tenga que leerlo
  entero: NO es defendible como multiplicador puntual. El OR resultante tiene
  un IC95% de ~1.8 a ~54 y un 6-7% de sorteos que son aritmeticamente
  imposibles. Esa cifra es el resultado, no un defecto del calculo.

POR QUE EXISTE
  El modelo original aplicaba OR 1.8-4.2 tomados de Heydari 2025 — un RANGO
  ENTRE ESTUDIOS de Vietnam, Brasil y Ecuador, sin IC, comparando perros
  expuestos con no expuestos — y los rotulaba como escenarios "moderado",
  "fuerte" y "extraordinario" del ENFEN. Esa calibracion era inventada.
  Serrano da un contraste ANO contra ANO, peruano, canino, ajustado y CON IC.
  Es mejor fuente. Este modulo comprueba si ademas es utilizable.

ERROR CORREGIDO Y DECLARADO
  La primera version de este calculo (25-sep-2026, en conversacion) aplico la
  RAZON DE PREVALENCIAS directamente sobre los ODDS de la base agrupada:
      p = RP * odds0 / (1 + RP * odds0)      <-- INCORRECTO
  Una RP se aplica a prevalencias, no a odds. Y aplicada a prevalencias,
  3.11 x 0.534 = 1.66, que es imposible. Ese desbordamiento no es un descuido:
  es la senal de que una RP medida sobre una base del 16.7% no se transporta a
  una base del 53%. Este modulo hace la conversion correcta y ensena el coste.

DUENO
  Modulo m2 (multiplicador). No escribe ningun fichero de otro modulo.
  Lee salidas/m1_base_agrupada.csv SOLO si existe, y solo para el anexo.

USO
    python m2_multiplicador.py
================================================================================
"""
import hashlib
import os
import sys

# Windows PowerShell puede abrir la consola en cp850/cp1252: si un caracter no
# entra, print() lanza UnicodeEncodeError y mata la corrida ANTES de escribir
# las salidas. Se degrada el caracter, nunca el resultado.
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ─── contrato ────────────────────────────────────────────────────────────────
SEMILLA = 20260925
SORTEOS = 200_000
ENTRADA = "datos/serrano2020_celdas.csv"
BASE_M1 = "salidas/m1_base_agrupada.csv"   # opcional
SALIDA = "salidas"

# Fuente primaria. Regla 1: nada entra sin cita, DOI y fecha de consulta.
FUENTE = ("Serrano-Martinez E, Burga C C, Hinostroza M E, Zuniga F R. 2020. "
          "Influencia de las estaciones climaticas en la presencia de leptospirosis "
          "canina en el norte y centro de Lima, Peru. Rev Inv Vet Peru 31(4): e19018.")
FUENTE_DOI = "10.15381/rivep.v31i4.19018"
FUENTE_FECHA = "2026-09-25"
FUENTE_COMO = "PDF editorial, Cuadros 1, 2 y 3 leidos directamente"
# Rutas con "/" literal y NO con os.path.join: el separador viaja dentro del
# .md y con "\\" de Windows el fichero deja de ser identico al de Linux aunque
# pese lo mismo. Se detecto comparando hashes entre los dos sistemas (regla 1.7).
# Hash del CSV de entrada congelado en el contrato. Si no coincide, se aborta.
HASH_ESPERADO = "4add776474228163028c321acf2cda23d7c808b6f35e126fc52d046ebb10e545"

# Paleta validada (skill dataviz, slots categoricos 1 y 2; las cinco
# comprobaciones pasan en modo claro: CVD dE 24.7, vision normal dE 33.6).
C_OK, C_MAL, C_TXT, C_GRIS = "#2a78d6", "#eb6834", "#0b0b0b", "#84827c"


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as fh:
        for bloque in iter(lambda: fh.read(65536), b""):
            h.update(bloque)
    return h.hexdigest()


def abortar(msg):
    print("\n  ABORTA -> %s" % msg)
    sys.exit(1)


# ─── cabecera obligatoria del contrato ───────────────────────────────────────
if not os.path.isfile(ENTRADA):
    abortar("no encuentro %s. ¿Estas en la raiz del repositorio?" % ENTRADA)
H = sha256(ENTRADA)
print("=" * 78)
print("m2_multiplicador.py")
print("  semilla            : %d" % SEMILLA)
print("  sorteos Monte Carlo: %s" % f"{SORTEOS:,}")
print("  entrada            : %s" % ENTRADA)
print("  sha256             : %s" % H)
if H != HASH_ESPERADO:
    abortar("el hash del CSV de entrada NO coincide con el del contrato.\n"
            "            esperado %s\n            obtenido %s\n"
            "            Alguien lo edito fuera del circuito. No se sigue."
            % (HASH_ESPERADO, H))
print("  hash               : coincide con el contrato")
print("-" * 78)
print("  fuente             : %s" % FUENTE)
print("  doi                : %s" % FUENTE_DOI)
print("  consultada         : %s  (%s)" % (FUENTE_FECHA, FUENTE_COMO))
print("=" * 78)

rng = np.random.default_rng(SEMILLA)
os.makedirs(SALIDA, exist_ok=True)
d = pd.read_csv(ENTRADA)

# ─── 1. VALIDACION: las celdas tienen que reproducir las RP publicadas ───────
print("\n[1] VALIDACION DE LAS CELDAS CONTRA LAS RP PUBLICADAS")
lineas_val = []
for var in ("anio", "estacion"):
    sub = d[d.variable == var]
    ref = sub[sub.es_referencia == "si"]
    if len(ref) != 1:
        abortar("la variable '%s' no tiene exactamente una referencia" % var)
    ref = ref.iloc[0]
    p_ref = ref.positivos / ref.n
    for _, r in sub[sub.es_referencia == "no"].iterrows():
        p = r.positivos / r.n
        rp_calc = p / p_ref
        rp_pub = r.rp_publicada_bivariada
        ok = abs(rp_calc - rp_pub) <= 0.02
        print("    %-18s %3d/%-4d p=%5.1f%%   RP calculada %.2f   publicada %.2f   %s"
              % (r.estrato, r.positivos, r.n, 100 * p, rp_calc, rp_pub,
                 "ok" if ok else "<<< NO REPRODUCE"))
        lineas_val.append((r.estrato, r.positivos, r.n, p, rp_calc, rp_pub, ok))
        if not ok:
            abortar("la celda de '%s' no reproduce su RP publicada. Extraccion mal hecha."
                    % r.estrato)

tot_pos = int(d[d.variable == "anio"].positivos.sum())
tot_n = int(d[d.variable == "anio"].n.sum())
tot_pos_e = int(d[d.variable == "estacion"].positivos.sum())
tot_n_e = int(d[d.variable == "estacion"].n.sum())
print("    totales por ano      : %d/%d = %.1f%%" % (tot_pos, tot_n, 100 * tot_pos / tot_n))
print("    totales por estacion : %d/%d = %.1f%%" % (tot_pos_e, tot_n_e, 100 * tot_pos_e / tot_n_e))
if (tot_pos, tot_n) != (tot_pos_e, tot_n_e):
    abortar("los totales por ano y por estacion no cuadran entre si")
if (tot_pos, tot_n) != (93, 271):
    abortar("los totales no son los 93/271 publicados por Serrano")
print("    ambos cuadran con los 93/271 publicados (prevalencia global 34%)")

aviso_ojo = d[~d.verificado_por.isin(("ambos", "ojo humano"))]
if len(aviso_ojo):
    print("\n    NIVEL DE VERIFICACION: %d fila(s) sin confirmacion de un humano -> %s"
          % (len(aviso_ojo), ", ".join(aviso_ojo.estrato)))

# Una errata del articulo publicado no es un aviso mas: se imprime entera y sola.
erratas = d[d.nota.fillna("").str.startswith("ERRATA")]
for _, r in erratas.iterrows():
    print("\n    !! CIFRA DISCUTIDA DE LA FUENTE -> estrato %s" % r.estrato)
    linea = ""
    for palabra in str(r.nota).split():
        if len(linea) + len(palabra) + 1 > 70:
            print("       " + linea); linea = palabra
        else:
            linea = (linea + " " + palabra).strip()
    if linea:
        print("       " + linea)

# ─── 2. CONVERSION EN LA POBLACION DE ORIGEN ─────────────────────────────────
r14 = d[(d.variable == "anio") & (d.estrato == "2014")].iloc[0]
r17 = d[(d.variable == "anio") & (d.estrato == "2017")].iloc[0]
x14, n14 = int(r14.positivos), int(r14.n)
x17, n17 = int(r17.positivos), int(r17.n)
p14, p17 = x14 / n14, x17 / n17
rp_aj, rp_lo, rp_hi = float(r17.rp_publicada_ajustada), float(r17.rp_ic_low), float(r17.rp_ic_high)

rp_cruda = p17 / p14
or_crudo = (x17 / (n17 - x17)) / (x14 / (n14 - x14))
p17_imp = rp_aj * p14
or_imp = (p17_imp / (1 - p17_imp)) / (p14 / (1 - p14))
rp_max = 1.0 / p14

print("\n[2] CONVERSION RP -> OR EN LA POBLACION DE ORIGEN (Serrano)")
print("    2014 = %d/%d  p = %.4f       2017 = %d/%d  p = %.4f" % (x14, n14, p14, x17, n17, p17))
print("    RP cruda  = %.2f   (publicada bivariada %.2f)" % (rp_cruda, r17.rp_publicada_bivariada))
print("    OR crudo  = %.2f" % or_crudo)
print("    RP ajustada publicada = %.2f  ->  p2017 implicada = %.4f  ->  OR implicado = %.2f"
      % (rp_aj, p17_imp, or_imp))
print("    FRONTERA: con p2014 = %.4f, cualquier RP > %.2f da p > 1." % (p14, rp_max))
print("              el limite superior publicado de la RP es %.2f -> %.3f  %s"
      % (rp_hi, rp_hi * p14, "lo cruza" if rp_hi * p14 >= 1 else "justo por debajo"))
print("              NO es un error de Serrano. Es una propiedad conocida de la regresion")
print("              de Poisson con errores robustos, que no respeta el limite [0,1] de una")
print("              prevalencia. Un modelo log-binomial habria acotado ese intervalo.")

# ─── 3. MONTE CARLO ──────────────────────────────────────────────────────────
mu_rp = np.log(rp_aj)
sd_rp = (np.log(rp_hi) - np.log(rp_lo)) / (2 * 1.959963985)
rp_s = rng.lognormal(mu_rp, sd_rp, SORTEOS)
p14_s = rng.beta(x14 + 0.5, n14 - x14 + 0.5, SORTEOS)   # Jeffreys
p17_s = rp_s * p14_s
imposible = p17_s >= 1.0
frac_imp = imposible.mean()
val = ~imposible
or_s = (p17_s[val] / (1 - p17_s[val])) / (p14_s[val] / (1 - p14_s[val]))

print("\n[3] MONTE CARLO  (%s sorteos, semilla %d)" % (f"{SORTEOS:,}", SEMILLA))
print("    RP   ~ lognormal(log %.2f, sd %.4f)  -> IC reconstruido %.2f-%.2f (publicado %.2f-%.2f)"
      % (rp_aj, sd_rp, np.exp(mu_rp - 1.96 * sd_rp), np.exp(mu_rp + 1.96 * sd_rp), rp_lo, rp_hi))
print("    p2014 ~ Beta(%.1f, %.1f)  -> mediana %.3f  IC %.3f-%.3f"
      % (x14 + .5, n14 - x14 + .5, np.median(p14_s), *np.percentile(p14_s, [2.5, 97.5])))
print("    SORTEOS IMPOSIBLES (p2017 >= 1): %.2f%%   <<< ESTO ES UN RESULTADO, NO UN FALLO"
      % (100 * frac_imp))
q = np.percentile(or_s, [2.5, 25, 50, 75, 90, 95, 97.5, 99])
print("    OR transportable: mediana CONDICIONAL %.2f   IC95%% %.2f - %.2f" % (q[2], q[0], q[6]))
print("      condicional = calculada solo sobre los sorteos posibles; descartar p>=1")
print("      condiciona la distribucion a la region [0,1) y hay que nombrarlo asi.")
print("      percentiles 25/75/90/95/99: %.2f / %.2f / %.2f / %.2f / %.2f" % (q[1], q[3], q[4], q[5], q[7]))
print("      media %.1f  <- inutil, la cola la domina" % or_s.mean())
# Sensibilidad al ORDEN DE SORTEO. Mismo modelo, misma semilla, distinto orden de
# consumo del flujo: los decimales se mueven. Se declara para que nadie culpe a NumPy.
rng_alt = np.random.default_rng(SEMILLA)
p14_alt = rng_alt.beta(x14 + 0.5, n14 - x14 + 0.5, SORTEOS)
rp_alt = rng_alt.lognormal(mu_rp, sd_rp, SORTEOS)
p17_alt = rp_alt * p14_alt
val_alt = p17_alt < 1.0
or_alt = (p17_alt[val_alt] / (1 - p17_alt[val_alt])) / (p14_alt[val_alt] / (1 - p14_alt[val_alt]))
frac_alt, med_alt = 1 - val_alt.mean(), float(np.median(or_alt))
print("    ORDEN DE SORTEO: este modulo sortea RP y despues p2014 -> %.2f%% / mediana %.2f"
      % (100 * frac_imp, q[2]))
print("                     con el orden inverso                  -> %.2f%% / mediana %.2f"
      % (100 * frac_alt, med_alt))
print("                     si un dia cambian los decimales, mirese el orden antes que NumPy.")

veredicto = ("NO UTILIZABLE como multiplicador puntual"
             if (q[6] / q[0]) > 10 else "utilizable con reservas")
print("\n    VEREDICTO: razon IC alto/bajo = %.1f  ->  %s" % (q[6] / q[0], veredicto))

# ─── 4. CONTRASTE CON HEYDARI (sensibilidad, no fuente principal) ────────────
print("\n[4] CONTRASTE CON EL RANGO TRANSPORTADO DE HEYDARI 2025")
print("    Heydari da OR 1.8-4.2 para 'precipitacion alta' como RANGO ENTRE 8 ESTUDIOS,")
print("    sin efecto agrupado y sin IC. No es comparable con un estimador con intervalo.")
print("    Se deja como contraste: el OR peruano mediana %.2f cae %s de ese rango."
      % (q[2], "dentro" if 1.8 <= q[2] <= 4.2 else "FUERA"))

# ─── 5. ANEXO: transporte a la base agrupada de m1, solo si m1 la publico ────
# Regla de oro de esta seccion: o corre, o dice EN VOZ ALTA por que no.
# Antes callaba, y el 25-09-2026 se comprobo que con el CSV real de m1 no
# imprimia absolutamente nada y salia con codigo 0. Un fallo silencioso es peor
# que un fallo: parece que funciono.
COLS_M1 = ("analisis", "metodo", "k", "p", "ci_z_low", "ci_z_high",
           "pi_low", "pi_high", "tau2")
anexo = None
cols_m1_presentes = ()
sd_pred = sd_chk = float("nan")
print("\n[5] ANEXO - transporte a la base agrupada de m1")
if not os.path.isfile(BASE_M1):
    print("    OMITIDO: no existe %s todavia." % BASE_M1)
    print("    m2 NO recalcula la base agrupada (regla 1.6 del contrato). Espera a m1.")
else:
    b1 = pd.read_csv(BASE_M1)
    cols_m1_presentes = tuple(b1.columns)
    faltan = [c for c in COLS_M1 if c not in b1.columns]
    fila = b1[(b1.analisis == "principal") & (b1.metodo == "REML")] if not faltan else None
    if faltan:
        print("    OMITIDO: a %s le faltan columnas de la seccion 1.5: %s"
              % (BASE_M1, ", ".join(faltan)))
        print("    m2 no adivina nombres de columna. Se arregla en el contrato, no aqui.")
    elif len(fila) != 1:
        print("    OMITIDO: esperaba UNA fila con analisis=principal y metodo=REML; hay %d."
              % len(fila))
    else:
        fila = fila.iloc[0]
        k1 = int(fila.k)
        lg = float(np.log(fila.p / (1 - fila.p)))

        def _lg(v):
            return float(np.log(v / (1 - v)))

        # La sd predictiva NO se recalcula: se lee del intervalo de prediccion que
        # publica m1 (regla 1.6). m1 lo construye con t(k-2), asi que se invierte
        # con la misma t. El IC normal sirve de control cruzado, no de fuente.
        t_pi = float(stats.t.ppf(0.975, k1 - 2))
        sd_pred = (_lg(fila.pi_high) - _lg(fila.pi_low)) / (2 * t_pi)
        se_z = (_lg(fila.ci_z_high) - _lg(fila.ci_z_low)) / (2 * 1.959963985)
        sd_chk = float(np.sqrt(float(fila.tau2) + se_z ** 2))
        print("    fila leida: k=%d  p=%.4f  tau2=%.4f  IP95%% %.1f-%.1f %%"
              % (k1, fila.p, fila.tau2, 100 * fila.pi_low, 100 * fila.pi_high))
        print("    sd predictiva del IP de m1 = %.4f   control sqrt(tau2+se2) = %.4f"
              % (sd_pred, sd_chk))
        if abs(sd_pred - sd_chk) / sd_chk > 0.02:
            print("    AVISO: los dos caminos difieren mas de un 2%. Se usa el IP de m1,")
            print("           que es la cantidad publicada, pero esto hay que mirarlo.")
        if "poblacion" in b1.columns:
            print("    poblacion de la base: %s" % fila.poblacion)
            if str(fila.poblacion).strip() != "con dueno":
                print("    AVISO: la base no es de perros con dueno. Revisar antes de usar.")
        else:
            print("    AVISO: no puedo comprobar de que perros es la base. El CSV de m1 no")
            print("           trae columna 'poblacion'. Enmienda pendiente de la seccion 1.5.")

        # La predictiva se sortea con t de k-2 gl, la misma ley con la que m1 construye su
        # intervalo de prediccion (Riley 2011). Con una normal, la banda 2.5-97.5 salia mas
        # estrecha que el IP publicado por m1 y el articulo mostraba dos "predictivas" distintas.
        base_s = 1 / (1 + np.exp(-(lg + sd_pred * rng.standard_t(k1 - 2, int(val.sum())))))
        ob = base_s / (1 - base_s)
        pf = or_s * ob / (1 + or_s * ob)
        anexo = dict(base=np.percentile(base_s, [2.5, 50, 97.5]),
                     final=np.percentile(pf, [2.5, 50, 97.5]))
        print("    base predictiva en sitio nuevo: mediana %.1f%%  IC95%% %.1f-%.1f"
              % (100 * anexo["base"][1], 100 * anexo["base"][0], 100 * anexo["base"][2]))
        print("    tras ano tipo Nino costero    : mediana %.1f%%  IC95%% %.1f-%.1f"
              % (100 * anexo["final"][1], 100 * anexo["final"][0], 100 * anexo["final"][2]))
        print("    ancho del IC: %.0f puntos. Se reporta como rango, no como valor puntual."
              % (100 * (anexo["final"][2] - anexo["final"][0])))

# ─── 6. FIGURA ───────────────────────────────────────────────────────────────
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2))
fig.patch.set_facecolor("#fcfcfb")
for ax in (a1, a2):
    ax.set_facecolor("#fcfcfb")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(C_GRIS)
        ax.spines[s].set_linewidth(0.8)
    ax.tick_params(colors=C_GRIS, labelsize=8)
    ax.grid(axis="y", color="#eceae5", lw=0.8)
    ax.set_axisbelow(True)

# Panel A: el producto RP x p2014 y la fraccion imposible
b1 = np.linspace(0, 2.0, 160)
a1.hist(p17_s[val], bins=b1, color=C_OK, alpha=.95)
a1.hist(p17_s[imposible], bins=b1, color=C_MAL, alpha=.95)
a1.axvline(1.0, color=C_TXT, lw=1.4)
a1.set_xlim(0, 2.0)
a1.set_xlabel("p2017 = RP × p2014", color=C_TXT, fontsize=9)
a1.set_ylabel("sorteos", color=C_TXT, fontsize=9)
a1.set_title("A · el transporte desborda", color=C_TXT, fontsize=10, loc="left")
yt = a1.get_ylim()[1]
a1.set_ylim(0, yt * 1.30)                      # banda blanca de rotulos, sin barras
a1.text(0.52, yt * 1.13, "posible", color=C_OK, fontsize=9, fontweight="bold",
        ha="center", va="center")
a1.text(1.45, yt * 1.13, "imposible · %.1f %%" % (100 * frac_imp), color=C_MAL,
        fontsize=9, fontweight="bold", ha="center", va="center")

# Panel B: el OR resultante, escala log
# el eje se recorta al 99,9 % porque la cola llega a 10^5 y dejaria el panel vacio;
# el recorte es del EJE, no de los datos, y se declara al pie
lo_v, hi_v = np.percentile(or_s, [0.1, 99.9])
fuera = float(((or_s < lo_v) | (or_s > hi_v)).mean())
a2.hist(np.log10(or_s), bins=140, color=C_OK, alpha=.95)
a2.set_xlim(np.log10(lo_v), np.log10(hi_v))
y2 = max(pa.get_height() for pa in a2.patches)   # alto real de la barra mas alta
a2.set_ylim(0, y2 * 1.34)                      # banda blanca de rotulos, sin barras
# alturas escalonadas: la mediana cae sobre la moda, asi que baja un piso
for v, et, alt, al in ((q[0], "2,5 %", 1.28, "left"),
                       (q[2], "mediana cond.", 1.10, "center"),
                       (q[6], "97,5 %", 1.28, "right")):
    lv = np.log10(v)
    a2.axvline(lv, color=C_TXT, lw=1.1, ls=":", ymax=0.74)
    a2.text(lv, y2 * alt, "%s\n%.1f" % (et, v), color=C_TXT, fontsize=8,
            ha=al, va="center", linespacing=1.35)
nota_eje = ("eje recortado al 99,9 %%\nqueda fuera el %.1f %% de los sorteos\nmáximo sorteado = %.0f"
        % (100 * fuera, or_s.max())).replace(".", ",")
a2.text(0.985, 0.60, nota_eje, transform=a2.transAxes, ha="right", va="top",
        fontsize=7, color=C_GRIS, linespacing=1.5)
# marcas rotuladas en OR, no en log10: el lector no debe convertir mentalmente
_marcas = [1, 2, 3, 5, 10, 20, 50, 100, 200, 500]
_vis = [m for m in _marcas if lo_v <= m <= hi_v]
a2.set_xticks([np.log10(m) for m in _vis])
a2.set_xticklabels([str(m) for m in _vis])
a2.set_xlabel("odds ratio transportable (eje logarítmico)", color=C_TXT, fontsize=9)
a2.set_ylabel("sorteos", color=C_TXT, fontsize=9)
a2.set_title("B · el OR condicional, y no es usable", color=C_TXT, fontsize=10, loc="left")

fig.suptitle("Serrano-Martínez 2020, año 2017 vs 2014 (n=26 perros) — conversión RP → OR",
             fontsize=10.5, color=C_TXT, x=.01, ha="left")
plt.tight_layout(rect=[0, 0, 1, .94])
plt.savefig(SALIDA + "/m2_mult_distribucion.png", dpi=200,
            facecolor=fig.get_facecolor())
plt.close()

# ─── 7. SALIDAS TABULARES ────────────────────────────────────────────────────
pd.DataFrame(dict(
    cantidad=["frac_imposible", "or_p2.5", "or_p25", "or_p50", "or_p75",
              "or_p90", "or_p95", "or_p97.5", "or_p99", "or_media",
              "rp_cruda", "or_crudo", "or_implicado_por_rp_ajustada", "rp_maxima_posible"],
    valor=[frac_imp, q[0], q[1], q[2], q[3], q[4], q[5], q[6], q[7], or_s.mean(),
           rp_cruda, or_crudo, or_imp, rp_max],
)).to_csv(SALIDA + "/m2_mult_montecarlo.csv", index=False,
            lineterminator="\n")   # LF explicito: hash comparable entre sistemas

# newline="\n": sin esto Windows escribe CRLF y el fichero deja de ser
# comparable por hash con el mismo fichero generado en Linux (regla 1.7)
with open(SALIDA + "/m2_mult_resultados.md", "w",
          encoding="utf-8", newline="\n") as f:
    w = f.write
    w("# m2 — multiplicador (Serrano-Martínez 2020)\n\n")
    w("Semilla `%d` · %s sorteos · entrada `%s` · sha256 `%s`\n\n" % (SEMILLA, f"{SORTEOS:,}", ENTRADA, H[:16]))
    w("**Fuente primaria.** %s DOI `%s`. Consultada el %s: %s.\n\n"
      % (FUENTE, FUENTE_DOI, FUENTE_FECHA, FUENTE_COMO))
    w("## Veredicto\n\n**%s.** IC95%% del OR = %.2f – %.2f (razón %.1f), con **%.2f %% de sorteos "
      "aritméticamente imposibles**. La mediana %.2f es una **mediana condicional**: se calcula "
      "solo sobre los sorteos posibles.\n\n"
      % (veredicto, q[0], q[6], q[6] / q[0], 100 * frac_imp, q[2]))
    w("## Celdas de origen\n\n| estrato | pos/n | p | RP calculada | RP publicada |\n|---|---|---|---|---|\n")
    for e, x, n, p, rc, rp_, _ok in lineas_val:
        w("| %s | %d/%d | %.1f %% | %.2f | %.2f |\n" % (e, x, n, 100 * p, rc, rp_))
    w("\nReferencias: 2014 = %d/%d (%.1f %%); otoño-invierno = 34/139.\n" % (x14, n14, 100 * p14))
    w("\n## Conversión\n\n- RP cruda %.2f · OR crudo %.2f\n- RP ajustada %.2f → p2017 implicada %.1f %% → "
      "**OR implicado %.2f**\n- Frontera: con p2014 = %.1f %%, cualquier RP > %.2f da p > 1. "
      "El límite superior publicado es %.2f.\n" % (rp_cruda, or_crudo, rp_aj, 100 * p17_imp, or_imp,
                                                    100 * p14, rp_max, rp_hi))
    w("\n## Monte Carlo\n\n| percentil | OR |\n|---|---|\n")
    for et, v in zip(("2,5", "25", "50", "75", "90", "95", "97,5", "99"), q):
        w("| %s | %.2f |\n" % (et, v))
    w("\n## Supuestos del transporte y sus límites\n\n")
    w("Tres cosas que este módulo hace y que sus datos no sostienen del todo. Ninguna cambia el "
      "veredicto; las tres tienen que viajar con él.\n\n")
    w("1. **La conversión mezcla dos cuadros.** Toma la RP *ajustada* del Cuadro 3 y la aplica "
      "sobre la base *cruda* de 2014 del Cuadro 2. Una RP ajustada se aplica, en rigor, a la "
      "prevalencia esperada bajo el modelo, no a la observada. Es una aproximación, es la única "
      "posible con lo publicado, y se declara como tal.\n")
    w("2. **La mediana es condicional.** Descartar los sorteos con p ≥ 1 condiciona la "
      "distribución del OR a la región posible. Reportar la fracción imposible es correcto; "
      "llamar «mediana» a secas a la mediana de lo que queda, no. Es %.2f **condicional a la "
      "región [0,1)**.\n" % q[2])
    w("3. **Que el IC publicado cruce la frontera no es un error de Serrano.** Es una propiedad "
      "conocida de la regresión de Poisson con errores estándar robustos, que no respeta el "
      "límite [0,1] de una prevalencia; un modelo log-binomial habría acotado el intervalo. "
      "El desbordamiento mide la incompatibilidad entre ese estimador y el transporte que "
      "queremos hacer, no un fallo de los autores.\n")
    w("\n**Sensibilidad al orden de sorteo.** Este módulo sortea la RP y después p2014: "
      "%.2f %% imposibles, mediana %.2f. Con el orden inverso, mismo modelo y misma semilla: "
      "%.2f %% y %.2f. Si un día los decimales cambian, mírese el orden antes que la versión "
      "de NumPy.\n" % (100 * frac_imp, q[2], 100 * frac_alt, med_alt))
    if len(erratas):
        w("\n## La cifra de 2015: se cita el 12, se calcula con 19\n\n")
        w("Decisión editorial (25-09-2026): en el texto se cita lo que Serrano imprime; en el "
          "cálculo entra la cifra que su propio cuadro exige. El detalle vive aquí.\n\n")
        for _, r in erratas.iterrows():
            w("**Estrato `%s`.** %s\n\n" % (r.estrato, str(r.nota)))
    w("\n## Avisos que viajan con el dato\n\n")
    w("- 2017 son **%d positivos sobre %d perros**.\n" % (x17, n17))
    for _, r in aviso_ojo.iterrows():
        _nt = "" if r.nota is None or str(r.nota).strip().lower() in ("", "nan") else str(r.nota)
        # la errata ya va entera en su propia seccion: aqui solo se la referencia
        _n = " Ver la sección de errata." if _nt.startswith("ERRATA") else (" " + _nt if _nt else "")
        w("- `%s`: verificado por %s.%s\n" % (r.estrato, r.verificado_por, _n))
    w("- La población de Serrano son perros clínicamente sospechosos remitidos a laboratorio: "
      "la RP por año mezcla exposición real con cambios en quién se muestrea.\n")
    w("- El mecanismo de Lima es térmico y de humedad (los autores retiran temperatura y humedad "
      "del modelo por colinealidad con la estación). El de Trujillo es hídrico.\n")
    if anexo:
        w("\n## Anexo — transporte a un sitio nuevo\n\n")
        w("La base de partida es la **distribución predictiva** de m1, no su intervalo de "
          "confianza: el sitio al que se transporta no es ninguno de los estudios agrupados. "
          "La `sd` predictiva se lee del intervalo de predicción que publica m1 (regla 1.6, no "
          "se recalcula) y los sorteos usan t de k−2 gl, la misma ley de ese intervalo; el "
          "control `sqrt(tau² + se²)` da %.4f frente a %.4f leído.\n\n"
          % (sd_chk, sd_pred))
        w("| cantidad | mediana | IC95 % |\n|---|---|---|\n")
        w("| base predictiva en sitio nuevo | %.1f %% | %.1f – %.1f |\n"
          % (100 * anexo["base"][1], 100 * anexo["base"][0], 100 * anexo["base"][2]))
        w("| tras un año tipo Niño costero | %.1f %% | %.1f – %.1f |\n"
          % (100 * anexo["final"][1], 100 * anexo["final"][0], 100 * anexo["final"][2]))
        w("\n**%.0f puntos porcentuales de ancho.** El resultado se reporta con su intervalo "
          "completo: acota un rango y una dirección, no afirma un valor puntual.\n"
          % (100 * (anexo["final"][2] - anexo["final"][0])))
        w("\nHereda los tres supuestos de la sección anterior, y uno más: que el OR de un año "
          "tipo Niño costero en perros sospechosos de Lima aplica a otra población en otro "
          "sitio. Eso no está demostrado por nada.\n")
        if "poblacion" not in cols_m1_presentes:
            w("\n> No se pudo comprobar de qué perros es la base: el CSV de m1 no trae columna "
              "`poblacion`. Enmienda pendiente de la sección 1.5 del contrato.\n")
    else:
        w("\n## Anexo\n\nOmitido: `%s` no existe o no cumple la sección 1.5. m2 no recalcula "
          "la base (regla 1.6). El motivo exacto se imprime en la consola, en el punto [5].\n"
          % BASE_M1)

print("\n[6] ESCRITO")
for fn in ("m2_mult_resultados.md", "m2_mult_montecarlo.csv", "m2_mult_distribucion.png"):
    p_ = SALIDA + "/" + fn
    print("    %-34s %s bytes" % (p_, os.path.getsize(p_)))
print("\nHECHO.")

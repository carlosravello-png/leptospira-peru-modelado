# -*- coding: utf-8 -*-
"""
m1_base.py — proyecto leptospira-peru-modelado
================================================================================
QUE HACE
  Metaanalisis de la seroprevalencia de Leptospira spp. (MAT) en perros del
  Peru, 2003-2023, a partir de datos/extraccion_seroprevalencia_canina_peru.csv.
  Su funcion en el articulo NO es dar una cifra nacional: es demostrar, con
  numeros, si la evidencia publicada se agrega o no (regla 2.2 del contrato).

  Produce:
    salidas/m1_base_resultados.md    informe legible
    salidas/m1_base_agrupada.csv     efecto agrupado por analisis (lo lee m2; regla 1.6 del protocolo)
    salidas/m1_base_influencia.csv   leave-one-out
    salidas/m1_base_forest.png       forest plot (fuera de la comparacion por hash, regla 1.7.4)

METODO (preespecificado el 25-sep-2026, antes de extraer las tesis pendientes)
  1. Transformacion logit de cada proporcion; varianza 1/x + 1/(n-x).
     Correccion de continuidad +0.5 SOLO si x=0 o x=n.
  2. Efectos aleatorios. tau2 por REML (estimador principal) y por
     DerSimonian-Laird (sensibilidad). Implementados a mano con numpy para no
     depender de la version de statsmodels (1.8 del contrato: solo coincide
     statsmodels entre entornos, pero la regla es no depender de nada que no
     se pueda leer en el propio fichero).
  3. IC95% del efecto agrupado por Hartung-Knapp (t con k-1 gl, varianza
     reescalada). Se reporta tambien el IC normal para que se vea la diferencia.
  4. Intervalo de prediccion de Riley et al. 2011: mu +/- t(k-2) * sqrt(tau2 + se2).
  5. Heterogeneidad: Q, I2, tau2, H.
  6. Influencia: leave-one-out con HK.
  7. Subgrupos preespecificados (cada uno con >=2 estudios por nivel para
     correr; si no, se declara y no se corre): macro_region, tipo de
     publicacion, corte MAT, poblacion, periodo de muestreo. Prueba de
     diferencia entre subgrupos: Q_between con tau2 comun (REML global).
  8. Sensibilidad: (a) incluyendo Siuce 2015 (sospechosos clinicos);
     (b) excluyendo estudios con n < 10.
  9. Sin funnel plot ni Egger con k < 10: se declara y no se hace.
 10. Sin escenarios de El Nino (regla 2.3: no van).

CORRECCIONES RESPECTO A modelo_seroprevalencia_canina.py (hash de57a2c18cb3fa50)
  - Rutas relativas a la raiz del repositorio (se corre desde la raiz,
    igual que m2: python src/m1_base.py).
  - Regla 1.7 completa: LF explicito, "/" literal, sin os.path.join en texto,
    tablas markdown escritas a mano (no to_markdown: tabulate cambia formato
    entre versiones y rompe el hash).
  - Hartung-Knapp y REML anadidos; DL pasa a sensibilidad.
  - Leave-one-out y subgrupos anadidos.
  - Escenarios "moderado / fuerte / extraordinario" ELIMINADOS: su calibracion
    contra las categorias ENFEN era inventada (contrato 2.3).
  - Los numeros del informe salen todos de este script; nada se copia a mano.

REVISION 3 (25-sep-2026, tras la auditoria cruzada de m2; solo presentacion e interfaz)
  - `poblacion` anadida como ultima columna de m1_base_agrupada.csv (poblaciones
    de los estudios que entran en cada fila, separadas por '; '). Enmienda 1.5.
  - `incluir_base` admite el valor `sensibilidad` (enmienda 1.2, dueno BASE): el estudio
    no entra en la base por muestreo no poblacional, pero se agrega en sensibilidad.
    Hoy: Siuce 2015 (sospechosos clinicos) y Salmon 2019 (hogares por serostatus humano).
  - `tipo_publicacion` pasa a columna cerrada del CSV (enmienda 1.2, dueno BASE):
    revisado por pares / tesis / informe tecnico / NR. La heuristica sobre texto
    libre desaparece.
  - Forest: el IC por estudio se rotula como Jeffreys (beta(x+0.5, n-x+0.5)), que
    es lo que se dibuja y lo coherente con la correccion +0.5. Eje x rotulado
    solo hasta 1.0. Titulo con anos de PUBLICACION y anos de MUESTREO por separado.
  - Frase sobre Sacsaquispe (n=3, peso ~9%) y por que ocurre cuando tau2 domina.
  - HK: es el puro (sin max(1, .)). Se imprime aviso si algun IC HK sale mas
    estrecho que el normal: esa es la senal para plantear la variante truncada.

DUENO
  Modulo m1 (base). Escribe solo los cuatro ficheros con prefijo m1_base_.
  No lee ni escribe salidas de m2.

USO (desde la raiz del repositorio)
    python src/m1_base.py
================================================================================
"""
import hashlib
import os
import sys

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
SEMILLA = 20260925            # este modulo no sortea nada; se declara igual (1.4)
ENTRADA = "datos/extraccion_seroprevalencia_canina_peru.csv"
SALIDA = "salidas"
# Hash del CSV congelado en el contrato (1.1). CAMBIA cada vez que entre una
# tesis: quien actualice el CSV actualiza esta constante y el contrato, en el
# mismo commit. Si no coincide, se aborta.
HASH_ESPERADO = "cefd58f97640be1bbb06caa2856f5ceac1aa0b103f686edee601400b133e6ed6"
ALFA = 0.05
FECHA_PREESPEC = "2026-09-25"
C_EST, C_RE, C_PI, C_TXT = "#0b0b0b", "#eb6834", "#2a78d6", "#0b0b0b"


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
print("m1_base.py")
print("  semilla            : %d  (sin sorteos en este modulo)" % SEMILLA)
print("  entrada            : %s" % ENTRADA)
print("  sha256             : %s" % H)
if H != HASH_ESPERADO:
    abortar("el hash del CSV de entrada NO coincide con el del contrato.\n"
            "            esperado %s\n            obtenido %s\n"
            "            Si el CSV cambio por una extraccion nueva, actualiza HASH_ESPERADO\n"
            "            y el contrato en el mismo commit. Si no, alguien lo edito fuera del circuito."
            % (HASH_ESPERADO, H))
print("  hash               : coincide con el contrato")
print("  preespecificacion  : %s (subgrupos y sensibilidades fijados antes de las tesis pendientes)"
      % FECHA_PREESPEC)
print("=" * 78)

os.makedirs(SALIDA, exist_ok=True)
df = pd.read_csv(ENTRADA)

# ─── 0. RECUENTO DE LA BUSQUEDA, leido del CSV (regla 1.2.3) ─────────────────
n_ident = len(df)
n_incl = int((df.incluir_base == "si").sum())
n_excl = int((df.incluir_base == "no").sum())
n_pend = int((df.incluir_base == "pendiente").sum())
n_sens = int((df.incluir_base == "sensibilidad").sum())
n_extr = int(df.positivos.notna().sum())
print("\n[0] RECUENTO")
print("    identificados %d | extraidos %d | incluidos en base %d | solo sensibilidad %d | excluidos %d | pendientes %d"
      % (n_ident, n_extr, n_incl, n_sens, n_excl, n_pend))
for _, r in df[df.incluir_base == "sensibilidad"].iterrows():
    print("    sensibilidad %-15s %s" % (r.estudio, str(r.nota)[:90]))
for _, r in df[df.incluir_base == "no"].iterrows():
    print("    excluido  %-18s %s" % (r.estudio, str(r.nota)[:90]))
for _, r in df[df.incluir_base == "pendiente"].iterrows():
    print("    pendiente %-18s n=%d" % (r.estudio, r.n))


# ─── funciones de metaanalisis (numpy puro) ──────────────────────────────────
def preparar(sub):
    s = sub.copy()
    s["x"] = s.positivos.astype(float)
    s["nn"] = s.n.astype(float)
    cc = (s.x == 0) | (s.x == s.nn)
    s.loc[cc, "x"] += 0.5
    s.loc[cc, "nn"] += 1.0
    s["cc"] = cc
    s["p"] = s.x / s.nn
    s["y"] = np.log(s.x / (s.nn - s.x))
    s["v"] = 1.0 / s.x + 1.0 / (s.nn - s.x)
    return s


def tau2_dl(y, v):
    w = 1.0 / v
    mu = np.sum(w * y) / np.sum(w)
    q = np.sum(w * (y - mu) ** 2)
    k = len(y)
    c = np.sum(w) - np.sum(w ** 2) / np.sum(w)
    return max(0.0, (q - (k - 1)) / c), q


def tau2_reml(y, v, tol=1e-10, maxit=1000):
    t2, _ = tau2_dl(y, v)          # arranque
    for _ in range(maxit):
        w = 1.0 / (v + t2)
        mu = np.sum(w * y) / np.sum(w)
        t2_new = np.sum(w ** 2 * ((y - mu) ** 2 - v)) / np.sum(w ** 2) + 1.0 / np.sum(w)
        t2_new = max(0.0, t2_new)
        if abs(t2_new - t2) < tol:
            t2 = t2_new
            break
        t2 = t2_new
    return t2


def inv_logit(z):
    return 1.0 / (1.0 + np.exp(-z))


def agrupar(sub, etiqueta, metodo="REML"):
    s = preparar(sub)
    y, v = s.y.values, s.v.values
    k = len(y)
    t2_dl, q = tau2_dl(y, v)
    t2 = tau2_reml(y, v) if metodo == "REML" else t2_dl
    w = 1.0 / (v + t2)
    mu = np.sum(w * y) / np.sum(w)
    se = np.sqrt(1.0 / np.sum(w))
    # Hartung-Knapp
    q_w = np.sum(w * (y - mu) ** 2)
    se_hk = se * np.sqrt(max(q_w / (k - 1), 1e-12)) if k > 1 else np.nan
    t_k1 = stats.t.ppf(1 - ALFA / 2, k - 1) if k > 1 else np.nan
    z = stats.norm.ppf(1 - ALFA / 2)
    ci_hk = (mu - t_k1 * se_hk, mu + t_k1 * se_hk)
    ci_z = (mu - z * se, mu + z * se)
    if k > 2:
        t_k2 = stats.t.ppf(1 - ALFA / 2, k - 2)
        pi = (mu - t_k2 * np.sqrt(t2 + se ** 2), mu + t_k2 * np.sqrt(t2 + se ** 2))
    else:
        pi = (np.nan, np.nan)
    i2 = max(0.0, (q - (k - 1)) / q) * 100 if q > 0 and k > 1 else 0.0
    hh = np.sqrt(q / (k - 1)) if k > 1 else np.nan
    p_q = 1 - stats.chi2.cdf(q, k - 1) if k > 1 else np.nan
    pobl = "; ".join(sorted(set(sub.poblacion.astype(str))))
    return dict(analisis=etiqueta, metodo=metodo, k=k, n=int(sub.n.sum()), poblacion=pobl,
                mu=mu, se=se, se_hk=se_hk, p=inv_logit(mu),
                ci_hk_low=inv_logit(ci_hk[0]), ci_hk_high=inv_logit(ci_hk[1]),
                ci_z_low=inv_logit(ci_z[0]), ci_z_high=inv_logit(ci_z[1]),
                pi_low=inv_logit(pi[0]), pi_high=inv_logit(pi[1]),
                tau2=t2, tau2_dl=t2_dl, I2=i2, H=hh, Q=q, gl=k - 1, p_Q=p_q,
                pesos=dict(zip(s.estudio, w / np.sum(w))), tabla=s)


def f1(x):
    return "%.1f" % (100 * x) if np.isfinite(x) else "nd"


def f3(x):
    return "%.3f" % x if np.isfinite(x) else "nd"


def linea_res(r):
    return ("k=%d, n=%d: p=%s%% (IC95%% HK %s-%s; IC normal %s-%s); IP95%% %s-%s; "
            "tau2=%s, I2=%.1f%%, Q=%.2f (gl %d, p=%s)"
            % (r["k"], r["n"], f1(r["p"]), f1(r["ci_hk_low"]), f1(r["ci_hk_high"]),
               f1(r["ci_z_low"]), f1(r["ci_z_high"]), f1(r["pi_low"]), f1(r["pi_high"]),
               f3(r["tau2"]), r["I2"], r["Q"], r["gl"], f3(r["p_Q"])))


# ─── 1. ANALISIS PRINCIPAL ───────────────────────────────────────────────────
base = df[df.incluir_base == "si"].copy()
if len(base) < 2:
    abortar("menos de 2 estudios incluidos; no hay nada que agrupar")
principal = agrupar(base, "principal", "REML")
principal_dl = agrupar(base, "principal", "DL")
print("\n[1] EFECTO AGRUPADO (linea de base: incluir_base == si)")
print("    REML/HK  " + linea_res(principal))
print("    DL       " + linea_res(principal_dl))
print("    pesos REML: " + ", ".join("%s %.1f%%" % (e, 100 * p) for e, p in principal["pesos"].items()))
cruda = base.positivos.sum() / base.n.sum()
print("    prevalencia cruda (suma de positivos / suma de n): %.1f%%  <- NO es el estimador; se muestra "
      "para ver hacia donde tira el peso" % (100 * cruda))

# ─── 2. LEAVE-ONE-OUT ────────────────────────────────────────────────────────
print("\n[2] INFLUENCIA (leave-one-out, REML/HK)")
loo = []
for est in base.estudio:
    r = agrupar(base[base.estudio != est], "sin " + est, "REML")
    loo.append(dict(sin_estudio=est, k=r["k"], p=r["p"], ci_hk_low=r["ci_hk_low"],
                    ci_hk_high=r["ci_hk_high"], pi_low=r["pi_low"], pi_high=r["pi_high"],
                    tau2=r["tau2"], I2=r["I2"]))
    print("    sin %-18s p=%5s%%  IC HK %s-%s  I2=%.1f%%" % (est, f1(r["p"]), f1(r["ci_hk_low"]),
                                                             f1(r["ci_hk_high"]), r["I2"]))
loo = pd.DataFrame(loo)
rango_loo = (loo.p.min(), loo.p.max())
print("    recorrido de la agrupada al quitar un estudio: %s%% a %s%%" % (f1(rango_loo[0]), f1(rango_loo[1])))

# ─── 3. SUBGRUPOS PREESPECIFICADOS ───────────────────────────────────────────
def periodo(anio):
    a = str(anio)
    if a == "NR" or a == "nan":
        return "NR"
    try:
        y0 = int(a[:4])
    except ValueError:
        return "NR"
    return "<2015" if y0 < 2015 else ">=2015"


base["sg_macro"] = base.macro_region
base["sg_pub"] = base.tipo_publicacion
base["sg_corte"] = base.corte_MAT.apply(lambda c: "1:100" if str(c) == "1:100" else "otro/NR")
base["sg_pobl"] = base.poblacion
base["sg_periodo"] = base.anio_muestreo.apply(periodo)
SUBGRUPOS = [("sg_macro", "macrorregion"), ("sg_pub", "tipo de publicacion"),
             ("sg_corte", "corte MAT"), ("sg_pobl", "poblacion"), ("sg_periodo", "periodo de muestreo")]

print("\n[3] SUBGRUPOS PREESPECIFICADOS (%s)" % FECHA_PREESPEC)
filas_sg = []
resumen_sg = []
tau2_comun = principal["tau2"]
for col, nombre in SUBGRUPOS:
    niveles = base[col].value_counts()
    niveles = niveles[niveles.index != "NR"]      # NR no es un nivel: se lista, no se agrupa
    n_nr = int((base[col] == "NR").sum())
    if n_nr:
        print("    %-22s %d estudio(s) con valor NR quedan fuera del subgrupo" % (nombre, n_nr))
    ok = (niveles >= 2).sum() >= 2
    if not ok:
        print("    %-22s NO SE CORRE: hace falta >=2 niveles con >=2 estudios (%s)"
              % (nombre, ", ".join("%s=%d" % (a, b) for a, b in niveles.items())))
        resumen_sg.append((nombre, "no se corre", "", ""))
        continue
    mus, ses = [], []
    for niv, cnt in niveles.items():
        if cnt < 2:
            print("    %-22s nivel '%s' con 1 estudio: se lista, no se agrupa" % (nombre, niv))
            continue
        r = agrupar(base[base[col] == niv], "%s: %s" % (nombre, niv), "REML")
        filas_sg.append(r)
        # para Q_between: mu y se con tau2 comun
        s = preparar(base[base[col] == niv])
        w = 1.0 / (s.v.values + tau2_comun)
        mus.append(np.sum(w * s.y.values) / np.sum(w))
        ses.append(np.sqrt(1.0 / np.sum(w)))
        print("    %-22s %-22s " % (nombre, niv) + linea_res(r))
    mus, ses = np.array(mus), np.array(ses)
    wg = 1.0 / ses ** 2
    mu_all = np.sum(wg * mus) / np.sum(wg)
    q_b = np.sum(wg * (mus - mu_all) ** 2)
    p_b = 1 - stats.chi2.cdf(q_b, len(mus) - 1)
    print("    %-22s Q_between=%.2f (gl %d) p=%.3f  [tau2 comun %.3f]" % (nombre, q_b, len(mus) - 1, p_b, tau2_comun))
    resumen_sg.append((nombre, "corre", "%.2f" % q_b, "%.3f" % p_b))

# ─── 4. SENSIBILIDAD ─────────────────────────────────────────────────────────
print("\n[4] SENSIBILIDAD")
sens = []
extra = df[(df.incluir_base == "sensibilidad") & df.positivos.notna()]
for _, e in extra.iterrows():
    r = agrupar(pd.concat([base, extra[extra.estudio == e.estudio]]), "sensibilidad: + " + e.estudio, "REML")
    sens.append(r)
    print("    + %-22s " % e.estudio + linea_res(r))
if len(extra) > 1:
    r = agrupar(pd.concat([base, extra]), "sensibilidad: + todos los de sensibilidad", "REML")
    sens.append(r)
    print("    + todos (%d)             " % len(extra) + linea_res(r))
grandes = base[base.n >= 10]
if len(grandes) >= 2 and len(grandes) < len(base):
    r = agrupar(grandes, "sensibilidad: solo n>=10", "REML")
    sens.append(r)
    print("    solo n>=10              " + linea_res(r))
print("    funnel plot / Egger: NO se hacen con k=%d (<10). Declarado." % principal["k"])

# ─── 5. FOREST PLOT (fuera del hash) ─────────────────────────────────────────
s = principal["tabla"]
fig, ax = plt.subplots(figsize=(8.5, 0.55 * len(s) + 3.0))
yy = np.arange(len(s))[::-1] + 1
wmax = max(principal["pesos"].values())
for i, (_, r) in enumerate(s.iterrows()):
    lo, hi = stats.beta.ppf([0.025, 0.975], r.positivos + 0.5, r.n - r.positivos + 0.5)
    ax.plot([lo, hi], [yy[i], yy[i]], color=C_EST, lw=1)
    ax.plot(r.positivos / r.n, yy[i], "s", color=C_EST,
            markersize=3 + 12 * principal["pesos"][r.estudio] / wmax)
    ax.text(1.02, yy[i], "%d/%d  (%.1f%%)" % (r.positivos, r.n, 100 * principal["pesos"][r.estudio]),
            va="center", fontsize=8, color=C_TXT)
ax.plot([principal["ci_hk_low"], principal["ci_hk_high"]], [0, 0], color=C_RE, lw=2.5)
ax.plot(principal["p"], 0, "D", color=C_RE)
ax.plot([principal["pi_low"], principal["pi_high"]], [-0.7, -0.7], color=C_PI, lw=1.2, ls="--")
ax.set_yticks(list(yy) + [0, -0.7])
ax.set_yticklabels(["%s (%s)" % (r.estudio, r.region) for _, r in s.iterrows()]
                   + ["Efectos aleatorios REML, IC Hartung-Knapp", "Intervalo de prediccion 95%"], fontsize=8)
ax.set_xlim(0, 1.22)
ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
ax.set_ylim(-1.3, len(s) + 0.7)
ax.set_xlabel("Seroprevalencia MAT. Por estudio: IC 95% de Jeffreys. Etiqueta: pos/n (peso REML)")
anos_pub = "%d-%d" % (base.anio_publicacion.min(), base.anio_publicacion.max())
_am = [int(str(a)[:4]) for a in base.anio_muestreo if str(a)[:4].isdigit()]
_nr = int((base.anio_muestreo.astype(str) == "NR").sum())
anos_mue = "%d-%d" % (min(_am), max(_am)) if _am else "NR"
anos_mue += " (%d sin fecha)" % _nr if _nr else ""
ax.set_title("Leptospira spp. en perros con dueno, Peru - k=%d, n=%d, I2=%.0f%%\nanos de publicacion %s; anos de muestreo %s"
             % (principal["k"], principal["n"], principal["I2"], anos_pub, anos_mue), fontsize=9)
ax.axvline(principal["p"], color=C_RE, ls=":", lw=0.8)
plt.tight_layout()
plt.savefig(SALIDA + "/m1_base_forest.png", dpi=200)

# ─── 6. SALIDAS DE TEXTO (regla 1.7: LF, "/", sin to_markdown) ───────────────
cols_agr = ["analisis", "metodo", "k", "n", "p", "ci_hk_low", "ci_hk_high", "ci_z_low", "ci_z_high",
            "pi_low", "pi_high", "tau2", "I2", "H", "Q", "gl", "p_Q", "poblacion"]
todas = [principal, principal_dl] + filas_sg + sens
# Dos cosas distintas: (i) q = Q_w/(k-1) < 1 hace se_hk < se (frecuente con REML,
# porque su tau2 es mayor); (ii) el IC HK queda MAS ESTRECHO que el normal solo si
# t(k-1)*se_hk < z*se. La variante ad hoc max(1, q) responde a (ii), no a (i).
q_menor_1 = [r["analisis"] + "/" + r["metodo"] for r in todas
             if np.isfinite(r["se_hk"]) and r["se_hk"] < r["se"]]
hk_estrecho = [r["analisis"] + "/" + r["metodo"] for r in todas
               if np.isfinite(r["se_hk"]) and
               stats.t.ppf(1 - ALFA / 2, r["k"] - 1) * r["se_hk"] < stats.norm.ppf(1 - ALFA / 2) * r["se"]]
print("\n[4b] HARTUNG-KNAPP PURO (sin max(1, .))")
print("    q=Q_w/(k-1) < 1 (se_hk < se) en: %s" % (", ".join(q_menor_1) if q_menor_1 else "ninguno"))
print("    IC HK mas estrecho que el normal en: %s" % (", ".join(hk_estrecho) if hk_estrecho else
      "ninguno -> no procede la variante truncada"))
if hk_estrecho:
    print("    -> senal para plantear la variante truncada (enmienda al contrato, no decision de este script)")
agr = pd.DataFrame([{c: r[c] for c in cols_agr} for r in todas])
for c in ["p", "ci_hk_low", "ci_hk_high", "ci_z_low", "ci_z_high", "pi_low", "pi_high", "tau2", "I2", "H", "Q", "p_Q"]:
    agr[c] = agr[c].map(lambda x: "%.6f" % x if np.isfinite(x) else "")
agr.to_csv(SALIDA + "/m1_base_agrupada.csv", index=False, lineterminator="\n")
loo_out = loo.copy()
for c in ["p", "ci_hk_low", "ci_hk_high", "pi_low", "pi_high", "tau2", "I2"]:
    loo_out[c] = loo_out[c].map(lambda x: "%.6f" % x if np.isfinite(x) else "")
loo_out.to_csv(SALIDA + "/m1_base_influencia.csv", index=False, lineterminator="\n")


def tabla_md(cab, filas):
    out = ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)]
    out += ["| " + " | ".join(str(c) for c in f) + " |" for f in filas]
    return "\n".join(out)


L = []
L += ["# m1 - base: seroprevalencia canina peruana (publicaciones %s; muestreos %s)" % (anos_pub, anos_mue), "",
      "Entrada `%s` - sha256 `%s` - preespecificacion %s - sin sorteos" % (ENTRADA, H[:16], FECHA_PREESPEC), "",
      "## Recuento de la busqueda (leido del CSV)", "",
      "identificados %d - extraidos %d - incluidos en la base %d - solo sensibilidad %d - excluidos %d - pendientes %d"
      % (n_ident, n_extr, n_incl, n_sens, n_excl, n_pend), ""]
if n_pend:
    L += ["**Pendientes:** " + ", ".join(df[df.incluir_base == "pendiente"].estudio) +
          ". Todo lo que sigue cambiara cuando entren. No es un resultado final.", ""]
L += ["## Veredicto", "",
      "**La evidencia incluida NO se agrega en una cifra utilizable.** I2 = %.1f%%, tau2 = %s, "
      "intervalo de prediccion %s-%s%%, y la agrupada se mueve entre %s%% y %s%% al quitar un solo estudio. "
      "La cifra agrupada se reporta como demostracion de heterogeneidad, no como estimacion (contrato 2.2 y 2.3)."
      % (principal["I2"], f3(principal["tau2"]), f1(principal["pi_low"]), f1(principal["pi_high"]),
         f1(rango_loo[0]), f1(rango_loo[1])), "",
      "## Estudios incluidos", ""]
L += [tabla_md(["estudio", "region", "poblacion", "corte", "pos/n", "p %", "peso REML %", "cc"],
               [(r.estudio, r.region, r.poblacion, r.corte_MAT, "%d/%d" % (r.positivos, r.n),
                 f1(r.positivos / r.n), "%.1f" % (100 * principal["pesos"][r.estudio]),
                 "si" if r.cc else "")
                for _, r in s.iterrows()]), "",
      "cc = correccion de continuidad aplicada (solo x=0 o x=n). Prevalencia cruda de la suma: %s%%." % f1(cruda), "",
      "Los anos del titulo son de publicacion; los de muestreo van en la columna del CSV y son los que "
      "importan para un articulo cuyo eje es el clima en el tiempo.", "",
      "**Sobre el estudio mas pequeno.** " + ("; ".join(
          "%s tiene n=%d y recibe el %.1f%% del peso" % (e, int(base.set_index("estudio").n[e]), 100 * w)
          for e, w in principal["pesos"].items() if int(base.set_index("estudio").n[e]) < 10) or "ninguno con n<10") +
      ". Es lo que hace un modelo de efectos aleatorios cuando tau2 (%s) es grande frente a la varianza "
      "muestral de cada estudio: los pesos 1/(v_i+tau2) se aplanan y un estudio diminuto pesa casi como uno grande. "
      "No es un error; es la razon por la que la sensibilidad n>=10 se reporta al lado." % f3(principal["tau2"]), "",
      "## Efecto agrupado", "",
      "- REML + Hartung-Knapp (principal): " + linea_res(principal),
      "- DerSimonian-Laird (sensibilidad): " + linea_res(principal_dl), "",
      "El IC normal se muestra al lado del HK para que se vea cuanto subestima con k pequeno. HK puro, sin max(1, .): "
      + ("en ningun analisis el HK sale mas estrecho que el normal." if not hk_estrecho else
         "AVISO: HK mas estrecho que el normal en " + ", ".join(hk_estrecho) + "."), "",
      "## Influencia (leave-one-out, REML/HK)", ""]
L += [tabla_md(["sin estudio", "k", "p %", "IC95 HK %", "IP95 %", "I2 %"],
               [(r.sin_estudio, r.k, f1(r.p), "%s-%s" % (f1(r.ci_hk_low), f1(r.ci_hk_high)),
                 "%s-%s" % (f1(r.pi_low), f1(r.pi_high)), "%.1f" % r.I2) for _, r in loo.iterrows()]), "",
      "## Subgrupos preespecificados", "",
      tabla_md(["subgrupo", "estado", "Q_between", "p"], resumen_sg), ""]
for r in filas_sg:
    L += ["- %s: %s" % (r["analisis"], linea_res(r))]
L += ["", "Regla: un subgrupo solo corre con >=2 niveles de >=2 estudios. Con k=%d la mayoria no corre y se declara."
      % principal["k"], "",
      "## Sensibilidad", ""]
for r in sens:
    L += ["- %s: %s" % (r["analisis"], linea_res(r))]
L += ["- Funnel plot y prueba de Egger: no se hacen con k<10. Declarado, no omitido.", "",
      "## Lo que este modulo NO hace", "",
      "- No estima una seroprevalencia nacional (2.2).",
      "- No proyecta escenarios de El Nino (2.3: los escenarios del modelo original no van).",
      "- No usa en la base los estudios marcados `sensibilidad` (muestreo no poblacional): " + ", ".join(df[df.incluir_base == "sensibilidad"].estudio) + ".",
      "- No usa Huerta 2013: caso-control.", "",
      "## Avisos que viajan con el dato", ""]
for _, r in df.iterrows():
    nota = str(r.nota)
    if nota.startswith(("INCONSISTENCIA", "EXCLUIDO", "SENSIBILIDAD", "SOLO RESUMEN", "PENDIENTE", "Texto completo")) or "no da entero" in nota or "PINZAS" in nota:
        L += ["- `%s`: %s" % (r.estudio, nota)]
L += ["- Ningun estudio incluido es de La Libertad.", ""]
with open(SALIDA + "/m1_base_resultados.md", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(L) + "\n")

print("\n[5] ESCRITO")
for nombre in ("m1_base_resultados.md", "m1_base_agrupada.csv", "m1_base_influencia.csv", "m1_base_forest.png"):
    ruta = SALIDA + "/" + nombre
    print("    %-32s %6d bytes  %s" % (ruta, os.path.getsize(ruta),
                                        sha256(ruta)[:16] if not nombre.endswith(".png") else "(png: fuera del hash)"))
print("\nHECHO.")

# -*- coding: utf-8 -*-
"""Modelo del Prode Mundial 2026: Elo -> Poisson (Dixon-Coles) -> blend con mercado.
Especificación completa en ../metodologia.md.

Recálculo entre fechas: cargar resultados reales en RESULTADOS (num -> (gl, gv))
y volver a ejecutar; el Elo se actualiza con K=60 y las fechas restantes se
recalculan solas. Salida: tools/salida_modelo.md
"""
from math import exp, factorial

# ---------------------------------------------------------------- datos
# Elo eloratings.net 9-jun-2026 (ver FINDINGS.md §2)
ELO = {
    "México": 1875, "Sudáfrica": 1517, "Corea del Sur": 1758, "República Checa": 1740,
    "Canadá": 1788, "Bosnia & Herzegovina": 1595, "Catar": 1421, "Suiza": 1891,
    "Brasil": 1991, "Marruecos": 1827, "Haití": 1548, "Escocia": 1782,
    "Estados Unidos": 1726, "Paraguay": 1834, "Australia": 1777, "Turquía": 1911,
    "Alemania": 1932, "Curazao": 1434, "Costa de Marfil": 1695, "Ecuador": 1938,
    "Países Bajos": 1948, "Japón": 1906, "Suecia": 1712, "Túnez": 1628,
    "España": 2157, "Cabo Verde": 1578, "Arabia Saudita": 1569, "Uruguay": 1892,
    "Bélgica": 1894, "Egipto": 1696, "Irán": 1772, "Nueva Zelanda": 1562,
    "Francia": 2063, "Senegal": 1867, "Irak": 1618, "Noruega": 1914,
    "Argentina": 2114, "Argelia": 1760, "Austria": 1830, "Jordania": 1680,
    "Portugal": 1986, "RD Congo": 1652, "Uzbekistán": 1714, "Colombia": 1982,
    "Inglaterra": 2021, "Croacia": 1912, "Ghana": 1510, "Panamá": 1730,
}

HA = 100          # localía solo anfitriones reales (MEX/USA/CAN en su país)
RHO = -0.11       # corrección Dixon-Coles
W_MERCADO = 0.6   # peso del mercado en el blend (Fecha 1)
MAXG = 12         # tamaño de la matriz de marcadores
K = 60            # K-factor mundial para el recálculo

# (fecha, num, día/hora, local, visitante, grupo, anfitrión: 'L'/'V'/None)
MATCHES = [
    (1, 1, "Jue 11/06 16:00", "México", "Sudáfrica", "A", "L"),
    (1, 2, "Jue 11/06 23:00", "Corea del Sur", "República Checa", "A", None),
    (1, 3, "Vie 12/06 16:00", "Canadá", "Bosnia & Herzegovina", "B", "L"),
    (1, 4, "Vie 12/06 22:00", "Estados Unidos", "Paraguay", "D", "L"),
    (1, 5, "Sáb 13/06 16:00", "Catar", "Suiza", "B", None),
    (1, 6, "Sáb 13/06 19:00", "Brasil", "Marruecos", "C", None),
    (1, 7, "Sáb 13/06 22:00", "Haití", "Escocia", "C", None),
    (1, 8, "Dom 14/06 1:00", "Australia", "Turquía", "D", None),
    (1, 9, "Dom 14/06 14:00", "Alemania", "Curazao", "E", None),
    (1, 10, "Dom 14/06 17:00", "Países Bajos", "Japón", "F", None),
    (1, 11, "Dom 14/06 20:00", "Costa de Marfil", "Ecuador", "E", None),
    (1, 12, "Dom 14/06 23:00", "Suecia", "Túnez", "F", None),
    (1, 13, "Lun 15/06 13:00", "España", "Cabo Verde", "G", None),
    (1, 14, "Lun 15/06 16:00", "Bélgica", "Egipto", "H", None),
    (1, 15, "Lun 15/06 19:00", "Arabia Saudita", "Uruguay", "G", None),
    (1, 16, "Lun 15/06 22:00", "Irán", "Nueva Zelanda", "H", None),
    (1, 17, "Mar 16/06 16:00", "Francia", "Senegal", "I", None),
    (1, 18, "Mar 16/06 19:00", "Irak", "Noruega", "I", None),
    (1, 19, "Mar 16/06 22:00", "Argentina", "Argelia", "J", None),
    (1, 20, "Mié 17/06 1:00", "Austria", "Jordania", "J", None),
    (1, 21, "Mié 17/06 14:00", "Portugal", "RD Congo", "K", None),
    (1, 22, "Mié 17/06 17:00", "Inglaterra", "Croacia", "L", None),
    (1, 23, "Mié 17/06 20:00", "Ghana", "Panamá", "L", None),
    (1, 24, "Mié 17/06 23:00", "Uzbekistán", "Colombia", "K", None),
    (2, 25, "Jue 18/06 13:00", "República Checa", "Sudáfrica", "A", None),
    (2, 26, "Jue 18/06 16:00", "Suiza", "Bosnia & Herzegovina", "B", None),
    (2, 27, "Jue 18/06 19:00", "Canadá", "Catar", "B", "L"),
    (2, 28, "Jue 18/06 22:00", "México", "Corea del Sur", "A", "L"),
    (2, 29, "Vie 19/06 16:00", "Estados Unidos", "Australia", "D", "L"),
    (2, 30, "Vie 19/06 19:00", "Escocia", "Marruecos", "C", None),
    (2, 31, "Vie 19/06 21:30", "Brasil", "Haití", "C", None),
    (2, 32, "Sáb 20/06 0:00", "Turquía", "Paraguay", "D", None),
    (2, 33, "Sáb 20/06 14:00", "Países Bajos", "Suecia", "F", None),
    (2, 34, "Sáb 20/06 17:00", "Alemania", "Costa de Marfil", "E", None),
    (2, 35, "Sáb 20/06 21:00", "Ecuador", "Curazao", "E", None),
    (2, 36, "Dom 21/06 1:00", "Túnez", "Japón", "F", None),
    (2, 37, "Dom 21/06 13:00", "España", "Arabia Saudita", "G", None),
    (2, 38, "Dom 21/06 16:00", "Bélgica", "Irán", "H", None),
    (2, 39, "Dom 21/06 19:00", "Uruguay", "Cabo Verde", "G", None),
    (2, 40, "Dom 21/06 22:00", "Nueva Zelanda", "Egipto", "H", None),
    (2, 41, "Lun 22/06 14:00", "Argentina", "Austria", "J", None),
    (2, 42, "Lun 22/06 18:00", "Francia", "Irak", "I", None),
    (2, 43, "Lun 22/06 21:00", "Noruega", "Senegal", "I", None),
    (2, 44, "Mar 23/06 0:00", "Jordania", "Argelia", "J", None),
    (2, 45, "Mar 23/06 14:00", "Portugal", "Uzbekistán", "K", None),
    (2, 46, "Mar 23/06 17:00", "Inglaterra", "Ghana", "L", None),
    (2, 47, "Mar 23/06 20:00", "Panamá", "Croacia", "L", None),
    (2, 48, "Mar 23/06 23:00", "Colombia", "RD Congo", "K", None),
    (3, 49, "Mié 24/06 16:00", "Suiza", "Canadá", "B", "V"),
    (3, 50, "Mié 24/06 16:00", "Bosnia & Herzegovina", "Catar", "B", None),
    (3, 51, "Mié 24/06 19:00", "Escocia", "Brasil", "C", None),
    (3, 52, "Mié 24/06 19:00", "Marruecos", "Haití", "C", None),
    (3, 53, "Mié 24/06 22:00", "Sudáfrica", "Corea del Sur", "A", None),
    (3, 54, "Mié 24/06 22:00", "República Checa", "México", "A", "V"),
    (3, 55, "Jue 25/06 17:00", "Ecuador", "Alemania", "E", None),
    (3, 56, "Jue 25/06 17:00", "Curazao", "Costa de Marfil", "E", None),
    (3, 57, "Jue 25/06 20:00", "Túnez", "Países Bajos", "F", None),
    (3, 58, "Jue 25/06 20:00", "Japón", "Suecia", "F", None),
    (3, 59, "Jue 25/06 23:00", "Turquía", "Estados Unidos", "D", "V"),
    (3, 60, "Jue 25/06 23:00", "Paraguay", "Australia", "D", None),
    (3, 61, "Vie 26/06 16:00", "Senegal", "Irak", "I", None),
    (3, 62, "Vie 26/06 16:00", "Noruega", "Francia", "I", None),
    (3, 63, "Vie 26/06 21:00", "Uruguay", "España", "G", None),
    (3, 64, "Vie 26/06 21:00", "Cabo Verde", "Arabia Saudita", "G", None),
    (3, 65, "Sáb 27/06 0:00", "Nueva Zelanda", "Bélgica", "H", None),
    (3, 66, "Sáb 27/06 0:00", "Egipto", "Irán", "H", None),
    (3, 67, "Sáb 27/06 18:00", "Panamá", "Inglaterra", "L", None),
    (3, 68, "Sáb 27/06 18:00", "Croacia", "Ghana", "L", None),
    (3, 69, "Sáb 27/06 20:30", "RD Congo", "Uzbekistán", "K", None),
    (3, 70, "Sáb 27/06 20:30", "Colombia", "Portugal", "K", None),
    (3, 71, "Sáb 27/06 23:00", "Jordania", "Argentina", "J", None),
    (3, 72, "Sáb 27/06 23:00", "Argelia", "Austria", "J", None),
]

# Probabilidades implícitas del mercado (%, sin margen) — Fecha 1, cuotas 8/9-jun (FINDINGS §6)
MERCADO = {
    1: (63.7, 21.8, 14.5), 2: (35.7, 30.2, 34.1), 3: (52.6, 24.9, 22.5),
    4: (47.1, 27.7, 25.1), 5: (10.0, 17.2, 72.8), 6: (59.1, 23.2, 17.7),
    7: (14.9, 20.7, 64.4), 8: (20.9, 26.9, 52.2), 9: (92.7, 4.9, 2.4),
    10: (46.3, 27.1, 26.6), 11: (27.2, 34.0, 38.8), 12: (48.2, 28.4, 23.4),
    13: (88.6, 8.1, 3.3), 14: (56.4, 24.8, 18.8), 15: (12.3, 21.8, 65.9),
    16: (56.9, 25.8, 17.3), 17: (65.9, 21.3, 12.8), 18: (7.8, 15.1, 77.1),
    19: (65.9, 20.8, 13.3), 20: (71.0, 17.2, 11.8), 21: (73.6, 17.5, 8.9),
    22: (54.7, 25.5, 19.8), 23: (47.0, 26.9, 26.1), 24: (12.5, 20.8, 66.8),
}

# Resultados reales: num -> (goles_local, goles_visitante). Completar tras cada fecha.
RESULTADOS = {}

# ---------------------------------------------------------------- modelo
def we(d):
    return 1.0 / (1.0 + 10 ** (-d / 400.0))

def lam_neutral(w):
    if w <= 0.9:
        return 3.90388*w**4 - 0.58486*w**3 - 2.98315*w**2 + 3.13160*w + 0.33193
    x = w - 0.9
    return 308097.45501*x**4 - 42803.04696*x**3 + 2116.35304*x**2 - 9.61869*x + 2.86899

def lam_anfitrion(w):
    if w <= 0.9:
        return -5.42301*w**4 + 15.49728*w**3 - 12.6499*w**2 + 5.36198*w + 0.22863
    x = w - 0.9
    return 231098.16153*x**4 - 30953.10199*x**3 + 1347.51495*x**2 - 1.63074*x + 2.54747

def mu_visitante(w):  # w = expectativa del anfitrión
    if w < 0.1:
        x = w - 0.1
        return 90173.57949*x**4 + 10064.38612*x**3 + 218.6628*x**2 - 11.06198*x + 2.28291
    return -1.25010*w**4 - 1.99984*w**3 + 6.54946*w**2 - 5.83979*w + 2.80352

def pois(l, k):
    return exp(-l) * l**k / factorial(k)

def matriz(lam, mu):
    m = [[pois(lam, h) * pois(mu, a) for a in range(MAXG + 1)] for h in range(MAXG + 1)]
    m[0][0] *= 1 - lam * mu * RHO
    m[0][1] *= 1 + lam * RHO
    m[1][0] *= 1 + mu * RHO
    m[1][1] *= 1 - RHO
    s = sum(sum(fila) for fila in m)
    return [[x / s for x in fila] for fila in m]

def probs_1x2(m):
    p1 = sum(m[h][a] for h in range(MAXG + 1) for a in range(MAXG + 1) if h > a)
    px = sum(m[i][i] for i in range(MAXG + 1))
    return p1, px, 1.0 - p1 - px

def marcador_pick(m, pick_idx):
    """Marcador más probable entre los compatibles con el pick (1/X/2)."""
    if pick_idx == 0:
        celdas = [(m[h][a], h, a) for h in range(MAXG + 1) for a in range(MAXG + 1) if h > a]
    elif pick_idx == 1:
        celdas = [(m[i][i], i, i) for i in range(MAXG + 1)]
    else:
        celdas = [(m[h][a], h, a) for h in range(MAXG + 1) for a in range(MAXG + 1) if h < a]
    _, h, a = max(celdas)
    return h, a

def d_partido(elo, loc, vis, host):
    return elo[loc] - elo[vis] + (HA if host == "L" else 0) - (HA if host == "V" else 0)

def evaluar(elo, partido):
    _, num, _, loc, vis, _, host = partido
    d = d_partido(elo, loc, vis, host)
    w = we(d)  # expectativa del listado como local
    if host == "L":
        lam, mu = lam_anfitrion(w), mu_visitante(w)
    elif host == "V":
        wh = 1.0 - w  # expectativa del anfitrión (que figura de visitante)
        lam, mu = mu_visitante(wh), lam_anfitrion(wh)
    else:
        lam, mu = lam_neutral(w), lam_neutral(1.0 - w)
    m = matriz(lam, mu)
    pm = probs_1x2(m)
    if num in MERCADO:
        q = [x / 100.0 for x in MERCADO[num]]
        p = [W_MERCADO * q[i] + (1 - W_MERCADO) * pm[i] for i in range(3)]
        s = sum(p)
        p = tuple(x / s for x in p)
    else:
        p = pm
    return {"p": p, "p_modelo": pm, "lam": lam, "mu": mu, "matriz": m, "d": d}

def actualizar_elo(elo, resultados):
    nuevo = dict(elo)
    for partido in MATCHES:
        _, num, _, loc, vis, _, host = partido
        if num not in resultados:
            continue
        gl, gv = resultados[num]
        w_exp = we(d_partido(nuevo, loc, vis, host))
        w_real = 1.0 if gl > gv else 0.5 if gl == gv else 0.0
        n = abs(gl - gv)
        g = 1.0 if n < 2 else 1.5 if n == 2 else (11 + n) / 8.0
        delta = K * g * (w_real - w_exp)
        nuevo[loc] += delta
        nuevo[vis] -= delta
    return nuevo

# ---------------------------------------------------------------- salida
def tier(pmax):
    return "FIJA" if pmax >= 0.60 else "PROBABLE" if pmax >= 0.45 else "PAREJA"

def main():
    elo = actualizar_elo(ELO, RESULTADOS)
    lineas = ["# Tablas generadas por tools/modelo.py", ""]
    resumen = {"FIJA": 0, "PROBABLE": 0, "PAREJA": 0}
    for f in (1, 2, 3):
        fuente = "blend 60% mercado / 40% modelo" if f == 1 else "modelo puro (recalcular con resultados)"
        lineas += [f"## Fecha {f} ({fuente})", "",
                   "| # | Partido | Gr | P1 | PX | P2 | Pick | Marc. | Confianza | Flags |",
                   "|---|---|---|---|---|---|---|---|---|---|"]
        for partido in [x for x in MATCHES if x[0] == f]:
            _, num, dia, loc, vis, gr, host = partido
            if num in RESULTADOS:
                gl, gv = RESULTADOS[num]
                lineas.append(f"| {num} | {loc}–{vis} | {gr} | — | — | — | jugado | {gl}-{gv} | — | resultado real |")
                continue
            r = evaluar(elo, partido)
            p1, px, p2 = r["p"]
            pick_idx = [p1, px, p2].index(max(p1, px, p2))
            pick = ["1", "X", "2"][pick_idx]
            t = tier(max(p1, px, p2))
            resumen[t] += 1
            flags = []
            if px >= 0.28 and max(p1, p2) - px <= 0.08:
                flags.append("X jugable")
            if num in MERCADO:
                q = MERCADO[num]
                pm = r["p_modelo"]
                if list(q).index(max(q)) != list(pm).index(max(pm)):
                    flags.append("mercado≠modelo")
            if host:
                flags.append("localía " + (loc if host == "L" else vis))
            h, a = marcador_pick(r["matriz"], pick_idx)
            lineas.append(
                f"| {num} | {loc}–{vis} | {gr} | {p1*100:.0f}% | {px*100:.0f}% | {p2*100:.0f}% "
                f"| **{pick}** | {h}-{a} | {t} | {', '.join(flags)} |")
        lineas.append("")
    lineas += ["## Resumen de confianza", "",
               f"- FIJA (≥60%): {resumen['FIJA']} partidos",
               f"- PROBABLE (45–60%): {resumen['PROBABLE']} partidos",
               f"- PAREJA (<45%): {resumen['PAREJA']} partidos"]
    out = __file__.rsplit("\\", 1)[0] + "\\salida_modelo.md"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lineas))
    print(f"OK -> {out}")
    print(f"FIJA {resumen['FIJA']} | PROBABLE {resumen['PROBABLE']} | PAREJA {resumen['PAREJA']}")

if __name__ == "__main__":
    main()

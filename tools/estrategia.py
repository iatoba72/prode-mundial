# -*- coding: utf-8 -*-
"""Capa de ESTRATEGIA sobre el modelo (no modifica modelo.py).

Convierte las probabilidades del modelo en PICKS para GANAR el prode bajo el
reglamento 12/5/2, para el caso: pozo chico (amigos), objetivo 1º puesto, jugador
con ventaja de modelo.

Lógica (ver metodologia.md §9): en un pozo chico tu ventaja ya te pone arriba; la
varianza alta la regala. Entonces se juega la ventaja en los partidos claros y se
toma solo la varianza "gratis": el empate 1-1 en los partidos parejos (que el pozo
casi nunca pronostica) y los contras del modelo (mercado≠modelo, sesgo de nombre).

Dial de varianza (env MODO):
  SEGURO      — marcador de máxima esperanza de puntos. Mínima varianza ("colocar").
  EQUILIBRADO — EV, pero toma el empate cuando el empate ES el marcador de máximo EV.
  GANADOR     — (default) agresión selectiva: marcador modal (máx. prob. del exacto 12)
                en partidos claros + empate 1-1 en los parejos (X jugable).

Genera tools/salida_estrategia.md. Marca cada pick: chalk / X libre / contra.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
import modelo as M

MODO = os.environ.get("MODO", "GANADOR").upper()
N = M.MAXG + 1
CAND = range(0, 8)


def pts(pa, pb, ha, hb):
    """Reglamento del prode: 12 exacto / 5 resultado / 2 goles de un equipo (suman)."""
    if pa == ha and pb == hb:
        return 12
    s = 0
    if ((pa > pb) - (pa < pb)) == ((ha > hb) - (ha < hb)):
        s += 5
    if pa == ha:
        s += 2
    if pb == hb:
        s += 2
    return s


def blend_consistente(m, p_obj):
    """Matriz de marcadores reescalada para que sus marginales 1X2 == p_obj (blend)."""
    p1, px, p2 = M.probs_1x2(m)
    f = (p_obj[0] / p1 if p1 else 0.0,
         p_obj[1] / px if px else 0.0,
         p_obj[2] / p2 if p2 else 0.0)
    return [[m[h][a] * f[0 if h > a else 1 if h == a else 2] for a in range(N)] for h in range(N)]


def ev(Q, pa, pb):
    return sum(Q[h][a] * pts(pa, pb, h, a) for h in range(N) for a in range(N))


def ev_max(Q):
    best, bev = (0, 0), -1.0
    for pa in CAND:
        for pb in CAND:
            e = ev(Q, pa, pb)
            if e > bev:
                bev, best = e, (pa, pb)
    return best, bev


def modal(Q, idx):
    """Marcador de mayor probabilidad dentro del resultado idx (0=local,1=empate,2=visita).
    Maximiza la probabilidad de pegar el marcador EXACTO (12 pts)."""
    if idx == 0:
        cells = [(Q[h][a], h, a) for h in range(N) for a in range(N) if h > a]
    elif idx == 1:
        cells = [(Q[i][i], i, i) for i in range(N)]
    else:
        cells = [(Q[h][a], h, a) for h in range(N) for a in range(N) if h < a]
    _, h, a = max(cells)
    return h, a


def es_coinflip(p):
    """Partido parejo donde el empate es jugable (misma def. que el flag del modelo)."""
    p1, px, p2 = p
    return px >= 0.28 and max(p1, p2) - px <= 0.08


def contra_mercado(num, r):
    if num not in M.MERCADO:
        return False
    q = M.MERCADO[num]
    return list(q).index(max(q)) != list(r["p_modelo"]).index(max(r["p_modelo"]))


def seleccionar(num, r):
    """Devuelve (idx_resultado, (h,a), ev_pick, tipo)."""
    p = r["p"]
    Q = blend_consistente(r["matriz"], p) if num in M.MERCADO else r["matriz"]
    base = list(p).index(max(p))
    (ea, eb), _ = ev_max(Q)
    ev_idx = 0 if ea > eb else 1 if ea == eb else 2
    contra = contra_mercado(num, r)

    if MODO == "SEGURO":
        idx, (h, a) = ev_idx, (ea, eb)
        tipo = "contra" if contra else "EV"
    elif MODO == "EQUILIBRADO":
        if ev_idx == 1 and base != 1:
            idx, (h, a), tipo = 1, (ea, eb), "X libre"
        else:
            idx, (h, a) = ev_idx, (ea, eb)
            tipo = "contra" if contra else "EV"
    else:  # GANADOR
        if es_coinflip(p):
            idx, (h, a), tipo = 1, modal(Q, 1), "X libre"
        else:
            idx, (h, a) = base, modal(Q, base)
            tipo = "contra" if contra else "chalk"
    return idx, (h, a), ev(Q, h, a), tipo


def pick_puro(r):
    """Lo que entrega modelo.py: argmax(1X2) + marcador modal de ese resultado."""
    idx = list(r["p"]).index(max(r["p"]))
    return idx, M.marcador_pick(r["matriz"], idx)


SIMB = ["1", "X", "2"]
cambios = []
lineas = [f"# Picks de estrategia — MODO {MODO}", "",
          "> Generado por tools/estrategia.py sobre el modelo. Reglamento 12/5/2.",
          "> `chalk` = favorito (jugás la ventaja) · `X libre` = empate 1-1 en partido parejo "
          "(varianza gratis, el pozo no lo juega) · `contra` = el modelo va contra el mercado.", ""]
ev_tot = 0.0
for f in (1, 2, 3):
    fuente = "blend 60/40 con mercado" if f == 1 else "modelo puro (recalcular con resultados)"
    lineas += [f"## Fecha {f} ({fuente})", "",
               "| # | Partido | Gr | P1 | PX | P2 | Pick | Marc. | EV | Tipo |",
               "|---|---|---|---|---|---|---|---|---|---|"]
    for partido in [x for x in M.MATCHES if x[0] == f]:
        _, num, dia, loc, vis, gr, host = partido
        r = M.evaluar(M.ELO, partido)
        idx, (h, a), evp, tipo = seleccionar(num, r)
        ev_tot += evp
        ip, (hp, ap) = pick_puro(r)
        if (idx, h, a) != (ip, hp, ap):
            cambios.append((num, loc, vis, f"{SIMB[ip]} {hp}-{ap}", f"{SIMB[idx]} {h}-{a}", tipo))
        p1, px, p2 = r["p"]
        lineas.append(f"| {num} | {loc}–{vis} | {gr} | {p1*100:.0f}% | {px*100:.0f}% | {p2*100:.0f}% "
                      f"| **{SIMB[idx]}** | {h}-{a} | {evp:.2f} | {tipo} |")
    lineas.append("")

lineas += ["## Cambios vs modelo puro (argmax + marcador modal)", ""]
if cambios:
    lineas += ["| # | Partido | Modelo puro | Estrategia | Tipo |", "|---|---|---|---|---|"]
    for num, loc, vis, a_puro, a_est, tipo in cambios:
        lineas.append(f"| {num} | {loc}–{vis} | {a_puro} | **{a_est}** | {tipo} |")
else:
    lineas.append("(ninguno)")
lineas += ["", f"EV total esperado (72 partidos): **{ev_tot:.1f} pts** (modo {MODO})."]

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "salida_estrategia.md")
with open(out, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lineas))
print(f"OK -> {out}  (MODO={MODO})")
print(f"Cambios vs modelo puro: {len(cambios)}")
for num, loc, vis, a_puro, a_est, tipo in cambios:
    print(f"  #{num} {loc}–{vis}: {a_puro}  ->  {a_est}  [{tipo}]")
print(f"EV total: {ev_tot:.1f} pts")

# -*- coding: utf-8 -*-
"""AUDITORÍA DE OBJETIVO (no modifica modelo.py).

El modelo elige pick = argmax(P1,PX,P2) y muestra el marcador MODAL del resultado.
Pero el prode puntúa: 12 (marcador exacto) / 5 (resultado) / 2 (goles de UN equipo),
y suman. Bajo ese reglamento, el pronóstico óptimo es el MARCADOR que maximiza la
esperanza de puntos sobre la matriz de probabilidades que el modelo ya calcula.

Este script compara, partido por partido, lo que entrega hoy el modelo contra el
marcador de máxima esperanza de puntos, y suma los puntos esperados que se dejan
sobre la mesa.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
import modelo as M

CAND = range(0, 8)  # marcadores candidatos a pronosticar (0..7 por lado, sobra)


def pts(pa, pb, ha, hb):
    """Puntos del reglamento para pronóstico (pa,pb) ante resultado real (ha,hb)."""
    if pa == ha and pb == hb:
        return 12
    s = 0
    if ((pa > pb) - (pa < pb)) == ((ha > hb) - (ha < hb)):  # mismo resultado 1/X/2
        s += 5
    if pa == ha:  # goles del local
        s += 2
    if pb == hb:  # goles del visitante
        s += 2
    return s


def blend_consistente(m, p_obj):
    """Reescala la matriz de marcadores para que sus marginales 1X2 == p_obj
    (mantiene la FORMA de marcadores del modelo, pero usa el 1X2 del blend con mercado)."""
    p1, px, p2 = M.probs_1x2(m)
    P1, PX, P2 = p_obj
    f = (P1 / p1 if p1 else 0.0, PX / px if px else 0.0, P2 / p2 if p2 else 0.0)
    Q = []
    for h in range(M.MAXG + 1):
        fila = []
        for a in range(M.MAXG + 1):
            k = 0 if h > a else 1 if h == a else 2
            fila.append(m[h][a] * f[k])
        Q.append(fila)
    return Q


def ev(Q, pa, pb):
    return sum(Q[h][a] * pts(pa, pb, h, a)
               for h in range(M.MAXG + 1) for a in range(M.MAXG + 1))


def mejor(Q):
    best, bev = (0, 0), -1.0
    for pa in CAND:
        for pb in CAND:
            e = ev(Q, pa, pb)
            if e > bev:
                bev, best = e, (pa, pb)
    return best, bev


def pick_hoy(r):
    p = r["p"]
    idx = list(p).index(max(p))
    return ["1", "X", "2"][idx], M.marcador_pick(r["matriz"], idx)


tot = {1: [0.0, 0.0, 0], 2: [0.0, 0.0, 0], 3: [0.0, 0.0, 0]}
print(f"{'#':>3}  {'partido':30} {'P1/PX/P2':>13}  {'hoy':>5}{'EV':>6}   {'ópt':>5}{'EV':>6}{'Δ':>6}  nota")
print("-" * 96)
for p in M.MATCHES:
    f, num, dia, loc, vis, gr, host = p
    r = M.evaluar(M.ELO, p)
    Q = blend_consistente(r["matriz"], r["p"]) if num in M.MERCADO else r["matriz"]
    pick, (ha, hb) = pick_hoy(r)
    e_hoy = ev(Q, ha, hb)
    (oa, ob), e_opt = mejor(Q)
    res = "1" if oa > ob else "X" if oa == ob else "2"
    nota = "" if res == pick else f"resultado {pick}->{res}"
    if res != pick:
        tot[f][2] += 1
    tot[f][0] += e_hoy
    tot[f][1] += e_opt
    pr = "/".join(f"{x*100:.0f}" for x in r["p"])
    print(f"{num:>3}  {(loc + '–' + vis):30.30} {pr:>13}  "
          f"{f'{ha}-{hb}':>5}{e_hoy:6.2f}   {f'{oa}-{ob}':>5}{e_opt:6.2f}{e_opt - e_hoy:6.2f}  {nota}")
    if num in (24, 48, 72):
        print("-" * 96)
print("=" * 96)
for f in (1, 2, 3):
    a, o, c = tot[f]
    print(f"FECHA {f}:  EV hoy {a:6.2f} pts  |  EV óptimo {o:6.2f} pts  |  "
          f"ganancia +{o - a:5.2f} pts  |  cambia el RESULTADO en {c}/24 partidos")
A = sum(tot[f][0] for f in (1, 2, 3))
O = sum(tot[f][1] for f in (1, 2, 3))
print(f"TOTAL 72: EV hoy {A:6.1f}  |  EV óptimo {O:6.1f}  |  ganancia +{O - A:.1f} pts esperados")

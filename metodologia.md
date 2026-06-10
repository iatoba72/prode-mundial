# Metodología — Modelo de pronóstico Prode Mundial 2026

Implementación: `tools/modelo.py` (Python puro, sin dependencias). Insumos y justificación: `FINDINGS.md`.

## Pipeline

```
Elo (9-jun-2026) ──► expectativa de victoria We ──► goles esperados (λ, μ) ──► matriz Poisson 11×11
                                                                            + corrección Dixon-Coles
            cuotas de mercado (Fecha 1) ──► prob. implícitas sin margen ──► BLEND 60/40 ──► P1/PX/P2
                                                                                    │
                                                                  pick = argmax · marcador = celda modal
```

## 1. Expectativa de victoria (Elo)

`We = 1 / (1 + 10^(−d/400))`, con `d = Elo_local − Elo_visitante + HA`.

- **HA = +100** puntos solo para el anfitrión real jugando en su país (México, USA, Canadá — los 9 partidos confirmados en `FINDINGS.md` §1). Todo el resto es cancha neutral (HA=0). Es el estándar de eloratings.net y resultó óptimo en backtests (hjjbh1314).
- En la Fecha 3 los anfitriones figuran como "visitante" (Chequia–México, Turquía–USA, Suiza–Canadá): el HA se aplica igual al anfitrión.

## 2. De We a goles esperados — polinomio cuártico (Football Rankings 2020 / Csató & Gyimesi, arXiv 2502.08565)

Cancha neutral, goles del equipo con expectativa W (el rival usa 1−W):

```
W ≤ 0.9:  λ(W) = 3.90388·W⁴ − 0.58486·W³ − 2.98315·W² + 3.13160·W + 0.33193
W > 0.9:  λ(W) = 308097.45501·(W−0.9)⁴ − 42803.04696·(W−0.9)³ + 2116.35304·(W−0.9)² − 9.61869·(W−0.9) + 2.86899
```

Partidos con anfitrión (W = We del anfitrión):

```
anfitrión  W ≤ 0.9: λ = −5.42301·W⁴ + 15.49728·W³ − 12.6499·W² + 5.36198·W + 0.22863
           W > 0.9: λ = 231098.16153·(W−0.9)⁴ − 30953.10199·(W−0.9)³ + 1347.51495·(W−0.9)² − 1.63074·(W−0.9) + 2.54747
visitante  W < 0.1: μ = 90173.57949·(W−0.1)⁴ + 10064.38612·(W−0.1)³ + 218.6628·(W−0.1)² − 11.06198·(W−0.1) + 2.28291
           W ≥ 0.1: μ = −1.25010·W⁴ − 1.99984·W³ + 6.54946·W² − 5.83979·W + 2.80352
```

Sanity check: a Elo iguales en neutral, λ = μ ≈ 1,32 (total ≈ 2,6 goles — consistente con el histórico 2,5).

## 3. Matriz de marcadores: Poisson + Dixon-Coles

Goles ~ Poisson(λ) y Poisson(μ) independientes, matriz 0–10 × 0–10, con corrección Dixon-Coles en los marcadores cortos (ρ = −0,11):

```
τ(0,0) = 1 − λμρ   τ(0,1) = 1 + λρ   τ(1,0) = 1 + μρ   τ(1,1) = 1 − ρ
```

(con ρ negativo sube la probabilidad de 0-0 y 1-1 y baja la de 1-0/0-1 — corrige la subestimación clásica del empate). Luego se renormaliza.

- `P1 = Σ h>a`, `PX = Σ h=a`, `P2 = Σ h<a`. A Elo parejos esto da PX ≈ 27–28%, dentro del rango histórico calibrado (21–24% promedio incondicional).
- **Marcador sugerido** = celda de mayor probabilidad de la matriz (modo).

## 4. Blend con mercado (solo donde hay cuotas)

`p_final = 0,6 · p_mercado + 0,4 · p_modelo` (renormalizado).

- Justificación: el consenso de cuotas fue el mejor predictor en 2018 y 2022 (Zeileis; Spearman 0,704 vs 0,592 del Elo) y ningún repo abierto le gana al mercado. El 40% de modelo amortigua cuotas ruidosas de selecciones chicas.
- Cobertura actual: los 24 partidos de la Fecha 1 (cuotas 8/9-jun). **Fechas 2 y 3 van a modelo puro** y se recalculan con cuotas frescas + Elo actualizado cuando lleguen (ver §7).

## 5. Pick y niveles de confianza

- **Pick prode = argmax(P1, PX, P2)** — óptimo en esperanza para puntaje plano.
- Tiers: **FIJA** (max ≥ 60%), **PROBABLE** (45–60%), **PAREJA** (< 45%).
- **X jugable**: se marca cuando PX queda a ≤ 5 puntos del máximo — son los únicos partidos donde apostar al empate tiene sentido (duelos muy parejos; en Fecha 3, además, pares que especulan).

## 6. Ajustes que NO hacemos (decisión consciente)

- **Sin ajuste manual por lesiones/forma**: el Elo del 9-jun ya digirió los amistosos de junio (la derrota de PB con Argelia, las goleadas de Bélgica, etc.). Sumar castigos a mano duplicaría la señal. Las lesiones se reflejan en la *justificación* y el *tier* de cada pick, no en el número.
- **Sin malus al campeón defensor** (Argentina): señal histórica débil y rota en 2022.
- **Sin bonus por altitud extra**: el +100 de localía ya promedia el efecto Azteca.

## 7. Recálculo entre fechas (para Fechas 2 y 3)

Después de cada fecha, `tools/modelo.py` actualiza el Elo con los resultados reales (cargarlos en `RESULTADOS` dentro del script o en `fixture.md`):

```
R' = R + K·G·(W_real − We)      K = 60 (mundial)
G = 1 (dif. 0 o 1 gol) · 1,5 (dif. 2) · (11+N)/8 (dif. N ≥ 3)
```

Una sorpresa grande mueve ~40–50 pts de Elo ≈ 5–7% de probabilidad en el partido siguiente. Además, antes de la Fecha 3 hay que revisar **incentivos de tabla** (equipos ya clasificados que rotan, pares donde el empate sirve a ambos — con 8 de 12 terceros avanzando, el empate en F3 vale más que lo histórico).

## 8. Expectativa realista (gestión de expectativas del prode)

Sobre 72 partidos: azar ≈ 24 aciertos; siempre-favorito ≈ 36; **este modelo bien calibrado: 40–43 (55–60%)**. Superar 60% requiere además suerte. Habrá ~1 batacazo histórico y 4–6 upsets moderados por fecha — es matemáticamente esperable errar esos.

## 9. Estrategia de prode: puntaje 12/5/2, dial de varianza y pozo chico

Implementación: `tools/estrategia.py` (capa sobre el modelo; **no toca `modelo.py`**). Diagnóstico que la justifica: `tools/auditoria_puntajes.py`. Tabla generada: `tools/salida_estrategia.md`.

**El reglamento real NO es 1X2 plano.** Marcador exacto = **12** · resultado (ganador/empate) = **5** · goles de un equipo = **2** (suman; máx. en el caso no-exacto = 7). Desempate = más marcadores exactos. **El marcador, no el resultado, es la moneda.**

**Auditoría del objetivo.** Reoptimizar cada pick a máxima esperanza de puntos (en vez del "marcador modal del argmax" que ya hacía el modelo) cambia el resultado en **1 de 72** partidos y gana **~1,2 pts** sobre toda la fase de grupos. Conclusión: el modelo ya estaba bien; **no se reescribe el objetivo**. EV del modelo: **~351 pts/72** (~4,9 por partido).

**Teoría del pozo chico (objetivo 1º puesto).** Con pocos rivales y ventaja de modelo, tu esperanza ya te pone arriba; la varianza alta *regala* esa ventaja (cada favorito +EV que abandonás por "diferenciarte" es una moneda al aire). La varianza solo hace falta para escapar de pozos grandes. Por eso: **jugar la ventaja y tomar únicamente la varianza gratis.**

**Dial de varianza (`MODO`, variable de entorno):**
- `SEGURO` — marcador de máximo EV (mínima varianza). EV ≈ **352** pts/72. Para "colocar".
- `EQUILIBRADO` — EV, tomando el empate cuando es el marcador de máximo EV.
- `GANADOR` *(default)* — agresión selectiva: en partidos claros, **marcador modal** = máxima probabilidad del exacto 12 (cuesta ~1 pt de EV vs SEGURO pero sube el techo); en partidos parejos (X jugable: `PX ≥ 28%` y a `≤ 8 pts` del favorito) **empate 1-1**; los contras del modelo (mercado≠modelo) se respetan. EV ≈ **351** pts/72.

**Las dos jugadas de varianza libre (modo GANADOR):**
1. **Empate 1-1 en partidos parejos** — los rivales casuales casi nunca pronostican empates; si entra, el salto es grande (12 si exacto, 5 si resultado) mientras ellos sacan 0. Cuesta ~0 en EV.
2. **Marcador modal (no el "obvio")** en partidos confiables — maximiza la chance del exacto 12, que es donde se define un pozo chico (todos cobran los 5 del favorito).

**Lo que NO se hace:** abandonar favoritos +EV por diferenciarse donde no hay borde (USA–Paraguay, PB–Japón *parecen* parejos pero el favorito es claro); desviar el exacto hacia marcadores "raros" a ciegas (sin ver las jugadas rivales, el modal ya es la mejor apuesta al 12).

**Cambios GANADOR vs modelo puro (4, todos "X libre"):** F1 #2 Corea–Chequia (1-1); F3 #55 Ecuador–Alemania, #64 Cabo Verde–Arabia, #70 Colombia–Portugal (1-1). En F2 no hay partidos parejos que crucen el umbral.

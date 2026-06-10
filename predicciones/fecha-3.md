# Predicciones — FECHA 3 (Mié 24/06 – Sáb 27/06) — PROVISIONAL (recalcular sí o sí)

> ⚠️⚠️ La Fecha 3 es **estructuralmente distinta**: partidos simultáneos por grupo y, para entonces,
> habrá equipos ya clasificados (rotaciones) y pares donde **el empate les sirve a los dos** — con 8 de
> 12 terceros avanzando, la X vale más que lo histórico. Estos picks son el baseline de modelo puro
> con Elo de hoy; **recalcular tras la Fecha 2 es obligatorio** (`tools/modelo.py` + revisar incentivos
> de tabla a mano).

## Tabla de carga rápida (baseline)

| # | Partido | Pick | Marcador | P(pick) | Confianza |
|---|---|---|---|---|---|
| 49 | Suiza–Canadá | **2** | 0-1 | 39% | 🔴 PAREJA |
| 50 | Bosnia–Catar | **1** | 2-0 | 58% | 🟡 PROBABLE |
| 51 | Escocia–Brasil | **2** | 0-2 | 63% | 🟢 FIJA |
| 52 | Marruecos–Haití | **1** | 2-0 | 73% | 🟢 FIJA |
| 53 | Sudáfrica–Corea del Sur | **2** | 0-2 | 68% | 🟢 FIJA |
| 54 | República Checa–México | **2** | 0-2 | 67% | 🟢 FIJA |
| 55 | Ecuador–Alemania | **1** | 2-1 | 36% | 🔴 PAREJA (X jugable) |
| 56 | Curazao–Costa de Marfil | **2** | 0-2 | 71% | 🟢 FIJA |
| 57 | Túnez–Países Bajos | **2** | 0-2 | 77% | 🟢 FIJA |
| 58 | Japón–Suecia | **1** | 2-0 | 61% | 🟢 FIJA |
| 59 | Turquía–Estados Unidos | **1** | 1-0 | 41% | 🔴 PAREJA |
| 60 | Paraguay–Australia | **1** | 2-1 | 42% | 🔴 PAREJA |
| 61 | Senegal–Irak | **1** | 2-0 | 69% | 🟢 FIJA |
| 62 | Noruega–Francia | **2** | 1-2 | 55% | 🟡 PROBABLE |
| 63 | Uruguay–España | **2** | 0-2 | 71% | 🟢 FIJA |
| 64 | Cabo Verde–Arabia Saudita | **1** | 2-1 | 37% | 🔴 PAREJA (X jugable) |
| 65 | Nueva Zelanda–Bélgica | **2** | 0-2 | 79% | 🟢 FIJA |
| 66 | Egipto–Irán | **2** | 1-2 | 45% | 🔴 PAREJA |
| 67 | Panamá–Inglaterra | **2** | 0-2 | 74% | 🟢 FIJA |
| 68 | Croacia–Ghana | **1** | 2-0 | 84% | 🟢 FIJA |
| 69 | RD Congo–Uzbekistán | **2** | 1-2 | 43% | 🔴 PAREJA |
| 70 | Colombia–Portugal | **2** | 1-2 | 36% | 🔴 PAREJA (X jugable) |
| 71 | Jordania–Argentina | **2** | 0-3 | 89% | 🟢 FIJA |
| 72 | Argelia–Austria | **2** | 1-2 | 44% | 🔴 PAREJA |

**14 fijas · 2 probables · 8 parejas** — la fecha más incierta, como corresponde.

## Análisis (los puntos calientes)

- **Suiza–Canadá (2, 39%)**: la localía de Vancouver da vuelta un Elo casi idéntico (1891 vs 1788+100). Si ambos llegan clasificados (probable), partido de especulación → X muy jugable tras recálculo.
- **Ecuador–Alemania (1, 36/29/35)**: moneda pura por el 1º del grupo E. Alemania ganó el único precedente (3-0 en 2006), pero este Ecuador es top-9 Elo. De los mejores candidatos a X del torneo.
- **Colombia–Portugal (2, 36/29/36)**: el partidazo de Miami, literalmente 50-50 (1 punto porcentual de diferencia). Si ambos llegan con 6 puntos, la X es el pick racional — confirmar con la tabla.
- **Turquía–USA / Paraguay–Australia (grupo D)**: simultáneos y probablemente definitorios; el grupo más parejo del Mundial (4 equipos en ~180 pts de Elo). Baseline: Turquía y Paraguay.
- **Cabo Verde–Arabia Saudita (1, 37%)**: el "partido de los puntos" del grupo G — quien gane casi seguro es tercero con chances de avanzar. CV llegó mejor (3-0 a Serbia).
- **Egipto–Irán (2) / Argelia–Austria (2) / RD Congo–Uzbekistán (2)**: parejas con sesgo leve; cualquier resultado de F1/F2 los da vuelta.
- **Noruega–Francia (2)**: Francia favorita (55%) pero si llega clasificada y Noruega se juega la vida, el incentivo se invierte. Vigilar.
- **Uruguay–España (2)**: dato color: España NUNCA le ganó a Uruguay en Mundiales (2-2 en 1950, 0-0 en 1990). El Elo dice España cómodo (71%); si España llega clasificada y rota, ojo.
- **Escocia–Brasil (2)**: Escocia jamás le ganó a Brasil en 4 cruces mundialistas. Riesgo único: Brasil clasificado que rota masivamente.
- Las fijas de los grandes contra débiles (Jordania–Argentina, Panamá–Inglaterra, NZ–Bélgica, Túnez–PB) se mantienen incluso con rotación — la brecha de plantel aguanta.

## Procedimiento de recálculo (post-Fecha 2)

1. Cargar resultados de F1+F2 en `RESULTADOS` de `tools/modelo.py` y correr → nuevo Elo + nuevas probabilidades.
2. Armar la tabla de posiciones de cada grupo y marcar: clasificados seguros (rotación posible), eliminados (sueltos, peligrosos), y pares donde el empate clasifica a ambos → subir X a mano en esos casos.
3. Buscar cuotas frescas de los 24 partidos (a esa altura el mercado ya las tiene afinadas) y reactivar el blend 60/40 agregándolas a `MERCADO`.

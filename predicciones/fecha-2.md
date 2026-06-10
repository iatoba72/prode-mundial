# Predicciones — FECHA 2 (Jue 18/06 – Mar 23/06) — PROVISIONAL

> ⚠️ **Recalcular después de la Fecha 1** (cargar resultados en `tools/modelo.py` → `RESULTADOS` y
> volver a correr; además habrá cuotas frescas para blendear). Estas predicciones son **modelo puro**
> (Elo-Poisson sin mercado): en partidos de brecha extrema el modelo es más confiado que el mercado
> (~97% donde el mercado diría ~88-90%) — los picks son robustos, los porcentajes leelos con ese sesgo.

## Tabla de carga rápida

| # | Partido | Pick | Marcador | P(pick) | Confianza |
|---|---|---|---|---|---|
| 25 | República Checa–Sudáfrica | **1** | 2-0 | 65% | 🟢 FIJA |
| 26 | Suiza–Bosnia | **1** | 2-0 | 75% | 🟢 FIJA |
| 27 | Canadá–Catar | **1** | 3-0 | 88% | 🟢 FIJA |
| 28 | México–Corea del Sur | **1** | 2-0 | 65% | 🟢 FIJA |
| 29 | Estados Unidos–Australia | **1** | 1-0 | 44% | 🔴 PAREJA |
| 30 | Escocia–Marruecos | **2** | 1-2 | 41% | 🔴 PAREJA |
| 31 | Brasil–Haití | **1** | 3-0 | 90% | 🟢 FIJA |
| 32 | Turquía–Paraguay | **1** | 2-1 | 45% | 🔴 PAREJA |
| 33 | Países Bajos–Suecia | **1** | 2-0 | 67% | 🟢 FIJA |
| 34 | Alemania–Costa de Marfil | **1** | 2-0 | 67% | 🟢 FIJA |
| 35 | Ecuador–Curazao | **1** | 4-0 | 94% | 🟢 FIJA |
| 36 | Túnez–Japón | **2** | 0-2 | 73% | 🟢 FIJA |
| 37 | España–Arabia Saudita | **1** | 5-0 | 97% | 🟢 FIJA |
| 38 | Bélgica–Irán | **1** | 2-1 | 51% | 🟡 PROBABLE |
| 39 | Uruguay–Cabo Verde | **1** | 2-0 | 77% | 🟢 FIJA |
| 40 | Nueva Zelanda–Egipto | **2** | 1-2 | 53% | 🟡 PROBABLE |
| 41 | Argentina–Austria | **1** | 2-0 | 73% | 🟢 FIJA |
| 42 | Francia–Irak | **1** | 3-0 | 90% | 🟢 FIJA |
| 43 | Noruega–Senegal | **1** | 2-1 | 41% | 🔴 PAREJA |
| 44 | Jordania–Argelia | **2** | 1-2 | 45% | 🟡 PROBABLE |
| 45 | Portugal–Uzbekistán | **1** | 2-0 | 72% | 🟢 FIJA |
| 46 | Inglaterra–Ghana | **1** | 4-0 | 95% | 🟢 FIJA |
| 47 | Panamá–Croacia | **2** | 0-2 | 60% | 🟡 PROBABLE |
| 48 | Colombia–RD Congo | **1** | 2-0 | 78% | 🟢 FIJA |

**14 fijas · 4 probables · 4 parejas** (y 2 fijas extremas que el recálculo puede matizar).

## Análisis (lo que define la fecha)

- **México–Corea (1)**: localía en Guadalajara (1.566 m) y un H2H mundialista 2/2 para México (1998, 2018). Corea es el rival directo por el 2º puesto del grupo A — si México pincha en el debut, este pick se revisa.
- **USA–Australia (1, finito)**: otra vez el problema USA — Australia tiene Elo casi igual (1777 vs 1726+100 de localía en Seattle). Si USA pierde con Paraguay en F1, acá puede convenir la X o el 2.
- **Escocia–Marruecos (2, finito)**: 31/29/41. Marruecos tiene mejor Elo (1827 vs 1782) y el precedente de 1998 (3-0). Pero Escocia llega goleando y Marruecos estrena DT. El recálculo post-F1 es clave acá.
- **Turquía–Paraguay (1, finito)**: 45/28/27, casi coin flip con sesgo turco (Elo 1911 vs 1834).
- **Noruega–Senegal (1, MUY finito)**: 41/29/30 — el partidazo de la fecha. Haaland vs el campeón de África. El Elo da a Noruega por 47 pts; los resultados de la F1 (Francia–Senegal e Irak–Noruega) van a mover mucho este número.
- **Bélgica–Irán (1)**: Irán es el rival incómodo clásico; Bélgica en forma brutal. 51% — probable apenas.
- **Jordania–Argelia (2)**: Argelia favorita pero con la altura del compromiso post-Argentina; 45%.
- **Fijas extremas** (España 5-0, Inglaterra 4-0, Ecuador 4-0, Brasil 3-0, Francia 3-0): picks seguros; los marcadores son el modo del Poisson, jugá algo más conservador si tu prode premia marcador exacto (3-0/2-0).
- **Panamá–Croacia (2)**: Croacia claramente superior; Panamá ya habrá mostrado su nivel real vs Ghana.

## Disparadores de recálculo (qué mirar en la F1)

1. Resultados de los 4 anfitriones-candidatos del grupo D y A (USA, México) → afecta #28, #29.
2. PB–Japón y Suecia–Túnez → recalibra todo el grupo F (#33, #36).
3. Francia–Senegal e Irak–Noruega → recalibra #42, #43.
4. Ghana–Panamá → confirma o desmiente el Elo bajo de Ghana antes de #46 y #47.

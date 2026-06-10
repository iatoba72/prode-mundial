# Predicciones — FECHA 1 · Lucía (estrategia SEGURO)

> **Para Lucía.** Cargar antes del **Jue 11/06 16:00**. Estos picks usan la estrategia
> **SEGURO** (máxima esperanza de puntos, mínima varianza) del mismo modelo Elo-Poisson + mercado.
> Reglamento del prode: **12** (marcador exacto) / **5** (resultado) / **2** (goles de un equipo).
> Generado con `MODO=SEGURO python tools/estrategia.py`. Metodología: `../metodologia.md` §9.

## Tabla de carga rápida

| # | Partido | Pick | Marcador | P(resultado) |
|---|---|---|---|---|
| 1 | México–Sudáfrica | **1** | 2-0 | 73% |
| 2 | Corea del Sur–República Checa | **X** | 1-1 | 30% |
| 3 | Canadá–Bosnia | **1** | 2-0 | 61% |
| 4 | Estados Unidos–Paraguay | **1** | 1-0 | 43% |
| 5 | Catar–Suiza | **2** | 0-3 | 81% |
| 6 | Brasil–Marruecos | **1** | 1-0 | 58% |
| 7 | Haití–Escocia | **2** | 0-2 | 65% |
| 8 | Australia–Turquía | **2** | 0-1 | 52% |
| 9 | Alemania–Curazao | **1** | 4-0 | 93% |
| 10 | Países Bajos–Japón | **1** | 1-0 | 44% |
| 11 | Costa de Marfil–Ecuador | **2** | 0-1 | 51% |
| 12 | Suecia–Túnez | **1** | 1-0 | 47% |
| 13 | España–Cabo Verde | **1** | 4-0 | 92% |
| 14 | Bélgica–Egipto | **1** | 2-0 | 59% |
| 15 | Arabia Saudita–Uruguay | **2** | 0-2 | 71% |
| 16 | Irán–Nueva Zelanda | **1** | 2-0 | 60% |
| 17 | Francia–Senegal | **1** | 2-0 | 64% |
| 18 | Irak–Noruega | **2** | 0-2 | 76% |
| 19 | Argentina–Argelia | **1** | 2-0 | 72% |
| 20 | Austria–Jordania | **1** | 2-0 | 65% |
| 21 | Portugal–RD Congo | **1** | 2-0 | 76% |
| 22 | Inglaterra–Croacia | **1** | 1-0 | 52% |
| 23 | Ghana–Panamá | **2** | 0-1 | 42% |
| 24 | Uzbekistán–Colombia | **2** | 0-2 | 69% |

**Esperanza ≈ 116 pts en la fecha.** La estrategia SEGURO elige marcadores bajos (1-0, 2-0, 0-2)
porque son los que maximizan los puntos esperados bajo el 12/5/2: la mayor probabilidad de pegar el
exacto (12) o al menos los goles de un equipo (2). Es la opción de menor riesgo — apunta a sumar
parejo y constante, no a los batacazos.

> Difiere de la versión GANADOR (agresión selectiva) solo en los marcadores, que acá son más
> conservadores. Coincide en las dos mejores jugadas del modelo: **Corea–Chequia 1-1** y
> **Ghana–Panamá (Panamá)**.

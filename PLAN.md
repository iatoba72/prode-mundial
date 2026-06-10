# PLAN — Prode Mundial 2026

> Proyecto: pronosticar las 3 fechas de la fase de grupos de la Copa Mundial FIFA 2026 (72 partidos)
> para completar el prode. Creado: 2026-06-09. **Deadline duro: Jue 11/06 16:00 (México–Sudáfrica).**

## 1. Objetivo

Producir picks 1X2 (y marcador sugerido) para los 24 partidos de cada una de las 3 fechas de grupos,
basados en un modelo cuantitativo + investigación actualizada, con metodología documentada y
reproducible para recalcular Fechas 2 y 3 a medida que haya resultados reales.

## 2. Contexto

- Mundial de 48 equipos, 12 grupos (A–L) de 4, en Estados Unidos / México / Canadá.
- El prode pide pronóstico de resultado (1X2) por partido; fechas 1–3 = fase de grupos completa.
- Hoy es 9 de junio de 2026: los repechajes de marzo 2026 ya se jugaron y los amistosos de
  preparación de junio también — **todo eso es posterior a mi conocimiento base y hay que investigarlo**.
- Horarios del prode presumiblemente en hora argentina (ART, UTC-3).

## 3. Entregables

| Archivo | Contenido |
|---|---|
| `PLAN.md` | Este plan (sirve además como design doc del proyecto) |
| `PROGRESS.md` | Bitácora de avance |
| `FINDINGS.md` | Síntesis de toda la investigación (ratings, forma, histórico, metodologías, cuotas) |
| `fixture.md` | Los 72 partidos parseados + grupos reconstruidos |
| `metodologia.md` | Modelo matemático, constantes, calibración y estrategia de prode |
| `predicciones/fecha-1.md` `-2.md` `-3.md` | Picks por partido con probabilidades, marcador y justificación |
| `tools/modelo.py` | Calculadora Elo→probabilidades (para reproducir y recalcular) |

## 4. Hallazgos necesarios (research plan)

Cada ítem se delega a un subagente de investigación en paralelo:

1. **Confirmación del torneo** — 48 clasificados definitivos (¿quiénes ganaron los repechajes UEFA
   e intercontinental de marzo 2026? El fixture sugiere: Rep. Checa, Bosnia, Turquía, Suecia, Irak,
   RD Congo), letras oficiales de los grupos A–L, sedes de cada partido (clave para localía de
   México/USA/Canadá), horarios.
2. **Ratings actuales** — Elo de eloratings.net (junio 2026) para los 48 equipos + último ranking
   FIFA. Es el insumo principal del modelo.
3. **Forma y noticias** — amistosos de marzo y junio 2026, lesiones y bajas en las listas de 26,
   cambios de DT, estado de las figuras (Mbappé, Messi, Haaland, Bellingham, Vinícius, Son, Salah…).
4. **Histórico 50 años (1974–2022)** — tasas base de fase de grupos: % de victoria del favorito,
   % de empates, rendimiento de anfitriones, maldición del campeón, debutantes, H2H mundialistas
   de los cruces de este fixture (p.ej. México–Sudáfrica 2010, Francia–Senegal 2002,
   Uruguay–Arabia Saudita 2018, Países Bajos–Japón 2010, Escocia–Marruecos 1998…).
5. **Proyectos GitHub / metodologías** — repos de predicción de mundiales (Elo, Poisson,
   Dixon-Coles, simulaciones Monte Carlo, modelos tipo FiveThirtyEight SPI), qué funcionó en 2018/2022.
6. **Cuotas y pronósticos de mercado** — odds de casas de apuestas para los partidos (mínimo Fecha 1),
   probabilidades implícitas (sin vig), pronósticos de supercomputadoras (Opta etc.).

## 5. Metodología (resumen — detalle en `metodologia.md`)

- **Base**: Elo de eloratings.net por equipo. Ajuste de localía **+80~100 Elo** solo para
  anfitriones jugando en su país (México, USA, Canadá); resto en cancha neutral.
- **Probabilidades 1X2**: expectativa de victoria Elo `We = 1/(1+10^(-d/400))` repartida en
  trinomial con modelo de empate calibrado a la tasa histórica de grupos (~25%) y contra cuotas.
- **Marcador**: Poisson independiente con goles esperados en función de la diferencia Elo,
  total medio ~2.6 goles.
- **Blend con mercado**: si hay cuotas → `p_final = 0.6·p_mercado + 0.4·p_modelo` (el mercado es
  más eficiente; el modelo cubre los partidos sin cuotas y las Fechas 2–3).
- **Pick prode**: argmax(P1, PX, P2). Señalar partidos "parejos" donde la X es jugable.

## 6. Fases de ejecución

- [x] Fase 0 — Setup: carpeta, plan, fixture parseado.
- [x] Fase 1 — Investigación: 6 subagentes en paralelo (ítems §4).
- [x] Fase 2 — Síntesis en `FINDINGS.md` + tabla de ratings consolidada.
- [x] Fase 3 — Modelo: `tools/modelo.py`, calibración, corrida de los 72 partidos.
- [x] Fase 4 — Predicciones: `predicciones/fecha-{1,2,3}.md` con picks finales.
- [x] Fase 5 — Cierre: PROGRESS final, resumen ejecutivo de picks.
- [ ] Fase 6 — Recálculo post-Fecha 1 y post-Fecha 2 (ver §8 y pendientes en PROGRESS.md).

## 7. Estrategia de prode

- Con puntaje plano por acierto 1X2, maximiza EV elegir siempre el resultado más probable.
- Los empates casi nunca son argmax (tope ~30%), pero en duelos muy parejos de equipos
  defensivos la X puede serlo — se marcan explícitamente.
- Fecha 3 es la más incierta hoy: con resultados de F1/F2 cambian los incentivos
  (clasificados que rotan, empates que sirven a ambos). **Se recalcula después de cada fecha** —
  las predicciones de F3 entregadas ahora son provisionales por diseño.

## 8. Plan de recálculo (post-Fecha 1 y post-Fecha 2)

1. Cargar resultados reales en `fixture.md`.
2. Actualizar Elo de cada equipo con esos resultados (`tools/modelo.py` lo soporta: K=60 mundial).
3. Releer incentivos de tabla (clasificación, diferencia de gol) y ajustar picks de la fecha
   siguiente, especialmente X estratégicas de Fecha 3.

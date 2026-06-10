# PROGRESS — Prode Mundial 2026

Bitácora de avance del proyecto. Más reciente abajo.

## 2026-06-09

- **Setup** — Creada estructura `prode-mundial/` (+ `predicciones/`, `tools/`). Python 3.14 y Node 24 disponibles.
- **PLAN.md** — Plan completo escrito: objetivo, 6 líneas de investigación, metodología Elo+Poisson con blend de mercado, fases, estrategia de prode y plan de recálculo.
- **fixture.md** — Parseados los 72 partidos de las 3 fechas desde el prode; reconstruidos los 12 grupos por cruces (letras provisionales a confirmar por investigación).
- **Fase 1 — Investigación** ✅ 6 subagentes en paralelo completados: (1) grupos/repechajes/sedes confirmados 100%; (2) Elo 9-jun de los 48 + FIFA abr-2026; (3) forma/lesiones (alertas: PB, Brasil, Inglaterra, Francia); (4) tasas base 1974–2022 + H2H; (5) repos GitHub + receta de modelo validada (~60% techo realista); (6) cuotas 1X2 de los 24 partidos de F1 + outright.
- **Fase 2 — Síntesis** ✅ `FINDINGS.md` escrito.
- **Fase 3 — Modelo** ✅ `metodologia.md` + `tools/modelo.py` (Elo→We→cuártico→Poisson+Dixon-Coles→blend 60/40 con mercado en F1; HA+100 anfitriones; marcador modal consistente con el pick; actualización Elo K=60 para recálculos). Corrida OK: 42 FIJA / 13 PROBABLE / 17 PAREJA.
- **Fase 4 — Predicciones** ✅ `predicciones/fecha-1.md` (blend, definitiva), `fecha-2.md` y `fecha-3.md` (modelo puro, PROVISIONALES con disparadores de recálculo).
- **Fase 5 — Cierre** ✅ Resumen entregado. Proyecto listo para cargar la Fecha 1 en el prode antes del Jue 11/06 16:00.

## 2026-06-10

- **Reevaluación + auditoría del modelo e insumos.** Verificado: Elo (48/48) y cuotas transcriptos OK desde `FINDINGS.md`; lógica del modelo correcta (dif. Elo, localía L/V en F3, Dixon-Coles, update K=60). Sin bugs de fondo. Nits menores: `actualizar_elo` muta el dict en el loop (orden-dependiente en un lote, despreciable para una fecha); ruta de salida solo-Windows.
- **Hallazgo clave — reglamento real:** el prode puntúa **12/5/2** (exacto / resultado / goles de un equipo, suman), no 1X2 plano. `tools/auditoria_puntajes.py` muestra que reoptimizar a máximo EV cambia **1/72** picks y gana ~1,2 pts → el modelo ya estaba bien calibrado. EV del modelo ≈ 351 pts/72.
- **Capa de estrategia** (`tools/estrategia.py`, no toca `modelo.py`): dial de varianza SEGURO/EQUILIBRADO/GANADOR. Caso del usuario (**1º puesto, pozo chico de amigos, ventaja de modelo**) → **GANADOR (agresión selectiva)**. Genera `tools/salida_estrategia.md`. Documentado en `metodologia.md` §9.
- **Cambios GANADOR vs modelo puro (4, todos "X libre" = empate 1-1 en parejos):** F1 #2 Corea–Chequia; F3 #55 Ecuador–Alemania, #64 Cabo Verde–Arabia, #70 Colombia–Portugal. `predicciones/fecha-1.md` actualizado (#2 → X 1-1).

### Pendiente (próximas sesiones)
- [ ] Post-Fecha 1 (≈18/06): cargar resultados reales en `RESULTADOS` de `tools/modelo.py`, buscar cuotas frescas de F2, recalcular y revisar picks finitos de F2 (#28, #29, #30, #32, #43).
- [ ] Post-Fecha 2 (≈24/06): ídem + tabla de posiciones por grupo e incentivos (X estratégicas de F3, rotaciones de clasificados).

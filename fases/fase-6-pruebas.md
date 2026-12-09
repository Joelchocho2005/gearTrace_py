# Fase 6 · Pruebas y trazabilidad

---

Fase 6 de GearTrace: pruebas. Lee `CLAUDE.md`, `docs/casos-de-uso.md` y `PENDIENTES.md`. Muéstrame un plan corto antes de programar.

Objetivo: demostrar que el código cumple el diseño (nombres) y la ERS (flujos y RNF), con un informe que sirva para la sustentación.

Tareas
1. Revisa la cobertura de pruebas existentes (`pytest --cov` si hace falta, agrégalo a `requirements-dev.txt`) y completa lo que falte para que cada flujo básico, ALT y EX de los 4 CU tenga prueba de API y de GUI.
2. `test_nombres_diagrama.py` debe pasar y, además, generar `informes/nombres.md` con la tabla clase → archivo → atributos y operaciones encontrados (evidencia de "nombres iguales a los diagramas").
3. Prueba de dependencias: ningún archivo de `Modelo/` importa de `Controlador/` o `Vista/`; ninguna Vista importa del Modelo; las dependencias entre módulos respetan `CLAUDE.md` regla 8 (sin ciclos).
4. RNF medibles en local: RNF-PER-01 (50 localizaciones, p95 ≤ 2 s), RNF-DIS-01 (30 búsquedas con LED apagado, 100 % completas), RNF-PER-04 (20 usuarios simultáneos 10 minutos con un script de httpx asíncrono; consultas de catálogo < 0,5 s, emisiones < 1 s; si es muy largo, deja el script y una corrida de 1 minuto), RNF-COM-01 (PDF ≤ 3 s), RNF-SEC-02 (48 pruebas: 8 operaciones de FIN × 6 roles; las no implementadas cuentan como pendientes), RNF-SEC-03 (100 % de emisiones con auditoría; UPDATE/DELETE fallan).
5. `informes/matriz-trazabilidad.md`: por cada CU, RF → clases → archivos → pruebas que lo verifican, una tabla por integrante (Joel INV, Leonardo SER, Josué ABA, Diego FIN).
6. Un comando único `make pruebas` o `herramientas/pruebas.sh` que levanta lo necesario y corre todo.

Listo cuando
- `pytest -q` pasa completo.
- Existen `informes/nombres.md`, `informes/rnf.md` (resultados con números) y `informes/matriz-trazabilidad.md`.

Al terminar: resumen de resultados y commit `fase 6: pruebas, RNF y trazabilidad`.

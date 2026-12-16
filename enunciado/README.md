# Taller: llevar el registro de gastos a «todo en verde»

El archivo `gastos.py` funciona, pero no supera las compuertas de calidad.

1. Ejecute `python ci_local.py` y observe qué pasos fallan.
2. **Parte A (análisis estático):** corrija los errores de `ruff check .` y agregue pruebas
   en `tests/test_gastos.py` hasta que la cobertura sea de al menos 80 %.
3. **Parte B (rendimiento y seguridad):** haga pasar la prueba de rendimiento, corrija los
   hallazgos de `bandit -q gastos.py` y actualice `requirements.txt` hasta que
   `pip-audit -r requirements.txt` no reporte vulnerabilidades.
4. **Parte C (integración continua):** complete los pasos TODO de `.github/workflows/ci.yml`.
5. Meta: `python ci_local.py` con las 5 compuertas en OK.

Reglas: no cambie el comportamiento de las funciones, no borre ni debilite la prueba de
rendimiento y no use `# nosec` ni `# noqa` para «silenciar» los hallazgos.

Entregable: la carpeta completa más un archivo `INFORME.md` con una tabla
«herramienta · hallazgo · corrección aplicada».

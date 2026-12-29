# Prueba de contenido: índice y ejemplos JSON de documentación

Desde la raíz de la rama, con Python 3 y Docker:

    docker pull python@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
    python3 -I .factory-tests/run.py

El lanzador copia únicamente las entradas enumeradas en `run.py`. Ejecuta el caso en un contenedor sin red, sin privilegios, con fuentes de solo lectura y directorio temporal efímero. Un código de salida distinto de cero indica fallo. No ejecuta la suite completa ni valida el despliegue. No cambia las reglas de GitHub.
Se prueba solo el ejemplo y sus referencias, no una aplicación funcional.

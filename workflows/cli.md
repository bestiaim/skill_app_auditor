# Workflow — CLI Application Audit

Auditoría de aplicaciones de línea de comandos y scripts automatizados.

> Ref: workflows/cli.md
> STATUS: SPECIALIZED

## Fase 1 — Análisis de Código y Parámetros
- Cargar checks `source-code.md`, `secrets.md` y `configuration.md`.
- Analizar el procesamiento de parámetros de consola para evitar inyección de argumentos.
- Verificar si la aplicación guarda credenciales locales o tokens en el historial de comandos o archivos de configuración.

## Fase 2 — Ejecución Controlada (MODE 1 - L1)
- Validar permisos de archivos locales generados por la herramienta CLI.
- Comprobar que no requiera privilegios elevados (sudo/root) para ejecutar operaciones ordinarias.

## Fase 3 — Documentación
- Registrar hallazgos según la plantilla estándar.

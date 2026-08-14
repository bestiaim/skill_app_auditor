# Workflow — Desktop Application Audit

Auditoría de aplicaciones de escritorio complejas nativas o híbridas (Electron/Tauri).

> Ref: workflows/desktop-application.md
> STATUS: SPECIALIZED

## Fase 1 — Inspección de Paquete e Instalador (MODE 1 - L0/L1)
- Descomprimir instaladores y paquetes de la aplicación.
- Cargar checks `desktop.md` y `binary.md`.
- En Electron: Analizar en los archivos Javascript si se habilitan directivas inseguras como `nodeIntegration` o deshabilitación de `contextIsolation`.
- En aplicaciones nativas: Validar protecciones PE/ELF del ejecutable principal.

## Fase 2 — Análisis de Ejecución Dinámica (MODE 2 - L2/L3)
- Con autorización, instalar la aplicación en un entorno de pruebas controlado.
- Monitorear la escritura de archivos locales, Named Pipes y puertos locales de escucha.
- Analizar el comportamiento del proceso de actualizaciones automáticas verificando firmas.

## Fase 3 — Registro de Vulnerabilidades
- Reportar los fallos identificados según el formato estándar.

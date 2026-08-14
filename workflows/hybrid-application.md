# Workflow — Hybrid Application Audit

Auditoría de aplicaciones que combinan tecnologías web nativas y móviles o de escritorio.

> Ref: workflows/hybrid-application.md
> STATUS: SPECIALIZED

## Fase 1 — Análisis Multitarget
- Separar el análisis de los componentes frontend (web) de los clientes nativos (móvil/escritorio).
- Cargar checks correspondientes a cada dominio involucrado.

## Fase 2 — Auditoría de Comunicación y Sincronización
- Auditar la comunicación y paso de mensajes entre el navegador/WebView y la capa nativa del sistema.
- Validar que no se expongan métodos privilegiados del sistema a través de puentes de JS vulnerables.

## Fase 3 — Reporte Consolidado
- Generar mapa de amenazas consolidado y registrar hallazgos de seguridad.

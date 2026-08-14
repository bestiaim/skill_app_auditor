# Workflow — Web Application Audit

Auditoría detallada de aplicaciones web interactuando con navegadores y endpoints HTTP/S.

> Ref: workflows/web-application.md
> STATUS: SPECIALIZED

## Fase 1 — Preparación y Reconocimiento
- Identificar la pila tecnológica completa del frontend y backend.
- Generar el perfil de la aplicación (`templates/application-profile.md`).
- Delimitar el alcance y fronteras de prueba de URLs y subdominios (`templates/scope.md`).

## Fase 2 — Análisis Estático (MODE 1 - L0/L1)
- Cargar y ejecutar los checks de: `web.md`, `authentication.md`, `authorization.md`, `cryptography.md`, `secrets.md`, `dependencies.md`.
- Inspeccionar archivos de configuración local, configuraciones de cookies, directivas CSP y CORS.
- Rastrear en código los flujos de entrada a sinks de XSS o inyección SQL.

## Fase 3 — Auditoría Dinámica Pasiva (MODE 1 - L1)
- Interceptar tráfico web regular mediante proxy pasivo en el navegador de pruebas.
- Analizar cabeceras de respuesta HTTP y cookies de sesión recibidas.
- Buscar fugas de información en el código de scripts cargados o archivos de source maps.

## Fase 4 — Validación Activa Controlada (MODE 2 - L2/L3)
- Con autorización granular humana, realizar pruebas de validación de XSS y SQLi no destructivas.
- Probar la manipulación de cookies de sesión para verificar session fixation o debilidades de caducidad.
- Realizar pruebas de escalada horizontal y vertical de privilegios (IDOR/BOLA) utilizando cuentas de prueba diferenciadas.
- Aplicar estrictamente condiciones de parada como `SC-03 SERVICE DEGRADATION` o `SC-08 SECURITY CONTROL TRIGGER`.

## Fase 5 — Reporte de Hallazgos y Remediación
- Generar reporte de hallazgos estructurado utilizando `templates/finding.md`.
- Presentar recomendaciones claras de remediación adaptadas al framework específico.
- Validar retests únicamente bajo aprobación explícita y bajo el mismo entorno controlado de autorización.
- Mapear adecuadamente con frameworks regulados (OWASP, CWE, etc.).

## Fase 6 — Informe final
- Generar el entregable de auditoría estructurado en base a las plantillas en `templates/final-report.md`.

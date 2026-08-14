# Workflow — Universal Assessment

Workflow universal para auditorías genéricas o targets sin perfil definido.

> Ref: workflows/universal-assessment.md
> STATUS: SPECIALIZED

## Fase 1 — Triage y Perfilado Rápido
- Detectar el tipo de aplicación (Web, API, Escritorio, Móvil, Código fuente).
- Generar el perfil técnico inicial en `templates/application-profile.md`.
- Cargar los checks correspondientes a los componentes identificados utilizando el **Classification Engine**.

## Fase 2 — Ejecución del Análisis Estático Base (MODE 1)
- Realizar escaneo de dependencias (SCA) y búsqueda de secretos expuestos en la configuración.
- Auditar el diseño y enrutamiento principal de la aplicación.
- Restringir la actividad a niveles L0/L1 siguiendo el **Decision Engine**.

## Fase 3 — Propuesta de Validación Activa (MODE 2)
- Si se detectan indicadores de debilidad que requieran pruebas dinámicas, generar una propuesta formal de validación y esperar autorización humana.

## Fase 4 — Consolidación y Reporte
- Generar los reportes correspondientes (Executive, Technical) basados exclusivamente en datos del **Audit Data Model**.

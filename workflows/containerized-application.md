# Workflow — Containerized Application Audit

Auditoría de aplicaciones desplegadas en imágenes de contenedor (Docker/OCI).

> Ref: workflows/containerized-application.md
> STATUS: SPECIALIZED

## Fase 1 — Auditoría Estática de Contenedores (MODE 1 - L0/L1)
- Cargar check `containers.md`.
- Analizar el archivo Dockerfile en busca de directivas de usuario (`USER`), imágenes base obsoletas y secretos embebidos.
- Escanear estáticamente compose.yml o manifiestos de Kubernetes en busca de montajes e interfaces de red laxas.

## Fase 2 — Escaneo de Vulnerabilidades de Imagen (MODE 1 - L1)
- Ejecutar herramientas automáticas de escaneo como Trivy o Grype contra la imagen compilada.
- Clasificar y priorizar vulnerabilidades de paquetes de SO e imágenes base.

## Fase 3 — Validación de Configuración en Runtime (MODE 2 - L2)
- Con autorización, arrancar los contenedores en entorno aislado de pruebas.
- Comprobar los permisos efectivos del proceso principal dentro del contenedor (confirmar que no corre como root).
- Validar el aislamiento de red del contenedor y límites de recursos asignados.

## Fase 4 — Reporte
- Detallar vulnerabilidades de imagen base y de configuración según la plantilla de hallazgos.

# Workflow — API Security Audit

Auditoría técnica de interfaces de programación de aplicaciones REST, GraphQL y WebSockets.

> Ref: workflows/api.md
> STATUS: SPECIALIZED

## Fase 1 — Descubrimiento y Mapeo
- Obtener especificaciones OpenAPI, Swagger o esquemas de GraphQL.
- Identificar endpoints protegidos y públicos de la API.
- Generar el perfil técnico en `templates/application-profile.md`.

## Fase 2 — Análisis de Lógica y Código (MODE 1 - L0/L1)
- Cargar checks de: `api.md`, `authentication.md`, `authorization.md`, `secrets.md`, `database.md`.
- Revisar en código la validación de autorización en controladores de endpoints.
- Analizar el comportamiento del analizador de entrada para comprobar la asignación masiva de parámetros (Mass Assignment).

## Fase 3 — Auditoría Dinámica (MODE 2 - L2/L3)
- Mediante autorización, enviar peticiones con payloads estructurados a la API.
- Validar fallos de BOLA/IDOR sustituyendo identificadores en las URLs.
- Evaluar límites de velocidad (Rate Limiting) enviando secuencias controladas de peticiones.
- En GraphQL: Probar introspección, profundidad de consultas y recursión.
- En WebSockets: Validar controles de origen durante el handshake y retransmisión de mensajes.

## Fase 4 — Análisis Forense y Reporte
- Recolectar evidencias de peticiones/respuestas HTTP minimizadas y sin credenciales reales expuestas.
- Registrar hallazgos estructurados según `templates/finding.md`.

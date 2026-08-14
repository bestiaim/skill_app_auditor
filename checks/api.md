# Check — API Security

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar de forma exhaustiva la seguridad en las interfaces de programación de aplicaciones (APIs) REST, GraphQL, y WebSockets, analizando autorización a nivel de objeto/función, validación de esquemas, consumo de recursos y exposición excesiva de datos.

## APPLICABILITY
Aplicable a cualquier arquitectura de backend que exponga endpoints de API (REST, SOAP, GraphQL, gRPC o WebSockets).

## PREREQUISITES
1. Especificaciones de la API (Swagger, OpenAPI, esquema GraphQL).
2. Credenciales y tokens de prueba para roles diferenciados.
3. Herramientas de pruebas de API disponibles.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis estático de código, configuraciones de API Gateway y mapeo de endpoints. MODE 2 (L2/L3) para validación activa de payloads, manipulación de IDs de objetos y fuzzing de parámetros con autorización previa.

## WHAT TO INSPECT
- Autorización a nivel de objeto (BOLA) y función (BFLA).
- Entrada y asignación masiva de propiedades (Mass Assignment).
- Validación de esquemas y tipos de datos en payloads (JSON/XML).
- Control de consumo de recursos y Rate Limiting.
- Exposición excesiva de datos en respuestas (exceso de atributos).
- Gestión de versiones de endpoints y rutas deprecadas expuestas.
- Seguridad en GraphQL (Introspección, profundidad de consultas, alias y batching).
- Seguridad en WebSockets (Handshake, validación de origen, persistencia de sesión).

## HOW TO INSPECT
1. **Mapeo de Endpoints (L0/L1)**: Identificar todos los endpoints expuestos a partir del código o documentación OpenAPI.
2. **Revisión de Control de Acceso (L1)**: Verificar en el código si los controladores validan que el usuario autenticado es dueño del recurso solicitado (BOLA) y tiene el rol adecuado (BFLA).
3. **Prueba de GraphQL (L1/L2)**: Intentar realizar introspección para obtener el esquema completo. Probar consultas recursivas profundas para verificar límites.
4. **Verificación de Rate Limiting (L2)**: Enviar peticiones automatizadas de bajo volumen para detectar cabeceras de límite de velocidad (`X-RateLimit-Limit`).

## SECURITY CONDITIONS
- BOLA/BFLA mitigados mediante validación server-side basada en el contexto de sesión.
- Esquemas de API validados estrictamente (rechazar campos no definidos).
- Límites estrictos a nivel de rate limiting por dirección IP y token de usuario.
- Exposición de datos limitada únicamente a los campos requeridos por el cliente.
- Introspección de GraphQL deshabilitada en producción.
- Origen de WebSockets verificado rigurosamente en el handshake.

## WEAKNESS INDICATORS
- IDs de recursos secuenciales o predecibles en la URL (p.ej., `/api/user/1001/data`).
- Introspección GraphQL activa devolviendo el esquema completo sin autenticación.
- Falta de validación de tipos o límites de tamaño de payload.
- Endpoints deprecados (`/v1/...`) activos y sin controles de seguridad actuales.
- Ausencia de cabeceras de Rate Limit en respuestas de API.

## FALSE POSITIVE CONSIDERATIONS
- **Filtrado en API Gateway**: Controles de Rate Limit y validación de esquemas delegados al API Gateway perimetral. Validar la configuración del gateway.
- **IDs Públicos no sensibles**: IDs secuenciales expuestos para datos de libre acceso (p.ej., catálogo de productos públicos).

## EVIDENCE TO COLLECT
- Archivo de definición OpenAPI/Swagger o esquema de GraphQL.
- Respuestas de error detalladas que revelen tecnologías o trazas de pila.
- Fragmentos de código donde se asocian permisos a rutas.
- Petición y respuesta HTTP (redactando tokens sensibles).

## RISK CONSIDERATIONS
- Fuga masiva de datos mediante manipulación de IDs de objetos (BOLA).
- Denegación de servicio por consultas excesivamente complejas (GraphQL nested queries).
- Bypass de autenticación en endpoints heredados u olvidados.

## FRAMEWORK MAPPING GUIDANCE
- OWASP API Security Top 10: API1:2023 (BOLA), API2:2023 (Broken Authentication), API3:2023 (BFLA), API6:2023 (Unrestricted Resource Consumption).
- CWE: CWE-284 (Improper Access Control), CWE-943 (SQL/NoSQL Injection in API).
- CAPEC: CAPEC-587 (Bypassing Object References).

## TOOL OPTIONS
- SAST: Semgrep, CodeQL para validación de flujo de parámetros API.
- DAST / Fuzzers: Postman, OWASP ZAP (con autorización), GraphQL Voyager.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: BOLA/BFLA demostrado mediante análisis de código fuente.
- SC-03 SERVICE DEGRADATION: Respuestas lentas o interrupciones en la API.
- SC-08 SECURITY CONTROL TRIGGER: Bloqueo inmediato de tokens de prueba o IPs.

## OUTPUT
- Inventario completo de endpoints de API inspeccionados.
- Reporte de vulnerabilidades de API según `templates/finding.md`.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE

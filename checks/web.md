# Check — Web Application

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar de forma exhaustiva la superficie HTTP, input/output handling, sesiones, browser controls, cabeceras de seguridad y flujos de lógica de negocio para identificar fallos como XSS, SQL Injection, CSRF, CORS mal configurado, SSRF, XXE, path traversal y file uploads inseguros.

## APPLICABILITY
Aplicaciones web, frontends y backends que expongan endpoints HTTP/HTTPS accesibles. Aplica tanto a análisis de código y configuración estática (MODE 1) como a interacciones controladas y validaciones activas (MODE 2 con autorización).

## PREREQUISITES
1. Inventario de endpoints, rutas expuestas, diagramas de arquitectura y flujos de datos.
2. Acceso a código fuente (SAST), archivos de configuración del servidor web/framework.
3. Cuentas de prueba (usuarios con diferentes niveles de privilegios).
4. Configuración del proxy interceptor (p.ej., OWASP ZAP) si se realiza validación interactiva.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis de configuración y código estático. MODE 2 (L2/L3) para validación de formularios, manipulación de cabeceras o peticiones de validación activa, sujeto a la matriz de actividades (`rules/TECHNIQUE-ACTIVITY-MATRIX.md`) y autorización previa.

## WHAT TO INSPECT
- Cabeceras HTTP: CSP (Content-Security-Policy), HSTS, X-Frame-Options, X-Content-Type-Options, Referrer-Policy.
- Cookies de sesión: atributos Secure, HttpOnly, SameSite (Strict/Lax), Domain, Path, y ciclo de vida.
- CORS: Access-Control-Allow-Origin, Access-Control-Allow-Credentials, Access-Control-Allow-Methods.
- Input/Output Handling: validación de entrada (esquemas, tipos) y codificación de salida contextual (HTML, JS, CSS, SQL Injection, Shell, XML).
- Sinks vulnerables en código: `innerHTML`, `document.write`, ejecución de queries dinámicas, comandos del sistema, file API.
- Flujos de subida de archivos: tipos de archivos permitidos, validación de extensión/MIME, almacenamiento seguro y restricciones de ejecución.
- Redirecciones y SSRF: funciones que acepten URLs externas y las consuman del lado servidor o fuercen redirects.

## HOW TO INSPECT
1. **Análisis Pasivo y de Configuración (L0/L1)**:
   - Examinar la configuración del framework (Django settings, Express middleware, Spring Security, etc.) buscando directivas de cookies y headers.
   - Analizar las políticas de CSP buscando directivas débiles (p.ej. `unsafe-inline`, `*` o falta de directivas de origen).
   - Revisar la configuración de CORS en busca de comodines (`*`) con `Allow-Credentials: true`.
2. **Análisis de Código (L1)**:
   - Buscar patrones de inyección SQL (concatenación en lugar de placeholders).
   - Trazar el flujo de datos desde parámetros de entrada (`request.GET`, `req.query`, etc.) hasta sinks de salida (HTML templates, etc.) sin sanitización contextual para identificar XSS.
3. **Validación Activa de Bajo Impacto (L2)**:
   - Realizar peticiones individuales con payloads de prueba no destructivos en parámetros para verificar si la respuesta refleja la entrada con caracteres especiales (`<`, `>`, `"`, `'`).
   - Probar la subida de archivos inofensivos (p.ej. archivo de texto plano con extensión inofensiva) para validar el comportamiento del endpoint.
   - Conservar evidencia completa según `rules/evidence.md`.

## SECURITY CONDITIONS
- Cabeceras: CSP estricta sin `unsafe-inline` ni orígenes abiertos; HSTS configurada con `includeSubDomains`.
- Cookies: HttpOnly habilitado en cookies de sesión; Secure activo para todo tráfico HTTPS; SameSite=Lax o Strict.
- CORS: Solo se permiten orígenes explícitamente autorizados y seguros; sin comodines con credenciales.
- Input/Output: Validación en el servidor; escape/codificación contextual de salidas.
- Uploads: Almacenamiento fuera de la raíz web, sin permisos de ejecución y con verificación estricta de extensiones/MIME.

## WEAKNESS INDICATORS
- CSP débil o cabeceras de seguridad faltantes.
- Cookies de sesión expuestas (falta HttpOnly/Secure).
- CORS configurado dinámicamente con orígenes comodín y credenciales permitidas.
- Concatenación directa de entradas de usuario en strings SQL o comandos de sistema.
- Uso de `innerHTML` o similares con entradas no saneadas.

## FALSE POSITIVE CONSIDERATIONS
- **WAF/Proxy**: Cabeceras aplicadas a nivel perimetral y no en código de la app.
- **Sanitización global**: Librerías DOMPurify/equivalentes aplicadas correctamente.
- **Auto-escaping**: Motores de templates que escapan HTML por defecto.

## CORS OUTCOME MODEL

El outcome depende del contexto, no solo de la presencia de direcciones comodín:

| CONTEXTO                                       | OUTCOME                            |
|------------------------------------------------|------------------------------------|
| `ACAO: *` sin Allow-Credentials, recurso público | HARDENING_OPPORTUNITY / SAFE_CONDITION |
| `ACAO: *` (o reflejo dinámico) + Allow-Credentials: true | VULNERABILITY (CWE-942) |
| Origen gap (reflejo de origin sin validación) con credenciales | POTENTIAL_WEAKNESS / VULNERABILITY (CWE-942) |
| Sin cabecera CORS (default deny) restringida a orígenes internos | SAFE_CONDITION |

Reglas:
- Un `Access-Control-Allow-Origin: *` sin credenciales y con recursos públicos (o sin `Allow-
  Credentials`) NO es automáticamente VULNERABILITY (CWE-942): es hardening recomendado.
- El caso VULNERABILITY (CWE-942) exige credenciales, alguna forma de develar datos protegidos, o
  orígenes dinámicos sin validación.
- Preferir evidencia real (header observado) sobre suposiciones, según `rules/evidence.md`.

## EVIDENCE TO COLLECT
- Copias de respuestas HTTP con cabeceras de seguridad.
- Configuración de cookies, CORS y base de datos.
- Fragmentos de código mostrando flujo de datos Source-Sink.
- Capturas o logs de errores mínimos.

## RISK CONSIDERATIONS
- Compromiso de cuentas de usuario mediante robo de sesión.
- Acceso o alteración de base de datos (SQL Injection).
- Ejecución remota de comandos o SSRF a red interna.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A01:2021, A03:2021, A05:2021.
- OWASP ASVS: Sección 3, 5 y 14.
- CWE: CWE-79, CWE-89, CWE-352, CWE-942, CWE-918.
- CAPEC: CAPEC-63, CAPEC-66, CAPEC-621.

## TOOL OPTIONS
- SAST: Semgrep, Bandit, CodeQL.
- DAST: OWASP ZAP, Burp Suite (bajo autorización).
- DevTools del navegador.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Hallazgo confirmado en configuración/código estático.
- SC-03 SERVICE DEGRADATION: Alta latencia o errores 503.
- SC-08 SECURITY CONTROL TRIGGER: Bloqueos de WAF o rate limit.
- SC-12 TECHNIQUE ESCALATION: Necesidad de L2+ sin autorización previa.

## OUTPUT
- Inventario técnico de endpoints web.
- Hallazgos documentados según `templates/finding.md`.
- Evidencia técnica recolectada.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE

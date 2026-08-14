# Check — Resilience and Rate Limiting

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar la resiliencia y el comportamiento de la aplicación ante cargas elevadas, garantizando la presencia de mecanismos de Rate Limiting, control de límites de recursos, manejo de timeouts de conexión, colas y degradación controlada de servicios para evitar interrupciones o Denegaciones de Servicio (DoS).

## APPLICABILITY
Cualquier backend expuesto a red, endpoints de API de alto tráfico y procesamiento asíncrono.

## PREREQUISITES
1. Especificación de los límites de recursos permitidos en el entorno.
2. Código fuente del middleware de rate limiting o configuraciones del proxy perimetral.
3. Arquitectura de las colas de mensajes y servicios asíncronos.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis de código, control de configuración y timeouts estáticos. MODE 2 (L2/L3) para validaciones activas de rate limiting de bajo volumen (con autorización). NUNCA realizar pruebas destructivas de stress o denegación de servicio (DoS) voluntarias.

## WHAT TO INSPECT
- Rate Limiting: Límites en endpoints críticos (autenticación, búsquedas costosas, subida de archivos).
- Timeouts: Tiempos de espera configurados en peticiones de red salientes y entrantes (evitar llamadas que queden bloqueadas indefinidamente).
- Tamaño de peticiones: Restricción del tamaño de carga máximo de las peticiones HTTP (`client_max_body_size`).
- Concurrencia y límites de hilos: Configuración del pool de conexiones de base de datos y servidores web.
- Manejo de fallos en colas de mensajes: Circuit Breaker implementado en integraciones externas.

## HOW TO INSPECT
1. **Auditoría de Timeouts (L1)**: Revisar que en las llamadas externas a APIs de terceros se especifique siempre un parámetro de timeout explícito (p.ej. `requests.get(url, timeout=5)` en Python).
2. **Revisión de Rate Limits (L1)**: Confirmar en las rutas críticas que se aplique un middleware de rate limit (p.ej., redis rate limiter, bucket4j).
3. **Validación de Límites en Servidor (L1)**: Comprobar en `nginx.conf` directivas como `limit_req_zone` y `limit_req`.

## SECURITY CONDITIONS
- Todas las llamadas de red externas definen un timeout estricto menor a 10 segundos.
- Los endpoints de autenticación y recursos costosos limitan el número de peticiones por token/IP.
- Tamaño de petición HTTP restringido a valores pequeños por defecto (p.ej., < 10MB).
- Patrón Circuit Breaker activo para evitar fallos en cadena cuando se cae un servicio externo.

## WEAKNESS INDICATORS
- Suplantación de peticiones masivas por falta de protección de velocidad.
- Llamadas HTTP salientes en código sin especificar timeout (por defecto indefinido).
- Ausencia completa de rate limiting en endpoints de consulta complejos o de autenticación.
- Servidor web configurado para aceptar cargas útiles de petición de tamaño ilimitado.

## FALSE POSITIVE CONSIDERATIONS
- **Rate Limit perimetral**: El framework carece de middleware de rate limit pero este se aplica correctamente en Cloudflare o en el API Gateway corporativo.

## EVIDENCE TO COLLECT
- Configuración de Nginx, Cloudflare o código del middleware de rate limit.
- Líneas de código de clientes HTTP que carezcan de timeouts.
- Identificar mecanismos de protección contra abusos de peticiones masivas.

## RISK CONSIDERATIONS
- Agotamiento de hilos del servidor que provoque denegación de servicio para todos los usuarios.
- Costes elevados en la nube por procesamiento innecesario de peticiones infinitas.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A05:2021-Security Misconfiguration.
- CWE: CWE-400 (Uncontrolled Resource Consumption), CWE-730 (OWASP API 2023 - Unrestricted Resource Consumption).

## TOOL OPTIONS
- SAST: Semgrep, Bandit.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Falta de timeout confirmada estáticamente en el código fuente.
- SC-03 SERVICE DEGRADATION: Detenerse si la aplicación muestra incremento de latencia tras pruebas leves.
- SC-07 RESOURCE EXHAUSTION: Detenerse si se detecta picos de uso de CPU o memoria en el servidor host.

## OUTPUT
- Evaluación de la resiliencia del sistema.
- Recomendaciones de configuración de Rate Limiting y Circuit Breaker.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE

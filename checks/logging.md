# Check — Logging and Monitoring

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar el comportamiento de los registros de eventos (logs) de la aplicación para garantizar la trazabilidad de eventos de seguridad (autenticación, fallos de autorización, acciones administrativas) y prevenir la fuga de información confidencial en los archivos de registro.

## APPLICABILITY
Cualquier aplicación o servicio backend que registre eventos.

## PREREQUISITES
1. Código fuente que gestione las llamadas de log (p.ej., `log.info`, `logger.debug`).
2. Configuración de los destinos de log (log rotation, syslog, Splunk).
3. Muestras de logs generadas en entornos de prueba.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis estático de llamadas de log en código e inspección de configuraciones. MODE 2 (L2/L3) para generar eventos y auditar si se registran correctamente los logs correspondientes en tiempo de ejecución (bajo autorización).

## WHAT TO INSPECT
- Fuga de datos sensibles: Contraseñas, números de tarjeta, tokens de sesión, PII (nombres, correos) en los logs.
- Eventos de seguridad clave: Registro de logins fallidos, intentos de acceso denegado (403), cambios de contraseña y privilegios.
- Detalles del evento: Presencia de marcas de tiempo estructuradas, IPs de origen, ID del usuario afectado.
- Integridad de logs: Protección contra ataques de Log Injection (caracteres de salto de línea `\r\n` en entradas registradas).
- Configuración de retención, rotación y envío de logs a sistemas SIEM centralizados.

## HOW TO INSPECT
1. **Búsqueda de Fugas en Código (L1)**: Buscar patrones en el código donde se registren variables de entrada del usuario de manera cruda (p.ej., `logger.info("Login attempt: " + username + " Password: " + password)`).
2. **Revisión de Sanitización (L1)**: Verificar la existencia de filtros o middlewares que redacten de manera automática campos sensibles de las peticiones (p.ej., enmascarar contraseñas).
3. **Auditoría de Inyección de Log (L1)**: Comprobar si el framework realiza codificación de las entradas antes de escribirlas en los registros locales.

## SECURITY CONDITIONS
- Ningún dato altamente sensible (contraseñas, secretos, tokens) se escribe en los archivos de log.
- Registro estructurado (p.ej., en formato JSON) de todos los fallos de autenticación y autorización.
- Los logs locales no son modificables por el propio usuario que ejecuta la aplicación web (privilegios de solo escritura/append).
- Los saltos de línea y caracteres especiales se codifican para evitar inyección en los registros.

## WEAKNESS INDICATORS
- Presencia de contraseñas de usuarios reflejadas en los archivos de log de desarrollo o producción.
- Falta de registro de eventos de seguridad críticos (p.ej., no se audita cuándo un administrador cambia un rol).
- Logs del sistema sin marca de tiempo (timestamp) estandarizada o sin dirección IP de origen.

## FALSE POSITIVE CONSIDERATIONS
- **Logs de Desarrollo Aislados**: Registro de información detallada en el entorno local del desarrollador que está explícitamente desactivada en los perfiles de producción.

## EVIDENCE TO COLLECT
- Fragmento de código que demuestre la escritura de variables crudas en el logger.
- Líneas de ejemplo de archivos de log que contengan información confidencial redactada.
- Archivo de configuración de la librería de logging.

## RISK CONSIDERATIONS
- Compromiso de cuentas de usuario si los administradores o atacantes tienen acceso de lectura a los logs del sistema.
- Dificultad para realizar un análisis forense tras un incidente debido a logs insuficientes.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A09:2021-Security Logging and Monitoring Failures.
- OWASP ASVS: Sección 7 (Error Handling and Logging).
- CWE: CWE-778 (Insufficient Logging), CWE-117 (Improper Output Handling for Logs).

## TOOL OPTIONS
- SAST: Semgrep, Bandit, CodeQL.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Evidencia clara de fuga de secretos en código o log estático.
- SC-06 DATA EXPOSURE BEYOND NEED: Redactar los secretos expuestos en la evidencia recolectada.

## OUTPUT
- Análisis del cumplimiento de la política de registros y auditoría.
- Hallazgos estructurados según `templates/finding.md`.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE

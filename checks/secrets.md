# Check — Secrets Management

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Identificar la presencia de credenciales, claves de API, tokens de acceso y certificados expuestos en el código fuente, archivos de configuración, logs y variables de entorno, asegurando el correcto aislamiento entre la detección y el uso de los mismos.

## APPLICABILITY
Cualquier código fuente, configuración, pipeline de CI/CD, base de datos local o binario compilado de la aplicación.

## PREREQUISITES
1. Acceso al código fuente y repositorios Git (incluyendo historial).
2. Acceso a archivos de configuración de despliegue (`.env`, `yaml`, `json`).
3. Herramientas de detección de secretos disponibles.

## DEFAULT MODE
MODE 1 (L0/L1) para escaneo estático de código, logs y configuraciones. NUNCA utilizar las credenciales descubiertas para autenticarse o validar accesos (MODE 2 prohibido para uso de secretos; la mera detección demuestra el fallo).

## WHAT TO INSPECT
- Claves de API (AWS, Google Cloud, Stripe, Github, etc.).
- Contraseñas de bases de datos y cuentas de administración harcodeadas.
- Claves privadas SSH o certificados SSL embebidos.
- Tokens JWT, de sesión o de servicios expuestos en repositorios.
- Historial de Git (commits pasados donde se hayan expuesto secretos).
- Logs del sistema (verificar si se imprimen secretos en el stdout/archivos).

## HOW TO INSPECT
1. **Escaneo Automático de Secretos (L1)**: Ejecutar Gitleaks o TruffleHog en el repositorio de código fuente, incluyendo la búsqueda en el historial de commits.
2. **Revisión de Archivos de Configuración (L1)**: Inspeccionar archivos `.env.example`, `.yml`, `.properties` confirmando que no se hayan subido versiones de producción con valores reales.
3. **Análisis de Logs (L1)**: Buscar funciones de depuración que impriman objetos de petición HTTP completos (p.ej., `logger.debug(request)`).

## SECURITY CONDITIONS
- Ningún secreto harcodeado en el código fuente ni en el historial de Git.
- Uso de gestores de secretos centralizados (HashiCorp Vault, AWS Secrets Manager, GCP Secret Manager).
- Secretos inyectados dinámicamente como variables de entorno al iniciar el contenedor o proceso.
- Archivos de configuración local con secretos reales excluidos del control de versiones mediante `.gitignore`.

## WEAKNESS INDICATORS
- Cadenas con asignaciones sospechosas (p.ej., `password = "123456"`, `api_key = "AIzaSy..."`).
- Archivos `.pem` o `.key` en la estructura de directorios del proyecto.
- Secretos reales en el historial de Git que no hayan sido revocados tras ser borrados del último commit.

## FALSE POSITIVE CONSIDERATIONS
- **Credenciales de Prueba**: Valores ficticios de base de datos local para testing (`db_pass = "password_test"`) que no suponen riesgo de producción.
- **Formateadores y Fórmulas**: Strings con entropía alta que resulten ser hashes estáticos no confidenciales o IDs de recursos no sensibles.

## EVIDENCE TO COLLECT
- Fragmento de código afectado ocultando/redactando al menos el 80% del secreto (p.ej. `API_KEY = "AIzaSy**************"`).
- Archivo y línea del secreto expuesto.
- Hash del commit de Git afectado.

## RISK CONSIDERATIONS
- Compromiso inmediato de servicios externos e infraestructura cloud si las credenciales son de administración.
- Multas por regulaciones si se exponen claves que protegen PII.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A05:2021-Security Misconfiguration.
- OWASP ASVS: Sección 6.4 (Secret Management).
- CWE: CWE-798 (Use of Hard-coded Credentials).

## TOOL OPTIONS
- Herramientas Especializadas: Gitleaks, TruffleHog.
- SAST: Semgrep, Bandit.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Secreto real detectado y verificado (no es necesario intentar su uso).
- SC-06 DATA EXPOSURE BEYOND NEED: Redactar siempre la evidencia para no almacenar secretos en el reporte final.
- SC-11 CREDENTIAL BOUNDARY: Detenerse si el análisis requiere usar el secreto descubierto para probar acceso.

## OUTPUT
- Reporte detallado de secretos expuestos (con censura de strings).
- Recomendaciones de rotación y saneamiento de Git.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE

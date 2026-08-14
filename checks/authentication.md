# Check — Authentication

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar el almacenamiento de contraseñas, configuraciones de hashing, mecanismos de MFA, gestión de sesiones, tokens de autenticación (JWT) y protecciones contra ataques de fuerza bruta, lockout de cuentas y enumeración de usuarios.

## APPLICABILITY
Cualquier aplicación o API que implemente flujos de login, registro, recuperación de contraseña o autenticación externa (OAuth/OIDC).

## PREREQUISITES
1. Código fuente de la lógica de login, registro y tokens.
2. Acceso a base de datos de prueba para verificar esquemas de usuarios.
3. Cuentas de prueba válidas y credenciales asociadas.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis de código, hashing y dependencias. MODE 2 (L2/L3) para validación interactiva de sesiones y rate limiting.

## WHAT TO INSPECT
- Almacenamiento de credenciales: Algoritmo de hash (Argon2id, bcrypt, PBKDF2).
- Autenticación multifactor (MFA): TOTP, WebAuthn, códigos de respaldo.
- Gestión de sesiones: Atributos de cookies, timeouts por inactividad, revocación en logout.
- Seguridad en JWT: Algoritmo (`RS256`, `ES256`), validación de firma, claim de expiración (`exp`), claves simétricas débiles.
- Recuperación de cuentas y políticas de bloqueo lockout temporales.
- Enumeración de usuarios: Respuestas uniformes ante usuarios válidos e inválidos.

## HOW TO INSPECT
1. **Verificación de Hashing (L1)**: Inspeccionar en código el uso de algoritmos seguros (p.ej., Argon2id con parámetros correctos).
2. **Revisión de JWT (L1)**: Decodificar tokens capturados, revisar firma, claims y si se permite el algoritmo `"none"`.
3. **Análisis de Logout (L2)**: Validar si un token de sesión sigue siendo aceptado por la API tras haber realizado una petición de logout.
4. **Verificación de Lockout (L2)**: Enviar múltiples peticiones erróneas controladas para verificar el bloqueo de la cuenta.

## SECURITY CONDITIONS
- Las contraseñas se almacenan únicamente usando Argon2id o bcrypt con un factor de coste mínimo adecuado.
- MFA obligatorio para todos los roles con privilegios.
- JWT firmado digitalmente usando algoritmos asimétricos robustos (RS256/ES256).
- Respuestas idénticas y lockout/rate limiting activo en endpoints de autenticación para evitar enumeración.

## WEAKNESS INDICATORS
- Contraseñas procesadas con MD5, SHA1 o SHA256 directo en base de datos.
- Cookies de sesión persistentes sin expiración explícitamente o sin atributos HttpOnly y Secure.
- El servidor acepta JWT con `alg: "none"`.
- Mensajes de error como "Usuario no encontrado" o "Contraseña incorrecta" diferenciados.

## FALSE POSITIVE CONSIDERATIONS
- **Hashing en Frontend**: Cifrado o hashing en el navegador que luego es re-procesado correctamente en el servidor.
- **Tokens de Corta Duración**: JWT simétricos (HS256) con claves robustas rotadas frecuentemente en un entorno cerrado de microservicios.

## EVIDENCE TO COLLECT
- Configuración del módulo de autenticación o de la librería JWT.
- Captura de cabeceras HTTP de respuesta de login mostrando cookies.
- Respuestas del servidor a intentos fallidos de autenticación.

## RISK CONSIDERATIONS
- Compromiso total de cuentas mediante ataques de fuerza bruta o relleno de credenciales.
- Secuestro de sesión por robo de tokens.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A02:2021-Cryptographic Failures, A07:2021-Identification and Authentication Failures.
- OWASP ASVS: Sección 2 (Authentication), Sección 3 (Session Management).
- CWE: CWE-307 (Improper Restriction of Excessive Authentication Attempts), CWE-522 (Insufficiently Protected Credentials).

## TOOL OPTIONS
- Analizadores JWT: jwt.io, PyJWT.
- SAST: Semgrep, Bandit.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Vulnerabilidad de hashing o autenticación verificado en el código.
- SC-04 ACCOUNT IMPACT: Bloqueo lockout inadvertido de cuentas de prueba debido a rate limits activos.

## OUTPUT
- Informe detallado del estado de controles de autenticación.
- Hallazgos según `templates/finding.md`.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE

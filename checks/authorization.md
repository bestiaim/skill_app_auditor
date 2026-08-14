# Check — Authorization

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar los controles de autorización aplicados en la aplicación para prevenir fallos de escalada de privilegios horizontal y vertical, IDOR (Insecure Direct Object Reference), BOLA, BFLA y asegurar el principio de mínimo privilegio.

## APPLICABILITY
Aplicable a cualquier aplicación multiusuario o API con diferentes roles y niveles de acceso a recursos.

## PREREQUISITES
1. Matriz de roles y permisos definida en la documentación.
2. Al menos dos cuentas de prueba para cada rol/nivel de privilegio.
3. Código fuente del middleware o anotaciones de autorización.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis estático del flujo de autorización y decoradores en código fuente. MODE 2 (L2/L3) para validación interactiva de escalada de privilegios utilizando cuentas de diferentes roles (con autorización granular).

## WHAT TO INSPECT
- Controles de acceso basados en Roles (RBAC) y Atributos (ABAC).
- Validación de autorización en todas las peticiones (server-side enforcement).
- Seguridad a nivel de fila de base de datos (Row-Level Security - RLS).
- Insecure Direct Object References (IDOR/BOLA): Acceso a recursos ajenos modificando IDs.
- Escalada de privilegios horizontal (entre usuarios del mismo nivel) y vertical (hacia administradores).
- Controles a nivel de propiedad de objetos en respuestas de API.

## HOW TO INSPECT
1. **Auditoría de Rutas y Decoradores (L1)**: Buscar controladores o controladores de API que carezcan de directivas de autorización (p.ej. `@Authorize`, `@RequiresRole`).
2. **Verificación de IDOR en Código (L1)**: Comprobar si las queries a la base de datos validan el ID del recurso junto al ID del usuario autenticado (p.ej., `WHERE id = ? AND owner_id = ?`).
3. **Prueba de Escalada Vertical (L2)**: Capturar una petición legítima de un rol privilegiado y reenviarla sustituyendo únicamente la cabecera de autenticación por la de un usuario de bajo privilegio.

## SECURITY CONDITIONS
- Todas las decisiones de autorización se toman estrictamente en el lado del servidor.
- El sistema utiliza por defecto una postura de denegación implícita ("default deny").
- Cada recurso expuesto requiere una comprobación explícita de propiedad del objeto (RLS).
- Mínimo privilegio aplicado a todas las cuentas y servicios de backend.

## WEAKNESS INDICATORS
- Rutas administrativas accesibles sin requerir tokens específicos (p.ej., `/admin/dashboard` sin validación).
- Métodos que consultan recursos basándose únicamente en parámetros de entrada sin validar la sesión.
- Lógica de autorización que reside únicamente en el cliente frontend (javascript oculta botones).

## FALSE POSITIVE CONSIDERATIONS
- **Rutas Públicas Intencionadas**: Recursos que de forma justificada son accesibles de forma pública (p.ej. `/api/public/profile`).
- **Lógica Delegada**: Comprobaciones de autorización realizadas en un microservicio de autorización centralizado antes de llegar al servicio auditado.

## EVIDENCE TO COLLECT
- Matriz de control de accesos del código fuente.
- Peticiones HTTP paralelas que muestren diferencias en códigos de estado (`200 OK` vs `403 Forbidden`).
- Capturas de directivas de configuración de seguridad de frameworks.

## RISK CONSIDERATIONS
- Compromiso masivo de datos de otros usuarios (IDOR masivo).
- Control total del sistema si se realiza escalada vertical exitosa.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A01:2021-Broken Access Control.
- OWASP ASVS: Sección 4 (Access Control).
- CWE: CWE-285 (Improper Authorization), CWE-639 (Access Control Bypass Through User-Controlled Key).

## TOOL OPTIONS
- SAST: Semgrep, Bandit, CodeQL.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Bypass de autorización verificado estáticamente.
- SC-05 DATA MODIFICATION: Detener la prueba si la verificación de IDOR implica alterar datos reales de otros usuarios.

## OUTPUT
- Matriz de cumplimiento de controles de acceso.
- Hallazgos según `templates/finding.md`.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE

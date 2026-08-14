# Check — Security Configuration

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar las configuraciones del framework, servidor web e infraestructura de la aplicación para identificar fallos de configuración de seguridad, interfaces administrativas expuestas, configuraciones predeterminadas e interfaces de depuración activas en producción.

## APPLICABILITY
Cualquier entorno de desarrollo, servidor web (Nginx, Apache), balanceador de carga o framework de aplicación.

## PREREQUISITES
1. Archivos de configuración del framework (p.ej., `settings.py`, `application.yml`, `web.xml`).
2. Archivos de configuración del servidor web (`nginx.conf`).
3. Acceso a endpoints administrativos de prueba.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis de archivos de configuración estáticos y cabeceras de respuesta del servidor. MODE 2 (L2/L3) para validar endpoints administrativos ocultos o probar accesos a consolas (con autorización).

## WHAT TO INSPECT
- Modo Depuración (Debug mode): Verificar que esté deshabilitado globalmente en entornos de producción.
- Contraseñas y cuentas predeterminadas del framework o servidor web.
- Exposición de interfaces de administración (p.ej., Django Admin, Actuator en Spring Boot, consola de Jenkins).
- Archivos residuales expuestos en la raíz web (p.ej., archivos de respaldo `.bak`, `.old`, repositorios `.git`).
- Listado de directorios (Directory Listing) activo en el servidor web.
- Exposición de información del servidor (cabeceras `Server`, `X-Powered-By` detalladas).

## HOW TO INSPECT
1. **Auditoría de Parámetros Debug (L1)**: Buscar directivas como `DEBUG = True`, `development_mode: true` en archivos de configuración.
2. **Revisión de Raíz Web (L1)**: Buscar archivos comunes huérfanos de despliegue mediante un script estático o mapeo local.
3. **Comprobación de Cabeceras (L1)**: Analizar la respuesta HTTP buscando firmas que revelen la versión exacta del sistema operativo o servidor web.

## SECURITY CONDITIONS
- Modo depuración desactivado en producción.
- Todas las cuentas predeterminadas de servicios externos o bases de datos eliminadas o modificadas.
- Consolas de administración restringidas a redes internas o protegidas con autenticación robusta y MFA.
- Listado de directorios web deshabilitado (`autoindex off` en Nginx).
- Eliminación de cabeceras que revelen marcas y versiones específicas de servidores.

## WEAKNESS INDICATORS
- Mensajes de error verbosos (trazas de pila completas) mostrados al usuario final ante errores 500.
- Presencia del directorio `.git` o archivos `.zip` de respaldo accesibles desde el navegador.
- Endpoints de monitoreo y depuración (`/actuator`, `/debug/pprof`) expuestos a internet sin autenticación.

## FALSE POSITIVE CONSIDERATIONS
- **Entorno de Staging controlado**: Configuraciones de depuración activadas de forma justificada en un entorno de desarrollo aislado protegido por IP.

## EVIDENCE TO COLLECT
- Archivo de configuración con parámetros débiles identificados.
- Capturas de respuestas de error que muestren trazas de código.
- Petición HTTP e información de cabeceras.

## RISK CONSIDERATIONS
- Divulgación masiva de información del código y base de datos a través de interfaces de depuración expuestas.
- Toma de control de la consola administrativa si se usan credenciales predeterminadas.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A05:2021-Security Misconfiguration.
- OWASP ASVS: Sección 14 (Configuration).
- CWE: CWE-16 (Configuration Problems), CWE-200 (Exposure of Sensitive Information).

## TOOL OPTIONS
- SAST: Semgrep, Bandit, CodeQL.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Configuración insegura validada en los archivos fuente del proyecto.
- SC-09 SCOPE BOUNDARY: Acceso a consolas que pertenezcan a la infraestructura de red del cliente fuera del alcance.

## OUTPUT
- Análisis del estado de las configuraciones de seguridad del sistema.
- Recomendaciones de endurecimiento de servidores.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE

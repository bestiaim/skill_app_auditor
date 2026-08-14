# Check — Source Code Analysis

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Guiar de forma sistemática el análisis de código fuente adaptado a múltiples lenguajes de programación, identificando vulnerabilidades mediante el rastreo de flujos de datos desde puntos de entrada hasta sumideros inseguros sin controles intermedios.

## APPLICABILITY
Proyectos de software con acceso al repositorio de código fuente completo o parcial (análisis White-Box).

## PREREQUISITES
1. Acceso de lectura al código fuente del proyecto.
2. Identificación del lenguaje de programación y frameworks principales del proyecto.
3. Herramientas SAST configuradas para el lenguaje de destino.

## DEFAULT MODE
MODE 1 (L0/L1) permitido en todo momento (análisis estático y rastreo manual de código). MODE 2 no aplica en este check a menos que se requiera validación activa del comportamiento de runtime del intérprete en entorno aislado.

## WHAT TO INSPECT
- Puntos de entrada (Sources): Parámetros de petición HTTP, cabeceras, archivos leídos, sockets de red, inputs de consola.
- Flujo de datos (Data Flow): Variables que transportan entradas del usuario a lo largo de clases y funciones.
- Validaciones y Transformaciones: Funciones de sanitización, casting de tipos, expresiones regulares de validación.
- Sumideros inseguros (Sinks): Queries SQL dinámicas, ejecución de comandos, renderizadores de plantillas, APIs de archivos.
- Controles de seguridad: Implementaciones de autenticación, middlewares de autorización, cifrado de datos.

## HOW TO INSPECT
1. **Identificación de Tecnología (L0)**: Detectar el lenguaje de programación, las librerías del manifiesto y la estructura de directorios.
2. **Ejecución SAST Estricta (L1)**: Ejecutar herramientas SAST específicas ( Bandit para Python, Semgrep, GoSec, etc.) aplicando reglas focalizadas.
3. **Trazado de Flujo de Datos (L1)**: Seleccionar un punto de entrada crítico (p.ej., controlador de login o de carga de perfil) y realizar un análisis de flujo (Taint Analysis) de los parámetros hacia los sinks correspondientes.
4. **Análisis de Confianza (L1)**: Clasificar los hallazgos en: CONFIRMED (verificado en código), HIGH CONFIDENCE (flujo rastreado pero faltan datos de configuración runtime), PROBABLE (sospecha fuerte) o POTENTIAL (patrón común pero controlado).

## SECURITY CONDITIONS
- Todas las entradas de usuario son validadas en el punto de entrada mediante esquemas o allowlists.
- Uso exclusivo de APIs parametrizadas u ORMs para consultas de base de datos.
- Desinfección contextual aplicada inmediatamente antes de renderizar datos en el navegador.
- Sin llamadas dinámicas a funciones de ejecución de procesos (`exec`, `eval`, `system`) con datos variables.
- Controles de autorización enforced en todos los puntos de entrada/controladores.

## WEAKNESS INDICATORS
- Presencia de variables de entrada concatenadas directamente en strings de consulta SQL.
- Uso de funciones inseguras nativas del lenguaje (p.ej., `pickle.loads` en Python, `unserialize` en PHP, `unsafe` en Go).
- Exclusiones manuales o comentarios de supresión de alertas de seguridad (p.ej., `# nosec`, `// gocyclo:ignore`).
- Controladores sin validación de permisos en la firma del método o anotaciones correspondientes.

## FALSE POSITIVE CONSIDERATIONS
- **Controladores Inactivos**: Código de prueba, endpoints huérfanos o funciones deprecadas no registradas en el enrutador de producción.
- **Validación Indirecta**: Parámetros que ya han sido convertidos a enteros (`int()`) o sanitizados por un middleware global antes de llegar al controlador.

## EVIDENCE TO COLLECT
- Nombre del archivo y rango de líneas de código exactas.
- Fragmento de código que ilustre el flujo Taint (Source -> Sink).
- Reporte crudo de la herramienta SAST utilizada.

## RISK CONSIDERATIONS
- Alto impacto potencial en caso de inyección (SQLi, RCE, Command Injection).
- Riesgo de falsos negativos si las reglas SAST son demasiado restrictivas.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A03:2021-Injection, A04:2021-Insecure Design.
- CWE: CWE-20 (Improper Input Validation), CWE-116 (Improper Encoding or Escaping of Output).
- CAPEC: Generalizado en base a la vulnerabilidad específica identificada.

## TOOL OPTIONS
- SAST: Semgrep, Bandit, CodeQL.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Código vulnerable perfectamente trazado en el archivo fuente.
- SC-09 SCOPE BOUNDARY: Acceso a librerías de terceros externas sin código disponible.

## OUTPUT
- Mapeo de flujos inseguros de código.
- Hallazgos detallados de código fuente según `templates/finding.md`.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE

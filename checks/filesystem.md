# Check — Filesystem Security

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar los controles del sistema de archivos de la aplicación para prevenir accesos no autorizados a archivos del sistema, inyecciones de ruta (Path Traversal), descargas arbitrarias y almacenamiento inseguro de archivos temporales.

## APPLICABILITY
Aplicable a cualquier aplicación que lea, escriba o manipule archivos en el almacenamiento del sistema operativo host.

## PREREQUISITES
1. Código fuente que interactúe con el File API de la plataforma.
2. Configuración de permisos de directorios de almacenamiento de la app.
3. Cuentas de prueba con capacidad de interactuar con subidas/descargas de archivos.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis de código de operaciones de archivo y permisos estáticos de directorios. MODE 2 (L2/L3) para validar fallos de path traversal enviando payloads estructurados (con autorización).

## WHAT TO INSPECT
- Permisos del sistema de archivos: Permisos de lectura/escritura en directorios de la app (mínimo privilegio).
- Path Traversal: Sanitización de entradas del usuario antes de concatenarlas en rutas de archivos (`../`).
- Almacenamiento seguro: Ubicación de archivos temporales y uso de APIs seguras de creación de temporales.
- Enlaces simbólicos: Prevención de ataques de Symlink Race y Link Follow.
- Subidas de archivos: Ubicación y permisos de ejecución en directorios donde se guardan archivos subidos por usuarios.

## HOW TO INSPECT
1. **Revisión de Concatenación de Rutas (L1)**: Buscar llamadas como `open(base_path + user_input)` en el código fuente.
2. **Auditoría de Permisos Locales (L1)**: Verificar los permisos efectivos de los archivos de configuración del proyecto (p.ej., asegurar que no tengan permisos de lectura pública `777` o `World-Readable`).
3. **Prueba de Path Traversal Controlada (L2)**: Enviar peticiones a endpoints de descarga intentando recuperar archivos conocidos (como `etc/passwd` o `win.ini`) utilizando caracteres de escape (`../`).

## SECURITY CONDITIONS
- Todas las rutas de archivos se resuelven utilizando funciones de resolución canónica absoluta (p.ej. `Path.resolve()` en JS o `os.path.realpath()` en Python) y se valida que la ruta resuelta pertenezca a un directorio base permitido.
- Permisos de archivos restringidos estrictamente al usuario de ejecución del servicio (p.ej., `chmod 600` para claves privadas).
- Archivos temporales generados con nombres aleatorios no predecibles en directorios aislados.
- Subidas de archivos almacenadas en volúmenes dedicados sin permisos de ejecución.

## WEAKNESS INDICATORS
- Código que utiliza variables del usuario directamente para abrir archivos sin escapar caracteres especiales.
- Archivos confidenciales de la aplicación (claves, bases de datos locales) con permisos de lectura para todos los usuarios locales del sistema operativo.
- Almacenamiento de archivos temporales en directorios compartidos (`/tmp`) con nombres predecibles (p.ej., `temp_user_id.txt`).

## FALSE POSITIVE CONSIDERATIONS
- **Rutas Relativas Internas**: Rutas construidas en código utilizando variables internas no accesibles ni controlables por el usuario final (p.ej., carga de plantillas HTML fijas).

## EVIDENCE TO COLLECT
- Fragmento del código fuente vulnerable.
- Listado de permisos de directorios del sistema de archivos.
- Estructura de la petición y respuesta que demuestre la lectura de un archivo fuera del directorio autorizado.

## RISK CONSIDERATIONS
- Fuga total de archivos del sistema operativo host (lectura de claves, configuraciones, credenciales).
- Sobrescritura de archivos críticos del sistema que resulte en RCE o denegación de servicio.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A01:2021-Broken Access Control.
- OWASP ASVS: Sección 12 (File and Resources Security).
- CWE: CWE-22 (Improper Limitation of a Pathname to a Restricted Directory), CWE-377 (Insecure Temporary File).

## TOOL OPTIONS
- SAST: Semgrep, Bandit, CodeQL.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Path traversal demostrado en el análisis de código o mediante una sola petición de validación exitosa.
- SC-02 UNEXPECTED STATE CHANGE: El proceso altera o elimina archivos del sistema durante la auditoría.
- SC-05 DATA MODIFICATION: Detenerse inmediatamente antes de intentar sobrescribir archivos del sistema.

## OUTPUT
- Análisis del manejo del sistema de archivos.
- Hallazgos detallados de almacenamiento según `templates/finding.md`.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE

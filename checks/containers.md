# Check — Container Security

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar la postura de seguridad de las imágenes de contenedor (Docker/OCI) y sus configuraciones de ejecución, identificando imágenes base vulnerables, ejecución como superusuario, privilegios innecesarios, exposición de puertos y secretos embebidos.

## APPLICABILITY
Aplicaciones empaquetadas en imágenes de contenedor Docker, Kubernetes o equivalentes.

## PREREQUISITES
1. Archivos de definición de contenedores (Dockerfile, compose.yml).
2. Manifiestos de Kubernetes u orquestación si aplica.
3. Herramientas de escaneo de vulnerabilidades de imágenes instaladas.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis estático de Dockerfiles y manifiestos. MODE 2 (L2/L3) para validar configuraciones de ejecución activa en un entorno Docker aislado (bajo autorización).

## WHAT TO INSPECT
- Imagen base: Uso de imágenes oficiales, actualizadas y minimalistas (distroless, alpine).
- Ejecución de procesos: Presencia de la directiva `USER` no root.
- Capacidades de Linux y modo privilegiado (`--privileged`, `cap-add`).
- Secretos: Presencia de claves, contraseñas o tokens en el Dockerfile o en las capas de la imagen.
- Puertos y Redes: Puertos expuestos innecesarios y aislamiento de red del contenedor.
- Sistemas de archivos: Montaje de directorios host de forma insegura (p.ej., montar `/var/run/docker.sock`).
- Límites de recursos: Configuración de límites de CPU y memoria para prevenir DoS local.

## HOW TO INSPECT
1. **Análisis de Dockerfile (L1)**: Buscar directivas `USER root` o la ausencia de la directiva `USER`.
2. **Escaneo de Imagen (L1)**: Ejecutar Trivy o Grype contra la imagen compilada para listar vulnerabilidades de paquetes de SO.
3. **Auditoría de Montajes (L1/L2)**: Inspeccionar el archivo compose.yml o manifiestos de Kubernetes buscando montajes de directorios críticos con acceso de escritura.

## SECURITY CONDITIONS
- El proceso principal del contenedor se ejecuta como un usuario no privilegiado (UID >= 10000).
- Imagen base minimalista con el mínimo número de librerías instaladas.
- Sistema de archivos del contenedor montado como de solo lectura (`read-only root filesystem`).
- Variables de entorno sin secretos harcodeados; inyección mediante Secrets de Kubernetes o volumen temporal.
- Socket de Docker del host protegido y no compartido con los contenedores de aplicación.

## WEAKNESS INDICATORS
- Dockerfile sin directiva `USER`, ejecutando por defecto como Root.
- Directivas `ENV` que definen contraseñas de bases de datos o claves de producción.
- Contenedores que se inician con el flag `--privileged` o con `network_mode: host`.
- Instalación de utilidades innecesarias en producción (`curl`, `netcat`, `compiler tools`).

## FALSE POSITIVE CONSIDERATIONS
- **Root temporal**: Contenedores que inician como root para realizar tareas de bootstrapping (como cambiar de propietario directorios montados) y luego degradan privilegios al usuario de la aplicación.
- **Herramientas de depuración justificadas**: Imágenes destinadas exclusivamente a diagnóstico y soporte interno.

## EVIDENCE TO COLLECT
- Dockerfile completo del contenedor afectado.
- Listado de vulnerabilidades críticas detectadas en la imagen base.
- Configuración de ejecución (compose.yml, deployment.yaml).

## RISK CONSIDERATIONS
- Escape de contenedor si se compromete un proceso ejecutado como root con acceso al socket de Docker del host.
- Agotamiento de recursos en el nodo host si no se configuran límites de CPU/memoria.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A05:2021-Security Misconfiguration.
- CWE: CWE-250 (Execution with Unnecessary Privileges), CWE-732 (Incorrect Permission Assignment for Critical Resource).

## TOOL OPTIONS
- Escáneres de Imágenes: Trivy, Grype.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Ejecución confirmada como root o secreto harcodeado en capas expuestas del contenedor.
- SC-02 UNEXPECTED STATE CHANGE: El contenedor altera archivos del host local durante la auditoría.

## OUTPUT
- Informe detallado del nivel de robustecimiento de imágenes y despliegue.
- Recomendaciones de migración a imágenes minimalistas y seguras.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE

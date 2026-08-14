# Check — CI/CD Pipeline Security

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar los workflows de integración y despliegue continuo (CI/CD) para identificar fallos de inyección de comandos en variables, permisos excesivos en tokens, runners mal configurados y manejo inseguro de secretos.

## APPLICABILITY
Sistemas de control de versiones con pipelines automatizados (GitHub Actions, GitLab CI, Jenkins, Azure DevOps).

## PREREQUISITES
1. Acceso de lectura a las configuraciones de pipeline (`.github/workflows/`, `.gitlab-ci.yml`, `Jenkinsfile`).
2. Configuración de permisos de los tokens de ejecución de la plataforma.
3. Permisos de lectura en las variables de entorno de CI/CD (sin requerir ver el secreto real).

## DEFAULT MODE
MODE 1 (L0/L1) para análisis de la estructura del pipeline, configuración de permisos y directivas de runners. MODE 2 (L2/L3) para validar la inyección de comandos en entornos de ejecución simulados (con autorización).

## WHAT TO INSPECT
- Permisos del token de CI/CD (`GITHUB_TOKEN` permisos mínimos de lectura).
- Inyección de comandos: Workflows que interpolen entradas variables (como nombres de rama, issues o PRs) en scripts bash.
- Aislamiento de Runners: Uso de runners autohospedados (Self-hosted runners) sin sandboxing.
- Integración de herramientas de seguridad (SAST, SCA, Linters) en el pipeline.
- Control de cambios: Protección de ramas (Branch Protection) y aprobación requerida para el despliegue.
- Almacenamiento de logs de compilación (verificación de que no se impriman secretos).

## HOW TO INSPECT
1. **Auditoría de Manifiestos de Workflows (L1)**: Buscar patrones como `${{ github.event.head_commit.message }}` embebidos directamente dentro de sentencias `run: | ...`.
2. **Revisión de Permisos de Token (L1)**: Confirmar que los jobs declaren explícitamente `permissions: contents: read` en lugar de heredar permisos amplios de escritura por defecto.
3. **Verificación de Reglas de Rama (L1)**: Validar en la configuración de la plataforma que se requiera aprobación de Pull Requests y pruebas aprobadas antes de la fusión.

## SECURITY CONDITIONS
- Permisos de escritura desactivados por defecto para el token del pipeline.
- Entradas externas desinfectadas antes de ser procesadas por scripts de compilación.
- Runners autohospedados aislados y sin acceso a redes internas corporativas no autorizadas.
- Secreto de CI/CD cargado exclusivamente en memoria durante la fase del pipeline que lo requiera.
- Ramas principales (`main`, `master`) protegidas contra escrituras directas.

## WEAKNESS INDICATORS
- Interpolación directa de datos dinámicos provenientes de Pull Requests externos dentro del intérprete Bash del runner.
- Configuración de runners autohospedados compartidos en repositorios públicos.
- Ejecución de pipelines ante PRs de forks externos sin aprobación de un colaborador (`pull_request_target` mal configurado).

## FALSE POSITIVE CONSIDERATIONS
- **Parámetros Sanitizados previamente**: Variables interpoladas que se originan de fuentes internas estrictamente controladas (p.ej. un hash de commit generado por el propio sistema).

## EVIDENCE TO COLLECT
- Copia del archivo de configuración del pipeline afectado.
- Fragmento exacto del script donde ocurre la interpolación insegura.
- Captura de pantalla de la política de permisos del repositorio.

## RISK CONSIDERATIONS
- Toma de control del repositorio y del entorno cloud de despliegue si se roban los secretos del runner.
- Compromiso del código fuente entregado a producción (inyección de malware).

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A05:2021-Security Misconfiguration, A08:2021-Software and Data Integrity Failures.
- OWASP Top 10 CI/CD Security: CICD-SEC-01 (Flow Control Abuse), CICD-SEC-04 (Credential Management), CICD-SEC-06 (Insufficient Pipeline Tainting).

## TOOL OPTIONS
- Linters de Workflows: `actionlint` (GitHub Actions).

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Permiso de escritura excesivo o inyección de comandos identificada estáticamente en el workflow.
- SC-05 DATA MODIFICATION: Detener la actividad si el pipeline intenta realizar cambios en las ramas principales de código.

## OUTPUT
- Informe detallado de seguridad en la tubería de integración y entrega.
- Recomendaciones de endurecimiento de pipelines.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE

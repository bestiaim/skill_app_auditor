# Check — Dependencies and SCA

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar las dependencias directas y transitivas de la aplicación para identificar vulnerabilidades conocidas (CVE), componentes obsoletos (EOL), dependencias abandonadas y licencias incompatibles, asegurando la reachability real del fallo.

## APPLICABILITY
Cualquier aplicación de software que utilice gestores de paquetes y librerías externas.

## PREREQUISITES
1. Manifiestos de dependencias (`package.json`, `requirements.txt`, `pom.xml`, `go.mod`, `Cargo.toml`).
2. Archivos de bloqueo de versión (`package-lock.json`, `poetry.lock`, `Cargo.lock`).
3. Herramientas SCA configuradas.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis estático de manifiestos, escaneo automático de vulnerabilidades e inventario de componentes. MODE 2 no aplica normalmente a menos que se requiera simulación dinámica del impacto de la librería.

## WHAT TO INSPECT
- Manifiestos y archivos Lock de dependencias directas y transitivas.
- Versiones de componentes vs listado de CVEs activos.
- Licencias asociadas a las dependencias (GPL, Apache, MIT) para verificar cumplimiento.
- Componentes al final de su ciclo de vida (EOL) o sin soporte activo.
- Reachability de las funciones vulnerables en el código principal.

## HOW TO INSPECT
1. **Inventario de Dependencias (L0/L1)**: Extraer la lista de componentes y sus versiones exactas a partir de los lockfiles.
2. **Escaneo SCA (L1)**: Ejecutar herramientas automáticas (p.ej. `npm audit`, `pip-audit`, `safety`, `trivy`).
3. **Análisis de Reachability (L1)**: Si se reporta una vulnerabilidad en una librería, verificar si la aplicación realmente importa y ejecuta el método vulnerable de la librería afectada.

## SECURITY CONDITIONS
- Todas las dependencias se analizan periódicamente en busca de vulnerabilidades.
- Dependencias actualizadas a versiones estables y con soporte de seguridad.
- Lockfiles comprometidos para garantizar la reproducibilidad segura de la compilación.
- Licencias compatibles con la política de distribución de la aplicación.

## WEAKNESS INDICATORS
- Lockfiles ausentes en el control de versiones (compilaciones no deterministas).
- Uso de componentes con vulnerabilidades críticas (p.ej. Log4j vulnerable) reportados desde hace meses.
- Dependencias que no han recibido commits o actualizaciones en más de 2 años.

## FALSE POSITIVE CONSIDERATIONS
- **Vulnerabilidad No Expuesta**: La librería tiene un CVE crítico en una función que no es importada ni alcanzable por el código de la aplicación.
- **Entorno de Desarrollo**: Alertas de vulnerabilidades críticas en librerías utilizadas únicamente para formatear código en el entorno local (`devDependencies`).

## EVIDENCE TO COLLECT
- Nombre de la dependencia vulnerable, versión actual y versión segura recomendada.
- Identificador de la alerta (CVE-YYYY-XXXX).
- Fragmento de código donde se importa o invoca la dependencia.

## RISK CONSIDERATIONS
- Explotación de vulnerabilidades de terceros (p.ej., deserialización insegura en un framework).
- Problemas legales por uso indebido de licencias.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A06:2021-Vulnerable and Outdated Components.
- OWASP ASVS: Sección 14.2 (Dependency Management).
- CWE: CWE-1395 (Dependency on Vulnerable Third-Party Component).

## TOOL OPTIONS
- Herramientas Libres: `npm audit`, `pip-audit`, `safety`, `trivy`, `cargo-audit`.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Dependencia vulnerable crítica identificada en manifiesto de producción.
- SC-09 SCOPE BOUNDARY: El análisis requiere auditar dependencias del propio sistema operativo host de testing.

## OUTPUT
- Matriz detallada de dependencias con vulnerabilidades identificadas.
- Recomendación de versiones de actualización.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE
